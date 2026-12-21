"""Revisão dirigida por provas ACCESS, 21/12/2026.

Adiciona material às aulas EXISTENTES, sem renomear tópicos ou substituir
explicações, questões, flashcards, registros de progresso ou edições do professor.
As questões são inéditas; referências apontam ao caderno usado como evidência.
"""
from collections import defaultdict
from db import now, tx
from .birigui_access_spec import ROLE, EDITAL_URL
from .birigui_pratica_v1 import item
from .loader import load_pack
from .access_reforco_basicas_v76 import ROWS as BASICAS, PROM, PSI, CRM, UFJ, BIR
from .access_reforco_ti_v76 import ROWS as TECNICAS, UNI

KEY = "content_birigui_access_reforco_v76"
MARKER = "## Como a ACCESS cobra — aprofundamento aplicado"
SOURCE = "Birigui — revisão por provas reais V76 (questão inédita autoral)"
OLD_EDITAL = "https://anexos-r2.selecao.net.br/uploads/422/concursos/191/anexos/87ad29dd-1060-4253-aaf9-a181d2c55bad.pdf"
REFS = {
    PROM: "https://opengabarito.com.br/provas/access-2026-prefeitura-de-promissao-sp-tecnico-em-redes/download/caderno",
    PSI: "https://www.qconcursos.com/questoes-de-concursos/provas/access-2026-prefeitura-de-promissao-sp-psicologo/questoes",
    CRM: "https://arquivos.qconcursos.com/prova/arquivo_prova/147268/instituto-access-2026-crm-pa-analista-de-tecnologia-da-informacao-prova.pdf",
    UFJ: "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf",
    UNI: "https://arquivos.qconcursos.com/prova/arquivo_prova/158769/instituto-access-2026-unipampa-analista-de-tecnologia-da-informacao-reaplicacao-prova.pdf",
    BIR: EDITAL_URL,
}
ROWS = BASICAS + TECNICAS


def reference_links(reference):
    links = []
    for part in reference.split("; "):
        matches = [url for title, url in REFS.items() if part.startswith(title)]
        if len(matches) != 1:
            raise ValueError(f"Referência não identificada: {part}")
        links.append(f"[{part}]({matches[0]})")
    return " · ".join(links)


def build():
    """Validação estática: um reforço e uma questão distintos por aula."""
    keys, statements = set(), set()
    result = []
    for i, (subject, title, ref, theory, prompt, options) in enumerate(ROWS):
        key = (subject, title)
        if key in keys or prompt in statements:
            raise ValueError(f"Reforço duplicado: {key}")
        if len(theory) < 350 or "\n\n" not in theory:
            raise ValueError(f"Reforço sem desenvolvimento: {title}")
        if len(options) != 4 or len({op.strip().casefold() for op, _ in options}) != 4 or any(len(why.strip()) < 18 for _, why in options):
            raise ValueError(f"Questão sem quatro alternativas comentadas: {title}")
        keys.add(key)
        statements.add(prompt)
        _, question = item(title, prompt, options, i + 7600)
        question["source"] = SOURCE
        section = (
            f"{MARKER}\n\n{theory.strip()}\n\n"
            f"**Referência para estudar no caderno/edital:** {reference_links(ref)}. "
            "O texto e o exercício de fixação deste reforço são autorais; "
            "não reproduzem questões oficiais nem indicam previsão de incidência."
        )
        result.append((subject, title, section, question))
    if len({subject for subject, *_ in result}) != 10:
        raise ValueError("Revisão deve alcançar as dez matérias da trilha.")
    return result


def apply(db):
    """Transação chamadora. Não cria aulas nem muda vínculos de cargo."""
    role = db.one("""SELECT r.id AS role_id,e.id AS exam_id,e.edital_url,e.notes
        FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?""",
        (ROLE, "Prefeitura de Birigui/SP"))
    if not role:
        raise ValueError("Cargo Birigui não encontrado.")
    indexed = {(r["subject"], r["title"]): r for r in db.q("""
        SELECT s.name AS subject,t.name AS title,l.id,l.body,l.origin
        FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
        JOIN subjects s ON s.id=t.subject_id
        JOIN lessons l ON l.topic_id=t.id
        WHERE rt.role_id=? AND l.status='publicado'
        """, (role["role_id"],))}
    grouped = defaultdict(list)
    updates, skipped, already = [], [], 0
    for subject, title, section, question in build():
        row = indexed.get((subject, title))
        # Não cria tópico paralelo caso uma aula tenha sido renomeada/despublicada.
        if not row or row["origin"] not in ("autoral", "ia") or not row["body"]:
            skipped.append(f"{subject}: {title}")
            continue
        body = row["body"]
        if MARKER in body:
            already += 1
        else:
            updates.append((body.rstrip() + "\n\n---\n\n" + section + "\n",
                            now(), row["id"], body))
        grouped[subject].append({"name": title, "questions": [question]})
    db.many("UPDATE lessons SET body=?,updated_at=? WHERE id=? AND body=?", updates)
    stats = load_pack(db, {"subjects": [{"name": s, "topics": ts}
                                       for s, ts in grouped.items()]})
    if stats["topics"] or stats["lessons"] or stats["flashcards"]:
        raise ValueError("Reforço não deve criar ou duplicar aulas/flashcards.")
    # Atualiza somente a URL anterior conhecida; preserva URL personalizada.
    if role["edital_url"] == OLD_EDITAL:
        db.x("UPDATE exams SET edital_url=? WHERE id=? AND edital_url=?",
             (EDITAL_URL, role["exam_id"], OLD_EDITAL))
    notes = role["notes"] or ""
    if "edital consolidado I e II;" in notes:
        db.x("UPDATE exams SET notes=? WHERE id=? AND notes=?",
             (notes.replace("edital consolidado I e II;", "edital consolidado I, II e III;", 1),
              role["exam_id"], notes))
    return {"updated": len(updates), "already_reviewed": already,
            "questions": stats["questions"], "skipped": skipped}


def seed_access_reforco_v76_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,)):
            return {"installed": False}
        stats = apply(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)", (KEY, now()))
        return {"installed": True, **stats}
