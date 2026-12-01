"""Simulados sobre PDFs oficiais da ACCESS e cartão-resposta digital.

Lê PDF diretamente da banca no navegador e registra as marcações no Neon.
O gabarito é mantido no servidor até a entrega, com tratamento de anuladas.
"""
from __future__ import annotations

from datetime import datetime, timezone
from flask import Blueprint, g, request

from auth import ApiError, login_required
from db import dumps, loads, now, tx
from conteudo.provas_access_oficiais import PAPERS
from conteudo.comentarios_access import coverage, get_explanation

bp = Blueprint("provas_access", __name__, url_prefix="/api")
CATALOG = {p["slug"]: p for p in PAPERS}
if len(CATALOG) != len(PAPERS):
    raise ValueError("Identificadores duplicados nas provas oficiais.")


def _validate_catalog() -> None:
    for p in PAPERS:
        count = p["sections"][-1][2]
        if len(p["answer_key"]) != count or p["options"] not in (4, 5):
            raise ValueError(f"Gabarito sem correspondência ao caderno: {p['slug']}")
        permitted = "ABCDE"[:p["options"]] + "X"
        if any(letter not in permitted for letter in p["answer_key"]):
            raise ValueError(f"Gabarito possui alternativa incompatível com caderno: {p['slug']}")
        next_num = 1
        for _, start, end in p["sections"]:
            if start != next_num or end < start:
                raise ValueError(f"Intervalos quebrados: {p['slug']}")
            next_num = end + 1


_validate_catalog()


def _metadata(p: dict) -> dict:
    keys = ("slug", "title", "year", "kind", "options", "duration_min",
            "exam", "official", "sections", "correction")
    r = {key: p[key] for key in keys if key in p}
    r["total"] = len(p["answer_key"])
    r["annulled_count"] = p["answer_key"].count("X")
    r["explanations"] = coverage(p["slug"])
    r["note"] = ("Caderno original publicado pelo Instituto ACCESS. "
                 "O aluno marca alternativas aqui, mas lê o enunciado no PDF. "
                 "A banca é diferente do concurso de Birigui.")
    return r


def _get_paper(slug: str) -> dict:
    p = CATALOG.get(slug)
    if not p:
        raise ApiError(404, "Prova oficial não cadastrada.")
    return p


def _get_attempt(db, aid: int):
    row = db.one("SELECT * FROM access_paper_attempts WHERE id=? AND user_id=?",
                 (aid, g.user["id"]))
    if not row:
        raise ApiError(404, "Essa tentativa não pertence à sua conta.")
    return row


def _display_attempt(row: dict) -> dict:
    p = _get_paper(row["paper_slug"])
    r = {
        "id": row["id"], "paper": _metadata(p),
        "started_at": row["started_at"], "updated_at": row["updated_at"],
        "finished_at": row["finished_at"],
        "responses": loads(row["responses"], {}),
        "flagged": loads(row["flagged"], []),
        "result": loads(row["result"]),
    }
    if row["finished_at"]:
        # Só revela solução da banca APÓS finalizar a tentativa.
        r["answer_key"] = list(p["answer_key"])
        r["key_url"] = p["key_url"]
    return r


@bp.get("/provas-access")
@login_required
def list_papers():
    with tx() as db:
        rows = db.q(
            "SELECT id, paper_slug, started_at, finished_at, result "
            "FROM access_paper_attempts WHERE user_id=? ORDER BY id DESC LIMIT 120",
            (g.user["id"],),
        )
    attempts = [
        {"id": row["id"], "slug": row["paper_slug"],
         "started_at": row["started_at"], "finished_at": row["finished_at"],
         "result": loads(row["result"])}
        for row in rows if row["paper_slug"] in CATALOG
    ]
    return {"papers": [_metadata(p) for p in PAPERS], "attempts": attempts,
            "notice": "Provas reais de outros órgãos organizadas pela ACCESS. "
                      "A plataforma digitaliza o cartão-resposta, não transcreve o PDF. "
                      "A pontuação é de treinamento e considera anuladas como ponto."}


@bp.post("/provas-access/<slug>/start")
@login_required
def start_paper(slug: str):
    p = _get_paper(slug)
    with tx() as db:
        timestamp = now()
        aid = db.insert("access_paper_attempts", {
            "user_id": g.user["id"], "paper_slug": p["slug"],
            "responses": dumps({}), "flagged": dumps([]),
            "started_at": timestamp, "updated_at": timestamp,
            "finished_at": None, "result": None,
        })
    return {"id": aid}


@bp.get("/provas-access/attempts/<int:aid>")
@login_required
def get_paper_attempt(aid: int):
    with tx() as db:
        row = _get_attempt(db, aid)
    return _display_attempt(row)


@bp.patch("/provas-access/attempts/<int:aid>")
@login_required
def save_paper_attempt(aid: int):
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        raise ApiError(400, "Envie as respostas em JSON válido.")
    with tx() as db:
        row = _get_attempt(db, aid)
        if row["finished_at"]:
            raise ApiError(409, "Prova entregue. Inicie uma nova tentativa para refazer.")
        p = _get_paper(row["paper_slug"])
        response_data = body.get("responses", loads(row["responses"], {}))
        flags = body.get("flagged", loads(row["flagged"], []))
        if not isinstance(response_data, dict) or not isinstance(flags, list):
            raise ApiError(400, "As marcações da prova são inválidas.")
        clean = {}
        for number, choice in response_data.items():
            if not isinstance(number, str) or not number.isdecimal() or not 1 <= int(number) <= len(p["answer_key"]):
                raise ApiError(400, "Número de questão fora do caderno.")
            if type(choice) is not str or len(choice) != 1 or choice not in "ABCDE"[:p["options"]]:
                raise ApiError(400, "Alternativa inválida para esse tipo de prova.")
            clean[str(int(number))] = choice
        if len(flags) > len(p["answer_key"]) or any(
            type(x) is not int or x < 1 or x > len(p["answer_key"]) for x in flags
        ):
            raise ApiError(400, "Marcação de revisão inválida.")
        db.update("access_paper_attempts", aid,
                  {"responses": dumps(clean), "flagged": dumps(sorted(set(flags))),
                   "updated_at": now()})
        updated = _get_attempt(db, aid)
    return _display_attempt(updated)


