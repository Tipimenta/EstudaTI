"""Ampliação v2 de flashcards: migração aditiva, com vínculo exato e deduplicação."""
from db import now, tx
from .birigui_access_spec import ROLE
from .flashcards_birigui_v2_ti import CARDS as TI
from .flashcards_birigui_v2_basicas import CARDS as BASIC
from .flashcards_birigui_v2_gerais import CARDS as GENERAL
from .flashcards_birigui_v2_aplicacao import CARDS as APPLIED

KEY = "content_birigui_flashcards_extra_v2"

def build_cards():
    merged = {}
    for part in (TI, BASIC, GENERAL, APPLIED):
        for title, cards in part.items():
            merged.setdefault(title, []).extend(cards)
    assert len(merged) == 110
    assert sum(map(len, merged.values())) == 560
    for title, cards in merged.items():
        assert len({f.strip().casefold() for f, b in cards}) == len(cards), title
        assert all(0 < len(f) <= 120 and 0 < len(b) <= 160 for f, b in cards), title
    return merged

def seed_flashcards_v2_once():
    return install_cards(KEY, build_cards())


def install_cards(key, cards_by_topic):
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?", (key,)):
            return {"installed": False, "added": 0}
        role = db.one("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",
                      (ROLE, "Prefeitura de Birigui/SP"))
        if not role:
            raise ValueError("Trilha Birigui não encontrada.")
        topics = db.q("""SELECT t.id,t.name FROM topics t JOIN role_topics rt ON rt.topic_id=t.id
                         WHERE rt.role_id=?""", (role["id"],))
        existing = {(r["topic_id"], r["front"].strip().casefold()) for r in db.q("SELECT topic_id,front FROM flashcards")}
        rows = []
        for title, cards in cards_by_topic.items():
            matches = [t for t in topics if t["name"] == title]
            if len(matches) != 1:
                raise ValueError(f"Vínculo de flashcard ambíguo ou ausente: {title}")
            tid = matches[0]["id"]
            for front, back in cards:
                identity = (tid, front.strip().casefold())
                if identity not in existing:
                    rows.append((tid, front, back, "ia", "publicada", now()))
                    existing.add(identity)
        db.many("INSERT INTO flashcards(topic_id,front,back,origin,status,created_at) VALUES (?,?,?,?,?,?)", rows)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)", (key, now()))
        total = db.val("""SELECT COUNT(f.id) FROM flashcards f JOIN role_topics rt ON rt.topic_id=f.topic_id
                          WHERE rt.role_id=? AND f.status='publicada'""", (role["id"],), 0)
        return {"installed": True, "added": len(rows), "total_birigui": total}
