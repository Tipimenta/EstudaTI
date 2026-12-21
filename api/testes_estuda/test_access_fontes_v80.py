"""V80: fontes e exercícios de recuperação disponíveis na aula, sem mutar acervo."""


def test_access_fontes_v80():
    import test_api
    from collections import Counter
    from conteudo.aulas_revisao_fontes import NOTES, review_for
    from conteudo.aulas_revisao_fontes_v80 import NOTES_V80, targets, DATE, SCOPE
    from conteudo.birigui_auditoria import audit_items
    from conteudo.birigui_access_spec import ROLE
    from db import tx

    assert len(NOTES) == 62 and len(NOTES_V80) == 87
    from conteudo.aulas_revisao_fontes_v79 import NOTES_V79
    assert len(NOTES_V79) == 64
    assert not ((set(NOTES) | set(NOTES_V79)) & set(NOTES_V80))
    assert review_for("inexistente") is None
    assert len({r["question"] for r in NOTES_V80.values()}) == 87
    assert len({r["explanation"] for r in NOTES_V80.values()}) == 87
    assert Counter(r["s"] for r in targets()) == {
        "Banco de Dados e SQL": 18,
        "Engenharia de Software": 25,
        "Redes de Computadores": 21,
        "Sistemas Operacionais e Virtualização": 23,
    }

    with tx() as db:
        rid = db.val("""SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id
            WHERE e.org=? AND r.name=?""", ("Prefeitura de Birigui/SP", ROLE))
        rows = db.q("""SELECT s.name subject,t.name title,t.id,l.body,l.updated_at
          FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
          JOIN subjects s ON s.id=t.subject_id
          JOIN lessons l ON l.topic_id=t.id AND l.status='publicado'
          WHERE rt.role_id=?""",(rid,))
        indexed = {(r["subject"],r["title"]):r for r in rows}
        audit = audit_items(db, rid)
        assert audit["published_lessons"] == 317
        assert audit["source_checked_lessons"] >= 213
        assert audit["fully_reasoned_questions"] >= 2360  # piso histórico; novas questões são aditivas
        assert not [r for r in audit["inventory"] if r["questions"] < 5]
    # Normal student access, not admin. Enrollment is independent and synthetic.
    h = test_api.auth("v80-fontes@teste.com", "Aluno V80")
    role = test_api.enroll(h)
    assert role["id"] == rid
    for target in targets():
        row = indexed[(target["s"],target["t"])]
        note = NOTES_V80[target["t"]]
        assert review_for(row["title"]) == note
        assert note["scope"] == SCOPE and note["date"] == DATE
        assert all(u.startswith("https://") for u in note["urls"])
        resp = test_api.c.get(f"/api/topics/{row['id']}",headers=h)
        assert resp.status_code == 200
        lesson = resp.get_json()["lesson"]
        assert lesson["source_review"] == note and lesson["body"] == row["body"]
        assert lesson["updated_at"] == row["updated_at"]
    print("V80: 87 pontos da V80 preservados e disponíveis.")
