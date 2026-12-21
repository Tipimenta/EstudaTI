"""V77: complemento do programa-base e segundo conjunto de casos técnicos.
Preserva estrutura original; não substitui conteúdo ou progressos.
"""
from collections import defaultdict
from db import now, tx
from .birigui_access_spec import ROLE
from .birigui_pratica_v1 import item
from .loader import load_pack
from .access_reforco_v76 import REFS as PREVIOUS_REFS, ROWS as PREVIOUS
from .access_reforco_basicas_v77 import ROWS as BASICAS, PROM_SUP
from .access_reforco_ti_v77 import ROWS as TECNICAS

KEY = "content_birigui_access_reforco_v77"
MARKER = "## Como resolver — revisão aplicada V77"
SOURCE = "Birigui — revisão de provas e edital V77 (questão inédita autoral)"
REFS = {**PREVIOUS_REFS, PROM_SUP: "https://opengabarito.com.br/provas/access-2026-prefeitura-de-promissao-sp-psicologo/download/caderno#page=1"}
ROWS = BASICAS + TECNICAS


def build():
    seen = {(s,t) for s,t,*_ in PREVIOUS}
    statements = {r[4] for r in PREVIOUS}
    result = []
    for i, (subject, title, ref, theory, prompt, options) in enumerate(ROWS):
        key = subject,title
        if key in seen or prompt in statements:
            raise ValueError(f"Tópico ou questão já selecionado: {key}")
        if len(theory) < 350 or "\n\n" not in theory:
            raise ValueError(f"Explicação insuficiente: {title}")
        if len(options) != 4 or len({a.casefold().strip() for a,_ in options}) != 4 or len({b.casefold().strip() for _,b in options}) != 4 or any(len(b.strip())<18 for _,b in options):
            raise ValueError(f"Alternativas/comentários incompletos: {title}")
        links = []
        for part in ref.split("; "):
            urls = [url for name,url in REFS.items() if part.startswith(name)]
            if len(urls) != 1:
                raise ValueError(f"Referência inválida: {part}")
            links.append(f"[{part}]({urls[0]})")
        seen.add(key)
        statements.add(prompt)
        _, question = item(title, prompt, options, i+7700)
        question["source"] = SOURCE
        section = (
            f"{MARKER}\n\n{theory.strip()}\n\n"
            "**Referência para revisão:** " + " · ".join(links) +
            ". As referências ao edital indicam cobertura obrigatória, não prova de cobrança anterior. "
            "O exemplo e a questão são autorais, não questões oficiais."
        )
        result.append((subject,title,section,question))
    return result


def apply(db):
    role = db.one("""SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id
        WHERE r.name=? AND e.org=?""", (ROLE,"Prefeitura de Birigui/SP"))
    if not role:
        raise ValueError("Cargo Birigui não encontrado.")
    indexed = {(r["subject"],r["title"]):r for r in db.q("""
        SELECT s.name AS subject,t.name AS title,l.id,l.body,l.origin
        FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
        JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id
        WHERE rt.role_id=? AND l.status='publicado'
        """,(role["id"],))}
    grouped = defaultdict(list)
    updates,skipped,already = [],[],0
    for subject,title,section,question in build():
        row = indexed.get((subject,title))
        if not row or row["origin"] not in ("autoral","ia") or not row["body"]:
            skipped.append(f"{subject}: {title}")
            continue
        body = row["body"]
        if MARKER in body:
            already += 1
        else:
            updates.append((body.rstrip()+"\n\n---\n\n"+section+"\n",now(),row["id"],body))
        grouped[subject].append({"name":title,"questions":[question]})
    db.many("UPDATE lessons SET body=?,updated_at=? WHERE id=? AND body=?",updates)
    stats = load_pack(db,{"subjects":[{"name":s,"topics":ts} for s,ts in grouped.items()]})
    if stats["topics"] or stats["lessons"] or stats["flashcards"]:
        raise ValueError("Migração não pode criar tópicos, aulas ou flashcards.")
    return {"updated":len(updates),"already_reviewed":already,"questions":stats["questions"],"skipped":skipped}


def seed_access_reforco_v77_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats = apply(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
