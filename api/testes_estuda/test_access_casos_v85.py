"""V85: conteúdo autoral aplicado, migração idempotente e visível ao estudante."""


def test_access_casos_v85():
    import test_api
    from collections import Counter
    from db import tx, loads
    from conteudo.access_casos_v85 import build, apply, KEY, SOURCE, MARKER, seed_access_casos_v85_once
    from conteudo.birigui_access_spec import ROLE
    from conteudo.birigui_auditoria import audit_items, question_quality

    from conteudo.access_casos_v82 import build as build_v82
    from conteudo.access_casos_v83 import build as build_v83
    from conteudo.access_casos_v84 import build as build_v84
    rows = build()
    assert not ({(s,t) for s,t,*_ in rows} & {(s,t) for s,t,*_ in build_v82()+build_v83()+build_v84()})
    assert len(rows) == len({(s,t) for s,t,*_ in rows}) == 24
    assert len({q["statement"] for *_,q in rows}) == 24
    assert not ({q["statement"] for *_,q in rows} & {q["statement"] for *_,q in build_v82()+build_v83()+build_v84()})
    assert sum("Aprofundamento complementar relacionado ao" in section for _,_,section,_ in rows)==4
    assert Counter(q["answer"] for *_,q in rows) == dict.fromkeys("ABCD",6)
    assert Counter(s for s,*_ in rows) == {
        "Língua Portuguesa":4, "Raciocínio Lógico":5, "Conhecimentos Gerais":3,
        "Banco de Dados e SQL":2, "Engenharia de Software":2,
        "Sistemas Operacionais e Virtualização":2, "Redes de Computadores":2,
        "Segurança da Informação":2, "Governança e Gestão de TI":1,
        "Legislação e Governo Digital":1,
    }
    assert seed_access_casos_v85_once() == {"installed":False}
    with tx() as db:
        assert db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,))
        rid = db.val("""SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id
            WHERE e.org=? AND r.name=?""", ("Prefeitura de Birigui/SP", ROLE))
        assert db.val("SELECT SUM(questions) FROM role_subjects WHERE role_id=?", (rid,)) == 40
        indexed = {(r["subject"],r["title"]):r for r in db.q("""
            SELECT s.name subject,t.name title,t.id tid,l.id lid,l.body,l.updated_at
            FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
            JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id
            WHERE rt.role_id=? AND l.status='publicado'""",(rid,))}
        assert len(indexed) == 317
        for subject,title,section,q in rows:
            r = indexed[(subject,title)]
            assert r["body"].count(MARKER) == 1 and r["body"].endswith(section+"\n")
            assert len(r["body"].split(MARKER)[0].strip()) > 100  # acervo preservado
            saved = db.one("SELECT * FROM questions WHERE topic_id=? AND statement=? AND source=?",
                           (r["tid"],q["statement"],SOURCE))
            assert saved and saved["origin"] == "autoral" and not saved["banca"] and not saved["prior_exam_id"]
            assert saved["answer"] == q["answer"] and loads(saved["options"],[]) == q["options"]
            assert loads(saved["rationales"],[]) == q["rationales"]
            assert question_quality(saved) == (True,True)
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?", (SOURCE,)) == 24
        audit = audit_items(db,rid)
        assert audit["published_lessons"] == audit["source_checked_lessons"] == 317
        assert audit["fully_reasoned_questions"] == 2456
        assert audit["invalid_questions"] == audit["incomplete_rationales"] == 0
        before = db.q("SELECT id,body,status,updated_at FROM lessons ORDER BY id")
        assert apply(db) == {"updated":0,"already_reviewed":24,"questions":0,"skipped":[]}
        assert db.q("SELECT id,body,status,updated_at FROM lessons ORDER BY id") == before
        # Ineligible/draft targets are skipped with no new lesson or questions.
        subject,title,_,_ = rows[0]
        db.x("UPDATE lessons SET status='rascunho' WHERE id=?", (indexed[(subject,title)]["lid"],))
        assert apply(db) == {"updated":0,"already_reviewed":23,"questions":0,"skipped":[f"{subject}: {title}"]}
        db.rollback()
    h = test_api.auth("v85-casos@teste.com","Aluno V85")
    assert test_api.enroll(h)["id"] == rid
    for subject,title,section,_ in rows:
        resp = test_api.c.get(f"/api/topics/{indexed[(subject,title)]['tid']}",headers=h)
        assert resp.status_code == 200
        assert section in resp.get_json()["lesson"]["body"]
    print("V85: 24 aprofundamentos e 24 questões autorais, 2456 questões comentadas.")
