"""Simulados sobre PDFs oficiais da ACCESS e cartão-resposta digital.

Lê PDF diretamente da banca no navegador e registra as marcações no Neon.
O gabarito é mantido no servidor até a entrega, com tratamento de anuladas.
"""
from __future__ import annotations

from datetime import datetime, timezone
from flask import Blueprint, Response, g, request

from auth import ApiError, login_required
from db import dumps, loads, now, tx
from conteudo.provas_access_oficiais import PAPERS
from conteudo.comentarios_access import coverage, get_explanation
from question_render import QuestionRenderError, render_question_png

bp = Blueprint("provas_access", __name__, url_prefix="/api")
CATALOG = {p["slug"]: p for p in PAPERS}
if len(CATALOG) != len(PAPERS):
    raise ValueError("Identificadores duplicados nas provas oficiais.")


def _validate_catalog() -> None:
    for p in PAPERS:
        count = p["sections"][-1][2]
        if len(p["answer_key"]) != count or p["options"] not in (2, 4, 5):
            raise ValueError(f"Gabarito sem correspondência ao caderno: {p['slug']}")
        choices = p.get("choices", list("ABCDE"[:p["options"]]))
        if len(choices) != p["options"] or len(set(choices)) != len(choices):
            raise ValueError(f"Alternativas inválidas: {p['slug']}")
        permitted = "".join(choices) + "X"
        if any(letter not in permitted for letter in p["answer_key"]):
            raise ValueError(f"Gabarito possui alternativa incompatível com caderno: {p['slug']}")
        next_num = 1
        for _, start, end in p["sections"]:
            if start != next_num or end < start:
                raise ValueError(f"Intervalos quebrados: {p['slug']}")
            next_num = end + 1


_validate_catalog()


def _metadata(p: dict) -> dict:
    keys = ("slug", "title", "year", "kind", "options", "choices", "scoring", "duration_min",
            "exam", "official", "sections", "correction", "item_offset")
    r = {key: p[key] for key in keys if key in p}
    r["total"] = len(p["answer_key"])
    r["inline_questions"] = True
    r["annulled_count"] = p["answer_key"].count("X")
    r["explanations"] = coverage(p["slug"])
    if p.get("scoring") == "cebraspe":
        r["note"] = ("Caderno original da Petrobras publicado pelo Cebraspe. "
                     "O enunciado permanece no PDF oficial; o Estuda digitaliza o cartão-resposta.")
    else:
        r["note"] = ("Caderno original publicado pelo Instituto ACCESS. "
                     "O aluno marca alternativas aqui, mas lê o enunciado no PDF. "
                     "A banca é a mesma; o cargo e o edital são de outro concurso.")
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
            "notice": "Cadernos e gabaritos oficiais das respectivas bancas. "
                      "A plataforma digitaliza o cartão-resposta, sem transcrever o PDF. "
                      "A regra de pontuação é informada em cada prova."}



@bp.get("/provas-access/<slug>/questions/<int:number>/image")
def official_question_image(slug: str, number: int):
    """Imagem pública de uma fonte já pública; URL externa nunca vem do usuário."""
    p = _get_paper(slug)
    if number < 1 or number > len(p["answer_key"]):
        raise ApiError(404, "Número de questão fora do caderno.")
    try:
        image, view = render_question_png(
            p, number, full_page=request.args.get("view") == "page",
            previous_page=request.args.get("view") == "previous",
            next_page=request.args.get("view") == "next"
        )
    except QuestionRenderError as exc:
        raise ApiError(503, str(exc)) from exc
    response = Response(image, mimetype="image/png")
    response.headers["Cache-Control"] = "public, max-age=86400"
    response.headers["X-Estuda-Question-View"] = view
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response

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
            choices = p.get("choices", list("ABCDE"[:p["options"]]))
            if type(choice) is not str or len(choice) != 1 or choice not in choices:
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
    valid = [x for x in detail if not x["annulled"]]
    correct_valid = sum(x["correct"] for x in valid)
    wrong_valid = sum(bool(x["chosen"]) and not x["correct"] for x in valid)
    annulled = len(detail)-len(valid)
    cebraspe = p.get("scoring") == "cebraspe"
    points = correct_valid - wrong_valid + annulled if cebraspe else correct_valid + annulled
    if cebraspe:
        for block, section in zip(blocks, p["sections"]):
            _, start, end = section
            group = detail[start-1:end]
            block["points"] = (sum(x["correct"] for x in group if not x["annulled"])
                               - sum(bool(x["chosen"]) and not x["correct"] for x in group if not x["annulled"])
                               + sum(x["annulled"] for x in group))
    return {
        "total": len(detail), "points": points,
        "percentage": round(100*max(0, points)/len(detail), 2),
        "annulled": annulled, "answered": sum(bool(x["chosen"]) for x in detail),
        "correct_valid": correct_valid, "wrong_valid": wrong_valid,
        "blank_valid": sum(not x["chosen"] for x in valid),
        "precision_valid": round(100*correct_valid/len(valid), 2) if valid else 100,
        "blocks": blocks, "detail": detail,
        "method": ("Cebraspe: +1 certa, -1 errada, 0 em branco; anuladas valem +1"
                   if cebraspe else "treino: anuladas contam ponto independentemente da marcação"),
    }




