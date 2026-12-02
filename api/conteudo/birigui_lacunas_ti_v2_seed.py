"""Migração aditiva de 7 aulas técnicas, questões e flashcards para Birigui.

Não altera matrícula, notas, histórico, textos editados ou grades dos outros cargos.
"""
from __future__ import annotations

from collections import defaultdict

from db import now, tx, slugify
from .loader import load_pack
from .birigui_access_seed import _build_subject
from .birigui_access_spec import ROLE
from .birigui_lacunas_ti_v2 import LESSONS

KEY = "content_birigui_lacunas_ti_v2"
MODULE = "ACCESS 2027: TI"


def build_pack() -> dict:
    groups = defaultdict(list)
    rationale_by_topic = {}
    for row in LESSONS:
        subject, title = row[:2]
        if len(row) != 11:
            raise ValueError(f"Aula técnica incompleta: {title}")
        groups[subject].append(row[1:10])
        rationale_by_topic[(subject, f"{MODULE} · {title}")] = row[10]
    subjects = []
    for name, entries in groups.items():
        generated = _build_subject(name, MODULE, entries)
        for topic in generated["topics"]:
            topic["lesson"]["origin"] = "ia"
            for card in topic["flashcards"]:
                card["origin"] = "ia"
            q = topic["questions"][0]
            q["origin"] = "ia"
            q["rationales"] = rationale_by_topic[(name, topic["name"])]
            q["source"] = "Exercício inédito assistido por IA — Birigui/ACCESS (não oficial)"
            if len(q["rationales"]) != 4 or min(map(len, q["rationales"])) < 20:
                raise ValueError(f"Comentários insuficientes: {topic['name']}")
        subjects.append(generated)
    return {"subjects": subjects, "exams": [], "discursives": []}


def seed_lacunas_v2_once() -> dict:
    pack = build_pack()
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,)):
            return {"installed": False, "reason": "already_installed"}
        role = db.one("""
            SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id
            WHERE r.name=? AND e.org=?
        """, (ROLE, "Prefeitura de Birigui/SP"))
        if not role:
            raise ValueError("Cargo Birigui de Analista TI ausente; migração cancelada.")
        added = load_pack(db, pack)
        if added["lessons"] != len(LESSONS) or added["flashcards"] != len(LESSONS) * 4:
            raise ValueError("Não foi possível carregar todas as aulas e revisões.")
        linked = []
        for s in pack["subjects"]:
            sid = db.one("SELECT id FROM subjects WHERE slug=?", (slugify(s["name"]),))
            if not sid:
                raise ValueError(f"Matéria não existe: {s['name']}")
            for topic in s["topics"]:
                row = db.one("SELECT id FROM topics WHERE subject_id=? AND name=?",
                             (sid["id"], topic["name"]))
                if not row:
                    raise ValueError(f"Aula não foi cadastrada: {topic['name']}")
                linked.append((role["id"], row["id"]))
        db.many(
            "INSERT INTO role_topics(role_id,topic_id) VALUES (?,?) "
            "ON CONFLICT(role_id,topic_id) DO NOTHING", linked
        )
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",
             (KEY, now()))
        return {"installed": True, "linked": len(linked), **added}
