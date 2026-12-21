"""V85: estudos resolvidos e questões autorais de aplicação.
Apenas complementa aulas publicadas da trilha de Birigui; não altera progresso.
"""
from collections import defaultdict
from pathlib import Path

from db import now, tx
from .aulas_revisao_fontes import review_for
from .birigui_access_spec import ROLE, EDITAL_URL, OFFICIAL_SECTIONS
from .birigui_pratica_v1 import item
from .loader import load_pack

KEY = "content_birigui_access_casos_v85"
SOURCE = "Birigui — aprofundamento e aplicação V85 (questão inédita autoral)"
MARKER = "## Aplicação em nível de prova — V85"
ROOT = Path(__file__).parent
EXPECTED = 24


def norm(s):
    return " ".join(s.split()).casefold()


def reference(ref):
    if ref.startswith(("EDITAL ", "COMPLEMENTAR ")):
        prefix, item = ref.split(" ",1)
        code = item.removeprefix("TI ")
        if code in {x[0] for group in OFFICIAL_SECTIONS.values() for x in group}:
            label = "Aprofundamento complementar relacionado ao" if prefix == "COMPLEMENTAR" else "Conteúdo relacionado ao"
            suffix = "O conceito complementar não está nominalmente listado; não indica incidência anterior." if prefix == "COMPLEMENTAR" else "Não indica incidência anterior."
            return f"{label} [edital consolidado de Birigui, item {code}]({EDITAL_URL}). {suffix}"
    raise ValueError(f"Referência V85 inválida: {ref}")


def blocks(path):
    header, text, prompt, options = None, [], None, []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("# "):
            if header is not None:
                yield (*header, "\n".join(text).strip(), prompt, options)
            header = tuple(line[2:].split("|"))
            text, prompt, options = [], None, []
            if len(header) != 3:
                raise ValueError(f"Cabeçalho V85 inválido: {line}")
        elif header is None:
            if line:
                raise ValueError("Texto antes de cabeçalho V85")
        elif line.startswith("? "):
            if prompt is not None:
                raise ValueError("Enunciado duplicado V85")
            prompt = line[2:]
        elif line.startswith(("+ ", "- ")):
            if prompt is None or (line.startswith("+ ") != (not options)):
                raise ValueError("A primeira alternativa deve ser a correta.")
            option, rationale = line[2:].split("|")
            options.append((option, rationale))
        elif prompt is None:
            text.append(line)
        elif line:
            raise ValueError("Texto inesperado após questão V85")
    if header is not None:
        yield (*header, "\n".join(text).strip(), prompt, options)


def build():
    # Read the prior target files, avoiding nested rebuilds of old batches.
    prior, previous_prompts = set(), set()
    for version in (82, 83, 84):
        for group in ("basicas", "ti"):
            for s,t,_,_,prompt,_ in blocks(ROOT / f"access_casos_v{version}_{group}.txt"):
                prior.add((s,t))
                previous_prompts.add(norm(prompt))
    if len(prior) != 72:
        raise ValueError("Inventário de casos anteriores inesperado.")
    out, seen, prompts = [], set(), set()
    for group in ("basicas", "ti"):
        for subject, title, ref, theory, prompt, options in blocks(ROOT / f"access_casos_v85_{group}.txt"):
            key = (subject, title)
            if key in prior or key in seen or not prompt or norm(prompt) in prompts or norm(prompt) in previous_prompts:
                raise ValueError(f"Caso duplicado/inválido: {key}")
            if len(theory) < 450 or "**Exemplo resolvido" not in theory:
                raise ValueError(f"Falta desenvolvimento aplicado: {title}")
            if (len(options) != 4 or len({norm(a) for a, _ in options}) != 4
                or len({norm(b) for _, b in options}) != 4
                or any(len(b) < 45 for _, b in options)):
                raise ValueError(f"Alternativas insuficientes: {title}")
            checked = review_for(title)
            if not checked or not checked.get("urls"):
                raise ValueError(f"Falta referência editorial prévia: {title}")
            refs = " · ".join(f"[Fonte de estudo {i}]({url})" for i, url in enumerate(checked["urls"], 1))
            section = (f"{MARKER}\n\n{theory}\n\n"
                       f"**Referências:** {reference(ref)} {refs}. "
                       "Estudo de caso e questão inéditos, autorais. Não são transcrição da banca.")
            _, q = item(title, prompt, options, 8931+len(out))
            q["source"] = SOURCE
            out.append((subject, title, section, q))
            seen.add(key)
            prompts.add(norm(prompt))
    if len(out) != EXPECTED:
        raise ValueError("Quantidade de estudos V85 incorreta.")
    return out


def apply(db):
    role = db.one("""SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id
                     WHERE r.name=? AND e.org=?""",(ROLE,"Prefeitura de Birigui/SP"))
    if not role:
        raise ValueError("Cargo Birigui não encontrado.")
    rows = db.q("""SELECT s.name subject,t.name title,l.id,l.body,l.origin
        FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
        JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id
        WHERE rt.role_id=? AND l.status='publicado'""", (role["id"],))
    indexed = defaultdict(list)
    for row in rows:
        indexed[(row["subject"], row["title"])].append(row)
    grouped = defaultdict(list)
    updates, skipped, already = [], [], 0
    for subject, title, section, q in build():
        candidates = indexed.get((subject, title), [])
        if len(candidates) != 1 or candidates[0]["origin"] not in ("autoral","ia") or not candidates[0]["body"]:
            skipped.append(f"{subject}: {title}")
            continue
        row = candidates[0]
        body = row["body"]
        if MARKER in body:
            already += 1
        else:
            updates.append((body.rstrip()+"\n\n---\n\n"+section+"\n", now(), row["id"], body))
        grouped[subject].append({"name":title,"questions":[q]})
    db.many("UPDATE lessons SET body=?,updated_at=? WHERE id=? AND body=?",updates)
    stats = load_pack(db, {"subjects":[{"name":s,"topics":ts} for s,ts in grouped.items()]})
    if any(stats[k] for k in ("topics","lessons","flashcards")):
        raise ValueError("V85 não pode criar aulas, tópicos ou flashcards.")
    return {"updated":len(updates),"already_reviewed":already,"questions":stats["questions"],"skipped":skipped}


def seed_access_casos_v85_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats = apply(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
