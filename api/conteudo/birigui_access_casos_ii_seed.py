"""Instala mais 28 casos inéditos de Birigui, sem substituir dados dos alunos."""
from __future__ import annotations

from db import now, tx, slugify
from .loader import load_pack
from .birigui_access_casos_seed import build_pack
from .birigui_access_casos_ii import QUESTIONS

KEY = "content_birigui_access_casos_ii_2026_v1"


def seed_cases_ii_once() -> dict:
    pack = build_pack(QUESTIONS, source_tag='Treino novo por blocos')
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,)):
            return {"installed": False, "reason": "already_installed"}
        not_found = []
        for subj in pack["subjects"]:
            for topic in subj["topics"]:
                if not db.one("""
                    SELECT t.id FROM topics t JOIN subjects s ON s.id=t.subject_id
                    WHERE s.slug=? AND t.name=?
                """, (slugify(subj["name"]), topic["name"])):
                    not_found.append(f"{subj['name']}: {topic['name']}")
        if not_found:
            raise ValueError(f"Os temas oficiais não estão na trilha: {not_found}")
        result = load_pack(db, pack)
        if result["questions"] != len(QUESTIONS):
            raise ValueError(f"Esperadas {len(QUESTIONS)} questões novas, recebidas {result['questions']}.")
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)", (KEY, now()))
        return {"installed": True, **result}
