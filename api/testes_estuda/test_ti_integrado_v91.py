"""Integração preserva o plano de Birigui, reaproveita IDs e permite treino por banca."""
def test_trilha_integrada_uniao_e_migracao_idempotente():
    import test_api
    from db import tx
    from conteudo.birigui_access_spec import ROLE as BIRIGUI
    from conteudo.petrobras_ti_integrado import (
        PETROBRAS_ROLE, INTEGRATED_ROLE, PREFIX, seed_petrobras_ti_integrado_once, build_pack
    )
    from conteudo.petrobras_ti_modulos import MODULES, SHARED_DRILLS, SOURCE

    assert seed_petrobras_ti_integrado_once() == {"installed": False, "reason": "already_installed"}
    pack = build_pack()
    assert len(MODULES) == 26
    assert sum(len(t.get("questions", [])) for s in pack["subjects"] for t in s["topics"]) == 3*len(MODULES)+len(SHARED_DRILLS)
    with tx() as db:
        def rid(name):
            return db.one("SELECT id FROM roles WHERE name=?", (name,))["id"]
        b,p,i = map(rid, (BIRIGUI, PETROBRAS_ROLE, INTEGRATED_ROLE))
        def tids(role):
            return {t["topic_id"] for t in db.q("SELECT topic_id FROM role_topics WHERE role_id=?", (role,))}
        assert tids(i) == tids(b) | tids(p)
        assert len(tids(b) & tids(p)) >= 32
        assert db.val("""SELECT COUNT(*) FROM role_topics p JOIN role_topics b ON b.topic_id=p.topic_id
                         JOIN topics t ON t.id=p.topic_id JOIN subjects s ON s.id=t.subject_id
                         WHERE p.role_id=? AND b.role_id=? AND s.name=?""", (p,b,"Redes de Computadores")) > 0
        assert len(tids(i)) > len(tids(b))
        assert db.val("SELECT SUM(questions) FROM role_subjects WHERE role_id=?", (b,)) == 40
        assert db.val("SELECT COUNT(*) FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name LIKE ?", (PREFIX+"%",)) == len(MODULES)
        assert db.val("SELECT COUNT(*) FROM role_subjects WHERE role_id=?", (i,)) == 11
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?", (SOURCE,)) == 3*len(MODULES)+len(SHARED_DRILLS)
        assert not db.one("SELECT id FROM topics WHERE name LIKE ? AND id NOT IN (SELECT topic_id FROM role_topics WHERE role_id=?)", (PREFIX+"%", i))

    headers = test_api.auth("ti-integrado-v91@example.test", "Estudo integrado")
    role = test_api.enroll(headers, INTEGRATED_ROLE)
    assert role["n_topics"] == role["n_lessons"]
    assert "Língua Inglesa" in role["subjects"] and "Conhecimentos Gerais" in role["subjects"]
    for style in ("multipla", "certo_errado"):
        response = test_api.c.post("/api/simulados/start", headers=headers,
                                   json={"n": 20, "question_style": style})
        assert response.status_code == 200, response.get_json()
        attempt = test_api.c.get(f"/api/attempts/{response.get_json()['id']}", headers=headers).get_json()
        assert attempt["style"] == style
        assert len(attempt["questions"]) == 20
        assert all(q["kind"] == style and "answer" not in q for q in attempt["questions"])
    assert test_api.c.post("/api/simulados/start", headers=headers,
                           json={"question_style": "mixed"}).status_code == 400
