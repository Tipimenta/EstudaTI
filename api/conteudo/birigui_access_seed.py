"""Reforço de Birigui/ACCESS: migração aditiva e correção da grade do cargo.

Mantém identificadores, matrícula, histórico, aulas editadas e outras provas.
Garante 10 Português + 10 Lógico + 10 Gerais + 10 específicos na grade.
"""
from __future__ import annotations
from db import now, tx
from .loader import _subject, load_pack
from .birigui_access_spec import (
    EDITAL_URL, EXAM_DATE, KEY, ROLE, TI_SUBJECTS,
)
from .birigui_logica import LESSONS as LOGIC
from .birigui_gerais import LESSONS as GENERAL
from .birigui_portugues import LESSONS as PORTUGUESE


def _build_subject(name: str, module: str, rows: list[list]) -> dict:
    topics = []
    for entry in rows:
        title, concept = entry[:2]
        choices_pos = next(
            (i for i, item in enumerate(entry) if isinstance(item, list) and len(item) == 4),
            -1,
        )
        if choices_pos < 5:
            raise ValueError(f"Questão sem quatro alternativas: {title}")
        sections = entry[2:choices_pos - 1]
        if len(sections) == 2:
            method, pitfall = sections
            example = ""
        elif len(sections) == 3:
            method, example, pitfall = sections
        else:
            raise ValueError(f"Formato de aula desconhecido: {title}")
        prompt = entry[choices_pos - 1]
        options, answer, explanation = entry[choices_pos:choices_pos + 3]
        if len(options) != 4 or answer not in "ABCD":
            raise ValueError(f"Questão inválida (ACCESS exige quatro alternativas): {title}")
        if len(set(options)) != 4 or len(concept) < 95 or len(method) < 75:
            raise ValueError(f"Questão/teoria insuficiente: {title}")
        source = entry[choices_pos + 3] if len(entry) > choices_pos + 3 else ""
        body = f"""# {title}

**Foco de prova:** Birigui/SP · Instituto ACCESS · Edital 220/2026

## Conceito e fundamentos

{concept}

## Como resolver — mecanismo e etapas

{method}

{f"## Exemplo desenvolvido" + chr(10) + chr(10) + example if example else ""}

## Armadilhas e comparações

{pitfall}

## Questão inédita comentada

**{prompt}**

A) {options[0]}

B) {options[1]}

C) {options[2]}

D) {options[3]}

**Resposta:** {answer}. **Resolução:** {explanation}

## Retenção

Sem olhar a aula, explique o conceito, refaça o exemplo, justifique
o gabarito e tente descrever por que as demais respostas não atendem
ao enunciado. Utilize os quatro flashcards para repetição espaçada.

**Origem:** texto e exercício autorais, não uma questão oficial da ACCESS.
"""
        if source:
            body += f"\n**Fonte de dados de referência:** {source}\n"
        card_details = [
            (f"O que é {title}?", concept),
            (f"Que procedimento aplicar em {title}?", method),
            (f"Explique a armadilha de {title}", pitfall),
            (f"Resolva o exercício de {title}", prompt + "\\nGabarito: " + answer + ". " + explanation),
        ]
        topics.append({
            "name": f"{module} · {title}", "general": True,
            "lesson": {"body": body, "summary": concept[:380], "minutes": 25, "origin": "autoral"},
            "questions": [{
                "kind": "multipla", "statement": prompt, "options": options,
                "answer": answer, "explanation": explanation,
                "origin": "autoral", "source": "Inédita autoral — treino Birigui/ACCESS 2027 (não oficial)",
            }],
            "flashcards": [
                {"front": front, "back": back, "origin": "autoral"}
                for front, back in card_details
            ],
        })
    return {"name": name, "topics": topics}


def build_pack() -> dict:
    return {"subjects": [
        _build_subject("Língua Portuguesa", "ACCESS 2027: Português", PORTUGUESE),
        _build_subject("Raciocínio Lógico", "ACCESS 2027: Matemática", LOGIC),
        _build_subject("Conhecimentos Gerais", "ACCESS 2027: Atualidades", GENERAL),
    ], "exams": [], "discursives": []}


def seed_birigui_access_once() -> dict:
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,)):
            return {"installed": False, "reason": "already_installed"}
        pack = build_pack()
        added = load_pack(db, pack)

        # Atualiza o cargo ORIGINAL, sem criar duplicações nem alterar matrículas.
        row = db.one("""
            SELECT r.id AS role_id, e.id AS exam_id
            FROM roles r JOIN exams e ON e.id=r.exam_id
            WHERE e.org=? AND r.name=?
        """, ("Prefeitura de Birigui/SP", ROLE))
        if not row:
            raise ValueError("Cargo Birigui Analista de TI não encontrado; migração abortada.")
        rid = row["role_id"]

        db.x("UPDATE exams SET edital_url=?, banca=?, notes=? WHERE id=?", (
            EDITAL_URL, "Instituto ACCESS",
            "BIRIGUI_ACCESS_220_2026; edital consolidado I, II e III; "
            "40 questões, 10 por bloco, quatro alternativas; "
            "prova prevista 14/02/2027, 14h–18h.",
            row["exam_id"],
        ))
        db.x("UPDATE roles SET exam_date=?, question_style=?, description=? WHERE id=?", (
            EXAM_DATE, "multipla",
            "Trilha oficial de conteúdos do Anexo II, com aulas autorais e "
            "simulado fiel à distribuição 10+10+10+10. "
            "Atualidades exigem atualização contínua; classificação não garantida.",
            rid,
        ))
        order = [
            ("Língua Portuguesa", 10),
            ("Raciocínio Lógico", 10),
            ("Conhecimentos Gerais", 10),
            *TI_SUBJECTS,
        ]
        if len(order) != 10 or sum(q for _,q in order) != 40:
            raise ValueError("A grade do edital não totaliza 40 questões.")
        links = []
        for index, (name, quantity) in enumerate(order):
            sid = _subject(db, name)
            db.x("""
                INSERT INTO role_subjects(role_id,subject_id,weight,questions,position)
                VALUES (?,?,?,?,?)
                ON CONFLICT(role_id,subject_id)
                DO UPDATE SET weight=excluded.weight,
                              questions=excluded.questions,position=excluded.position
            """, (rid, sid, 1, quantity, index))
            rows = db.q(
                "SELECT t.id FROM topics t JOIN lessons l ON l.topic_id=t.id "
                "WHERE t.subject_id=? AND l.status='publicado' "
                "ORDER BY t.position,t.id", (sid,)
            )
            links.extend((rid, t["id"]) for t in rows)
        db.many(
            "INSERT INTO role_topics(role_id,topic_id) VALUES (?,?) "
            "ON CONFLICT(role_id,topic_id) DO NOTHING", links)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)", (KEY, now()))
        return {"installed": True, "role_id": rid, "subjects": len(order),
                "questions_expected": 40, "links_considered": len(links), **added}
