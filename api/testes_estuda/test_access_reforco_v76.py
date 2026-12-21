"""V76: instalação completa, proveniência, idempotência e preservação."""
def test_access_reforco_v76_esta_instalado():
    import test_api  # inicializa a mesma base isolada dos testes de integração
    from conteudo.access_reforco_v76 import (
        ROWS, SOURCE, MARKER, KEY, build, apply, seed_access_reforco_v76_once,
    )
    from conteudo.birigui_access_spec import ROLE, EDITAL_URL
    from conteudo.birigui_auditoria import question_quality
    from db import tx
    from collections import Counter

    assert len(ROWS) == len(build()) == 56
    assert Counter(subject for subject, *_ in ROWS) == {
        "Língua Portuguesa": 8, "Raciocínio Lógico": 10,
        "Conhecimentos Gerais": 12, "Redes de Computadores": 4,
        "Sistemas Operacionais e Virtualização": 5, "Banco de Dados e SQL": 3,
        "Engenharia de Software": 4, "Segurança da Informação": 3,
        "Governança e Gestão de TI": 4, "Legislação e Governo Digital": 3,
    }
    assert seed_access_reforco_v76_once() == {"installed": False}
    with tx() as db:
        assert db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,))
        role = db.one("""SELECT r.id,e.edital_url FROM roles r JOIN exams e ON e.id=r.exam_id
             WHERE e.org=? AND r.name=?""", ("Prefeitura de Birigui/SP", ROLE))
        assert role["edital_url"] == EDITAL_URL
        assert db.val("SELECT SUM(questions) FROM role_subjects WHERE role_id=?", (role["id"],)) == 40
        indexed = {(r["subject"],r["title"]): r for r in db.q("""
            SELECT s.name subject,t.name title,t.id tid,l.id,l.body
            FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
            JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id
            WHERE rt.role_id=?""", (role["id"],))}
        for subject,title,section,q in build():
            row = indexed[(subject,title)]
            assert row["body"].count(MARKER) == 1, title
            assert section in row["body"], title
            saved = db.one("SELECT * FROM questions WHERE topic_id=? AND statement=? AND source=?",
                           (row["tid"],q["statement"],SOURCE))
            assert saved and saved["origin"] == "autoral" and not saved["banca"]
            assert saved["answer"] == q["answer"]
            assert question_quality(saved) == (True,True)
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?", (SOURCE,)) == 56
        assert apply(db) == {"updated":0,"already_reviewed":56,"questions":0,"skipped":[]}

        # Simula uma aula antiga com edição personalizada e reinstala apenas o reforço.
        subject,title,section,_ = build()[0]
        row = indexed[(subject,title)]
        old = row["body"].split("\n\n---\n\n" + MARKER,1)[0] + "\n\nTexto personalizado do professor."
        db.x("UPDATE lessons SET body=? WHERE id=?", (old,row["id"]))
        stats = apply(db)
        assert stats == {"updated":1,"already_reviewed":55,"questions":0,"skipped":[]}
        new = db.val("SELECT body FROM lessons WHERE id=?", (row["id"],))
        assert new.startswith(old) and section in new
        # Uma aula despublicada não vira tópico novo.
        db.x("UPDATE lessons SET status='rascunho' WHERE id=?", (row["id"],))
        stats = apply(db)
        assert len(stats["skipped"]) == 1 and stats["updated"] == stats["questions"] == 0
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?", (SOURCE,)) == 56
        db.rollback()
