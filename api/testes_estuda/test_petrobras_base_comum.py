"""A trilha Petrobras reutiliza IDs e progresso, sem se apresentar como edital."""
def test_petrobras_base_comum():
    import test_api
    from conteudo.petrobras_base_comum import KEY, ORG, LACUNAS, seed_petrobras_base_once
    from conteudo.petrobras_ti_integrado import PETROBRAS_ROLE as ROLE
    from conteudo.birigui_access_spec import ROLE as BIRIGUI_ROLE
    from db import now, tx

    assert seed_petrobras_base_once() == {"installed": False, "reason": "already_installed"}
    with tx() as db:
        petrobras = db.one("""SELECT r.id,e.notes,r.exam_date,r.question_style,r.description
                              FROM roles r JOIN exams e ON e.id=r.exam_id
                              WHERE e.org=? AND r.name=?""", (ORG, ROLE))
        birigui = db.one("SELECT id FROM roles WHERE name=?", (BIRIGUI_ROLE,))
        assert petrobras and birigui
        assert petrobras["exam_date"] is None
        assert petrobras["question_style"] == "certo_errado"
        assert "Não existe novo edital" in petrobras["notes"]
        assert "específicos" in petrobras["description"]

        shared = db.q("""SELECT p.topic_id FROM role_topics p
                         JOIN role_topics b ON b.topic_id=p.topic_id
                         WHERE p.role_id=? AND b.role_id=?""",
                      (petrobras["id"], birigui["id"]))
        assert len(shared) >= 20

        # Progresso é global por tópico: a mesma linha atende aos dois concursos.
        uid = db.insert("users", {"email": "petrobras-progress@example.test", "name": "Teste",
                                  "password_hash": "x", "is_admin": 0, "created_at": now()})
        tid = shared[0]["topic_id"]
        db.x("INSERT INTO lesson_progress(user_id,topic_id,done_at,notes) VALUES (?,?,?,?)",
             (uid, tid, now(), "concluída uma única vez"))
        for role_id in (petrobras["id"], birigui["id"]):
            assert db.val("""SELECT COUNT(*) FROM lesson_progress lp
                             JOIN role_topics rt ON rt.topic_id=lp.topic_id
                             WHERE lp.user_id=? AND lp.topic_id=? AND rt.role_id=?""",
                          (uid, tid, role_id)) == 1

        assert db.val("SELECT COUNT(*) FROM topics WHERE name LIKE ?",
                      ("Petrobras (histórico) · %",)) == len(LACUNAS)
        assert db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,))
        db.rollback()
