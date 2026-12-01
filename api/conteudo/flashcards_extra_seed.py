"""Ampliação aditiva, com perguntas curtas vinculadas a aulas existentes."""
from db import now, tx
from .birigui_access_spec import ROLE
from .flashcards_birigui_extra import CARDS

KEY = "content_birigui_flashcards_extra_v1"

def resolve_topic(topics, title):
    matches = [t for t in topics if t["name"].partition(" · ")[2] == title]
    if title == "Progressões aritmética e geométrica":
        matches = [t for t in matches if t["name"].startswith("ACCESS 2027: Matemática · ")]
    if len(matches) != 1:
        raise ValueError(f"Vínculo de flashcard ambíguo ou ausente: {title}")
    return matches[0]["id"]

def seed_flashcards_extra_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,)):
            return {"installed": False, "added": 0}
        role = db.one("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",
                      (ROLE, "Prefeitura de Birigui/SP"))
        if not role:
            raise ValueError("Trilha Birigui não encontrada")
        topics = db.q("""SELECT t.id,t.name FROM topics t JOIN role_topics rt ON rt.topic_id=t.id
                         WHERE rt.role_id=?""", (role["id"],))
        existing = {(r["topic_id"], r["front"].strip().casefold()) for r in db.q("SELECT topic_id,front FROM flashcards")}
        rows = []
        for title, cards in CARDS.items():
            tid = resolve_topic(topics, title)
            for front, back in cards:
                assert 0 < len(front) <= 120 and 0 < len(back) <= 160
                key = (tid, front.strip().casefold())
                if key not in existing:
                    rows.append((tid, front, back, "ia", "publicada", now()))
                    existing.add(key)
        db.many("INSERT INTO flashcards(topic_id,front,back,origin,status,created_at) VALUES (?,?,?,?,?,?)", rows)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)", (KEY, now()))
        return {"installed": True, "added": len(rows)}
