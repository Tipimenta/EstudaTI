"""Instala questões autorais de casos e assertivas no currículo Birigui/ACCESS.

Idempotente, só referencia tópicos já existentes; nunca importa conteúdo
comercial ou registra questão original de banca sem fonte verificável.
"""
from __future__ import annotations
from db import now, tx, slugify
from .loader import load_pack
from .birigui_access_casos import QUESTIONS

KEY = "content_birigui_access_casos_v1"


def build_pack(rows=QUESTIONS, source_tag='Treino original de casos') -> dict:
    grouped: dict[str, list[dict]] = {}
    seen = set()
    for subject, topic, prompt, options, answer, explanation, rationales in rows:
        if not isinstance(options, list) or len(options) != 4 or answer not in "ABCD":
            raise ValueError(f"Questão inválida: {subject}/{topic}")
        if len(rationales) != 4 or len(set(options)) != 4:
            raise ValueError(f"Comentário por alternativa faltando: {topic}")
        if len(prompt) < 100 or len(explanation) < 70:
            raise ValueError(f"Enunciado/explicação insuficiente: {topic}")
        if prompt in seen:
            raise ValueError(f"Questão repetida: {topic}")
        seen.add(prompt)
        lst = grouped.setdefault(subject, [])
        entry = next((t for t in lst if t["name"] == topic), None)
        if not entry:
            entry = {"name": topic, "questions": []}
            lst.append(entry)
        entry["questions"].append({
            "kind": "multipla",
            "statement": prompt,
            "options": options,
            "answer": answer,
            "explanation": explanation,
            "rationales": rationales,
            "origin": "autoral",
            "source": f"{source_tag} — Birigui/ACCESS 2027 (NÃO oficial)",
        })
    return {
        "subjects": [{"name": name, "topics": rows}
                     for name, rows in grouped.items()],
        "exams": [], "discursives": [],
    }


def seed_cases_once() -> dict:
    pack = build_pack()
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,)):
            return {"installed": False, "reason": "already_installed"}
        missing = []
        for subj in pack["subjects"]:
            for topic in subj["topics"]:
                if not db.one("""
                    SELECT t.id FROM topics t JOIN subjects s ON s.id=t.subject_id
                    WHERE s.slug=? AND t.name=?
                """, (slugify(subj["name"]), topic["name"])):
                    missing.append(f'{subj["name"]} → {topic["name"]}')
        if missing:
            raise ValueError(f"Tópicos não encontrados para casos: {missing}")
        out = load_pack(db, pack)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",
             (KEY, now()))
        return {"installed": True, **out}
