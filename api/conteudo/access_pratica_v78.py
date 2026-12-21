"""V78: treino autoral nos 75 tópicos menos exercitados na auditoria V77."""
from collections import defaultdict
import json
from pathlib import Path

from db import now, tx
from .birigui_access_spec import ROLE
from .birigui_pratica_v1 import item
from .loader import load_pack

KEY = "content_birigui_access_pratica_v78"
SOURCE = "Birigui — treino autoral V78 (não é questão oficial ACCESS)"
ROOT = Path(__file__).parent
FILES = ("gestao", "basicas", "infra")


def norm(text):
    return " ".join(text.split()).casefold()


def targets():
    data = json.loads((ROOT / "access_alvos_v78.json").read_text(encoding="utf-8"))
    if len(data) != 75 or len({(r["s"], r["t"]) for r in data}) != 75:
        raise ValueError("Manifesto V78 inválido.")
    if any(r["n"] not in (3, 4) for r in data) or sum(5-r["n"] for r in data) != 134:
        raise ValueError("Contagens do manifesto V78 inválidas.")
    return data


def build():
    manifest = targets()
    groups = defaultdict(list)
    headers = set()
    seen = set()
    for suffix in FILES:
        index = None
        for raw in (ROOT / f"access_pratica_v78_{suffix}.txt").read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line:
                continue
            if line.startswith("#"):
                index = int(line[1:])
                if not 1 <= index <= len(manifest) or index in headers:
                    raise ValueError(f"Alvo repetido ou inválido: {index}")
                headers.add(index)
                continue
            pieces = [field.strip() for field in line.split("|")]
            if index is None or len(pieces) != 9 or not all(pieces):
                raise ValueError(f"Questão V78 malformada: {suffix}, alvo {index}")
            prompt = pieces[0]
            pairs = list(zip(pieces[1::2], pieces[2::2]))
            if (len(prompt) < 25 or norm(prompt) in seen
                or len({norm(a) for a, _ in pairs}) != 4
                or len({norm(b) for _, b in pairs}) != 4
                or any(len(b) < 18 for _, b in pairs)):
                raise ValueError(f"Questão V78 repetida ou insuficiente: {prompt}")
            seen.add(norm(prompt))
            groups[index].append((prompt, pairs))
    result = []
    for index, target in enumerate(manifest, 1):
        if len(groups[index]) != 5-target["n"]:
            raise ValueError(f"Treino V78 incompleto para o alvo {index}")
        for prompt, pairs in groups[index]:
            _, question = item(target["t"], prompt, pairs, 7800+len(result))
            question["source"] = SOURCE
            result.append((target["s"], target["t"], question))
    if len(result) != 134:
        raise ValueError("Quantidade de questões V78 incorreta.")
    return result


def apply(db):
    role = db.one("""SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id
        WHERE r.name=? AND e.org=?""", (ROLE, "Prefeitura de Birigui/SP"))
    if not role:
        raise ValueError("Cargo Birigui não encontrado.")
    indexed = {(r["subject"], r["title"]) for r in db.q("""
        SELECT s.name subject,t.name title
        FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
        JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id
        WHERE rt.role_id=? AND l.status='publicado'
        """, (role["id"],))}
    grouped = defaultdict(lambda: defaultdict(list))
    skipped = set()
    for subject, title, q in build():
        if (subject, title) not in indexed:
            skipped.add(f"{subject}: {title}")
            continue
        grouped[subject][title].append(q)
    stats = load_pack(db, {"subjects": [
        {"name": subject, "topics": [{"name": title, "questions": qs} for title, qs in topics.items()]}
        for subject, topics in grouped.items()
    ]})
    if any(stats[k] for k in ("topics", "lessons", "flashcards")):
        raise ValueError("V78 não pode criar tópicos, aulas ou flashcards.")
    return {"questions": stats["questions"], "topics": sum(map(len, grouped.values())),
            "skipped": sorted(skipped)}


def seed_access_pratica_v78_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,)):
            return {"installed": False}
        stats = apply(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)", (KEY, now()))
        return {"installed": True, **stats}
