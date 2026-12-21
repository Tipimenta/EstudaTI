"""Validação da cobertura, comentários individuais e instalação aditiva V78."""


def test_access_pratica_v78():
    import test_api
    from collections import Counter
    from conteudo.access_pratica_v78 import KEY, SOURCE, apply, build, targets, seed_access_pratica_v78_once
    from conteudo.birigui_access_spec import ROLE
    from conteudo.birigui_auditoria import question_quality, audit_items
    from db import tx, loads

    rows = build()
    assert len(rows) == 134
    assert len({q["statement"] for _, _, q in rows}) == 134
    assert Counter((s, t) for s, t, _ in rows) == {
        (r["s"], r["t"]): 5-r["n"] for r in targets()
    }
    assert seed_access_pratica_v78_once() == {"installed":False}
    with tx() as db:
        assert db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,))
        rid = db.val("""SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id
            WHERE e.org=? AND r.name=?""", ("Prefeitura de Birigui/SP", ROLE))
        assert db.val("SELECT SUM(questions) FROM role_subjects WHERE role_id=?", (rid,)) == 40
        indexed = {(r["subject"],r["title"]): r for r in db.q("""
            SELECT s.name subject,t.name title,t.id tid,l.id,l.body,l.status
            FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
            JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id
            WHERE rt.role_id=?""", (rid,))}
        for subject, title, q in rows:
            row = indexed[(subject, title)]
            saved = db.one("SELECT * FROM questions WHERE topic_id=? AND statement=? AND source=?",
                           (row["tid"],q["statement"],SOURCE))
            assert saved and saved["origin"] == "autoral" and not saved["banca"] and not saved["prior_exam_id"]
            assert saved["answer"] == q["answer"] and loads(saved["options"], []) == q["options"]
            assert loads(saved["rationales"], []) == q["rationales"]
            assert question_quality(saved) == (True,True)
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?", (SOURCE,)) == 134
        audit = audit_items(db, rid)
        under = [r for r in audit["inventory"] if r["reasoned"] < 5]
        assert not under, under
        assert audit["invalid_questions"] == audit["incomplete_rationales"] == 0
        before = db.q("SELECT id,body,status,updated_at FROM lessons ORDER BY id")
        assert apply(db) == {"questions":0,"topics":75,"skipped":[]}
        assert db.q("SELECT id,body,status,updated_at FROM lessons ORDER BY id") == before
        subject, title, _ = rows[0]
        db.x("UPDATE lessons SET status='rascunho' WHERE id=?", (indexed[(subject,title)]["id"],))
        assert apply(db) == {"questions":0,"topics":74,"skipped":[f"{subject}: {title}"]}
        db.rollback()
        print(f"V78: {audit['published_lessons']} aulas, {audit['fully_reasoned_questions']} questões explicadas; {len(under)} tópicos abaixo de cinco.")