def _grade(p: dict, choices: dict[str, str]) -> dict:
    detail = []
    for i, correct in enumerate(p["answer_key"], start=1):
        chosen = choices.get(str(i), "")
        annulled = correct == "X"
        ok = annulled or chosen == correct
        detail.append({"number": i, "chosen": chosen, "answer": correct,
                       "annulled": annulled, "correct": ok})
    blocks = []
    for label, start, end in p["sections"]:
        group = detail[start-1:end]
        blocks.append({
            "name": label, "total": len(group),
            "points": sum(q["correct"] for q in group),
            "answered": sum(bool(q["chosen"]) for q in group),
            "annulled": sum(q["annulled"] for q in group),
        })
    points = sum(x["correct"] for x in detail)
    valid = [x for x in detail if not x["annulled"]]
    correct_valid = sum(x["correct"] for x in valid)
    return {
        "total": len(detail), "points": points, "percentage": round(100*points/len(detail), 2),
        "annulled": len(detail)-len(valid), "answered": sum(bool(x["chosen"]) for x in detail),
        "correct_valid": correct_valid, "wrong_valid": sum(bool(x["chosen"]) and not x["correct"] for x in valid),
        "blank_valid": sum(not x["chosen"] for x in valid),
        "precision_valid": round(100*correct_valid/len(valid), 2) if valid else 100,
        "blocks": blocks, "detail": detail,
        "method": "treino: anuladas contam ponto independentemente da marcação",
    }




@bp.get("/provas-access/attempts/<int:aid>/explanations/<int:number>")
@login_required
def question_explanation(aid: int, number: int):
    """Somente após finalização; sem gabarito ou texto inventados."""
    with tx() as db:
        row = _get_attempt(db, aid)
    if not row["finished_at"]:
        raise ApiError(403, "Entregue a prova antes de consultar os comentários e o gabarito.")
    paper = _get_paper(row["paper_slug"])
    if number < 1 or number > len(paper["answer_key"]):
        raise ApiError(404, "Número de questão fora do caderno.")
    item = get_explanation(paper["slug"], number, paper["answer_key"][number-1])
    if item is None:
        return {
            "available": False, "question": number,
            "message": "A correção por alternativa desta questão ainda não foi revisada. "
                       "O gabarito oficial pode ser conferido na tela de resultados.",
            "source": paper["exam"],
        }
    # Links reais de aulas existentes, por correspondência de títulos;
    # são sugestões de aprofundamento, não comprovação de cobertura da questão.
    hint_terms = {
        31: ("CI/CD", "DevOps"), 32: ("Requisitos",), 33: ("UML", "Casos de uso"),
        34: ("Git",), 35: ("Testes",), 36: ("Scrum", "Kanban"),
        37: ("XML", "XPath"), 38: ("Ordenação", "Algoritmos"),
        39: ("Cache", "HTTP"), 40: ("Sistemas operacionais",),
        41: ("Estruturas de dados", "Algoritmos"), 42: ("Exceções", "Python"),
        43: ("API", "Integração"), 44: ("Casos de uso", "UML"),
        45: ("Classes", "Orientação a objetos"), 46: ("Python",),
        47: ("Scrum", "Ágil"), 48: ("UML", "Atividades"),
        49: ("SOLID", "Engenharia de Software"), 50: ("Docker", "Containers"),
        51: ("DNS", "OSI"), 52: ("Programação",), 53: ("Arquitetura", "Memória"),
        54: ("Python",), 55: ("Linux", "Permissões"), 56: ("Git",),
        57: ("Python",), 58: ("Testes", "Pytest"), 59: ("Scrum",),
        60: ("Arquitetura", "Cache"),
    }
    suggestions = []
    with tx() as db:
        for term in hint_terms.get(number, ()):
            matches = db.q("""
                SELECT t.id, t.name, s.name AS subject
                FROM topics t JOIN subjects s ON s.id=t.subject_id
                JOIN lessons l ON l.topic_id=t.id
                WHERE l.status='publicado' AND LOWER(t.name) LIKE ?
                ORDER BY t.id DESC LIMIT 3
            """, (f"%{term.lower()}%",))
            for lesson in matches:
                if lesson["id"] not in {x["id"] for x in suggestions}:
                    suggestions.append(lesson)
            if len(suggestions) >= 3:
                break
    return {"available": True, **item, "suggested_lessons": suggestions[:3],
            "suggestion_note": "Sugestões por título; confira se a aula aborda a dificuldade da questão."}

@bp.post("/provas-access/attempts/<int:aid>/finish")
@login_required
def finish_paper_attempt(aid: int):
    with tx() as db:
        row = _get_attempt(db, aid)
        if row["finished_at"]:
            return _display_attempt(row)
        p = _get_paper(row["paper_slug"])
        result = _grade(p, loads(row["responses"], {}))
        db.update("access_paper_attempts", aid,
                  {"result": dumps(result), "finished_at": now(), "updated_at": now()})
        completed = _get_attempt(db, aid)
    return _display_attempt(completed)