_UFAC_HINTS = {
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

_PAPER_HINTS = {
    "ufac-2025-analista-ti-tipo1": {
        1: ["Ortografia"],
        2: ["Regência"],
        3: ["Semântica"],
        4: ["Figuras de linguagem"],
        5: ["Acentuação"],
        6: ["Crase"],
        7: ["Tipologia textual"],
        8: ["Interpretação"],
        9: ["Sintaxe"],
        10: ["Coesão"],
        11: ["Wi-Fi","Segurança de redes"],
        12: ["Cache","Memória"],
        13: ["Excel"],
        14: ["Windows"],
        15: ["Word"],
        21: ["Princípios administrativos"],
        22: ["Licitações"],
        23: ["Responsabilidade fiscal"],
        24: ["Atos administrativos"],
        25: ["Administração indireta"],
        26: ["LGPD"],
        27: ["Ética"],
        28: ["Acesso à Informação"],
        29: ["Poder de polícia"],
        30: ["Improbidade"],
    },
    "unipampa-2026-ti-tipo1": {
        1: ["Figuras de linguagem"],
        2: ["Sintaxe"],
        3: ["Coesão","Coerência"],
        4: ["Interpretação"],
        5: ["Interpretação"],
        6: ["Orações subordinadas"],
        7: ["Pontuação"],
        8: ["Crase","Regência"],
        9: ["Redação oficial"],
        10: ["Redação oficial"],
        11: ["Improbidade"],
        12: ["LGPD"],
        13: ["Poder hierárquico"],
        14: ["Acesso à Informação"],
        15: ["Ética"],
        16: ["Assédio"],
        17: ["Acumulação de cargos"],
        18: ["Processo administrativo"],
        19: ["Lei 11.091"],
        20: ["Responsabilidade fiscal"],
        21: ["Atos administrativos"],
        22: ["Lei 8.112"],
        23: ["Licitações"],
        24: ["Ética","Impessoalidade"],
        25: ["Órgãos públicos"],
        26: ["Writer","LibreOffice"],
        27: ["Criptografia","Autenticação"],
        28: ["Governo digital","Assinatura digital"],
        29: ["Google Docs","Gmail"],
        30: ["Calc","LibreOffice"],
        31: ["Criptografia","Certificados digitais"],
        32: ["SQL Server","Modelagem de dados"],
        33: ["Governança","Gestão de riscos"],
        34: ["Algoritmos","Estruturas de dados"],
        35: ["Arquitetura","Binário"],
        36: ["Modelo relacional","Integridade referencial"],
        37: ["Windows","Linux"],
        38: ["ETL","Business Intelligence"],
        39: ["SOLID","Java"],
        40: ["RAID","Virtualização"],
        41: ["Segurança da informação"],
        42: ["TCP/IP","DNS"],
        43: ["Encapsulamento","Orientação a objetos"],
        44: ["Switch","Redes"],
        45: ["TLS","HTTPS"],
        46: ["Normalização","SQL"],
        47: ["Arquitetura de computadores"],
        48: ["Firewall","VPN","IDS"],
        49: ["Active Directory","LDAP"],
        50: ["UML","Casos de uso"],
    },
    "ufj-2023-analista-ti-sistemas": {
        1: ["Interpretação"],
        2: ["Tipologia textual"],
        3: ["Figuras de linguagem"],
        4: ["Semântica"],
        5: ["Coesão"],
        6: ["Fonologia"],
        7: ["Orações subordinadas"],
        8: ["Sintaxe"],
        9: ["Coesão"],
        10: ["Voz passiva"],
        11: ["Inequações"],
        12: ["Progressão aritmética"],
        13: ["Regra de três"],
        14: ["Progressão geométrica"],
        15: ["Lógica proposicional"],
        16: ["Função exponencial"],
        17: ["Função quadrática"],
        18: ["Porcentagem"],
        19: ["Função afim"],
        20: ["Proporcionalidade"],
        21: ["Roteamento","Roteadores"],
        22: ["Firefox"],
        23: ["Word"],
        24: ["Excel"],
        25: ["Firewall"],
        26: ["UFJ"],
        27: ["Lei 8.112"],
        28: ["Lei 11.091"],
        29: ["Saúde no trabalho"],
        30: ["Estatuto da UFJ"],
        31: ["Discos rígidos","Armazenamento"],
        32: ["Processamento em lote"],
        33: ["Binário","Hexadecimal"],
        34: ["Entrada e saída","Periféricos"],
        35: ["Duplex","Transmissão de dados"],
        36: ["TCP/IP","ARP"],
        37: ["IPv4","Endereçamento"],
        38: ["Sub-redes","CIDR"],
        39: ["Ethernet","Wi-Fi"],
        40: ["Bash","Shell"],
        41: ["PHP","MySQL"],
        42: ["PHP"],
        43: ["HTML","CSS"],
        44: ["JavaScript"],
        45: ["HTML"],
        46: ["Engenharia de software","Modelagem"],
        47: ["Fluxo de dados"],
        48: ["UML","Atividades"],
        49: ["Arquitetura de software","UML"],
        50: ["Usabilidade","Qualidade de software"],
        51: ["Pilha","Fila"],
        52: ["Algoritmos","Repetição"],
        53: ["Arquitetura de banco de dados"],
        54: ["SQL","DCL"],
        55: ["Data Warehouse","Business Intelligence"],
    },
}


def _lesson_hint_terms(paper_slug: str, number: int):
    """Nunca reutiliza números de questões de cadernos diferentes."""
    if paper_slug == "ufac-2025-analista-ti-tipo1" and number in _UFAC_HINTS:
        return _UFAC_HINTS[number]
    if paper_slug == "ufj-2023-analista-ti-redes" and 1 <= number <= 30:
        paper_slug = "ufj-2023-analista-ti-sistemas"
    return _PAPER_HINTS.get(paper_slug, {}).get(number, ())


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
    suggestions = []
    with tx() as db:
        for term in _lesson_hint_terms(paper["slug"], number):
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

def _require_birigui_practice(db,uid):
    from conteudo.birigui_access_sim import is_birigui_role
    e=db.one("SELECT role_id FROM enrollments WHERE user_id=? AND active=1",(uid,))
    if not e or not is_birigui_role(db,e["role_id"]):
        raise ApiError(403,"Escolha o concurso de Birigui para esta prática direcionada.")

# Os cadernos UFJ Redes e Sistemas compartilham as questões 1–30,
# conferidas página por página (inclusive figuras e ordem das alternativas).
# Provas completas continuam independentes; só a prática avulsa é unificada.
_UFJ_SHARED_PAPER = "ufj-2023-analista-ti-sistemas"
_UFJ_NETWORK_PAPER = "ufj-2023-analista-ti-redes"
assert CATALOG[_UFJ_SHARED_PAPER]["answer_key"][:30] == CATALOG[_UFJ_NETWORK_PAPER]["answer_key"][:30]

def _practice_identity(slug, number):
    return (_UFJ_SHARED_PAPER if slug == _UFJ_NETWORK_PAPER and 1 <= number <= 30 else slug, number)

@bp.get("/provas-access/practice")
@login_required
def access_practice_catalog():
    uid=g.user["id"]
    with tx() as db:
        _require_birigui_practice(db,uid)
        answered={_practice_identity(r["paper_slug"],r["number"]):r["correct"] for r in db.q("SELECT paper_slug,number,correct FROM access_practice WHERE user_id=? ORDER BY answered_at,paper_slug",(uid,))}
    out=[]
    for p in (paper for paper in PAPERS if paper.get("scoring") != "cebraspe"):
        sections=[]
        for name,first,last in p["sections"]:
            numbers=[n for n in range(first,last+1) if p["answer_key"][n-1]!="X" and _practice_identity(p["slug"],n)==(p["slug"],n)]
            if not numbers:
                continue
            # Não tratar anuladas como itens de prática, nem revelar gabarito.
            sections.append({"name":name,"numbers":numbers,"answered":[n for n in numbers if (p["slug"],n) in answered],
                  "correct":[n for n in numbers if answered.get((p["slug"],n))==1]})
        out.append({**_metadata(p),"practice_sections":sections, **({"practice_shared_with":_UFJ_SHARED_PAPER} if p["slug"]==_UFJ_NETWORK_PAPER else {})})
    return {"papers":out,"total":sum(len(s["numbers"]) for p in out for s in p["practice_sections"])}

@bp.post("/provas-access/practice/<slug>/<int:number>/answer")
@login_required
def access_practice_answer(slug,number):
    uid=g.user["id"]
    p=_get_paper(slug)
    if p.get("scoring") == "cebraspe":
        raise ApiError(404,"Use o modo prova para este caderno Cebraspe.")
    b=request.get_json(silent=True) or {}
    chosen=b.get("chosen")
    if not isinstance(chosen,str) or chosen not in list("ABCDE"[:p["options"]]):
        raise ApiError(400,"Alternativa inválida para o caderno.")
    if not 1<=number<=len(p["answer_key"]) or p["answer_key"][number-1]=="X":
        raise ApiError(404,"Questão inválida ou anulada.")
    answer=p["answer_key"][number-1]
    correct=int(chosen==answer)
    with tx() as db:
        _require_birigui_practice(db,uid)
        db.x("""INSERT INTO access_practice(user_id,paper_slug,number,chosen,correct,answered_at)
          VALUES (?,?,?,?,?,?) ON CONFLICT(user_id,paper_slug,number) DO UPDATE SET
          chosen=excluded.chosen,correct=excluded.correct,tries=access_practice.tries+1,answered_at=excluded.answered_at""",
          (uid,*_practice_identity(slug,number),chosen,correct,now()))
    item=get_explanation(slug,number,answer)
    return {"correct":bool(correct),"answer":answer,"comment":item,"key_url":p["key_url"],
        "notice":"Gabarito definitivo daquele concurso. Comentários autorais, quando disponíveis; legislação e versões podem ter mudado."}
