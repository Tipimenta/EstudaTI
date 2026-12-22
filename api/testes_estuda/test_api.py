"""Testes de ponta a ponta da API. Rodar:  cd api && python -m pytest -q testes_estuda   (ou: python testes_estuda/test_api.py)"""
import io
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
_tmp = tempfile.mkdtemp()
os.environ["DATABASE_PATH"] = os.path.join(_tmp, "test.sqlite3")
# Por padrão, nunca herdar a URL de um banco real ao executar testes.
# O modo PostgreSQL aceita exclusivamente o serviço descartável de CI.
if os.getenv("ESTUDA_TEST_POSTGRES") == "1":
    from urllib.parse import urlsplit
    url = urlsplit(os.environ.get("DATABASE_URL", ""))
    if not (url.scheme in ("postgresql", "postgres") and
            url.hostname in ("127.0.0.1", "localhost") and url.port == 5432 and
            url.path == "/estuda_ci" and url.username == "estuda_ci"):
        raise RuntimeError("Testes PostgreSQL exigem o banco local descartável estuda_ci")
    import uuid
    os.environ["PG_SCHEMA"] = "estuda_test_" + uuid.uuid4().hex
else:
    os.environ["DATABASE_URL"] = ""
os.environ.pop("ADMIN_EMAIL", None)
os.environ["AI_PROVIDER"] = "fake"
os.environ["APP_SECRET"] = "x" * 40

from app import app  # noqa: E402

c = app.test_client()


def auth(email="admin@teste.com", name="Admin"):
    # Cada conta sintética usa um IP reservado para documentação, evitando
    # compartilhar o limite de cadastros entre testes independentes.
    import hashlib
    digest=hashlib.sha256(email.encode()).hexdigest()
    ip="2001:db8::"+":".join(digest[i:i+4] for i in range(0,16,4))
    environ={"REMOTE_ADDR":ip}
    r = c.post("/api/auth/register", json={"name": name, "email": email, "password": "senha-forte-1"},environ_overrides=environ)
    if r.status_code == 409:
        r = c.post("/api/auth/login", json={"email": email, "password": "senha-forte-1"},environ_overrides=environ)
    assert r.status_code==200, (r.status_code,r.get_json())
    return {"Authorization": "Bearer " + r.get_json()["token"]}


ADMIN = auth()
ALUNO = auth("aluno@teste.com", "Aluno")


def test_first_user_is_admin_and_second_is_not():
    assert c.get("/api/me", headers=ADMIN).get_json()["user"]["is_admin"] is True
    assert c.get("/api/me", headers=ALUNO).get_json()["user"]["is_admin"] is False
    assert c.get("/api/admin/overview", headers=ALUNO).status_code == 403


def test_login_errors_are_clear():
    r = c.post("/api/auth/login", json={"email": "aluno@teste.com", "password": "errada"})
    assert r.status_code == 401 and "incorretos" in r.get_json()["error"]
    assert c.get("/api/today").status_code == 401


def enroll(headers, role_name="Analista"):
    roles = c.get("/api/catalog", headers=headers).get_json()["roles"]
    role = next(r for r in roles if role_name in r["name"])
    assert c.post("/api/enrollments", json={"role_id": role["id"], "minutes_per_day": 120}, headers=headers).status_code == 200
    return role


def test_catalog_has_seed_packs():
    roles = c.get("/api/catalog", headers=ALUNO).get_json()["roles"]
    names = {r["name"] for r in roles}
    assert {"Analista de Tecnologia da Informação", "Escrivão de Polícia"} <= names
    ti = next(r for r in roles if r["name"].startswith("Analista"))
    assert ti["n_topics"] >= 150 and ti["n_lessons"] == ti["n_topics"]


def test_study_flow_lesson_questions_review():
    assert c.get("/api/today", headers=ALUNO).get_json().get("needs_onboarding")
    enroll(ALUNO)
    plan = c.get("/api/today", headers=ALUNO).get_json()
    lesson_task = next(t for t in plan["tasks"] if t["type"] == "aula")
    tid = lesson_task["topic_id"]
    topic = c.get(f"/api/topics/{tid}", headers=ALUNO).get_json()
    assert topic["lesson"]["body"] and topic["n_questions"] >= 1
    assert c.post(f"/api/topics/{tid}/done", headers=ALUNO).status_code == 200
    qs = c.get(f"/api/practice?topic_id={tid}&limit=5", headers=ALUNO).get_json()["questions"]
    assert qs and "answer" not in qs[0]
    # Resposta incorreta precisa ser uma opção existente: letra inválida é erro 400.
    from db import tx
    with tx() as db:
        answer = db.one("SELECT answer,options FROM questions WHERE id=?", (qs[0]["id"],))
    from db import loads
    wrong = next(l for l in "ABCDE"[:len(loads(answer["options"], []))] if l != answer["answer"])
    r = c.post(f"/api/questions/{qs[0]['id']}/answer",
               json={"chosen": wrong, "seconds": 30}, headers=ALUNO).get_json()
    assert r["correct"] is False and r["answer"] in "ABCDE"
    # questão errada volta na revisão amanhã; a lista de erradas a inclui
    wrong = c.get("/api/practice?mode=erradas", headers=ALUNO).get_json()["questions"]
    assert any(q["id"] == qs[0]["id"] for q in wrong)
    t2 = c.get(f"/api/topics/{tid}", headers=ALUNO).get_json()
    assert t2["done"] and t2["stats"]["status"] == "estudando"


def test_flashcard_grading():
    roles = c.get("/api/catalog", headers=ALUNO).get_json()["roles"]
    assert roles
    plan = c.get("/api/trail", headers=ALUNO).get_json()
    tid = plan["subjects"][0]["topics"][0]["id"]
    cards = c.get(f"/api/topics/{tid}/flashcards", headers=ALUNO).get_json()["cards"]
    assert cards
    r = c.post(f"/api/flashcards/{cards[0]['id']}/grade", json={"grade": 3}, headers=ALUNO).get_json()
    assert r["interval_days"] >= 1


def test_flashcard_preview_matches_grade():
    from datetime import date, timedelta
    from srs import _plan
    day = "2026-12-02"
    assert [_plan(None, g, day)["interval_days"] for g in range(4)] == [1, 1, 2, 4]
    row = {"ease": 2.5, "interval_days": 2, "reps": 1, "lapses": 0,
           "last_at": "2026-11-30T10:00:00+00:00", "due": day}
    assert [_plan(row, g, day)["interval_days"] for g in range(4)] == [1, 3, 6, 9]
    row["due"] = "2026-12-04"
    assert _plan(row, 3, day)["unchanged"]
    assert _plan(row, 0, day)["due"] == "2026-12-03"
    plan = c.get("/api/trail", headers=ALUNO).get_json()
    tid = plan["subjects"][0]["topics"][0]["id"]
    fid = c.get(f"/api/topics/{tid}/flashcards", headers=ALUNO).get_json()["cards"][0]["id"]
    first = c.get(f"/api/flashcards/{fid}/preview", headers=ALUNO)
    assert first.status_code == 200
    preview = first.get_json()
    assert len(preview["choices"]) == 4
    assert c.get(f"/api/flashcards/{fid}/preview", headers=ALUNO).get_json() == preview
    choice = preview["choices"][2]
    result = c.post(f"/api/flashcards/{fid}/grade", json={"grade": 2}, headers=ALUNO).get_json()
    assert result["due"] == choice["due"]
    assert result["interval_days"] == choice["interval_days"]
    assert c.get("/api/flashcards/999999999/preview", headers=ALUNO).status_code == 404


def test_personalized_simulado():
    enroll(ALUNO)
    aid = c.post("/api/simulados/start", json={"n": 20}, headers=ALUNO).get_json()["id"]
    at = c.get(f"/api/attempts/{aid}", headers=ALUNO).get_json()
    assert len(at["questions"]) == 20 and "answer" not in at["questions"][0]
    responses = {str(q["id"]): "A" for q in at["questions"][:10]}
    assert c.patch(f"/api/attempts/{aid}", json={"responses": responses}, headers=ALUNO).status_code == 200
    res = c.post(f"/api/attempts/{aid}/finish", json={}, headers=ALUNO).get_json()["result"]
    assert res["total"] == 20 and res["blank"] == 10 and res["subjects"]
    done = c.get(f"/api/attempts/{aid}", headers=ALUNO).get_json()
    assert "answer" in done["questions"][0]


def test_ai_generation_for_empty_topic():
    enroll(ALUNO, "Escrivão")
    trail = c.get("/api/trail", headers=ALUNO).get_json()
    penal = next(s for s in trail["subjects"] if s["name"] == "Direito Penal")
    tid = penal["topics"][0]["id"]
    assert not penal["topics"][0]["has_lesson"]
    r = c.post(f"/api/topics/{tid}/generate", json={}, headers=ALUNO).get_json()
    assert r["lesson"] and r["questions"] == 5 and r["flashcards"] == 4
    t = c.get(f"/api/topics/{tid}", headers=ALUNO).get_json()
    assert t["lesson"]["origin"] == "ia" and t["n_questions"] == 5
    assert c.post("/api/tutor", json={"topic_id": tid, "question": "O que é dolo?"}, headers=ALUNO).get_json()["answer"]


def test_edital_import():
    text = "CONTEÚDO PROGRAMÁTICO " + "Língua Portuguesa: crase, concordância. " * 10
    prop = c.post("/api/admin/edital/parse", data={"text": text}, headers=ADMIN).get_json()
    assert prop["subjects"][0]["existing_id"]  # Língua Portuguesa já existe e é reaproveitada
    r = c.post("/api/admin/edital/apply", json={"exam": {"org": "TJ Teste", "banca": "FGV"},
                                                "role": {"name": "Técnico Judiciário"}, "subjects": prop["subjects"]},
               headers=ADMIN).get_json()
    assert r["topics"] == 3
    st = c.get(f"/api/admin/roles/{r['role_id']}/structure", headers=ADMIN).get_json()
    assert [s["name"] for s in st["subjects"]] == ["Língua Portuguesa", "Direito Penal"]


def test_prior_exam_local_extraction_and_simulado():
    prova = "\n".join(
        f"{n}. Enunciado da questão número {n} sobre crase?\n(A) um\n(B) dois\n(C) três\n(D) quatro\n(E) cinco" for n in range(1, 6))
    gab = "1-A 2-B 3-C 4-D 5-X"
    r = c.post("/api/admin/prior-exams/extract",
               data={"prova": (io.BytesIO(prova.encode()), "prova.txt"), "gabarito_text": gab, "use_ai": "0"},
               headers=ADMIN, content_type="multipart/form-data").get_json()
    assert r["method"] == "local" and len(r["questions"]) == 5
    assert [q["answer"] for q in r["questions"]] == ["A", "B", "C", "D", "X"]
    sid = c.get("/api/admin/subjects", headers=ADMIN).get_json()["subjects"][0]["id"]
    for q in r["questions"]:
        q["subject_id"] = sid
    saved = c.post("/api/admin/prior-exams", json={"exam": {"title": "Prova Teste 2024", "banca": "Vunesp", "year": 2024,
                                                             "duration_min": 30, "publish": True},
                                                    "questions": r["questions"]}, headers=ADMIN).get_json()
    assert saved["saved"] == 5
    sims = c.get("/api/simulados", headers=ALUNO).get_json()["exams"]
    exam = next(e for e in sims if e["title"] == "Prova Teste 2024")
    aid = c.post("/api/simulados/start", json={"prior_exam_id": exam["id"]}, headers=ALUNO).get_json()["id"]
    at = c.get(f"/api/attempts/{aid}", headers=ALUNO).get_json()
    resp = {str(q["id"]): "A" for q in at["questions"]}
    res = c.post(f"/api/attempts/{aid}/finish", json={"responses": resp}, headers=ALUNO).get_json()["result"]
    assert res["correct"] == 2  # questão 1 certa + questão 5 anulada


def test_prior_exam_ai_extraction():
    prova = "\n".join(f"{n}. Texto da questão {n}" for n in range(1, 4))
    r = c.post("/api/admin/prior-exams/extract",
               data={"prova_text": prova, "gabarito_text": "1 A 2 B 3 C 4 D 5 E", "use_ai": "1"},
               headers=ADMIN, content_type="multipart/form-data").get_json()
    assert r["method"] == "ia" and [q["answer"] for q in r["questions"]] == ["A", "B", "C"]
    assert r["questions"][0]["subject_id"]  # "Língua Portuguesa" casou com a matéria existente


def test_question_import_with_duplicates():
    csv_text = ("enunciado;A;B;C;D;gabarito;materia;assunto\n"
                "Qual é a capital do Brasil?;Rio;Brasília;Salvador;Recife;B;Atualidades;Geografia\n"
                "Qual é a capital do Brasil?;Brasília;Rio;Salvador;Recife;A;Atualidades;Geografia\n")
    r = c.post("/api/admin/questions/import", data={"file": (io.BytesIO(csv_text.encode()), "q.csv"), "publish": "1"},
               headers=ADMIN, content_type="multipart/form-data").get_json()
    assert r["created"] == 1 and r["duplicates"] == 1


def test_discursive_and_stats():
    items = c.get("/api/discursivas", headers=ALUNO).get_json()["items"]
    did = items[0]["id"]
    r = c.post(f"/api/discursivas/{did}/answer", json={"text": "Resposta longa " * 10}, headers=ALUNO).get_json()
    assert r["score"] == 7
    s = c.get("/api/stats", headers=ALUNO).get_json()
    assert s["answered"] >= 1 and len(s["days"]) == 28
    assert s["radar"] and sum(r["answered"] for r in s["radar"]) == s["answered"]
    assert all(0<=r["mastered"]<=r["topics"] and 0<=r["stable"]<=r["cards"] for r in s["radar"])


def test_spa_fallback_and_api_404():
    assert c.get("/api/nao-existe").status_code == 404



def test_estuda_dominio_nao_depende_de_cinco_questoes():
    """Questões escassas não devem tornar o status Dominado impossível."""
    from db import tx
    headers = auth("dominio-2dias@teste.local", "Retenção")
    enroll(headers)
    tid = next(
        t["id"] for sub in c.get("/api/trail", headers=headers).get_json()["subjects"]
        for t in sub["topics"] if t["name"] == "Modelo OSI e TCP/IP"
    )
    uid = c.get("/api/me", headers=headers).get_json()["user"]["id"]
    with tx() as db:
        qs = db.q("SELECT id, answer FROM questions WHERE topic_id=? ORDER BY id LIMIT 2", (tid,))
    assert len(qs) == 2
    assert c.post(f"/api/topics/{tid}/done", headers=headers).status_code == 200
    with tx() as db:
        for q in qs:
            db.insert("answers", {"user_id": uid, "question_id": q["id"],
                                  "chosen": q["answer"], "correct": 1,
                                  "context": "treino", "seconds": 30,
                                  "created_at": "2026-11-10T12:00:00+00:00"})
    first = c.get(f"/api/topics/{tid}", headers=headers).get_json()["stats"]
    assert first["status"] == "estudando"
    assert first["study_days"] == 1
    with tx() as db:
        for q in qs:
            db.insert("answers", {"user_id": uid, "question_id": q["id"],
                                  "chosen": q["answer"], "correct": 1,
                                  "context": "revisao", "seconds": 20,
                                  "created_at": "2026-11-11T12:00:00+00:00"})
    final = c.get(f"/api/topics/{tid}", headers=headers).get_json()["stats"]
    assert final["status"] == "dominado"
    assert final["study_days"] == 2 and final["attempts"] == 4
    assert final["accuracy"] == 1.0
    assert final["first_accuracy"] == 1.0
    assert final["practice_events"] == 4
    assert final["retained_questions"] == 2
    with tx() as db:
        for _ in range(5):
            db.insert("answers", {"user_id": uid, "question_id": qs[0]["id"],
                                  "chosen": qs[0]["answer"], "correct": 1,
                                  "context": "treino", "seconds": 5,
                                  "created_at": "2026-11-11T13:00:00+00:00"})
    repeated = c.get(f"/api/topics/{tid}", headers=headers).get_json()["stats"]
    assert repeated["attempts"] == 9
    assert repeated["practice_events"] == 4
    assert repeated["retained_questions"] == 2
    with tx() as db:
        db.insert("answers", {"user_id": uid, "question_id": qs[0]["id"],
                              "chosen": "", "correct": 0,
                              "context": "treino", "seconds": 5,
                              "created_at": "2026-11-12T13:00:00+00:00"})
    lost = c.get(f"/api/topics/{tid}", headers=headers).get_json()["stats"]
    assert lost["first_accuracy"] == 1.0
    assert lost["accuracy"] == 0.5
    assert lost["retained_questions"] == 1
    assert lost["status"] != "dominado"



def test_estuda_conclusao_repetida_nao_inflaciona_atividade():
    headers = auth("conclusao-unica@teste.local", "Conclusão")
    enroll(headers)
    tid = next(
        t["id"] for s in c.get("/api/trail", headers=headers).get_json()["subjects"]
        for t in s["topics"] if t.get("has_lesson")
    )
    before = c.get("/api/today", headers=headers).get_json()["today"]
    first = c.post(f"/api/topics/{tid}/done", headers=headers).get_json()
    once = c.get("/api/today", headers=headers).get_json()["today"]
    again = c.post(f"/api/topics/{tid}/done", headers=headers).get_json()
    twice = c.get("/api/today", headers=headers).get_json()["today"]
    assert first["newly_completed"] is True
    assert again["newly_completed"] is False
    assert once["items"] == before["items"] + 1
    assert twice["items"] == once["items"] and twice["minutes"] == once["minutes"]


def test_estuda_guias_especificos_persistidos_no_banco():
    from conteudo.aprofundamentos import SUPPLEMENTS
    from conteudo.migracao_editorial import migrate_editorial_once, EDITORIAL_MIGRATION
    from db import tx
    assert len(SUPPLEMENTS) == 169
    with tx() as db:
        rows = db.q("""
            SELECT s.name AS subject, t.name AS topic, l.body
            FROM lessons l JOIN topics t ON t.id=l.topic_id
            JOIN subjects s ON s.id=t.subject_id
        """)
        by_topic = {(r["subject"], r["topic"]): r["body"] for r in rows}
        assert db.val("SELECT COUNT(*) FROM schema_migrations WHERE version=?",
                      (EDITORIAL_MIGRATION,), 0) == 1
    for key, extra in SUPPLEMENTS.items():
        assert key in by_topic
        body = by_topic[key]
        assert body.count(extra.strip().splitlines()[0]) == 1, key
        assert extra.strip() in body, key
    # A execução repetida não regrava textos possivelmente editados pelo admin.
    assert migrate_editorial_once()["installed"] is False
    with tx() as db:
        for key in list(SUPPLEMENTS)[:3]:
            assert db.one("""
                SELECT l.body FROM lessons l JOIN topics t ON t.id=l.topic_id
                JOIN subjects s ON s.id=t.subject_id
                WHERE s.name=? AND t.name=?
            """, key)["body"] == by_topic[key]


def test_estuda_feedback_gratuito_usa_trecho_especifico_de_aula():
    headers = auth("feedback-material@teste.local", "Treino de explicação")
    enroll(headers)
    tr = c.get("/api/trail", headers=headers).get_json()
    t = next(t for s in tr["subjects"] for t in s["topics"]
             if t["name"] == "Modelo OSI e TCP/IP")
    qs = c.get(f"/api/practice?topic_id={t['id']}&limit=5", headers=headers).get_json()["questions"]
    assert qs
    q = qs[0]
    correct = c.post(f"/api/questions/{q['id']}/answer",
                     headers=headers, json={"chosen": "A", "context": "treino", "seconds": 5})
    assert correct.status_code == 200
    explain = c.post(f"/api/questions/{q['id']}/explain",
                     headers=headers, json={"chosen": "A"})
    assert explain.status_code == 200
    result = explain.get_json()
    assert result["source"] == "editorial"
    assert result["ai_used"] is False
    assert "Reforce o conceito na aula" in result["explanation"]
    assert "Modo gratuito, sem IA" in result["explanation"]


def test_estuda_tutor_exige_modo_valido():
    headers = auth("tutor-modos@teste.local", "Tutor")
    enroll(headers)
    tid = next(
        t["id"] for s in c.get("/api/trail", headers=headers).get_json()["subjects"]
        for t in s["topics"] if t.get("has_lesson")
    )
    assert c.post("/api/tutor", json={"topic_id": tid, "mode": "invalido",
                                      "question": "Explique"}, headers=headers).status_code == 400
    r = c.post("/api/tutor", json={"topic_id": tid, "mode": "do_zero",
                                   "question": "Explique o assunto do zero."},
               headers=headers)
    assert r.status_code == 200
    assert r.get_json()["mode"] == "do_zero"
    assert r.get_json()["source"] == "material"
    assert r.get_json()["ai_used"] is False
    assert r.get_json()["answer"]
    assert "Modo gratuito, sem IA" in r.get_json()["answer"]
    r2 = c.post("/api/tutor", json={"topic_id": tid, "mode": "exemplo",
                                    "question": "Explique com um caso real.",
                                    "use_ai": True}, headers=headers)
    assert r2.status_code == 200
    assert r2.get_json()["source"] == "ai" and r2.get_json()["ai_used"] is True


def test_estuda_exportacao_privada_nao_vaza_hash_ou_dados_de_outra_conta():
    first = auth("export-privado-1@teste.local", "Exportação A")
    second = auth("export-privado-2@teste.local", "Exportação B")
    enroll(first)
    enroll(second)
    assert c.get("/api/account/export").status_code == 401
    result = c.get("/api/account/export", headers=first)
    assert result.status_code == 200
    payload = result.get_json()
    assert payload["format"] == "estuda-study-export-v1"
    assert payload["profile"]["email"] == "export-privado-1@teste.local"
    assert "password_hash" not in payload["profile"]
    assert "token" not in payload
    assert "lesson_progress" in payload["data"]
    assert "reviews" in payload["data"]
    assert "answers" in payload["data"]
    assert all(e["user_id"] == payload["profile"]["id"] for e in payload["data"]["enrollments"])


def test_estuda_auditoria_pedagogica_so_para_admin_e_sem_dados_pessoais():
    student = auth("auditoria-aluno@teste.local", "Estudante")
    assert c.get("/api/admin/content-quality", headers=student).status_code == 403
    result = c.get("/api/admin/content-quality", headers=ADMIN)
    assert result.status_code == 200
    audit = result.get_json()
    assert audit["with_lesson"] >= 169
    assert audit["deepened"] >= 36
    assert audit["topics"]
    assert "issues" in audit["topics"][0]
    assert "body" not in audit["topics"][0]
    assert "email" not in audit["topics"][0]


def test_estuda_nao_registra_resposta_vazia_e_nao_expoe_rascunho():
    from db import tx
    headers = auth("seguranca-questoes@teste.local", "Proteger respostas")
    enroll(headers)
    q = c.get("/api/practice?limit=4", headers=headers).get_json()["questions"][0]
    qid = q["id"]
    for chosen in ("", "Z", "?"):
        r = c.post(f"/api/questions/{qid}/answer",
                   headers=headers, json={"chosen": chosen, "context": "treino"})
        assert r.status_code == 400
    uid = c.get("/api/me", headers=headers).get_json()["user"]["id"]
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM answers WHERE user_id=? AND question_id=?",
                      (uid, qid), 0) == 0
        db.x("UPDATE questions SET status='rascunho' WHERE id=?", (qid,))
    try:
        r = c.post(f"/api/questions/{qid}/answer",
                   headers=headers, json={"chosen": "A"})
        assert r.status_code == 404
        r2 = c.post(f"/api/questions/{qid}/explain",
                    headers=headers, json={"chosen": "A"})
        assert r2.status_code == 404
    finally:
        with tx() as db:
            db.x("UPDATE questions SET status='publicada' WHERE id=?", (qid,))


def test_estuda_rejeita_revisao_de_flashcard_inexistente():
    headers = auth("cartao-inexistente@teste.local", "Cartão")
    enroll(headers)
    r = c.post("/api/flashcards/999999999/grade",
               headers=headers, json={"grade": 3})
    assert r.status_code == 404



def test_anotacao_nao_conclui_aula():
    """Anotar é diferente de estudar: não deve inflar o progresso."""
    headers = auth("anotacoes-regressao@teste.local", "Anotações")
    role = enroll(headers)
    tr = c.get("/api/trail", headers=headers).get_json()
    tid = tr["subjects"][0]["topics"][0]["id"]
    before = c.get(f"/api/topics/{tid}", headers=headers).get_json()
    assert before["done"] is False and before["stats"]["status"] == "novo"
    assert c.post(f"/api/topics/{tid}/notes", json={"notes": "Minha dúvida inicial"},
                  headers=headers).status_code == 200
    after = c.get(f"/api/topics/{tid}", headers=headers).get_json()
    assert after["notes"] == "Minha dúvida inicial"
    assert after["done"] is False
    assert after["stats"]["status"] == "novo"
    assert c.post(f"/api/topics/{tid}/done", headers=headers).status_code == 200
    studied = c.get(f"/api/topics/{tid}", headers=headers).get_json()
    assert studied["done"] is True and studied["stats"]["status"] == "estudando"


def test_explicacao_sem_credito_ia_e_sem_gabarito_antecipado():
    headers = auth("explicacao-regressao@teste.local", "Explicação")
    enroll(headers)
    from db import tx
    with tx() as db:
        qid = db.val(
            "SELECT id FROM questions WHERE status='publicada' AND kind='multipla' "
            "AND LENGTH(TRIM(explanation))>0 ORDER BY id LIMIT 1"
        )
    assert qid is not None
    # Antes de responder não deve ser possível revelar o gabarito por esta rota.
    early = c.post(f"/api/questions/{qid}/explain", json={"chosen": "A"}, headers=headers)
    assert early.status_code == 409
    response = c.post(f"/api/questions/{qid}/answer", json={"chosen": "A"}, headers=headers)
    assert response.status_code == 200
    explanation = c.post(f"/api/questions/{qid}/explain", json={"chosen": "A"}, headers=headers)
    assert explanation.status_code == 200
    payload = explanation.get_json()
    assert payload["explanation"].strip() and payload["source"] == "editorial"
    assert payload["ai_used"] is False


def test_aprofundamento_pedagogico_preserva_dados_do_aluno():
    headers = auth("aprof-regressao@teste.local", "Aprofundamento")
    enroll(headers)
    tr = c.get("/api/trail", headers=headers).get_json()
    t = next((x for subject in tr["subjects"] for x in subject["topics"] if x["name"] == "Modelo OSI e TCP/IP"), None)
    assert t is not None
    response = c.get(f"/api/topics/{t['id']}", headers=headers).get_json()
    lesson = response["lesson"]
    assert "Aprofundamento 2.2" in lesson["body"]
    assert "Bit I/G" in lesson["body"] and "Bit U/L" in lesson["body"]
    # O texto integral está persistido no banco, não em metadata transitória.
    from db import tx
    with tx() as db:
        saved = db.one("SELECT body FROM lessons WHERE topic_id=?", (t["id"],))
    assert saved["body"] == lesson["body"]
    assert response["done"] is False


def test_estuda_expansao_idempotente_sem_apagar_progresso():
    """Novas matérias e trilhas têm instalação única inclusive em banco já povoado."""
    from conteudo.loader import seed_expansion_once, EXPANSION_KEY
    from db import tx
    headers = auth("novas-materias@teste.local", "Novas matérias")
    enroll(headers)
    with tx() as db:
        before = {
            "roles": db.val("SELECT COUNT(*) FROM roles", (), 0),
            "topics": db.val("SELECT COUNT(*) FROM topics", (), 0),
            "answers": db.val("SELECT COUNT(*) FROM answers", (), 0),
            "marks": db.val("SELECT COUNT(*) FROM schema_migrations WHERE version=?", (EXPANSION_KEY,), 0),
        }
        additional = db.q(
            "SELECT name FROM subjects WHERE name IN (?,?,?)",
            ("Direito Constitucional", "Estatística e Análise de Dados", "Nuvem e DevOps"))
        assert len(additional) == 3
        assert before["marks"] == 1
        assert db.val("SELECT COUNT(*) FROM exams WHERE notes LIKE '%ESTUDA_TEMPLATE_V1%'", (), 0) == 1
        assert db.val("SELECT COUNT(*) FROM roles WHERE name LIKE '%pré-edital%'", (), 0) >= 10
    assert seed_expansion_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM roles", (), 0) == before["roles"]
        assert db.val("SELECT COUNT(*) FROM topics", (), 0) == before["topics"]
        assert db.val("SELECT COUNT(*) FROM answers", (), 0) == before["answers"]
    catalog = c.get("/api/catalog?q=pré-edital", headers=headers).get_json()["roles"]
    assert len(catalog) >= 10
    assert all(r["preparatory"] for r in catalog if "pré-edital" in r["name"])


def test_estuda_busca_externa_sem_confundir_noticia_com_edital(monkeypatch):
    import api_discovery
    from email.utils import format_datetime
    from datetime import datetime, timezone
    date = format_datetime(datetime.now(timezone.utc))
    xml = (
        "<rss><channel><item><title>Concurso público para analista TI - Jornal</title>"
        "<link>https://news.google.com/rss/articles/xyz</link><pubDate>" + date + "</pubDate>"
        "<source>Jornal</source></item>"
        "<item><title>Resultado sem concurso</title>"
        "<link>http://unsafe.example/x</link><pubDate>" + date + "</pubDate></item>"
        "</channel></rss>"
    )
    monkeypatch.setattr(api_discovery, "_search_online",
                        lambda term, uf, days: api_discovery._read_feed(xml, days))
    api_discovery._cache.clear()
    assert c.get("/api/discover").status_code == 401
    result = c.get("/api/discover?q=analista+TI&uf=SP&days=30", headers=ALUNO)
    assert result.status_code == 200
    payload = result.get_json()
    assert payload["online"] is True
    assert len(payload["items"]) == 1
    assert payload["items"][0]["verified"] is False
    assert payload["items"][0]["url"].startswith("https://news.google.com/")
    assert payload["official_sources"]
    assert "não" in payload["notice"].lower()


def test_estuda_noticia_cria_rascunho_restrito_ao_admin():
    from db import tx
    body = {
        "org": "Órgão de teste",
        "role": "Analista de TI de teste",
        "headline": "Notícia de concurso de teste",
        "source_url": "https://news.google.com/rss/articles/exemplo",
    }
    assert c.post("/api/admin/discovered-draft", headers=ALUNO, json=body).status_code == 403
    assert c.post("/api/admin/discovered-draft", headers=ADMIN,
                  json={**body, "source_url": "http://exemplo.org"}).status_code == 400
    catalog = c.get("/api/catalog?q=pré-edital", headers=ALUNO).get_json()["roles"]
    assert catalog
    res = c.post("/api/admin/discovered-draft", headers=ADMIN,
                 json={**body, "copy_from": catalog[0]["id"]})
    assert res.status_code == 200
    result = res.get_json()
    assert result["published"] is False
    with tx() as db:
        exam = db.one("SELECT * FROM exams WHERE id=?", (result["exam_id"],))
        assert exam["published"] == 0
        assert "RASCUNHO" in exam["notes"]
        assert db.val("SELECT COUNT(*) FROM role_subjects WHERE role_id=?",
                      (result["role_id"],), 0) > 0
    # Não se publica automaticamente nem expõe o cargo no catálogo do aluno.
    visible = c.get("/api/catalog?q=Analista+de+TI+de+teste", headers=ALUNO).get_json()["roles"]
    assert all(x["id"] != result["role_id"] for x in visible)


def test_estuda_curriculo_extensivo_tem_aulas_distintas_e_flashcards_uteis():
    from conteudo.curso_extensivo import build_pack, stats
    pack = build_pack()
    info = stats()
    assert info["subjects"] == 19
    assert info["topics"] >= 160
    assert info["flashcards"] >= 640
    seen = set()
    for subject in pack["subjects"]:
        for topic in subject["topics"]:
            key = (subject["name"], topic["name"])
            assert key not in seen
            seen.add(key)
            lesson = topic["lesson"]["body"]
            assert "## Como funciona" in lesson
            assert "## Exemplo aplicado" in lesson
            assert "## Limites" in lesson
            assert len(lesson.split()) >= 160, key
            assert len(topic["flashcards"]) == 4
            assert len({card["front"] for card in topic["flashcards"]}) == 4
            assert all(len(card["back"]) >= 75 for card in topic["flashcards"])
            assert all(card["origin"] == "ia" for card in topic["flashcards"])


def test_estuda_curriculo_extensivo_instalacao_independente_de_contas():
    from conteudo.loader import EXTENSIVE_KEY, seed_extensive_once
    from db import tx
    with tx() as db:
        stamp = db.val("SELECT COUNT(*) FROM schema_migrations WHERE version=?",
                       (EXTENSIVE_KEY,), 0)
        assert stamp == 1
        before = {
            "topics": db.val("SELECT COUNT(*) FROM topics", (), 0),
            "cards": db.val("SELECT COUNT(*) FROM flashcards", (), 0),
            "answers": db.val("SELECT COUNT(*) FROM answers", (), 0),
        }
        newer = db.val("SELECT COUNT(*) FROM topics WHERE name LIKE '% · %'", (), 0)
        assert newer >= 160
    assert seed_extensive_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM topics", (), 0) == before["topics"]
        assert db.val("SELECT COUNT(*) FROM flashcards", (), 0) == before["cards"]
        assert db.val("SELECT COUNT(*) FROM answers", (), 0) == before["answers"]
        assert db.val("SELECT COUNT(*) FROM role_topics rt "
                      "JOIN roles r ON r.id=rt.role_id JOIN exams e ON e.id=r.exam_id "
                      "WHERE e.notes LIKE '%ESTUDA_TEMPLATE_V1%' "
                      "AND rt.topic_id IN (SELECT id FROM topics WHERE name LIKE '% · %')",
                      (), 0) >= 160



def test_estuda_pdf_remoto_bloqueia_ssrf_interno(monkeypatch):
    import remote_pdf
    import socket
    from auth import ApiError

    for url in (
        "http://site.example/edital.pdf",
        "https://localhost/edital.pdf",
        "https://127.0.0.1/edital.pdf",
        "https://169.254.169.254/latest/meta-data",
        "https://user:secret@public.example/file.pdf",
        "https://public.example:8080/file.pdf",
        "https://private.internal/edital.pdf",
    ):
        try:
            remote_pdf.download_public_pdf(url)
            raise AssertionError("URL perigosa permitida: " + url)
        except ApiError as exc:
            assert exc.status in (400, 502)

    def poisoned_dns(host, port, type=0):
        return [
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("8.8.8.8", 443)),
            (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("10.0.0.5", 443)),
        ]
    monkeypatch.setattr(remote_pdf.socket, "getaddrinfo", poisoned_dns)
    try:
        remote_pdf.download_public_pdf("https://www.public.example/edital.pdf")
        raise AssertionError("DNS com IP privado deveria ser recusado")
    except ApiError as exc:
        assert exc.status == 400


def test_estuda_pdf_remoto_pina_ip_e_revalida_redirecionamento(monkeypatch):
    import remote_pdf
    from auth import ApiError
    calls = []
    class FakeResponse:
        status = 302
        headers = {"Location": "http://127.0.0.1/segredo"}
        def release_conn(self):
            pass
    class FakePool:
        def __init__(self, host, **kwargs):
            calls.append((host, kwargs))
        def request(self, *args, **kwargs):
            assert kwargs["redirect"] is False
            assert kwargs["headers"]["Host"] == "public.example"
            return FakeResponse()
        def close(self):
            pass
    monkeypatch.setattr(remote_pdf, "_public_ip_addresses", lambda host: ["8.8.8.8"])
    monkeypatch.setattr(remote_pdf.urllib3, "HTTPSConnectionPool", FakePool)
    try:
        remote_pdf.download_public_pdf("https://public.example/edital.pdf")
        raise AssertionError("Redirect privado não deve funcionar")
    except ApiError as exc:
        assert exc.status == 400
    assert calls[0][0] == "8.8.8.8"
    assert calls[0][1]["server_hostname"] == "public.example"
    assert calls[0][1]["assert_hostname"] == "public.example"


def test_estuda_link_edital_so_analisa_antes_de_aplicar(monkeypatch):
    import api_admin
    from db import tx
    from auth import ApiError
    url = "https://concursos.exemplo.gov.br/edital.pdf"
    monkeypatch.setattr(api_admin, "download_public_pdf", lambda u: b"%PDF-1.7\nmock")
    monkeypatch.setattr(api_admin, "pdf_text", lambda data, max_pages: "edital " * 100)
    monkeypatch.setattr(api_admin.ai, "parse_edital",
                        lambda text, hint: {
                            "org": "Órgão de teste", "role": "Analista TI",
                            "banca": "", "exam_date": "", "style": "multipla",
                            "subjects": [{"name": "Língua Portuguesa", "questions": 5,
                                          "weight": 1, "topics": ["Interpretação de texto"]}]
                        })
    with tx() as db:
        before = db.val("SELECT COUNT(*) FROM exams", (), 0)
    assert c.post("/api/admin/edital/parse-url", json={"url": url}, headers=ALUNO).status_code == 403
    response = c.post("/api/admin/edital/parse-url",
                      headers=ADMIN, json={"url": url, "role_hint": "Analista"})
    assert response.status_code == 200, response.get_json()
    data = response.get_json()
    assert data["requires_review"] is True
    assert data["saved"] is False
    assert data["source_url"] == url
    assert data["subjects"][0]["existing_id"] is not None
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM exams", (), 0) == before



def test_estuda_edital_sem_ia_retorna_previa_sem_inventar_banca(monkeypatch):
    import api_admin
    from local_edital import parse_edital_local
    from db import tx
    text = ("CONTEÚDO PROGRAMÁTICO\n"
            "LÍNGUA PORTUGUESA:\n"
            "1. Interpretação de textos e inferência.\n"
            "2. Concordância verbal e nominal.\n"
            "DIREITO ADMINISTRATIVO:\n"
            "1. Atos administrativos e poderes.\n"
            "2. Agentes públicos e licitações.\n")
    p = parse_edital_local(text, "Analista de TI")
    assert p["analysis_method"] == "local_sem_ia"
    assert p["banca"] == "" and p["org"] == ""
    assert len(p["subjects"]) == 2
    assert len(p["subjects"][0]["topics"]) == 2
    monkeypatch.setattr(api_admin.ai, "status", lambda: {"enabled": False})
    with tx() as db:
        before = db.val("SELECT COUNT(*) FROM exams", (), 0)
    r = c.post("/api/admin/edital/parse", headers=ADMIN,
               data={"text": text, "role_hint": "Analista de TI"})
    assert r.status_code == 200, r.get_json()
    assert r.get_json()["analysis_method"] == "local_sem_ia"
    assert r.get_json()["requires_review"] is True
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM exams", (), 0) == before



def test_birigui_access_edital_quarenta_questoes_quatro_blocos():
    from conteudo.birigui_access_seed import build_pack, seed_birigui_access_once
    from conteudo.birigui_access_spec import (
        OFFICIAL_SECTIONS, TI_SUBJECTS, KEY, EDITAL_URL,
    )
    from db import tx, loads
    assert len(OFFICIAL_SECTIONS["Raciocínio Lógico e Matemático"]) == 18
    assert len(OFFICIAL_SECTIONS["Conhecimentos Específicos - TI"]) == 30
    assert sum(n for _, n in TI_SUBJECTS) == 10
    pack = build_pack()
    assert sum(len(x["topics"]) for x in pack["subjects"]) >= 50
    for subj in pack["subjects"]:
        for topic in subj["topics"]:
            assert len(topic["flashcards"]) == 4
            assert len(topic["questions"]) == 1
            q = topic["questions"][0]
            assert len(q["options"]) == 4
            assert q["answer"] in "ABCD"
            assert q["explanation"] and len(topic["lesson"]["body"]) > 600

    enroll(ALUNO)
    assert seed_birigui_access_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM schema_migrations WHERE version=?", (KEY,), 0) == 1
        row = db.one("""
            SELECT r.id, e.edital_url FROM roles r JOIN exams e ON e.id=r.exam_id
            WHERE r.name='Analista de Tecnologia da Informação'
                  AND e.org='Prefeitura de Birigui/SP'
        """)
        assert row["edital_url"] == EDITAL_URL
        total = db.val("SELECT SUM(questions) FROM role_subjects WHERE role_id=?",
                       (row["id"],), 0)
        assert total == 40
        assert db.val(
            "SELECT COUNT(*) FROM topics WHERE subject_id="
            "(SELECT id FROM subjects WHERE name='Conhecimentos Gerais')",
            (), 0) >= 19

    r = c.post("/api/simulados/start", json={"official_format": True}, headers=ALUNO)
    assert r.status_code == 200, r.get_json()
    aid = r.get_json()["id"]
    with tx() as db:
        raw = db.one("SELECT question_ids,duration_min,title FROM attempts WHERE id=?", (aid,))
        ids = loads(raw["question_ids"], [])
        assert len(ids) == len(set(ids)) == 40
        assert raw["duration_min"] == 240
        assert "ACCESS" in raw["title"]
        buckets = []
        for qid in ids:
            row = db.one("SELECT s.name, q.options FROM questions q "
                         "JOIN subjects s ON s.id=q.subject_id WHERE q.id=?", (qid,))
            assert len(loads(row["options"], [])) == 4
            buckets.append(row["name"])
        assert buckets[:10] == ["Língua Portuguesa"] * 10
        assert buckets[10:20] == ["Raciocínio Lógico"] * 10
        assert buckets[20:30] == ["Conhecimentos Gerais"] * 10
        assert set(buckets[30:]) <= {name for name, _ in TI_SUBJECTS}

    ov = c.get("/api/birigui/overview", headers=ALUNO)
    assert ov.status_code == 200, ov.get_json()
    result = ov.get_json()
    assert result["active"] is True
    assert result["valid_blueprint"] is True
    assert result["format"]["total"] == 40
    assert len(result["groups"]) == 4
    assert all(g["questions_target"] == 10 for g in result["groups"])


def test_birigui_simulado_exige_matricula_correta():
    enroll(ALUNO, "Escrivão")
    r = c.post("/api/simulados/start", json={"official_format": True}, headers=ALUNO)
    assert r.status_code == 400
    enroll(ALUNO)


def test_birigui_casos_ineditos_questoes_comentadas_por_alternativa():
    from conteudo.birigui_access_casos_seed import KEY, build_pack, seed_cases_once
    from db import tx, loads
    pack = build_pack()
    questions = [q for subj in pack["subjects"] for topic in subj["topics"]
                 for q in topic["questions"]]
    assert len(questions) == 20
    assert len({q["statement"] for q in questions}) == 20
    assert all(len(q["options"]) == 4 and len(q["rationales"]) == 4 for q in questions)
    assert all("NÃO oficial" in q["source"] for q in questions)
    assert seed_cases_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM schema_migrations WHERE version=?", (KEY,), 0) == 1
        case_rows = db.q(
            "SELECT options, rationales, explanation, banca, source FROM questions "
            "WHERE source LIKE ?",
            ("%Treino original de casos%",),
        )
        assert len(case_rows) == 20
        for q in case_rows:
            assert len(loads(q["options"], [])) == 4
            assert len(loads(q["rationales"], [])) == 4
            assert len(q["explanation"]) >= 70
            assert not q["banca"]


def test_birigui_resultado_simulado_mostra_quatro_blocos_e_meta_36():
    enroll(ALUNO)
    r = c.post("/api/simulados/start", json={"official_format": True}, headers=ALUNO)
    assert r.status_code == 200
    aid = r.get_json()["id"]
    r = c.get(f"/api/attempts/{aid}", headers=ALUNO)
    assert r.status_code == 200
    qs = r.get_json()["questions"]
    assert len(qs) == 40
    response = {str(q["id"]): "A" for q in qs[:17]}
    finished = c.post(f"/api/attempts/{aid}/finish",
                      headers=ALUNO, json={"responses": response})
    assert finished.status_code == 200, finished.get_json()
    result = finished.get_json()["result"]
    assert result["total"] == 40
    assert len(result["blocks"]) == 4
    assert all(group["total"] == 10 for group in result["blocks"])
    assert result["blocks"][0]["name"] == "Língua Portuguesa"
    assert result["blocks"][1]["name"] == "Raciocínio Lógico e Matemático"
    assert result["blocks"][2]["name"] == "Conhecimentos Gerais"
    assert result["blocks"][3]["name"] == "Conhecimentos Específicos - TI"
    assert sum(group["correct"] for group in result["blocks"]) == result["correct"]
    assert sum(group["blank"] for group in result["blocks"]) == result["blank"]
    assert result["goal_36"] is False
    assert result["official_approval_minimum"] is False



def test_birigui_28_questoes_adicionais_por_bloco_e_idempotencia():
    from conteudo.birigui_access_casos_ii_seed import KEY, seed_cases_ii_once
    from conteudo.birigui_access_casos_ii import QUESTIONS
    from conteudo.birigui_access_casos_seed import build_pack
    from db import tx, loads

    assert len(QUESTIONS) == 28
    from collections import Counter
    groups = Counter(x[0] for x in QUESTIONS)
    assert groups["Língua Portuguesa"] == 7
    assert groups["Raciocínio Lógico"] == 7
    assert groups["Conhecimentos Gerais"] == 7
    assert sum(v for k, v in groups.items()
               if k not in ("Língua Portuguesa", "Raciocínio Lógico", "Conhecimentos Gerais")) == 7
    questions = [q for subj in build_pack(QUESTIONS)["subjects"]
                 for topic in subj["topics"] for q in topic["questions"]]
    assert len(questions) == 28
    assert len({q["statement"] for q in questions}) == 28
    assert all(len(q["options"]) == 4 and len(q["rationales"]) == 4 for q in questions)
    assert all(q["source"].endswith("(NÃO oficial)") for q in questions)
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM schema_migrations WHERE version=?", (KEY,), 0) == 1
        before = db.val("SELECT COUNT(*) FROM questions", (), 0)
        qrows = db.q(
            "SELECT statement, options, rationales, explanation, banca, status, source FROM questions WHERE statement IN ("
            + ",".join("?" for _ in QUESTIONS) + ")",
            [row[2] for row in QUESTIONS]
        )
        assert len(qrows) == 28
        for q in qrows:
            assert len(loads(q["options"], [])) == 4
            assert len(loads(q["rationales"], [])) == 4
            assert all(len(x) >= 20 for x in loads(q["rationales"], []))
            assert len(q["explanation"]) > 65 and q["status"] == "publicada"
            assert q["banca"] == "" and "NÃO oficial" in q["source"]
    assert seed_cases_ii_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM questions", (), 0) == before


def test_birigui_auditoria_apresenta_lacunas_sem_promessas():
    enroll(ALUNO)
    response = c.get("/api/birigui/overview", headers=ALUNO)
    assert response.status_code == 200
    result = response.get_json()
    audit = result["audit"]
    assert audit and audit["total"] == 52
    assert len(audit["sections"]) == 4
    assert "Não atesta cobertura" in audit["notice"]
    codes = [(section["name"], item["code"]) for section in audit["sections"]
             for item in section["items"]]
    assert len(codes) == len(set(codes))
    assert all(item["match_method"].startswith("heurístico")
               for section in audit["sections"] for item in section["items"])
    p2 = next(item for s in audit["sections"] for item in s["items"]
              if item["code"] == "P2")
    assert p2["lessons"] >= 1 and p2["questions"] >= 1
    assert all("id" in t and "name" in t for t in p2["examples"])


def test_prova_anterior_pdf_publico_com_gabarito_e_alternativas_clicaveis(monkeypatch):
    import api_admin
    prova = "\n".join(
        f"{n}. Uma prova sobre a atuação do setor municipal perguntou qual opção é correta?\n"
        "(A) item 1\n(B) item 2\n(C) item 3\n(D) item 4"
        for n in range(1, 4)
    )
    seen = []
    def fake_download(url):
        seen.append(url)
        return (b"PROVA" if "caderno" in url else b"GABARITO")
    def fake_pdf(data, max_pages=200):
        return prova if data == b"PROVA" else "1-A 2-C 3-D"
    monkeypatch.setattr(api_admin, "download_public_pdf", fake_download)
    monkeypatch.setattr(api_admin, "pdf_text", fake_pdf)
    params = {
        "prova_url": "https://example.gov.br/caderno.pdf",
        "gabarito_url": "https://example.gov.br/gabarito.pdf",
        "use_ai": "0",
    }
    assert c.post("/api/admin/prior-exams/extract", data=params,
                  headers=ALUNO).status_code == 403
    result = c.post("/api/admin/prior-exams/extract",
                    data=params, headers=ADMIN)
    assert result.status_code == 200, result.get_json()
    payload = result.get_json()
    assert len(payload["questions"]) == 3
    assert [q["answer"] for q in payload["questions"]] == ["A", "C", "D"]
    assert all(len(q["options"]) == 4 for q in payload["questions"])
    assert payload["sources"]["prova"] == params["prova_url"]
    assert payload["sources"]["gabarito"] == params["gabarito_url"]
    assert seen == [params["prova_url"], params["gabarito_url"]]


def test_birigui_quinze_aulas_ti_com_flashcards_e_vinculo_ao_cargo():
    from conteudo.birigui_lacunas_ti_seed import KEY, build_pack, seed_lacunas_once
    from conteudo.birigui_lacunas_ti import LESSONS
    from conteudo.birigui_lacunas_ti_v2_seed import KEY as KEY2, build_pack as build_pack2, seed_lacunas_v2_once
    from conteudo.birigui_lacunas_ti_v2 import LESSONS as LESSONS2
    from db import tx, loads

    assert len(LESSONS) == 8 and len(LESSONS2) == 7
    topics = [t for pack in (build_pack(), build_pack2()) for s in pack["subjects"] for t in s["topics"]]
    assert len(topics) == len({t["name"] for t in topics}) == 15
    assert all(len(t["flashcards"]) == 4 and len(t["questions"]) == 1
               for t in topics)
    for topic in topics:
        assert topic["lesson"]["origin"] == "ia"
        assert len(topic["lesson"]["body"]) > 700
        q = topic["questions"][0]
        assert len(q["options"]) == 4
        assert len(q["rationales"]) == 4
        assert len(q["explanation"]) >= 40 and all(len(r) >= 20 for r in q["rationales"])
        assert "não oficial" in q["source"]
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM schema_migrations WHERE version=?", (KEY,), 0) == 1
        assert db.val("SELECT COUNT(*) FROM schema_migrations WHERE version=?", (KEY2,), 0) == 1
        topics_in_db = db.q("""
            SELECT t.id, t.name, l.body FROM topics t
            JOIN lessons l ON l.topic_id=t.id
            WHERE t.name LIKE ?
        """, ("%ACCESS 2027: TI · %",))
        assert len(topics_in_db) == 15
        assert {t['name'] for t in topics_in_db} == {t['name'] for t in topics}
        old_answers = db.val("SELECT COUNT(*) FROM answers", (), 0)
        for row in topics_in_db:
            assert db.one("""
                SELECT rt.role_id FROM role_topics rt JOIN roles r ON rt.role_id=r.id
                JOIN exams e ON r.exam_id=e.id WHERE rt.topic_id=?
                AND e.org='Prefeitura de Birigui/SP'
                AND r.name='Analista de Tecnologia da Informação'
            """, (row["id"],))
            stored = db.q("SELECT front,back FROM flashcards WHERE topic_id=?", (row["id"],))
            original = next(t for t in topics if t["name"] == row["name"])
            assert all(any(r["front"] == card["front"] and r["back"] == card["back"]
                           for r in stored) for card in original["flashcards"])
            assert len(stored) >= 4
            questions = db.q(
                "SELECT options,rationales,statement FROM questions WHERE topic_id=?",
                (row["id"],))
            initial = [q for q in questions if q["statement"] == original["questions"][0]["statement"]]
            assert len(initial) == 1
            assert len(loads(initial[0]["rationales"], [])) == 4
    assert seed_lacunas_once()["installed"] is False
    assert seed_lacunas_v2_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM answers", (), 0) == old_answers



def test_associacoes_catalogo_quatro_blocos_e_gabarito_escondido():
    from conteudo.associacoes_access import ACTIVITIES
    from collections import Counter
    assert len(ACTIVITIES) == 24
    assert len({x["id"] for x in ACTIVITIES}) == 24
    blocks = Counter(x["area"] for x in ACTIVITIES)
    modes = Counter(x["mode"] for x in ACTIVITIES)
    assert len(blocks) == 4 and set(blocks.values()) == {6}
    assert set(modes) == {"ligar", "ordem", "situacao", "analogia"}
    assert c.get("/api/associacoes").status_code == 401
    response = c.get("/api/associacoes", headers=ALUNO)
    assert response.status_code == 200
    catalog = response.get_json()
    assert len(catalog["activities"]) == catalog["total"] > 24
    for item in catalog["activities"]:
        assert "answer" not in item
        assert "why" not in item
        assert "pairs" not in item
        if item["mode"] == "ligar":
            assert len(item["left"]) == len(item["right"]) == 4
        elif item["mode"] == "ordem":
            assert len(item["steps"]) == 4
        else:
            assert len(item["options"]) == 4


def test_associacoes_resultado_parcial_repeticao_e_isolamento_por_usuario():
    from conteudo.associacoes_access import ACTIVITIES
    from api_associacoes import PERM
    from db import tx
    matching = next(x for x in ACTIVITIES if x["mode"] == "ligar")
    wrong = c.post("/api/associacoes/answer",
                   json={"id": matching["id"], "answers": [0, 1, 2, 3]},
                   headers=ALUNO)
    assert wrong.status_code == 200
    assert wrong.get_json()["correct"] is False
    correct = [PERM.index(i) for i in range(4)]
    ok = c.post("/api/associacoes/answer",
                json={"id": matching["id"], "answers": correct}, headers=ALUNO)
    assert ok.status_code == 200
    res = ok.get_json()
    assert res["correct"] is True and res["score"] == 1
    assert res["solution"] == correct
    assert res["progress"]["best_score"] == 1
    assert res["progress"]["tries"] == 2
    assert "explanation" in res
    assert c.post("/api/associacoes/answer",
                  json={"id": matching["id"], "answers": [0, 0, 1, 2]},
                  headers=ALUNO).status_code == 400
    assert c.post("/api/associacoes/answer",
                  json={"id": matching["id"], "answers": [True, 1, 2, 3]},
                  headers=ALUNO).status_code == 400
    other = auth("outra-associacao@teste.local", "Outra pessoa")
    catalog = c.get("/api/associacoes", headers=other).get_json()
    assert catalog["mastered"] == 0
    assert matching["id"] not in catalog["progress"]
    with tx() as db:
        rows = db.q("SELECT * FROM association_results WHERE activity_id=?",
                    (matching["id"],))
        assert len(rows) == 1


def test_associacoes_ordenacao_casos_analogias_e_dados_invalidos():
    from conteudo.associacoes_access import ACTIVITIES
    from api_associacoes import PERM
    for kind in ("ordem", "situacao", "analogia"):
        item = next(x for x in ACTIVITIES if x["mode"] == kind)
        payload = {"id": item["id"], "answers": [PERM.index(i) for i in range(4)]}
        if kind != "ordem":
            payload = {"id": item["id"], "choice": item["answer"]}
        result = c.post("/api/associacoes/answer", json=payload, headers=ALUNO)
        assert result.status_code == 200
        assert result.get_json()["correct"] is True
        assert result.get_json()["progress"]["best_score"] == 1
    assert c.post("/api/associacoes/answer",
                  json={"id": "nao-existe", "choice": 1},
                  headers=ALUNO).status_code == 404
    assert c.post("/api/associacoes/answer",
                  json={"id": "m-conjuntos", "choice": 99},
                  headers=ALUNO).status_code == 400



def test_provas_access_catalogo_e_gabaritos_por_tipo_conferidos():
    from conteudo.provas_access_oficiais import PAPERS
    assert [(p["slug"], len(p["answer_key"]), p["options"]) for p in PAPERS] == [
        ("unipampa-2026-ti-tipo1", 50, 4),
        ("ufac-2025-analista-ti-tipo1", 60, 5),
        ("ufj-2023-analista-ti-sistemas", 55, 5),
        ("crm-pa-2026-analista-ti-tipo1", 50, 4),
        ("apiai-2024-assistente-ti", 50, 4),
        ("ufj-2023-analista-ti-redes", 55, 5),
        ("petrobras-2023-2-conhecimentos-basicos", 40, 2),
        ("petrobras-2023-1-conhecimentos-basicos", 40, 2),
        ("petrobras-2021-conhecimentos-basicos", 50, 2),
        ("petrobras-2021-ti-infraestrutura", 70, 2),
    ]
    assert [p["answer_key"].count("X") for p in PAPERS] == [2, 5, 2, 5, 0, 1, 2, 1, 3, 2]
    assert PAPERS[4]["answer_key"] == "CBACABCAADCCCDDDACBDABADBACCABCBBCBCACDCBCCACAACCD"
    assert PAPERS[0]["answer_key"][0] == "D"
    assert PAPERS[0]["answer_key"][2] == "X"
    assert PAPERS[0]["answer_key"][18] == "X"
    assert PAPERS[1]["answer_key"][31] == "X"  # retificação posterior UFAC tipo 1
    assert PAPERS[2]["answer_key"][31] == "X"
    assert PAPERS[2]["answer_key"][39] == "E"
    assert PAPERS[2]["answer_key"][42] == "D"
    assert all(x["exam"].startswith(("https://anexos", "https://www.apiai.sp.leg.br/arquivo/", "https://cdn.cebraspe.org.br/")) and
               x["key_url"].startswith(("https://anexos", "https://www.apiai.sp.leg.br/arquivo/", "https://cdn.cebraspe.org.br/")) for x in PAPERS)
    assert c.get("/api/provas-access").status_code == 401
    data = c.get("/api/provas-access", headers=ALUNO).get_json()
    assert len(data["papers"]) == 10
    assert all("answer_key" not in p and "key_url" not in p for p in data["papers"])
    assert all(p["total"] in (40, 50, 55, 60, 70) for p in data["papers"])


def test_prova_access_persistencia_revisao_tempo_e_isolamento():
    r = c.post("/api/provas-access/unipampa-2026-ti-tipo1/start",
               json={}, headers=ALUNO)
    assert r.status_code == 200
    aid = r.get_json()["id"]
    blank = c.get(f"/api/provas-access/attempts/{aid}", headers=ALUNO).get_json()
    assert blank["paper"]["total"] == 50
    assert "answer_key" not in blank and "key_url" not in blank
    assert not blank["finished_at"]
    assert blank["responses"] == {}
    forbidden = c.get(f"/api/provas-access/attempts/{aid}", headers=ADMIN)
    assert forbidden.status_code == 404

    for patch in (
        {"responses": {"51": "A"}},
        {"responses": {"1": "E"}},  # UNIPAMPA tem A-D
        {"responses": {"1": None}},
        {"responses": {"1": ["A"]}},
        {"responses": {"0": "A"}},
        {"flagged": [0]},
        {"flagged": [True]},
    ):
        assert c.patch(f"/api/provas-access/attempts/{aid}",
                       json=patch, headers=ALUNO).status_code == 400
    saved = c.patch(f"/api/provas-access/attempts/{aid}",
                    json={"responses": {"1": "D", "2": "A", "4": "C"},
                          "flagged": [2, 7]}, headers=ALUNO)
    assert saved.status_code == 200
    assert saved.get_json()["responses"]["1"] == "D"
    assert saved.get_json()["flagged"] == [2, 7]
    again = c.get(f"/api/provas-access/attempts/{aid}", headers=ALUNO).get_json()
    assert again["responses"] == {"1": "D", "2": "A", "4": "C"}

    finish = c.post(f"/api/provas-access/attempts/{aid}/finish",
                    json={}, headers=ALUNO)
    assert finish.status_code == 200
    outcome = finish.get_json()
    assert outcome["finished_at"] and len(outcome["answer_key"]) == 50
    assert outcome["result"]["annulled"] == 2
    assert outcome["result"]["correct_valid"] == 2
    assert outcome["result"]["wrong_valid"] == 1
    assert outcome["result"]["blank_valid"] == 45
    assert outcome["result"]["points"] == 4  # duas anuladas pontuam, mesmo em branco
    assert len(outcome["result"]["blocks"]) == 4
    assert len(outcome["result"]["detail"]) == 50
    assert c.patch(f"/api/provas-access/attempts/{aid}",
                   json={"responses": {}}, headers=ALUNO).status_code == 409
    twice = c.post(f"/api/provas-access/attempts/{aid}/finish",
                   json={}, headers=ALUNO)
    assert twice.status_code == 200
    assert twice.get_json()["result"]["points"] == 4
    assert c.post(f"/api/provas-access/attempts/{aid}/finish",
                  json={}, headers=ADMIN).status_code == 404


def test_provas_access_gabarito_anulado_e_historico_por_aluno():
    from api_provas_access import _grade
    from conteudo.provas_access_oficiais import PAPERS
    for paper in PAPERS:
        full = {str(i): "A" for i in range(1, len(paper["answer_key"])+1)}
        result = _grade(paper, full)
        assert result["annulled"] == paper["answer_key"].count("X")
        expected = (paper["answer_key"].count("A") + result["annulled"])
        if paper.get("scoring") == "cebraspe":
            # O teste marca A, alternativa inexistente no cartão C/E; equivale a erro
            # em todos os itens válidos, além do ponto dos anulados.
            expected = result["annulled"] - (len(paper["answer_key"]) - result["annulled"])
        assert result["points"] == expected
        assert result["total"] == len(paper["answer_key"])
    other = auth("outra-prova-access@teste.local", "Aluno prova")
    catalog = c.get("/api/provas-access", headers=other).get_json()
    assert not catalog["attempts"]
    r = c.post("/api/provas-access/ufj-2023-analista-ti-sistemas/start",
               json={}, headers=other)
    assert r.status_code == 200
    aid = r.get_json()["id"]
    assert c.get(f"/api/provas-access/attempts/{aid}", headers=ALUNO).status_code == 404
    data = c.get("/api/provas-access", headers=other).get_json()
    assert len(data["attempts"]) == 1
    assert data["attempts"][0]["slug"] == "ufj-2023-analista-ti-sistemas"



def test_access_comentarios_ufac_completos_por_alternativa_e_anuladas():
    from conteudo.comentarios_access import EXPLANATIONS, coverage, get_explanation
    from conteudo.provas_access_oficiais import PAPERS
    uf = next(p for p in PAPERS if p["slug"] == "ufac-2025-analista-ti-tipo1")
    assert len(EXPLANATIONS) == 60
    assert set(EXPLANATIONS) == set(range(1, 61))
    assert coverage(uf["slug"])["commented"] == 60
    assert coverage(uf["slug"])["total"] == 60
    assert coverage("unipampa-2026-ti-tipo1")["commented"] == 50
    assert coverage("ufj-2023-analista-ti-sistemas")["commented"] == 55
    for number in sorted(EXPLANATIONS):
        key = uf["answer_key"][number-1]
        info = get_explanation(uf["slug"], number, key)
        assert info is not None
        assert info["topic"] and len(info["theory"]) >= 120
        assert len(info["alternatives"]) == 5
        assert [o["letter"] for o in info["alternatives"]] == list("ABCDE")
        assert len({o["reason"] for o in info["alternatives"]}) == 5
        assert all(len(o["reason"]) >= 55 for o in info["alternatives"])
        if key == "X":
            assert info["annulled"] and info["answer"] == "ANULADA"
            assert not any(o["officially_correct"] for o in info["alternatives"])
            assert info["caution"]
        else:
            assert not info["annulled"] and info["answer"] == key
            assert [o["letter"] for o in info["alternatives"]
                    if o["officially_correct"]] == [key]
    assert uf["answer_key"][31] == "X" and uf["answer_key"][44] == "X"
    assert "DNS reverso" in EXPLANATIONS[51]["notes"]
    assert get_explanation("ufj-2023-analista-ti-sistemas", 1, "B")["answer"] == "B"


def test_access_comentarios_escondidos_ate_entrega_e_respeitam_dono():
    slug = "ufac-2025-analista-ti-tipo1"
    aid = c.post(f"/api/provas-access/{slug}/start",
                 json={}, headers=ALUNO).get_json()["id"]
    route = f"/api/provas-access/attempts/{aid}/explanations"
    assert c.get(f"{route}/31").status_code == 401
    assert c.get(f"{route}/31", headers=ALUNO).status_code == 403
    assert c.get(f"{route}/31", headers=ADMIN).status_code == 404
    assert c.post(f"/api/provas-access/attempts/{aid}/finish",
                  json={}, headers=ALUNO).status_code == 200
    first = c.get(f"{route}/31", headers=ALUNO)
    assert first.status_code == 200
    text = first.get_json()
    assert text["available"] is True
    assert text["answer"] == "E"
    assert len(text["alternatives"]) == 5
    assert isinstance(text["suggested_lessons"], list)
    assert all(set(["id", "name", "subject"]).issubset(row) for row in text["suggested_lessons"])
    annulled = c.get(f"{route}/32", headers=ALUNO)
    assert annulled.status_code == 200
    assert annulled.get_json()["annulled"] is True
    assert all(not x["officially_correct"] for x in annulled.get_json()["alternatives"])
    last_general = c.get(f"{route}/30", headers=ALUNO)
    assert last_general.status_code == 200 and last_general.get_json()["available"] is True
    assert last_general.get_json()["annulled"] is True
    assert c.get(f"{route}/61", headers=ALUNO).status_code == 404


def test_access_comentarios_unipampa_quatro_alternativas():
    from conteudo.comentarios_access import coverage, get_explanation
    from conteudo.provas_access_oficiais import PAPERS
    p = next(p for p in PAPERS if p["slug"] == "unipampa-2026-ti-tipo1")
    slug = p["slug"]
    assert coverage(slug)["commented"] == 50
    assert coverage(slug)["total"] == 50
    assert coverage(slug)["status"] == "completo"
    assert get_explanation(slug, 24, p["answer_key"][23])["answer"] == "D"
    for n in range(1, 51):
        key = p["answer_key"][n-1]
        item = get_explanation(slug, n, key)
        assert len(item["alternatives"]) == 4
        assert [v["letter"] for v in item["alternatives"] if v["officially_correct"]] == ([] if key == "X" else [key])
        if key == "X":
            assert item["annulled"] and item["caution"]
    for n in range(31, 51):
        key = p["answer_key"][n-1]
        item = get_explanation(slug, n, key)
        assert item["answer"] == key
        assert [v["letter"] for v in item["alternatives"]] == list("ABCD")
        assert [v["letter"] for v in item["alternatives"] if v["officially_correct"]] == [key]
        assert item["source"] == p["exam"] and item["official_key"] == p["key_url"]
    aid = c.post(f"/api/provas-access/{slug}/start", json={}, headers=ALUNO).get_json()["id"]
    route = f"/api/provas-access/attempts/{aid}/explanations"
    assert c.get(f"{route}/31", headers=ALUNO).status_code == 403
    assert c.post(f"/api/provas-access/attempts/{aid}/finish", json={}, headers=ALUNO).status_code == 200
    item = c.get(f"{route}/31", headers=ALUNO).get_json()
    assert item["available"] is True and len(item["alternatives"]) == 4



def test_access_comentarios_ufj_especificos():
    from conteudo.comentarios_access import coverage, get_explanation
    from conteudo.provas_access_oficiais import PAPERS
    slug = "ufj-2023-analista-ti-sistemas"
    paper = next(p for p in PAPERS if p["slug"] == slug)
    assert coverage(slug)["commented"] == 55
    assert coverage(slug)["total"] == 55
    assert coverage(slug)["status"] == "completo"
    assert paper["answer_key"][30:] == "EXBDAECABEDBDCACABDBCEACE"
    for n in range(1, 56):
        key = paper["answer_key"][n-1]
        item = get_explanation(slug, n, key)
        assert item["annulled"] == (key == "X")
        assert [v["letter"] for v in item["alternatives"]] == list("ABCDE")
        assert [v["letter"] for v in item["alternatives"] if v["officially_correct"]] == ([] if key == "X" else [key])
        assert item["source"] == paper["exam"]
        assert item["official_key"] == paper["key_url"]
    for n in (17, 28, 32, 40, 41, 43, 45):
        assert get_explanation(slug, n, paper["answer_key"][n-1])["caution"]
    aid = c.post(f"/api/provas-access/{slug}/start", json={}, headers=ALUNO).get_json()["id"]
    route = f"/api/provas-access/attempts/{aid}/explanations"
    assert c.get(f"{route}/31", headers=ALUNO).status_code == 403
    assert c.post(f"/api/provas-access/attempts/{aid}/finish", json={}, headers=ALUNO).status_code == 200
    item = c.get(f"{route}/31", headers=ALUNO).get_json()
    assert item["available"] is True and len(item["alternatives"]) == 5



def test_access_sugestoes_de_aulas_por_caderno():
    from api_provas_access import _lesson_hint_terms
    assert "DevOps" in _lesson_hint_terms("ufac-2025-analista-ti-tipo1", 31)
    assert "Criptografia" in _lesson_hint_terms("unipampa-2026-ti-tipo1", 31)
    assert "Armazenamento" in _lesson_hint_terms("ufj-2023-analista-ti-sistemas", 31)
    assert "Excel" in _lesson_hint_terms("ufj-2023-analista-ti-sistemas", 24)
    assert "Ética" in _lesson_hint_terms("unipampa-2026-ti-tipo1", 24)
    assert not _lesson_hint_terms("caderno-inexistente", 31)


def test_flashcards_extra_e_biblioteca_birigui():
    from db import tx
    from conteudo.flashcards_birigui_extra import CARDS
    from conteudo.flashcards_extra_seed import seed_flashcards_extra_once, resolve_topic
    assert len(CARDS) == 35 and sum(map(len,CARDS.values())) == 140
    with tx() as db:
        role = db.one("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE e.org=? AND r.name=?", ("Prefeitura de Birigui/SP","Analista de Tecnologia da Informação"))
        topics = db.q("SELECT t.id,t.name FROM role_topics rt JOIN topics t ON t.id=rt.topic_id WHERE rt.role_id=?", (role["id"],))
        for title, cards in CARDS.items():
            tid = resolve_topic(topics, title)
            stored = db.q("SELECT front,back FROM flashcards WHERE topic_id=? AND status='publicada'", (tid,))
            assert all(any(r["front"] == f and r["back"] == b for r in stored) for f,b in cards)
    assert seed_flashcards_extra_once()["installed"] is False
    headers = auth("flashcards-teste@teste.com", "Teste Cartões")
    assert c.post("/api/enrollments", json={"role_id": role["id"], "minutes_per_day": 60}, headers=headers).status_code == 200
    library = c.get("/api/flashcards/library",headers=headers).get_json()
    assert library["total"] >= 140 and library["new"] == library["total"]
    sid = library["subjects"][0]["id"]
    session = c.get(f"/api/flashcards/session?subject_id={sid}&mode=new&limit=10",headers=headers).get_json()["cards"]
    assert 0 < len(session) <= 10 and len({x["id"] for x in session}) == len(session)
    assert all(x["subject"] == library["subjects"][0]["name"] for x in session)
    assert c.post(f"/api/flashcards/{session[0]['id']}/grade",json={"grade":2},headers=headers).status_code == 200
    assert c.get("/api/flashcards/library",headers=headers).get_json()["new"] == library["new"]-1
    assert c.get("/api/flashcards/session?limit=9999",headers=headers).status_code == 400
    assert c.get("/api/flashcards/library").status_code == 401


def test_flashcards_v2_cobertura_e_idempotencia():
    from db import tx
    from conteudo.flashcards_v2_seed import build_cards, seed_flashcards_v2_once
    cards = build_cards()
    with tx() as db:
        role = db.one("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE e.org=? AND r.name=?", ("Prefeitura de Birigui/SP", "Analista de Tecnologia da Informação"))
        topics = db.q("SELECT t.id,t.name FROM role_topics rt JOIN topics t ON t.id=rt.topic_id WHERE rt.role_id=?", (role["id"],))
        total = db.val("SELECT COUNT(*) FROM flashcards", (), 0)
        for title, pairs in cards.items():
            matches = [t["id"] for t in topics if t["name"] == title]
            assert len(matches) == 1, title
            stored = db.q("SELECT front,back FROM flashcards WHERE topic_id=? AND status='publicada'", (matches[0],))
            for front, back in pairs:
                assert sum(r["front"].strip().casefold() == front.strip().casefold() for r in stored) == 1, front
                assert any(r["front"] == front and r["back"] == back for r in stored), front
    assert seed_flashcards_v2_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM flashcards", (), 0) == total


def test_flashcards_v3_cobertura_e_idempotencia():
    from db import tx
    from conteudo.flashcards_v3_seed import build_cards, seed_flashcards_v3_once
    cards = build_cards()
    with tx() as db:
        role = db.one("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE e.org=? AND r.name=?", ("Prefeitura de Birigui/SP", "Analista de Tecnologia da Informação"))
        topics = db.q("SELECT t.id,t.name FROM role_topics rt JOIN topics t ON t.id=rt.topic_id WHERE rt.role_id=?", (role["id"],))
        total = db.val("SELECT COUNT(*) FROM flashcards", (), 0)
        for title, pairs in cards.items():
            matches = [t["id"] for t in topics if t["name"] == title]
            assert len(matches) == 1, title
            stored = db.q("SELECT front,back FROM flashcards WHERE topic_id=? AND status='publicada'", (matches[0],))
            for front, back in pairs:
                assert sum(r["front"].strip().casefold() == front.strip().casefold() for r in stored) == 1, front
                assert any(r["front"] == front and r["back"] == back for r in stored), front
    assert seed_flashcards_v3_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM flashcards", (), 0) == total


def test_review_count_leve_e_isolada():
    from db import tx, today
    h = auth("performance@teste.com", "Performance")
    other = auth("performance-outro@teste.com", "Outro")
    uid = c.get("/api/me", headers=h).get_json()["user"]["id"]
    assert c.get("/api/review/count").status_code == 401
    assert c.get("/api/review/count", headers=h).get_json() == {"questions": 0, "cards": 0, "total": 0}
    enroll(h)
    enroll(other)
    with tx() as db:
        rid=db.val("SELECT role_id FROM enrollments WHERE user_id=? AND active=1",(uid,))
        fid = db.val("SELECT f.id FROM flashcards f JOIN role_topics rt ON rt.topic_id=f.topic_id WHERE rt.role_id=? AND f.status='publicada' LIMIT 1",(rid,))
        qid = db.val("SELECT q.id FROM questions q JOIN role_topics rt ON rt.topic_id=q.topic_id WHERE rt.role_id=? AND q.status='publicada' LIMIT 1",(rid,))
        db.x("INSERT INTO reviews(user_id,item_type,item_id,due) VALUES (?,?,?,?)", (uid, "f", fid, today()))
        db.x("INSERT INTO reviews(user_id,item_type,item_id,due) VALUES (?,?,?,?)", (uid, "q", qid, today()))
    assert c.get("/api/review/count", headers=h).get_json() == {"questions": 1, "cards": 1, "total": 2}
    assert c.get("/api/review/count", headers=other).get_json()["total"] == 0


def test_conexoes_didaticas_e_meta_restante():
    from db import tx, today
    from conteudo.conexoes_estudo import GROUPS, connections_for
    from conteudo.associacoes_access import ACTIVITIES
    # IP isolado para este cadastro de teste: mantém o limite de produção intacto.
    result = c.post("/api/auth/register", json={"name": "Conexões", "email": "conexoes@teste.com", "password": "senha-forte-1"}, environ_overrides={"REMOTE_ADDR": "127.0.0.29"})
    assert result.status_code == 200, result.get_json()
    h = {"Authorization": "Bearer " + result.get_json()["token"]}
    uid = c.get("/api/me", headers=h).get_json()["user"]["id"]
    with tx() as db:
        role = db.one("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE e.org=? AND r.name=?", ("Prefeitura de Birigui/SP", "Analista de Tecnologia da Informação"))
        topics = db.q("SELECT t.id,t.name FROM role_topics rt JOIN topics t ON t.id=rt.topic_id WHERE rt.role_id=?", (role["id"],))
    assert c.post("/api/enrollments", json={"role_id": role["id"], "minutes_per_day": 60}, headers=h).status_code == 200
    reg = next(t for t in topics if t["name"] == "ACCESS 2027: Português · Regência verbal e nominal")
    payload = c.get(f"/api/topics/{reg['id']}", headers=h).get_json()
    assert any("Crase:" in t["name"] for t in payload["related"])
    assert any(a["id"] == "p-crase" for a in payload["associations"])
    ids = {t["id"] for t in topics}
    from conteudo.associacoes_v2 import ACTIVITIES_V2
    from conteudo.associacoes_v3 import ACTIVITIES_V3
    from conteudo.associacoes_v4 import ACTIVITIES_V4
    activity_ids = {a["id"] for a in ACTIVITIES+ACTIVITIES_V2+ACTIVITIES_V3+ACTIVITIES_V4}
    for t in topics:
        links = connections_for(t, topics)
        assert all(x["id"] in ids and x["id"] != t["id"] for x in links["related"])
        assert all(x["id"] in activity_ids for x in links["associations"])
    with tx() as db:
        db.x("INSERT INTO study_log(user_id,day,minutes,items) VALUES (?,?,?,?)", (uid,today(),53,1))
    p = c.get("/api/today",headers=h).get_json()
    assert p["remaining_minutes"] == 7
    assert sum(t["minutes"] for t in p["tasks"]) <= 7
    with tx() as db:
        db.x("UPDATE study_log SET minutes=60 WHERE user_id=? AND day=?", (uid,today()))
    p = c.get("/api/today",headers=h).get_json()
    assert p["remaining_minutes"] == 0 and p["tasks"] == []


def test_pmsp_catalogo_reuso_simulado_e_isolamento():
    from db import tx
    from conteudo.pmsp_2027_seed import ORG, ROLE, QUOTAS, REUSE, seed_pmsp_once
    result = c.post("/api/auth/register", json={"name":"PM Teste","email":"pmsp@teste.com","password":"senha-forte-1"}, environ_overrides={"REMOTE_ADDR":"127.0.0.30"})
    assert result.status_code == 200, result.get_json()
    h = {"Authorization":"Bearer "+result.get_json()["token"]}
    roles = c.get("/api/catalog",headers=h).get_json()["roles"]
    role = next(r for r in roles if r["org"]==ORG and r["name"]==ROLE)
    assert role["n_topics"]==72 and role["n_lessons"]==72
    assert c.post("/api/enrollments",json={"role_id":role["id"],"minutes_per_day":60},headers=h).status_code==200
    assert c.get("/api/me",headers=h).get_json()["active"]["role"]==ROLE
    with tx() as db:
        shared = db.one("SELECT id FROM topics WHERE name=?", (REUSE["Língua Portuguesa"][0],))
        assert db.val("SELECT COUNT(*) FROM role_topics WHERE topic_id=?",(shared["id"],))>=2
        ti = db.one("SELECT t.id FROM topics t JOIN subjects s ON s.id=t.subject_id WHERE s.name='Redes de Computadores' LIMIT 1")
    assert c.get(f"/api/practice?topic_id={ti['id']}",headers=h).get_json()["questions"]==[]
    result = c.post("/api/simulados/start",json={"official_format":True},headers=h)
    assert result.status_code==200, result.get_json()
    aid = result.get_json()["id"]
    at = c.get(f"/api/attempts/{aid}",headers=h).get_json()
    assert len(at["questions"])==60
    from collections import Counter
    assert Counter(q["subject"] for q in at["questions"])==QUOTAS
    assert all(len(q["options"])==5 and "answer" not in q for q in at["questions"])
    assert c.get(f"/api/attempts/{aid}",headers=ALUNO).status_code==404
    catalog = c.get("/api/associacoes",headers=h).get_json()
    assert catalog["total"] > 12
    assert not any(a["area"]=="Conhecimentos Específicos - TI" for a in catalog["activities"])
    assert any(a["area"]=="Administração pública" for a in catalog["activities"])
    assert c.post("/api/associacoes/answer",json={"id":"v2-t-raid","answers":[0,1,2,3]},headers=h).status_code==404
    assert seed_pmsp_once()["installed"] is False
    assert len(c.get("/api/discursivas",headers=h).get_json()["items"])==3
    stats = c.get("/api/stats",headers=h).get_json()
    assert len(stats["radar"]) == 5
    assert sum(r["topics"] for r in stats["radar"]) == 72
    assert all(r["read"]==0 and r["mastered"]==0 for r in stats["radar"])
    assert sum(r["answered"] for r in stats["radar"]) == 0
    assert all(r["next_topic"] and r["next_action"]=="Estudar aula" for r in stats["radar"])


def test_edital_aluno_previa_pedido_e_revisao():
    r = c.post("/api/edital/preview",data={"text":"CONTEÚDO PROGRAMÁTICO\nLÍNGUA PORTUGUESA\n1. Texto verbal, não verbal e multimodal.\nMATEMÁTICA\n1. Equações do primeiro grau.\nCONHECIMENTOS GERAIS\n1. História geral.\n5. ATUALIDADES\nFatos nacionais e internacionais.\nNOÇÕES BÁSICAS DE INFORMÁTICA\n1. Windows 10.\nNOÇÕES DE ADMINISTRAÇÃO PÚBLICA\n1. Constituição Federal.\nANEXO C\nOutro texto.", "role_hint":"Cargo Teste"},headers=ALUNO)
    assert r.status_code==200, r.get_json()
    p=r.get_json()
    assert len(p["subjects"])==5
    assert p["subjects"][0]["existing_topics"]==1
    p["org"]="Órgão teste de pedido";p["role"]="Cargo de pedido"
    result=c.post("/api/edital/requests",json={"proposal":p,"source_note":"Edital teste"},headers=ALUNO)
    assert result.status_code==200, result.get_json()
    rid=result.get_json()["id"]
    assert c.get("/api/admin/edital/requests",headers=ALUNO).status_code==403
    assert c.get(f"/api/admin/edital/requests/{rid}",headers=ADMIN).get_json()["proposal"]["org"]==p["org"]
    assert any(i["id"]==rid for i in c.get("/api/edital/requests",headers=ALUNO).get_json()["items"])
    assert c.post(f"/api/admin/edital/requests/{rid}/reject",json={},headers=ADMIN).status_code==200
    assert any(i["id"]==rid and i["status"]=="recusado" for i in c.get("/api/edital/requests",headers=ALUNO).get_json()["items"])


def test_catalogo_publicado_compartilhado_entre_contas():
    admin = c.get("/api/catalog", headers=ADMIN)
    aluno = c.get("/api/catalog", headers=ALUNO)
    assert admin.status_code == aluno.status_code == 200
    assert admin.get_json()["roles"] == aluno.get_json()["roles"]
    names = {r["name"] for r in aluno.get_json()["roles"]}
    assert {"Aluno-Soldado PM", "Analista de Tecnologia da Informação"} <= names


def test_associacoes_v2_catalogo_e_correcao():
    from conteudo.associacoes_v2 import ACTIVITIES_V2
    assert len(ACTIVITIES_V2)==48
    assert len({a["id"] for a in ACTIVITIES_V2})==48
    enroll(ALUNO)
    catalog=c.get("/api/associacoes",headers=ALUNO).get_json()
    item=next(a for a in catalog["activities"] if a["id"]=="v2-p-crase")
    original=next(a for a in ACTIVITIES_V2 if a["id"]==item["id"])
    solution=[item["right"].index(pair[1]) for pair in original["pairs"]]
    assert c.post("/api/associacoes/answer",json={"id":item["id"],"answers":solution},headers=ALUNO).get_json()["correct"]


def test_learning_tools_and_isolation():
    from db import tx
    enroll(ALUNO)
    h=ALUNO
    uid=c.get("/api/me",headers=h).get_json()["user"]["id"]
    mission=c.get("/api/study/mission",headers=h).get_json()
    assert mission["cards"] and mission["questions"] and mission["lesson"]["body"]
    tid=mission["lesson"]["id"]
    assert all(q["topic_id"]==tid and "answer" not in q for q in mission["questions"])
    assert c.get(f"/api/study/offline/{tid}",headers=h).status_code==200
    assert "notes" not in c.get(f"/api/study/offline/{tid}",headers=h).get_json()
    assert c.get(f"/api/study/map/{tid}",headers=h).get_json()["root"]["id"]==tid
    assert c.get("/api/study/search?q=crase",headers=h).get_json()["total"]>0
    assert c.post("/api/study/bookmarks",json={"topic_id":tid,"excerpt":"trecho de teste"},headers=h).status_code==200
    assert c.post("/api/study/bookmarks",json={"topic_id":tid,"excerpt":"trecho de teste"},headers=h).status_code==200
    items=c.get("/api/study/bookmarks",headers=h).get_json()["items"]
    item=next(x for x in items if x["topic_id"]==tid and x["excerpt"]=="trecho de teste")
    c.delete(f"/api/study/bookmarks/{item['id']}",headers=ADMIN)
    assert any(x["id"]==item["id"] for x in c.get("/api/study/bookmarks",headers=h).get_json()["items"])
    c.delete(f"/api/study/bookmarks/{item['id']}",headers=h)
    assert not any(x["id"]==item["id"] for x in c.get("/api/study/bookmarks",headers=h).get_json()["items"])
    d=c.post("/api/study/diagnostic",json={},headers=h)
    assert d.status_code==200,d.get_json()
    at=c.get(f"/api/attempts/{d.get_json()['id']}",headers=h).get_json()
    from collections import Counter
    assert max(Counter(q["subject"] for q in at["questions"]).values())<=3
    assert all("answer" not in q for q in at["questions"])
    assert c.get(f"/api/attempts/{d.get_json()['id']}",headers=ADMIN).status_code==404
    p=c.get("/api/practice?mode=progressivo&stage=basica&limit=5",headers=h).get_json()
    assert p["questions"] and all(q["difficulty"] in ("basica","sem_amostra") for q in p["questions"])


def test_cristais_vidas_e_diaria():
    import game
    from db import tx
    from datetime import date,timedelta
    from unittest.mock import patch
    uid=c.get("/api/me",headers=ALUNO).get_json()["user"]["id"]
    day=date(2027,1,1)
    with patch.object(game,"local_day",return_value=day):
        with tx() as db:
            db.x("DELETE FROM study_rewards WHERE user_id=?",(uid,))
            db.x("DELETE FROM study_wallet WHERE user_id=?",(uid,))
            assert game.snapshot(db,uid)["lives"]==2
            assert game.reward(db,uid,"lesson",100)["crystals"]==10
            assert game.reward(db,uid,"lesson",100)["crystals"]==10
            assert not game.reward(db,uid,"question",101)["daily_done"]
            game.reward(db,uid,"question",102)
            w=game.reward(db,uid,"question",103)
            assert w["daily_done"] and w["streak"]==1 and w["crystals"]==26
            assert game.reward(db,uid,"question",103)["crystals"]==26
    with patch.object(game,"local_day",return_value=day+timedelta(days=1)):
        w=c.get("/api/study/game",headers=ALUNO).get_json()
        assert w["lives"]==2 and w["streak"]==1 and not w["daily_done"]
    with patch.object(game,"local_day",return_value=day+timedelta(days=2)):
        w=c.get("/api/study/game",headers=ALUNO).get_json()
        assert w["lives"]==1 and w["streak"]==1
        assert c.get("/api/study/game",headers=ALUNO).get_json()["lives"]==1
        assert c.post("/api/study/game/recover",headers=ALUNO,json={}).status_code==409
    with patch.object(game,"local_day",return_value=day+timedelta(days=3)):
        w=c.get("/api/study/game",headers=ALUNO).get_json()
        assert w["lives"]==0 and w["streak"]==0 and w["best_streak"]==1
        with tx() as db:
            for n in range(10):
                game.reward(db,uid,"lesson",200+n)
        w=c.post("/api/study/game/recover",headers=ALUNO,json={}).get_json()
        assert w["lives"]==1 and w["crystals"]==26 and not w["daily_done"]
        for n in range(5):
            with tx() as db:
                w=game.reward(db,uid,"question",300+n)
        assert w["daily_done"] and w["streak"]==1
    assert c.get("/api/study/game").status_code==401


def test_associacoes_v3_300_e_variantes():
    from api_associacoes import ALL_ACTIVITIES
    from conteudo.associacoes_v3 import ACTIVITIES_V3
    assert len(ALL_ACTIVITIES)==312
    assert len({a["id"] for a in ALL_ACTIVITIES})==312
    assert len({tuple(tuple(p) for p in a["pairs"]) for a in ACTIVITIES_V3})==228
    enroll(ALUNO)
    catalog=c.get("/api/associacoes",headers=ALUNO).get_json()
    item=next(a for a in catalog["activities"] if a["id"]=="v3-aumento-01")
    original=next(a for a in ACTIVITIES_V3 if a["id"]==item["id"])
    from conteudo.associacoes_v4 import ACTIVITIES_V4
    assert len(ACTIVITIES_V4)==12
    answer=[item["right"].index(p[1]) for p in original["pairs"]]
    assert c.post("/api/associacoes/answer",json={"id":item["id"],"answers":answer},headers=ALUNO).get_json()["correct"]
    assert all("solution" not in a and "pairs" not in a for a in catalog["activities"])


def test_estrategia_ate_prova_e_revisao_sem_inflar():
    from datetime import date,timedelta
    from unittest.mock import patch
    from db import tx
    import planner,srs
    tr={"subjects":[{"topics":[{"has_lesson":1,"read":False,"minutes":30},{"has_lesson":0,"read":False,"minutes":None}]}]}
    day=date(2027,1,1)
    for n,phase in [(60,"fundamentos"),(35,"consolidacao"),(15,"intensificacao"),(5,"reta_final")]:
        r=planner.exam_strategy(tr,{"exam_date":(day+timedelta(days=n)).isoformat(),"minutes_per_day":60},day)
        assert r["phase"]==phase and r["reading_minutes"]==30 and r["missing_lessons"]==1
    uid=c.get("/api/me",headers=ALUNO).get_json()["user"]["id"]
    with tx() as db:
        fid=db.val("SELECT id FROM flashcards LIMIT 1")
        db.x("DELETE FROM reviews WHERE user_id=? AND item_type='f' AND item_id=?",(uid,fid))
        first=srs.schedule(db,uid,"f",fid,2)
        assert srs.schedule(db,uid,"f",fid,3)==first
        assert db.val("SELECT reps FROM reviews WHERE user_id=? AND item_type='f' AND item_id=?",(uid,fid))==1
        srs.schedule(db,uid,"f",fid,0)
        assert db.val("SELECT reps FROM reviews WHERE user_id=? AND item_type='f' AND item_id=?",(uid,fid))==0
        srs.schedule(db,uid,"f",fid,3)
        assert db.val("SELECT reps FROM reviews WHERE user_id=? AND item_type='f' AND item_id=?",(uid,fid))==0


def test_desafios_semanais_sem_recompensa_duplicada():
    from db import tx
    from datetime import date
    from unittest.mock import patch
    import game
    uid=c.get("/api/me",headers=ADMIN).get_json()["user"]["id"]
    with patch.object(game,"local_day",return_value=date(2028,1,3)):
        with tx() as db:
            for n in range(30):
                game.reward(db,uid,"question","weekly-test-"+str(n))
            before=game.snapshot(db,uid)["crystals"]
            assert next(x for x in game.weekly(db,uid)["goals"] if x["id"]=="questions")["done"]==30
        assert c.post("/api/study/game/weekly/claim",json={"id":"questions"},headers=ADMIN).status_code==200
        assert c.post("/api/study/game/weekly/claim",json={"id":"questions"},headers=ADMIN).status_code==200
        with tx() as db:
            assert game.snapshot(db,uid)["crystals"]==before+20
        assert c.post("/api/study/game/weekly/claim",json={"id":"cards"},headers=ADMIN).status_code==409
    assert c.get("/api/study/game/weekly").status_code==401


def test_visual_reward_once_and_scoped():
    from db import tx
    enroll(ALUNO)
    uid=c.get("/api/me",headers=ALUNO).get_json()["user"]["id"]
    with tx() as db:
        db.x("DELETE FROM study_rewards WHERE user_id=? AND kind='visual'",(uid,))
    wrong=c.post("/api/study/visual/answer",headers=ALUNO,json={"id":"crase","chosen":0})
    assert wrong.status_code==200,wrong.get_json()
    assert wrong.get_json()["earned"]==0
    first=c.post("/api/study/visual/answer",headers=ALUNO,json={"id":"crase","chosen":2})
    assert first.get_json()["earned"]==3
    assert c.post("/api/study/visual/answer",headers=ALUNO,json={"id":"crase","chosen":2}).get_json()["earned"]==0
    assert c.post("/api/study/visual/answer",headers=ALUNO,json={"id":"invalid","chosen":1}).status_code==404
    assert c.post("/api/study/visual/answer",json={"id":"crase","chosen":2}).status_code==401


def test_pmsp_deep_preserves_topics_and_adds_content():
    from conteudo.pmsp_2027_deep import ROWS,seed_pmsp_deep_once
    from db import tx
    assert len(ROWS)==33
    assert seed_pmsp_deep_once()["installed"] is False
    with tx() as db:
        for row in ROWS:
            topic=db.one("SELECT t.id,l.body FROM topics t JOIN lessons l ON l.topic_id=t.id WHERE t.name=?",("PM-SP 2027 · "+row["title"],))
            assert row["theory"] in topic["body"]
            assert db.val("SELECT COUNT(*) FROM questions WHERE topic_id=? AND source=?",(topic["id"],"PM-SP 2027 — aprofundamento autoral, NÃO oficial"))==1
            assert db.val("SELECT COUNT(*) FROM flashcards WHERE topic_id=?",(topic["id"],))>=4


def test_birigui_pratica_v1():
    from conteudo.birigui_pratica_v1 import build,NOTES,SOURCE
    from conteudo.birigui_pratica_seed import seed_birigui_pratica_once
    from db import tx
    rows=build()
    assert len(rows)==289
    assert seed_birigui_pratica_once()["installed"] is False
    assert all(len(q["options"])==len(q["rationales"])==4 and q["answer"] in "ABCD" for _,q in rows)
    assert build()==rows
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==len(rows)
        for title,code,url,note in NOTES:
            body=db.val("SELECT l.body FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(title,))
            assert note in body and url in body


def test_practice_counts_match_scope():
    enroll(ALUNO)
    count=c.get("/api/practice/counts",headers=ALUNO).get_json()
    assert count["total"]>0 and count["total"]==count["new"]+count["answered"]
    assert c.get("/api/practice?mode=todas&limit=1",headers=ALUNO).get_json()["available"]==count["total"]
    assert c.get("/api/practice?mode=novas&limit=1",headers=ALUNO).get_json()["available"]==count["new"]
    assert c.get("/api/practice/counts?topic_id=999999",headers=ALUNO).get_json()["total"]==0
    assert c.get("/api/practice/counts").status_code==401


def test_access_pratica_avulsa_gabarito_e_isolamento():
    enroll(ALUNO)
    h=ALUNO
    catalog=c.get("/api/provas-access/practice",headers=h)
    assert catalog.status_code==200,catalog.get_json()
    assert catalog.get_json()["total"]==276
    p=next(p for p in catalog.get_json()["papers"] if p["slug"]=="crm-pa-2026-analista-ti-tipo1")
    assert "answer_key" not in p and 4 not in p["practice_sections"][0]["numbers"]
    route="/api/provas-access/practice/"+p["slug"]
    assert c.post(route+"/4/answer",headers=h,json={"chosen":"A"}).status_code==404
    assert c.post(route+"/1/answer",headers=h,json={"chosen":"E"}).status_code==400
    res=c.post(route+"/1/answer",headers=h,json={"chosen":"A"}).get_json()
    assert res["correct"] and res["answer"]=="A"
    p=next(p for p in c.get("/api/provas-access/practice",headers=h).get_json()["papers"] if p["slug"]=="crm-pa-2026-analista-ti-tipo1")
    assert 1 in p["practice_sections"][0]["answered"] and 1 in p["practice_sections"][0]["correct"]
    assert c.get("/api/provas-access/practice").status_code==401


def test_birigui_atualidades_inventory():
    from conteudo.birigui_atualidades_v1 import ROWS,seed_birigui_atualidades_once
    from db import tx
    assert seed_birigui_atualidades_once()["installed"] is False
    enroll(ALUNO)
    inv=c.get("/api/birigui/overview",headers=ALUNO).get_json()["audit"]["inventory"]
    assert len(inv)>150 and len({r["id"] for r in inv})==len(inv)
    assert sum(bool(r["review"]) for r in inv)==11
    with tx() as db:
        for row in ROWS:
            assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",("Atualidades 2026 — autoral | "+row["url"],))==len(row["qs"])


def test_birigui_pratica_v2():
    from conteudo.birigui_pratica_v2 import build,GROUPS,SOURCE
    from conteudo.birigui_pratica_v2_seed import seed_birigui_pratica_v2_once
    from db import tx
    rows=build()
    assert len(rows)==126
    assert seed_birigui_pratica_v2_once()["installed"] is False
    assert all(len(set(q["options"]))==len(q["rationales"])==4 and q["answer"] in "ABCD" for _,q in rows)
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==len(rows)
        for row in GROUPS:
            if row["note"]:
                body=db.val("SELECT l.body FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(row["title"],))
                assert row["note"] in body


def test_crmpa_comentarios_prioritarios():
    from conteudo.comentarios_access import coverage,get_explanation
    from conteudo.provas_access_oficiais import PAPERS
    slug="crm-pa-2026-analista-ti-tipo1"
    p=next(p for p in PAPERS if p["slug"]==slug)
    assert coverage(slug)["commented"]==50 and coverage(slug)["status"]=="completo"
    for n in range(1,51):
        key=p["answer_key"][n-1]
        exp=get_explanation(slug,n,key)
        assert exp and len(exp["alternatives"])==4
        assert sum(a["officially_correct"] for a in exp["alternatives"])==(0 if key=="X" else 1)
    assert get_explanation(slug,11,"X")["annulled"]
    assert get_explanation(slug,14,"X")["annulled"]
    assert "fixação" in get_explanation(slug,13,"A")["caution"]


def test_birigui_pratica_v3():
    from conteudo.birigui_pratica_v3 import build,NOTES,SOURCE
    from conteudo.birigui_pratica_v3_aplicacao import build_application
    from conteudo.birigui_pratica_v3_seed import seed_birigui_pratica_v3_once
    from db import tx
    assert len(build())==57 and len(build_application())==144
    rows=build()+build_application()
    assert len(set(q["statement"] for _,q in rows))==len(rows)==201
    assert seed_birigui_pratica_v3_once()["installed"] is False
    assert all(len(set(q["options"]))==len(q["rationales"])==4 and q["answer"] in "ABCD" for _,q in rows)
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==201
        for title,url,note in NOTES:
            body=db.val("SELECT l.body FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(title,))
            assert note in body and url in body

def test_birigui_pratica_v4():
    from conteudo.birigui_pratica_v4 import build,NOTES,SOURCE
    from conteudo.birigui_pratica_v4_textos import PASSAGES
    from conteudo.birigui_pratica_v4_seed import seed_birigui_pratica_v4_once
    from db import tx
    rows=build()
    assert len(PASSAGES)==12
    assert sum(len(p["qs"]) for p in PASSAGES)==36
    assert len(rows)==85 and len(set(q["statement"] for _,q in rows))==85
    assert seed_birigui_pratica_v4_once()["installed"] is False
    assert all(len(set(q["options"]))==len(q["rationales"])==4 and q["answer"] in "ABCD" for _,q in rows)
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==85
        for title,url,note in NOTES:
            body=db.val("SELECT l.body FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(title,))
            assert note in body and url in body

def test_birigui_pratica_v6():
    from conteudo.birigui_pratica_v6 import build, NOTES, SOURCE
    from conteudo.birigui_pratica_v6_seed import seed_birigui_pratica_v6_once
    from collections import Counter
    from db import tx
    rows=build()
    assert len(rows)==32 and len({q["statement"] for _,q in rows})==32
    assert len(Counter(title for title,_ in rows))==16
    assert all(n==2 for n in Counter(title for title,_ in rows).values())
    assert all(len(set(q["options"]))==len(q["rationales"])==4 and q["explanation"]==q["rationales"]["ABCD".index(q["answer"])] for _,q in rows)
    assert seed_birigui_pratica_v6_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==32
        for title,url,note in NOTES:
            body=db.val("SELECT l.body FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(title,))
            assert note in body


def test_birigui_pratica_v5():
    from conteudo.birigui_pratica_v5 import build, NOTES, SOURCE
    from conteudo.birigui_pratica_v5_seed import seed_birigui_pratica_v5_once
    from db import tx
    from collections import Counter
    rows=build()
    assert len(rows)==36 and len(set(q["statement"] for _,q in rows))==36
    assert len(Counter(title for title,_ in rows))==18
    assert all(n==2 for n in Counter(title for title,_ in rows).values())
    assert seed_birigui_pratica_v5_once()["installed"] is False
    assert all(len(set(q["options"]))==len(q["rationales"])==4 and q["answer"] in "ABCD" for _,q in rows)
    assert all(q["explanation"]==q["rationales"]["ABCD".index(q["answer"])] for _,q in rows)
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==36
        for title,url,note in NOTES:
            body=db.val("SELECT l.body FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(title,))
            assert note in body

def test_adaptive_selection_and_endpoint():
    from adaptive_exam import select_adaptive
    import random
    rows=[{"id":i,"subject_id":1 if i<=6 else 2,"topic_id":i//2} for i in range(1,13)]
    ids=select_adaptive(rows,{1:1,2:1},8,{1:0,2:0,3:1,7:0},random.Random(1))
    assert len(ids)==len(set(ids))==8
    assert sum(i<=6 for i in ids)==4
    assert 1 in ids or 2 in ids
    assert 7 in ids
    assert len(select_adaptive(rows,{1:9,2:1},12,{},random.Random(2)))==12
    assert select_adaptive([],{},10,{})==[]
    enroll(ALUNO)
    response=c.post("/api/simulados/start",json={"n":20,"adaptive":True},headers=ALUNO)
    assert response.status_code==200
    attempt=c.get(f"/api/attempts/{response.get_json()['id']}",headers=ALUNO).get_json()
    assert "adaptativo" in attempt["title"]
    assert len(attempt["questions"])==20
    assert len({q["id"] for q in attempt["questions"]})==20
    assert all("answer" not in q for q in attempt["questions"])


def test_birigui_pratica_v7():
    from conteudo.birigui_pratica_v7 import build, NOTES, SOURCE
    from conteudo.birigui_pratica_v7_seed import seed_birigui_pratica_v7_once
    from db import tx
    rows=build()
    assert len(rows)==12 and len({q["statement"] for _,q in rows})==12
    assert len({title for title,_ in rows})==6
    assert all(len(set(q["options"]))==len(q["rationales"])==4 for _,q in rows)
    assert seed_birigui_pratica_v7_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==12
        for title,url,note in NOTES:
            content=db.val("SELECT l.body FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(title,))
            assert note in content
            if url:
                assert url in content


def test_apiai_comentarios_prioritarios():
    from conteudo.comentarios_access import coverage,get_explanation
    from conteudo.provas_access_oficiais import PAPERS
    slug="apiai-2024-assistente-ti"
    paper=next(p for p in PAPERS if p["slug"]==slug)
    assert coverage(slug)["commented"]==50 and coverage(slug)["status"]=="completo"
    for n in range(1,51):
        exp=get_explanation(slug,n,paper["answer_key"][n-1])
        assert exp and len(exp["alternatives"])==4
        assert sum(a["officially_correct"] for a in exp["alternatives"])==1
    assert get_explanation(slug,39,"D")["caution"]
    assert "divergência" in get_explanation(slug,48,"C")["theory"].lower()
    assert "resposta pela Lei Orgânica consultada é A" in get_explanation(slug,48,"C")["caution"]


def test_birigui_pratica_v8():
    from conteudo.birigui_pratica_v8 import build, NOTES, SOURCE
    from conteudo.birigui_pratica_v8_seed import seed_birigui_pratica_v8_once
    from db import tx
    rows=build()
    assert len(rows)==32 and len({q["statement"] for _,q in rows})==32
    assert len({title for title,_ in rows})==16
    assert all(len(set(q["options"]))==len(q["rationales"])==4 and q["answer"] in "ABCD" for _,q in rows)
    assert seed_birigui_pratica_v8_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==32
        for title,url,note in NOTES:
            content=db.val("SELECT l.body FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(title,))
            assert note in content


def test_birigui_pratica_v9():
    from conteudo.birigui_pratica_v9 import build, NOTES, SOURCE
    from conteudo.birigui_pratica_v9_seed import seed_birigui_pratica_v9_once
    from collections import Counter
    from db import tx
    rows=build()
    assert len(rows)==48 and len({q["statement"] for _,q in rows})==48
    counts=Counter(title for title,_ in rows)
    assert len(counts)==16 and set(counts.values())=={3}
    assert all(len(set(q["options"]))==len(q["rationales"])==4 and q["answer"] in "ABCD" for _,q in rows)
    assert all(q["rationales"]["ABCD".index(q["answer"])]==q["explanation"] for _,q in rows)
    assert seed_birigui_pratica_v9_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==48
        for title,url,note in NOTES:
            content=db.val("SELECT l.body FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(title,))
            assert note in content


def test_birigui_simulado_variedade_e_repeticao():
    import random
    from conteudo.birigui_access_sim import diverse_pick
    rows=[{"id":i,"topic_id":(i-1)//4} for i in range(1,17)]
    original=list(rows)
    selected=diverse_pick(rows,4,set(),set(range(1,5)),random.Random(10))
    assert len(selected)==len(set(selected))==4
    assert not set(selected).intersection(range(1,5))
    assert len({(i-1)//4 for i in selected})>=3
    assert rows==original
    assert len(diverse_pick(rows,30,set(),set(),random.Random(1)))==16
    assert diverse_pick([],10,set(),set())==[]


def test_aulas_guiadas_preservam_material():
    from conteudo.aulas_guiadas import GUIDES, guide_for
    from db import tx
    role=enroll(ALUNO)
    assert len(GUIDES)==317
    assert sum('adapted_from' in g for g in GUIDES.values())==102
    assert guide_for("Título não revisado")==None
    with tx() as db:
        topics=db.q("""SELECT t.id,t.name,l.body FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
                       JOIN lessons l ON l.topic_id=t.id AND l.status='publicado' WHERE rt.role_id=?""",(role["id"],))
    by_name={t["name"]:t for t in topics}
    assert set(GUIDES)<=set(by_name),set(GUIDES)-set(by_name)
    print(f"REVISAO_PEDAGOGICA: {len(GUIDES)} guias de {len(topics)} aulas vinculadas")
    for name,guide in GUIDES.items():
        assert len(guide["steps"])==4 and all(guide[k] for k in ("simple","association","example","solution","trap","recall","answer","depth"))
        t=by_name[name]
        r=c.get(f"/api/topics/{t['id']}",headers=ALUNO)
        assert r.status_code==200
        lesson=r.get_json()["lesson"]
        assert lesson["guided"]==guide and lesson["body"]==t["body"]
        assert len(lesson["recall_cards"])<=4
        assert all(x["front"] and x["back"] for x in lesson["recall_cards"])
    untouched=next((t for t in topics if t["name"] not in GUIDES),None)
    if untouched:
        legacy=c.get(f"/api/topics/{untouched['id']}",headers=ALUNO).get_json()["lesson"]
        assert legacy["guided"] is None and "recall_cards" in legacy
    import json
    from pathlib import Path
    base=json.loads((Path(__file__).resolve().parents[1]/"conteudo"/"packs"/"ti_birigui.json").read_text(encoding="utf-8"))
    base_titles={t["name"] for s in base["subjects"] for t in s["topics"] if t.get("lesson")}
    assert len(base_titles)==169
    assert base_titles<=set(GUIDES),base_titles-set(GUIDES)
    for title,guide in GUIDES.items():
        if "adapted_from" in guide:
            assert guide["adapted_from"] in GUIDES
            assert guide["example"]!=GUIDES[guide["adapted_from"]]["example"]
    from conteudo.birigui_access_seed import build_pack
    assert all(t["name"] in GUIDES for s in build_pack()["subjects"] for t in s["topics"])


def test_revisao_de_fontes():
    from conteudo.aulas_revisao_fontes import NOTES,review_for
    from db import tx
    role=enroll(ALUNO)
    assert len(NOTES)==62 and review_for("inexistente") is None
    with tx() as db:
        topics=db.q("""SELECT t.id,t.name,l.body FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
          JOIN lessons l ON l.topic_id=t.id AND l.status='publicado' WHERE rt.role_id=?""",(role["id"],))
    by_name={t["name"]:t for t in topics}
    assert set(NOTES)<=set(by_name),set(NOTES)-set(by_name)
    for name,note in NOTES.items():
        assert note["scope"] and note["answer"] and note["question"]
        assert note["urls"] and all(url.startswith("https://") for url in note["urls"])
        t=by_name[name]
        lesson=c.get(f"/api/topics/{t['id']}",headers=ALUNO).get_json()["lesson"]
        assert lesson["source_review"]==note and lesson["body"]==t["body"]


def test_ferramentas_de_aprendizagem():
    from conteudo.aulas_glossario import TERMS,glossary_for
    from conteudo.aulas_comparacoes import TABLES,comparison_for
    from conteudo.aulas_prerequisitos import CHAINS,prerequisites_for
    from db import tx
    role=enroll(ALUNO)
    assert len(TERMS)==98 and len({r[0] for r in TERMS})==98
    assert len(TABLES)==27 and len(CHAINS)==33
    assert comparison_for('Desempenho · Índices B-tree, composto e EXPLAIN')['title']=='Índice não é garantia de plano'
    assert comparison_for('Segurança de redes · VLAN, trunk e roteamento inter-VLAN')['title']=='Segmentação Ethernet'
    assert comparison_for('Lógica proposicional · Implicação, recíproca, inversa e contrapositiva')['title']=='Implicação e suas transformações'
    assert glossary_for("sem termo","texto sem sigla")==[]
    assert {r["term"] for r in glossary_for("DNS e DHCP","ARP DNS")}=={"DNS","DHCP","ARP"}
    assert comparison_for("Assunto não cadastrado") is None
    with tx() as db:
        topics=db.q("""SELECT t.id,t.name FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
             JOIN lessons l ON l.topic_id=t.id AND l.status='publicado' WHERE rt.role_id=?""",(role["id"],))
    by_name={t["name"]:t for t in topics}
    assert {name for chain in CHAINS for name in chain}<=set(by_name)
    for chain in CHAINS:
        assert len(set(chain))==len(chain)
        topic=by_name[chain[-1]]
        expected=prerequisites_for(topic,topics)
        assert expected and all(x["id"]!=topic["id"] for x in expected)
        result=c.get(f"/api/topics/{topic['id']}",headers=ALUNO).get_json()
        assert [{k:x[k] for k in ("id","name")} for x in result["prerequisites"]]==expected
        assert all(isinstance(x["done"],bool) for x in result["prerequisites"])
        assert result["retention"]["scheduled"]>=result["retention"]["due"]>=0
        assert len(result["lesson"]["glossary"])<=18


def test_desafios_access_na_aula():
    from conteudo.aulas_access_desafios import CASES,challenge_for
    from db import tx
    role=enroll(ALUNO)
    assert len(CASES)==22 and len({row[0] for row in CASES})==22
    assert challenge_for("Título inexistente") is None
    with tx() as db:
        topics=db.q("""SELECT t.id,t.name FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
           JOIN lessons l ON l.topic_id=t.id AND l.status='publicado' WHERE rt.role_id=?""",(role["id"],))
    by_name={t["name"]:t for t in topics}
    assert {r[0] for r in CASES}<=set(by_name)
    for title,scenario,items in CASES:
        assert scenario and len(items)==4 and {v for _,v,_ in items}=={True,False}
        assert all(t and w for t,_,w in items)
        actual=c.get(f"/api/topics/{by_name[title]['id']}",headers=ALUNO).get_json()
        assert actual["lesson"]["access_challenge"]==challenge_for(title)


def test_birigui_pratica_v10():
    from conteudo.birigui_pratica_v10 import build, NOTES, SOURCE, CASES, calculation_cases
    from conteudo.birigui_pratica_v10_seed import seed_birigui_pratica_v10_once
    from db import tx
    rows=build()
    assert len(CASES)==40 and len(calculation_cases())==32
    assert len(rows)==len({q["statement"] for _,q in rows})==72
    assert len({title for title,_ in rows})==20
    assert all(len(set(q["options"]))==len(q["rationales"])==4 and q["answer"] in "ABCD" for _,q in rows)
    assert all(q["rationales"]["ABCD".index(q["answer"])]==q["explanation"] for _,q in rows)
    assert seed_birigui_pratica_v10_once()["installed"] is False
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==72
        for title,url,note in NOTES:
            content=db.val("SELECT l.body FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(title,))
            assert note in content


def test_caderno_permanente_de_erros():
    from db import tx,loads
    role=enroll(ALUNO)
    with tx() as db:
        q=db.one("""SELECT q.id,q.topic_id,q.options,q.answer FROM questions q
            JOIN role_topics rt ON rt.topic_id=q.topic_id AND rt.role_id=?
            WHERE q.kind='multipla' AND q.status='publicada' AND q.answer IN ('A','B','C','D')
            AND NOT EXISTS (SELECT 1 FROM answers a WHERE a.question_id=q.id AND a.correct=0)
            ORDER BY q.id DESC LIMIT 1""",(role["id"],))
    assert q
    wrong=next(x for x in "ABCDE"[:len(loads(q["options"],[]))] if x!=q["answer"])
    def notebook():
        res=c.get("/api/practice/error-notebook",headers=ALUNO)
        assert res.status_code==200
        return res.get_json()
    before=notebook()
    for _ in range(2):
        assert c.post(f"/api/questions/{q['id']}/answer",headers=ALUNO,json={"chosen":wrong}).get_json()["correct"] is False
    after=notebook()
    assert after["total"]==before["total"]+1
    assert after["pending"]==before["pending"]+1
    assert after["recurrent"]==before["recurrent"]+1
    assert q["id"] in {r["id"] for r in c.get(f"/api/practice?mode=recorrentes&topic_id={q['topic_id']}&limit=60",headers=ALUNO).get_json()["questions"]}
    assert c.post(f"/api/questions/{q['id']}/answer",headers=ALUNO,json={"chosen":q["answer"]}).get_json()["correct"]
    recovered=notebook()
    assert recovered["total"]==after["total"] and recovered["pending"]==after["pending"]-1
    assert recovered["recovered"]==after["recovered"]+1
    assert q["id"] in {r["id"] for r in c.get(f"/api/practice?mode=historico_erros&topic_id={q['topic_id']}&limit=60",headers=ALUNO).get_json()["questions"]}
    assert recovered["recurrent"]==after["recurrent"]
    assert c.get("/api/practice/error-notebook").status_code==401


def test_precisao_matematica_preserva_aulas():
    from conteudo.aulas_math_precision_seed import PATCHES,seed_math_precision_once
    from conteudo.birigui_access_seed import build_pack
    from db import tx
    assert len(PATCHES)==8 and len({r[0] for r in PATCHES})==6
    source={t["name"]:t["lesson"]["body"] for s in build_pack()["subjects"] for t in s["topics"]}
    assert seed_math_precision_once()["installed"] is False
    with tx() as db:
        for title,old,new in PATCHES:
            name="ACCESS 2027: Matemática · "+title
            assert new in source[name] and old not in source[name]
            row=db.one("SELECT t.id,l.body FROM topics t JOIN lessons l ON l.topic_id=t.id WHERE t.name=?",(name,))
            from conteudo.matematica_clareza_v71 import PATCHES as CLARITY
            replacement=next((p["new"] for p in CLARITY if p["title"]==name and p["old"]==new),new)
            assert replacement in row["body"] and old not in row["body"]
            cards=db.q("SELECT back FROM flashcards WHERE topic_id=? AND origin='autoral'",(row["id"],))
            assert not any(old in card["back"] for card in cards)
            assert any(new in card["back"] for card in cards)


def test_pratica_v11_aplicacao_e_precisao():
    from conteudo.birigui_pratica_v11 import build,CASES,calculation_cases,SOURCE
    from conteudo.birigui_pratica_v11_seed import seed_birigui_pratica_v11_once
    from db import tx
    role=enroll(ALUNO)
    rows=build()
    assert len(CASES)==32 and len(calculation_cases())==64
    assert len(rows)==len({q["statement"] for _,q in rows})==96
    assert all(len(q["options"])==len(set(q["options"]))==len(q["rationales"])==4 for _,q in rows)
    assert all(q["answer"] in "ABCD" and q["rationales"]["ABCD".index(q["answer"])]==q["explanation"] for _,q in rows)
    assert seed_birigui_pratica_v11_once()["installed"] is False
    with tx() as db:
        count=db.val("""SELECT COUNT(*) FROM questions q JOIN role_topics rt ON rt.topic_id=q.topic_id
            WHERE q.source=? AND rt.role_id=? AND q.status='publicada'""",(SOURCE,role["id"]))
        assert count==96
        assert not db.val("SELECT COUNT(*) FROM questions WHERE source=? AND origin<>'autoral'",(SOURCE,))

def test_favoritos_e_anotacoes_privadas():
    enroll(ALUNO)
    q=c.get("/api/practice?limit=1",headers=ALUNO).get_json()["questions"][0]
    path=f"/api/questions/{q['id']}/notebook"
    assert c.get(path).status_code==401
    assert c.get(path,headers=ALUNO).get_json()=={"favorite":False,"notes":""}
    assert c.post(path,headers=ALUNO,json={"favorite":True,"notes":"Rever este raciocínio."}).get_json()=={"favorite":True,"notes":"Rever este raciocínio."}
    assert c.get(path,headers=ADMIN).get_json()=={"favorite":False,"notes":""}
    assert q["id"] in {r["id"] for r in c.get("/api/practice?mode=favoritas&limit=60",headers=ALUNO).get_json()["questions"]}
    assert q["id"] in {r["id"] for r in c.get("/api/practice?mode=anotadas&limit=60",headers=ALUNO).get_json()["questions"]}
    assert c.post(path,headers=ALUNO,json={"favorite":"sim"}).status_code==400
    assert c.post(path,headers=ALUNO,json={"notes":"x"*5001}).status_code==400
    assert c.post(path,headers=ALUNO,json={"favorite":False}).get_json()=={"favorite":False,"notes":"Rever este raciocínio."}
    assert c.post(path,headers=ALUNO,json={"notes":""}).get_json()=={"favorite":False,"notes":""}
    assert q["id"] not in {r["id"] for r in c.get("/api/practice?mode=favoritas&limit=60",headers=ALUNO).get_json()["questions"]}

def test_pratica_v12_diagnostico_e_calculo():
    from conteudo.birigui_pratica_v12 import build,CASES,SOURCE
    from conteudo.birigui_pratica_v12_seed import seed_birigui_pratica_v12_once
    from db import tx
    role=enroll(ALUNO)
    rows=build()
    assert len(CASES)==len(rows)==68
    assert len({q["statement"] for _,q in rows})==68
    assert len({title for title,_ in rows})==26
    assert all(len(q["options"])==len(set(q["options"]))==len(q["rationales"])==4 for _,q in rows)
    assert all(q["answer"] in "ABCD" and q["rationales"]["ABCD".index(q["answer"])]==q["explanation"] for _,q in rows)
    assert seed_birigui_pratica_v12_once()["installed"] is False
    with tx() as db:
        assert db.val("""SELECT COUNT(*) FROM questions q JOIN role_topics rt ON rt.topic_id=q.topic_id
            WHERE q.source=? AND rt.role_id=? AND q.status='publicada'""",(SOURCE,role["id"]))==68
        assert not db.val("SELECT COUNT(*) FROM questions WHERE source=? AND origin<>'autoral'",(SOURCE,))

def test_pratica_v13_transferencia():
    from conteudo.birigui_pratica_v13 import build, SOURCE
    from conteudo.birigui_pratica_v13_seed import seed_birigui_pratica_v13_once
    from db import tx
    role=enroll(ALUNO)
    rows=build()
    assert len(rows)==len({q["statement"] for _,q in rows})==30
    assert len({title for title,_ in rows})==30
    for _,q in rows:
        assert q["origin"]=="autoral" and q["source"]==SOURCE
        assert len(q["options"])==len(set(q["options"]))==len(q["rationales"])==4
        assert q["answer"] in "ABCD"
        assert q["rationales"]["ABCD".index(q["answer"])]==q["explanation"]
        assert all(q["rationales"])
    assert seed_birigui_pratica_v13_once()["installed"] is False
    with tx() as db:
        assert db.val("""SELECT COUNT(*) FROM questions q JOIN role_topics rt ON rt.topic_id=q.topic_id
            WHERE q.source=? AND rt.role_id=? AND q.status='publicada'""",(SOURCE,role["id"]))==30

def test_cobertura_edital_ativo():
    from db import tx
    role=enroll(ALUNO)
    response=c.get("/api/practice/coverage",headers=ALUNO)
    assert response.status_code==200
    result=response.get_json()
    rows=result["topics"]
    assert result["total"]==len(rows)==len({t["topic_id"] for t in rows})
    assert result["without_questions"]==sum(t["questions"]==0 for t in rows)
    assert result["few_questions"]==sum(0<t["questions"]<5 for t in rows)
    assert result["without_lesson"]==sum(not t["lesson"] for t in rows)
    assert result["without_guide"]==sum(t["lesson"] and not t["guided"] for t in rows)
    assert all(0<=t["official"]<=t["questions"] for t in rows)
    with tx() as db:
        expected={r["topic_id"] for r in db.q("SELECT topic_id FROM role_topics WHERE role_id=?",(role["id"],))}
    assert {t["topic_id"] for t in rows}==expected
    assert c.get("/api/practice/coverage").status_code==401
    practice=c.get("/api/practice?mode=inteligente&limit=10",headers=ALUNO)
    assert practice.status_code==200
    assert len(practice.get_json()["questions"])<=10
    assert all("answer" not in q for q in practice.get_json()["questions"])


def test_game_recompensa_repetida_e_virada():
    import game
    from db import tx
    from datetime import date,timedelta
    from unittest.mock import patch
    headers=auth("game-v24@teste.local","Carteira V24")
    uid=c.get("/api/me",headers=headers).get_json()["user"]["id"]
    day=date(2027,2,1)
    with patch.object(game,"local_day",return_value=day):
        with tx() as db:
            assert game.reward(db,uid,"lesson",1)["crystals"]==10
            assert game.reward(db,uid,"association","a")["crystals"]==15
            assert game.reward(db,uid,"question",1)["crystals"]==17
    with patch.object(game,"local_day",return_value=day+timedelta(days=1)):
        with tx() as db:
            assert game.reward(db,uid,"lesson",1)["crystals"]==17
            assert game.reward(db,uid,"association","a")["crystals"]==17
            w=game.reward(db,uid,"question",1)
            assert w["crystals"]==17 and w["lives"]==1
            assert w["counts"]["question"]==0
    with patch.object(game,"local_day",return_value=day+timedelta(days=2)):
        with tx() as db:
            w=game.reward(db,uid,"question",1)
            assert w["crystals"]==19 and w["lives"]==0
            assert w["counts"]["question"]==1

def test_discursive_v25_free_and_validated_feedback():
    import ai
    from unittest.mock import patch
    enroll(ALUNO)
    items=c.get("/api/discursivas",headers=ALUNO).get_json()["items"]
    did=items[0]["id"]
    answer="Uma resposta de treino com conteúdo técnico e justificativa para análise."
    with patch.object(ai,"grade_discursive",side_effect=AssertionError("Não chamar IA")):
        response=c.post(f"/api/discursivas/{did}/answer",headers=ALUNO,json={"text":answer,"use_ai":False})
    assert response.status_code==200
    result=response.get_json()
    assert result["score"] is None and result["feedback"]["method"]=="self_review"
    assert result["feedback"]["criteria"]
    assert all(x["score"] is None for x in result["feedback"]["criteria"])
    assert c.post(f"/api/discursivas/{did}/answer",headers=ALUNO,json={"text":"a"*12001}).status_code==400
    with patch.object(ai,"complete_json",return_value={"score":8,"criteria":[
        {"name":"Conceito","score":8,"evidence":"conteúdo técnico"},
        {"name":"Justificativa","score":99,"evidence":"trecho inventado"}]}):
        feedback=ai.grade_discursive("Enunciado",[],"Modelo",answer)
    assert feedback["criteria"][0]["evidence"]=="conteúdo técnico"
    assert feedback["criteria"][1]["evidence"]==""
    assert feedback["criteria"][1]["score"] is None
    with patch.object(ai,"complete_json",return_value={"score":11}):
        try:
            ai.grade_discursive("Enunciado",[],"Modelo",answer)
        except ai.ApiError as e:
            assert e.status==502
        else:
            raise AssertionError("Nota inválida aceita")

def test_pratica_v14_blocos_gerais_e_facetas():
    from conteudo.birigui_pratica_v14 import build,SOURCE
    from conteudo.birigui_pratica_v14_seed import seed_birigui_pratica_v14_once
    from conteudo.aulas_guiadas import GUIDES
    from conteudo.birigui_auditoria import FACETS,audit_items
    from db import tx
    role=enroll(ALUNO)
    rows=build()
    assert len(rows)==len({q["statement"] for _,q in rows})==22
    assert all(title in GUIDES for title,_ in rows)
    for _,q in rows:
        assert len(q["options"])==len(set(q["options"]))==len(q["rationales"])==4
        assert q["answer"] in "ABCD"
        assert q["rationales"]["ABCD".index(q["answer"])]==q["explanation"]
    assert seed_birigui_pratica_v14_once()["installed"] is False
    with tx() as db:
        assert db.val("""SELECT COUNT(*) FROM questions q JOIN role_topics rt ON rt.topic_id=q.topic_id
            WHERE q.source=? AND rt.role_id=? AND q.status='publicada'""",(SOURCE,role["id"]))==22
        audit=audit_items(db,role["id"])
    facets=[f for s in audit["sections"] for item in s["items"] for f in item["facets"]]
    assert len(facets)==audit["facets_total"]==sum(map(len,FACETS.values()))==120
    assert audit["facets_without_lesson"]==sum(not f["lessons"] for f in facets)

def test_editorial_v38_corrige_banco_antigo_sem_trocar_ids():
    from conteudo.birigui_editorial_v38 import repair, seed_editorial_v38_once, TOPIC, OLD, NEW
    from conteudo.birigui_pratica_v14 import SOURCE
    from db import tx, dumps, loads, fingerprint
    assert seed_editorial_v38_once()["installed"] is False
    with tx() as db:
        lesson=db.one("SELECT l.id,l.body FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(TOPIC,))
        assert NEW in lesson["body"]
        from conteudo.matematica_clareza_v71 import PATCHES as CLARITY,repair as restore_clarity
        patch=next(p for p in CLARITY if p["title"]==TOPIC)
        # Simula a aula anterior à V38: desfaça também a seção adicionada pela V77.
        from conteudo.access_reforco_v77 import MARKER as V77_MARKER, apply as restore_v77
        base=lesson["body"].split("\n\n---\n\n"+V77_MARKER,1)[0]
        assert base!=lesson["body"]
        from conteudo.birigui_access_seed import build_pack as original_pack
        original=next(t["lesson"]["body"] for s in original_pack()["subjects"] for t in s["topics"] if t["name"]==TOPIC)
        # A migração aditiva usa rstrip antes do separador; o corpo histórico
        # tem newline final e a V38 só altera o original exato.
        assert original!=base and original.replace(patch["old"],patch["new"],1).rstrip()==base
        db.x("UPDATE lessons SET body=? WHERE id=?",(original.replace(NEW,OLD),lesson["id"]))
        rows=db.q("SELECT id,statement,options,answer,rationales FROM questions WHERE source=?",(SOURCE,))
        expected={}
        for row in rows:
            opts=loads(row["options"],[])
            reasons=loads(row["rationales"],[])
            if "Multiplicou o resultado por dez." in reasons:
                previous_opts=["200 m" if x=="20 km" else x for x in opts]
                previous_reasons=["Faltou fator dez." if x=="Multiplicou o resultado por dez." else x for x in reasons]
            elif "Satisfaz a soma, mas a diferença seria 23." in reasons:
                previous_opts=opts
                previous_reasons=["Não satisfaz a soma." if x=="Satisfaz a soma, mas a diferença seria 23." else x for x in reasons]
            else:
                continue
            expected[row["id"]]=(opts,reasons,row["answer"])
            db.x("UPDATE questions SET options=?,rationales=?,fingerprint=? WHERE id=?",
                (dumps(previous_opts),dumps(previous_reasons),fingerprint(row["statement"],previous_opts),row["id"]))
        assert len(expected)==2
        count=db.val("SELECT COUNT(*) FROM questions")
        result=repair(db)
        assert result["lessons"]==1 and result["questions"]==2
        assert db.val("SELECT body FROM lessons WHERE id=?",(lesson["id"],))==original
        assert restore_clarity(db)["updated"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(lesson["id"],)).rstrip()==base
        assert restore_v77(db)=={"updated":1,"already_reviewed":38,"questions":0,"skipped":[]}
        assert db.val("SELECT body FROM lessons WHERE id=?",(lesson["id"],))==lesson["body"]
        assert db.val("SELECT COUNT(*) FROM questions")==count
        for qid,(opts,reasons,answer) in expected.items():
            row=db.one("SELECT options,rationales,answer FROM questions WHERE id=?",(qid,))
            assert loads(row["options"],[])==opts and loads(row["rationales"],[])==reasons and row["answer"]==answer
        assert not any(repair(db).values())

def test_db_percentuais_literais_e_parametros():
    from db import tx
    with tx() as db:
        assert db.val("SELECT 10 % 3")==1
        assert db.val("SELECT 10 % ?",(3,))==1
        assert bool(db.val("SELECT 'ESTUDA_TEMPLATE_V1' LIKE '%TEMPLATE%'"))
        assert bool(db.val("SELECT ? LIKE '%TEMPLATE%'",("ESTUDA_TEMPLATE_V1",)))
        assert bool(db.val("SELECT 'ESTUDA_TEMPLATE_V1' LIKE ?",("%TEMPLATE%",)))
        assert db.val("SELECT ?",("100%",))=="100%"
        assert not bool(db.val("SELECT ? LIKE '%TEMPLATE%'",("OUTRO",)))


def test_access_ufj_redes_catalogo_e_correcao():
    from conteudo.provas_access_oficiais import PAPERS
    from conteudo.comentarios_access import coverage
    slug="ufj-2023-analista-ti-redes"
    paper=next(p for p in PAPERS if p["slug"]==slug)
    systems=next(p for p in PAPERS if p["slug"]=="ufj-2023-analista-ti-sistemas")
    assert paper["answer_key"][:30]==systems["answer_key"][:30]
    assert paper["answer_key"][30:]=="CBECDEABADCEDCAECDABDBABE"
    assert paper["answer_key"][16]=="X"
    assert coverage(slug)["status"]=="completo" and coverage(slug)["commented"]==55
    response=c.post(f"/api/provas-access/{slug}/start",json={},headers=ALUNO)
    assert response.status_code==200
    aid=response.get_json()["id"]
    route=f"/api/provas-access/attempts/{aid}"
    attempt=c.get(route,headers=ALUNO).get_json()
    assert "answer_key" not in attempt and attempt["paper"]["total"]==55
    assert c.patch(route,json={"responses":{"31":"C"}},headers=ALUNO).status_code==200
    assert c.post(route+"/finish",json={},headers=ALUNO).status_code==200
    result=c.get(route,headers=ALUNO).get_json()
    assert result["result"]["points"]==2 and result["result"]["correct_valid"]==1
    assert result["answer_key"][30]=="C"


def test_access_ufj_redes_comentarios_especificos():
    from conteudo.comentarios_access import get_explanation,coverage
    from conteudo.provas_access_oficiais import PAPERS
    slug="ufj-2023-analista-ti-redes"
    p=next(x for x in PAPERS if x["slug"]==slug)
    assert coverage(slug)["commented"]==55
    for n in range(31,56):
        key=p["answer_key"][n-1]
        item=get_explanation(slug,n,key)
        assert item and len(item["theory"])>=120
        assert len({o["reason"] for o in item["alternatives"]})==5
        assert [o["letter"] for o in item["alternatives"] if o["officially_correct"]]==[key]
        assert item["official_key"]==p["key_url"]
    for n in (36,38,40,44,45,53,54,55):
        assert get_explanation(slug,n,p["answer_key"][n-1])["caution"]
    for n in range(1,31):
        item=get_explanation(slug,n,p["answer_key"][n-1])
        original=get_explanation("ufj-2023-analista-ti-sistemas",n,p["answer_key"][n-1])
        assert item["theory"]==original["theory"]
        assert item["alternatives"]==original["alternatives"]
        assert item["source"]==p["exam"]
        assert "100648" not in item["question_reference"]


def test_access_ufj_pratica_unifica_bloco_geral_sem_perder_historico():
    from db import tx
    from api_provas_access import _lesson_hint_terms
    h=auth("ufj-pratica-v44@teste.local","Aluno UFJ V44")
    enroll(h)
    redes="ufj-2023-analista-ti-redes"
    sistemas="ufj-2023-analista-ti-sistemas"
    with tx() as db:
        uid=db.val("SELECT id FROM users WHERE email=?",("ufj-pratica-v44@teste.local",))
        db.x("INSERT INTO access_practice(user_id,paper_slug,number,chosen,correct,answered_at) VALUES (?,?,?,?,?,?)",
             (uid,redes,1,"B",1,"2026-01-01T00:00:00+00:00"))
    data=c.get("/api/provas-access/practice",headers=h).get_json()
    assert data["total"]==276
    r=next(p for p in data["papers"] if p["slug"]==redes)
    a=next(p for p in data["papers"] if p["slug"]==sistemas)
    assert r["practice_shared_with"]==sistemas
    assert [n for s in r["practice_sections"] for n in s["numbers"]]==list(range(31,56))
    assert 1 in a["practice_sections"][0]["correct"]
    result=c.post(f"/api/provas-access/practice/{redes}/1/answer",headers=h,json={"chosen":"A"}).get_json()
    assert result["correct"] is False and result["answer"]=="B" and result["comment"]
    data=c.get("/api/provas-access/practice",headers=h).get_json()
    a=next(p for p in data["papers"] if p["slug"]==sistemas)
    assert 1 in a["practice_sections"][0]["answered"] and 1 not in a["practice_sections"][0]["correct"]
    with tx() as db:
        assert db.val("SELECT COUNT(*) FROM access_practice WHERE user_id=? AND number=1",(uid,))==2
    assert _lesson_hint_terms(redes,24)==_lesson_hint_terms(sistemas,24)


def test_dominio_topico_com_uma_unica_questao_exige_retencao_e_cartoes():
    from db import tx
    from planner import topic_stats
    headers=auth("dominio-escasso-v45@teste.local","Retenção em tema escasso")
    role=enroll(headers)
    uid=c.get("/api/me",headers=headers).get_json()["user"]["id"]
    with tx() as db:
        tid=db.val("""SELECT t.id FROM topics t JOIN role_topics rt ON rt.topic_id=t.id
            WHERE rt.role_id=? AND (SELECT COUNT(*) FROM questions q WHERE q.topic_id=t.id
            AND q.status='publicada' AND q.answer<>'X')>=2
            AND (SELECT COUNT(*) FROM flashcards f WHERE f.topic_id=t.id AND f.status='publicada')>=2
            ORDER BY t.id LIMIT 1""",(role["id"],))
        assert tid
        q=db.one("SELECT id,answer FROM questions WHERE topic_id=? AND status='publicada' AND answer<>'X' ORDER BY id LIMIT 1",(tid,))
        cards=db.q("SELECT id FROM flashcards WHERE topic_id=? AND status='publicada' ORDER BY id LIMIT 2",(tid,))
    assert c.post(f"/api/topics/{tid}/done",headers=headers).status_code==200
    with tx() as db:
        # Simula escassez dentro da transação de teste, independentemente
        # da expansão futura do acervo; a alteração é revertida ao final.
        db.x("UPDATE questions SET status='rascunho' WHERE topic_id=? AND id<>? AND status='publicada'",(tid,q["id"]))
        for day in range(10,14):
            db.insert("answers",{"user_id":uid,"question_id":q["id"],"chosen":q["answer"],"correct":1,
                "context":"revisao","seconds":20,"created_at":f"2026-11-{day}T12:00:00+00:00"})
        before=topic_stats(db,uid,[tid])[tid]
        assert before["available_questions"]==1 and before["practice_events"]==4
        assert before["status"]!="dominado"
        for card in cards:
            db.x("""INSERT INTO reviews(user_id,item_type,item_id,due,reps,last_at) VALUES (?,?,?,?,?,?)
                ON CONFLICT(user_id,item_type,item_id) DO UPDATE SET due=excluded.due,reps=excluded.reps,last_at=excluded.last_at""",
                (uid,"f",card["id"],"2026-11-19",2,"2026-11-13T12:00:00+00:00"))
        after=topic_stats(db,uid,[tid])[tid]
        assert after["status"]=="dominado" and after["stable_cards"]==2
        # Se o acervo cresce, a exigência volta a incluir duas questões distintas.
        source=db.one("SELECT subject_id FROM topics WHERE id=?",(tid,))
        from db import dumps,fingerprint,now
        prompt="Questão temporária para testar mudança no acervo V45"
        options=["A","B","C","D"]
        qid=db.insert("questions",{"subject_id":source["subject_id"],"topic_id":tid,
            "kind":"multipla","statement":prompt,"options":dumps(options),"answer":"A",
            "origin":"autoral","status":"publicada","fingerprint":fingerprint(prompt,options),"created_at":now()})
        assert topic_stats(db,uid,[tid])[tid]["status"]!="dominado"
        db.rollback()  # restaura o acervo e remove os dados sintéticos desta transação


def test_pratica_inteligente_sem_matricula_aceita_questao_sem_topico():
    from db import tx,dumps,fingerprint,now
    h=auth("pratica-sem-topico-v45@teste.local","Sem matrícula")
    with tx() as db:
        sid=db.val("SELECT id FROM subjects ORDER BY id LIMIT 1")
        prompt="Questão temporária sem tópico V45"
        opts=["A","B","C","D"]
        qid=db.insert("questions",{"subject_id":sid,"topic_id":None,"kind":"multipla",
            "statement":prompt,"options":dumps(opts),"answer":"A","origin":"autoral",
            "status":"publicada","fingerprint":fingerprint(prompt,opts),"created_at":now()})
    try:
        r=c.get("/api/practice?mode=inteligente&limit=60",headers=h)
        assert r.status_code==200 and r.get_json()["available"]>0
    finally:
        with tx() as db:
            db.x("DELETE FROM questions WHERE id=?",(qid,))


def test_pratica_reforcos_v16_a_v29_integridade_e_instalacao():
    from importlib import import_module
    from conteudo.aulas_guiadas import GUIDES
    from db import tx
    role=enroll(ALUNO)
    total=0
    for version,count in ((16,28),(17,32),(18,28),(19,20),(20,24),(21,24),(22,32),(23,28),(24,30),(25,30),(26,51),(27,60),(28,60),(29,37)):
        module=import_module(f"conteudo.birigui_pratica_v{version}")
        seed=import_module(f"conteudo.birigui_pratica_v{version}_seed")
        rows=module.build()
        assert len(rows)==len({q["statement"] for _,q in rows})==count
        for title,q in rows:
            assert title in GUIDES
            assert len(q["options"])==len(set(q["options"]))==len(q["rationales"])==4
            assert q["answer"] in "ABCD"
            assert q["rationales"]["ABCD".index(q["answer"])]==q["explanation"]
        assert getattr(seed,f"seed_birigui_pratica_v{version}_once")()["installed"] is False
        with tx() as db:
            installed=db.q("""SELECT q.statement,q.fingerprint FROM questions q JOIN role_topics rt ON rt.topic_id=q.topic_id
                WHERE q.source=? AND rt.role_id=? AND q.status='publicada'""",(module.SOURCE,role["id"]))
            if len(installed)!=count:
                from db import fingerprint
                seen={x["fingerprint"] for x in installed}
                missing=[]
                for title,q in rows:
                    fp=fingerprint(q["statement"],q["options"])
                    if fp not in seen:
                        collision=db.one("SELECT statement,source,topic_id FROM questions WHERE fingerprint=?",(fp,))
                        missing.append((title,q["statement"],collision))
                assert len(installed)==count, (version,missing)
        total+=count
    assert total==484


def test_editorial_v56_comentarios_sql_preservam_identidade():
    from conteudo.birigui_editorial_v56 import ROWS,repair,seed_editorial_v56_once
    from db import tx,loads,fingerprint,dumps
    assert len(ROWS)==34
    assert seed_editorial_v56_once()["installed"] is False
    with tx() as db:
        for item in ROWS:
            row=db.one("SELECT * FROM questions WHERE fingerprint=?",(fingerprint(item["statement"],item["options"]),))
            assert row and row["answer"]==item["answer"] and row["explanation"]==item["explanation"]
            assert loads(row["options"],[])==item["options"]
            assert loads(row["rationales"],[])==item["rationales"],item["statement"]
            assert len(set(item["rationales"]))==4
        assert repair(db)["updated"]==0
        # Simula acervo antigo: repõe só as justificativas sem mudar identidade.
        item=ROWS[0]
        fp=fingerprint(item["statement"],item["options"])
        qid=db.val("SELECT id FROM questions WHERE fingerprint=?",(fp,))
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps([]),qid))
        assert repair(db)["updated"]==1
        after=db.one("SELECT id,answer,rationales FROM questions WHERE fingerprint=?",(fp,))
        assert after["id"]==qid and after["answer"]==item["answer"]
        assert loads(after["rationales"],[])==item["rationales"]
        db.rollback()


def test_editorial_v57_comentarios_engenharia_preservam_identidade():
    from conteudo.birigui_editorial_v57 import ROWS,repair,seed_editorial_v57_once
    from db import tx,loads,fingerprint,dumps
    assert len(ROWS)==33
    assert seed_editorial_v57_once()["installed"] is False
    with tx() as db:
        for item in ROWS:
            row=db.one("SELECT * FROM questions WHERE fingerprint=?",(fingerprint(item["statement"],item["options"]),))
            assert row and row["answer"]==item["answer"] and row["explanation"]==item["explanation"]
            assert loads(row["options"],[])==item["options"]
            assert loads(row["rationales"],[])==item["rationales"],item["statement"]
            assert len(set(item["rationales"]))==4
        assert repair(db)["updated"]==0
        item=ROWS[0]
        fp=fingerprint(item["statement"],item["options"])
        qid=db.val("SELECT id FROM questions WHERE fingerprint=?",(fp,))
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps([]),qid))
        assert repair(db)["updated"]==1
        after=db.one("SELECT id,answer,rationales FROM questions WHERE fingerprint=?",(fp,))
        assert after["id"]==qid and after["answer"]==item["answer"]
        assert loads(after["rationales"],[])==item["rationales"]
        # Comentários personalizados já existentes não devem ser sobrescritos.
        custom=["Comentário A","Comentário B","Comentário C","Comentário D"]
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps(custom),qid))
        assert repair(db)["updated"]==0
        assert loads(db.val("SELECT rationales FROM questions WHERE id=?",(qid,)),[])==custom
        db.rollback()


def test_editorial_v58_comentarios_redes_seguranca_preservam_identidade():
    from conteudo.birigui_editorial_v58 import ROWS,repair,seed_editorial_v58_once
    from db import tx,loads,fingerprint,dumps
    assert len(ROWS)==69
    assert seed_editorial_v58_once()["installed"] is False
    with tx() as db:
        for item in ROWS:
            row=db.one("SELECT * FROM questions WHERE fingerprint=?",(fingerprint(item["statement"],item["options"]),))
            assert row and row["answer"]==item["answer"] and row["explanation"]==item["explanation"]
            assert loads(row["options"],[])==item["options"]
            assert loads(row["rationales"],[])==item["rationales"],item["statement"]
            assert len(set(item["rationales"]))==4
        assert repair(db)["updated"]==0
        item=ROWS[0]
        fp=fingerprint(item["statement"],item["options"])
        qid=db.val("SELECT id FROM questions WHERE fingerprint=?",(fp,))
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps([]),qid))
        assert repair(db)["updated"]==1
        after=db.one("SELECT id,answer,rationales FROM questions WHERE fingerprint=?",(fp,))
        assert after["id"]==qid and after["answer"]==item["answer"]
        assert loads(after["rationales"],[])==item["rationales"]
        # Comentários personalizados já existentes não devem ser sobrescritos.
        custom=["Comentário A","Comentário B","Comentário C","Comentário D"]
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps(custom),qid))
        assert repair(db)["updated"]==0
        assert loads(db.val("SELECT rationales FROM questions WHERE id=?",(qid,)),[])==custom
        db.rollback()


def test_editorial_v59_comentarios_portugues_matematica_preservam_identidade():
    from conteudo.birigui_editorial_v59 import ROWS,repair,seed_editorial_v59_once
    from db import tx,loads,fingerprint,dumps
    assert len(ROWS)==32
    assert seed_editorial_v59_once()["installed"] is False
    with tx() as db:
        for item in ROWS:
            row=db.one("SELECT * FROM questions WHERE fingerprint=?",(fingerprint(item["statement"],item["options"]),))
            assert row and row["answer"]==item["answer"] and row["explanation"]==item["explanation"]
            assert loads(row["options"],[])==item["options"]
            assert loads(row["rationales"],[])==item["rationales"],item["statement"]
            assert len(set(item["rationales"]))==4
        assert repair(db)["updated"]==0
        item=ROWS[0]
        fp=fingerprint(item["statement"],item["options"])
        qid=db.val("SELECT id FROM questions WHERE fingerprint=?",(fp,))
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps([]),qid))
        assert repair(db)["updated"]==1
        after=db.one("SELECT id,answer,rationales FROM questions WHERE fingerprint=?",(fp,))
        assert after["id"]==qid and after["answer"]==item["answer"]
        assert loads(after["rationales"],[])==item["rationales"]
        # Comentários personalizados já existentes não devem ser sobrescritos.
        custom=["Comentário A","Comentário B","Comentário C","Comentário D"]
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps(custom),qid))
        assert repair(db)["updated"]==0
        assert loads(db.val("SELECT rationales FROM questions WHERE id=?",(qid,)),[])==custom
        db.rollback()


def test_editorial_v60_comentarios_conhecimentos_gerais_preservam_identidade():
    from conteudo.birigui_editorial_v60 import ROWS,repair,seed_editorial_v60_once
    from db import tx,loads,fingerprint,dumps
    assert len(ROWS)==19
    assert seed_editorial_v60_once()["installed"] is False
    with tx() as db:
        for item in ROWS:
            row=db.one("SELECT * FROM questions WHERE fingerprint=?",(fingerprint(item["statement"],item["options"]),))
            assert row and row["answer"]==item["answer"] and row["explanation"]==item["explanation"]
            assert loads(row["options"],[])==item["options"]
            assert loads(row["rationales"],[])==item["rationales"],item["statement"]
            assert len(set(item["rationales"]))==4
        assert repair(db)["updated"]==0
        item=ROWS[0]
        fp=fingerprint(item["statement"],item["options"])
        qid=db.val("SELECT id FROM questions WHERE fingerprint=?",(fp,))
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps([]),qid))
        assert repair(db)["updated"]==1
        after=db.one("SELECT id,answer,rationales FROM questions WHERE fingerprint=?",(fp,))
        assert after["id"]==qid and after["answer"]==item["answer"]
        assert loads(after["rationales"],[])==item["rationales"]
        # Comentários personalizados já existentes não devem ser sobrescritos.
        custom=["Comentário A","Comentário B","Comentário C","Comentário D"]
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps(custom),qid))
        assert repair(db)["updated"]==0
        assert loads(db.val("SELECT rationales FROM questions WHERE id=?",(qid,)),[])==custom
        db.rollback()


def test_editorial_v61_comentarios_governanca_infraestrutura_preservam_identidade():
    from conteudo.birigui_editorial_v61 import ROWS,repair,seed_editorial_v61_once
    from db import tx,loads,fingerprint,dumps
    assert len(ROWS)==68
    assert seed_editorial_v61_once()["installed"] is False
    with tx() as db:
        for item in ROWS:
            row=db.one("SELECT * FROM questions WHERE fingerprint=?",(fingerprint(item["statement"],item["options"]),))
            assert row and row["answer"]==item["answer"] and row["explanation"]==item["explanation"]
            assert loads(row["options"],[])==item["options"]
            assert loads(row["rationales"],[])==item["rationales"],item["statement"]
            assert len(set(item["rationales"]))==4
        assert repair(db)["updated"]==0
        item=ROWS[0]
        fp=fingerprint(item["statement"],item["options"])
        qid=db.val("SELECT id FROM questions WHERE fingerprint=?",(fp,))
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps([]),qid))
        assert repair(db)["updated"]==1
        after=db.one("SELECT id,answer,rationales FROM questions WHERE fingerprint=?",(fp,))
        assert after["id"]==qid and after["answer"]==item["answer"]
        assert loads(after["rationales"],[])==item["rationales"]
        # Comentários personalizados já existentes não devem ser sobrescritos.
        custom=["Comentário A","Comentário B","Comentário C","Comentário D"]
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps(custom),qid))
        assert repair(db)["updated"]==0
        assert loads(db.val("SELECT rationales FROM questions WHERE id=?",(qid,)),[])==custom
        db.rollback()


def test_editorial_v62_comentarios_legislacao_preservam_identidade():
    from conteudo.birigui_editorial_v62 import ROWS,repair,seed_editorial_v62_once
    from db import tx,loads,fingerprint,dumps
    assert len(ROWS)==33
    assert seed_editorial_v62_once()["installed"] is False
    with tx() as db:
        for item in ROWS:
            row=db.one("SELECT * FROM questions WHERE fingerprint=?",(fingerprint(item["statement"],item["options"]),))
            assert row and row["answer"]==item["answer"] and row["explanation"]==item["explanation"]
            assert loads(row["options"],[])==item["options"]
            assert loads(row["rationales"],[])==item["rationales"],item["statement"]
            assert len(set(item["rationales"]))==4
        assert repair(db)["updated"]==0
        item=ROWS[0]
        fp=fingerprint(item["statement"],item["options"])
        qid=db.val("SELECT id FROM questions WHERE fingerprint=?",(fp,))
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps([]),qid))
        assert repair(db)["updated"]==1
        after=db.one("SELECT id,answer,rationales FROM questions WHERE fingerprint=?",(fp,))
        assert after["id"]==qid and after["answer"]==item["answer"]
        assert loads(after["rationales"],[])==item["rationales"]
        # Comentários personalizados já existentes não devem ser sobrescritos.
        custom=["Comentário A","Comentário B","Comentário C","Comentário D"]
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps(custom),qid))
        assert repair(db)["updated"]==0
        assert loads(db.val("SELECT rationales FROM questions WHERE id=?",(qid,)),[])==custom
        db.rollback()


def test_editorial_v63_comentarios_portugues_logico_legado_preservam_identidade():
    from conteudo.birigui_editorial_v63 import ROWS,repair,seed_editorial_v63_once
    from db import tx,loads,fingerprint,dumps
    assert len(ROWS)==66
    assert seed_editorial_v63_once()["installed"] is False
    with tx() as db:
        for item in ROWS:
            row=db.one("SELECT * FROM questions WHERE fingerprint=?",(fingerprint(item["statement"],item["options"]),))
            assert row and row["answer"]==item["answer"] and row["explanation"]==item.get("corrected_explanation",item["explanation"])
            assert loads(row["options"],[])==item["options"]
            assert loads(row["rationales"],[])==item["rationales"],item["statement"]
            assert len(set(item["rationales"]))==4
        assert repair(db)["updated"]==0
        item=next(q for q in ROWS if "corrected_explanation" in q)
        fp=fingerprint(item["statement"],item["options"])
        qid=db.val("SELECT id FROM questions WHERE fingerprint=?",(fp,))
        db.x("UPDATE questions SET rationales=?,explanation=? WHERE id=?",(dumps([]),item["explanation"],qid))
        assert repair(db)["updated"]==1
        assert db.val("SELECT explanation FROM questions WHERE id=?",(qid,))==item["corrected_explanation"]
        assert db.val("SELECT answer FROM questions WHERE id=?",(qid,))==item["answer"]
        item=ROWS[0]
        fp=fingerprint(item["statement"],item["options"])
        qid=db.val("SELECT id FROM questions WHERE fingerprint=?",(fp,))
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps([]),qid))
        assert repair(db)["updated"]==1
        after=db.one("SELECT id,answer,rationales FROM questions WHERE fingerprint=?",(fp,))
        assert after["id"]==qid and after["answer"]==item["answer"]
        assert loads(after["rationales"],[])==item["rationales"]
        # Comentários personalizados já existentes não devem ser sobrescritos.
        custom=["Comentário A","Comentário B","Comentário C","Comentário D"]
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps(custom),qid))
        assert repair(db)["updated"]==0
        assert loads(db.val("SELECT rationales FROM questions WHERE id=?",(qid,)),[])==custom
        db.rollback()


def test_editorial_v64_auditoria_estrutura_questoes():
    from conteudo.birigui_auditoria import question_quality
    from db import dumps

    q={"statement":"Pergunta?", "answer":"B", "options":dumps(["a","b","c","d"]),
       "explanation":"Explicação.", "rationales":dumps(["um","dois","três","quatro"])}
    assert question_quality(q)==(True,True)
    for invalid in ("", "[]", "{}", "json inválido", dumps(["um","dois"]),
                    dumps(["um","dois","três"," "]), dumps(["um","UM ","três","quatro"]),
                    dumps(["um","dois","três",None])):
        assert question_quality({**q,"rationales":invalid})==(True,False)
    assert question_quality({**q,"explanation":" "})==(True,False)
    assert question_quality({**q,"answer":"E"})==(False,False)
    assert question_quality({**q,"options":dumps(["a","A ","c","d"])})==(False,False)
    assert question_quality({**q,"statement":" "})==(False,False)


def test_editorial_v64_auditoria_contagem_real_e_isolamento():
    from conteudo.birigui_auditoria import audit_items
    from conteudo.birigui_access_spec import ROLE
    from db import tx,dumps

    with tx() as db:
        rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",
                   (ROLE,"Prefeitura de Birigui/SP"))
        before=audit_items(db,rid)
        assert before["valid_questions"]==sum(t["questions"] for t in before["inventory"])
        assert before["fully_reasoned_questions"]==sum(t["reasoned"] for t in before["inventory"])
        assert before["incomplete_rationales"]==before["valid_questions"]-before["fully_reasoned_questions"]
        qid=db.val("SELECT q.id FROM role_topics rt JOIN questions q ON q.topic_id=rt.topic_id WHERE rt.role_id=? AND q.kind='multipla' AND q.status='publicada' AND q.answer='B' AND q.rationales NOT IN ('','[]') LIMIT 1",(rid,))
        assert qid
        from conteudo.birigui_auditoria import question_quality
        q=db.one("SELECT statement,answer,options,explanation,rationales FROM questions WHERE id=?",(qid,))
        assert question_quality(q)==(True,True)
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps(["um","dois","três"," "]),qid))
        after=audit_items(db,rid)
        assert after["valid_questions"]==before["valid_questions"]
        assert after["fully_reasoned_questions"]==before["fully_reasoned_questions"]-1
        assert after["incomplete_rationales"]==before["incomplete_rationales"]+1
        db.x("UPDATE questions SET options=? WHERE id=?",(dumps(["a","a","b","c"]),qid))
        after=audit_items(db,rid)
        assert after["valid_questions"]==before["valid_questions"]-1
        assert after["invalid_questions"]==before["invalid_questions"]+1
        db.rollback()


def test_pratica_v30_reforco_36_topicos_prioritarios():
    from conteudo.birigui_pratica_v30 import build,SOURCE
    from conteudo.birigui_pratica_v30_seed import seed_birigui_pratica_v30_once
    from conteudo.birigui_auditoria import audit_items,question_quality
    from conteudo.birigui_access_spec import ROLE
    from db import tx,loads,fingerprint
    rows=build()
    assert len(rows)==len({topic for topic,q in rows})==36
    assert len({q["statement"] for _,q in rows})==36
    assert seed_birigui_pratica_v30_once()["installed"] is False
    with tx() as db:
        rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",
                   (ROLE,"Prefeitura de Birigui/SP"))
        inventory={r["name"]:r for r in audit_items(db,rid)["inventory"]}
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==36
        for topic,q in rows:
            assert topic in inventory and inventory[topic]["questions"]>=3
            assert question_quality(q)==(True,True)
            assert q["rationales"]["ABCD".index(q["answer"])]==q["explanation"]
            saved=db.one("SELECT * FROM questions WHERE fingerprint=?",(fingerprint(q["statement"],q["options"]),))
            assert saved and saved["source"]==SOURCE and saved["answer"]==q["answer"]
            assert saved["topic_id"]==inventory[topic]["id"]
            assert loads(saved["rationales"],[])==q["rationales"]


def test_editorial_v66_corrige_15_justificativas_identificadas():
    from conteudo.birigui_editorial_v66 import ROWS,repair,seed_editorial_v66_once
    from conteudo.birigui_auditoria import audit_items,question_quality
    from conteudo.birigui_access_spec import ROLE
    from db import tx,loads,dumps,fingerprint
    assert len(ROWS)==len({q["fingerprint"] for q in ROWS})==15
    assert seed_editorial_v66_once()["installed"] is False
    with tx() as db:
        for q in ROWS:
            assert fingerprint(q["statement"],q["options"])==q["fingerprint"]
            row=db.one("SELECT * FROM questions WHERE fingerprint=?",(q["fingerprint"],))
            assert row and row["answer"]==q["answer"] and row["explanation"]==q["explanation"]
            assert loads(row["options"],[])==q["options"]
            assert loads(row["rationales"],[])==q["rationales"]
            assert question_quality(row)==(True,True)
        assert repair(db)["updated"]==0
        rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",
                   (ROLE,"Prefeitura de Birigui/SP"))
        audit=audit_items(db,rid)
        assert audit["incomplete_rationales"]==0 and audit["invalid_questions"]==0
        q=ROWS[0]
        qid=db.val("SELECT id FROM questions WHERE fingerprint=?",(q["fingerprint"],))
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps(q["old_rationales"]),qid))
        assert repair(db)["updated"]==1
        assert loads(db.val("SELECT rationales FROM questions WHERE id=?",(qid,)),[])==q["rationales"]
        assert db.val("SELECT answer FROM questions WHERE id=?",(qid,))==q["answer"]
        custom=["Comentário personalizado A","Comentário personalizado B","Comentário personalizado C","Comentário personalizado D"]
        db.x("UPDATE questions SET rationales=? WHERE id=?",(dumps(custom),qid))
        assert repair(db)["updated"]==0
        assert loads(db.val("SELECT rationales FROM questions WHERE id=?",(qid,)),[])==custom
        db.rollback()


def test_v67_baseline_estrutural_birigui_sem_exigir_expansao():
    from conteudo.birigui_auditoria import audit_items,baseline_readiness
    from conteudo.birigui_access_spec import ROLE
    from db import tx
    with tx() as db:
        rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",
                   (ROLE,"Prefeitura de Birigui/SP"))
        audit=audit_items(db,rid)
    result=audit["readiness"]
    assert result["structurally_ready"],result["blocking"]
    assert len(result["checks"])==9 and all(result["checks"].values())
    sample = {**audit["inventory"][0], "questions":3, "source_checked":False}
    expansion = baseline_readiness({**audit,"inventory":[sample]})
    assert expansion["structurally_ready"]
    assert expansion["topics_under_5"]==1 and expansion["topics_under_15"]==1
    assert expansion["lessons_without_source_review"]==1
    assert "não atesta correção factual" in result["notice"]
    assert audit["valid_questions"]>=2131
    assert baseline_readiness({**audit,"invalid_questions":1})["blocking"]==["questoes_validas"]
    assert baseline_readiness({**audit,"incomplete_rationales":1})["blocking"]==["justificativas_completas"]
    assert not baseline_readiness({**audit,"inventory":[]})["structurally_ready"]
    assert not baseline_readiness({**audit,"inventory":[{**audit["inventory"][0],"questions":2}]})["structurally_ready"]


def test_v69_revisao_didatica_24_aulas_preserva_conteudo():
    from conteudo.aulas_clareza_v69 import PATCHES,repair,seed_clarity_v69_once
    from db import tx
    assert len(PATCHES)==len({p["title"] for p in PATCHES})==24
    assert seed_clarity_v69_once()["installed"] is False
    with tx() as db:
        for p in PATCHES:
            row=db.one("""SELECT l.id,l.body FROM lessons l JOIN topics t ON t.id=l.topic_id
                           JOIN subjects s ON s.id=t.subject_id WHERE t.name=? AND s.name=? AND l.status='publicado'""",
                       (p["title"],p["subject"]))
            assert row and row["body"].count(p["new"])==1,p["title"]
            assert "## Para que serve" in row["body"] and "## Resumo para revisar" in row["body"]
            assert p["old"] not in row["body"]
        assert repair(db)["updated"]==0
        p=PATCHES[0]
        row=db.one("""SELECT l.id,l.body FROM lessons l JOIN topics t ON t.id=l.topic_id
                      JOIN subjects s ON s.id=t.subject_id WHERE t.name=? AND s.name=?""",(p["title"],p["subject"]))
        original=row["body"].replace(p["new"],p["old"],1)
        db.x("UPDATE lessons SET body=? WHERE id=?",(original,row["id"]))
        assert repair(db)["updated"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(row["id"],))==row["body"]
        customized=original.replace(p["old"],"Explicação personalizada pelo editor.",1)
        db.x("UPDATE lessons SET body=? WHERE id=?",(customized,row["id"]))
        assert repair(db)["updated"]==0
        assert db.val("SELECT body FROM lessons WHERE id=?",(row["id"],))==customized
        db.rollback()


def test_v70_portugues_revisao_didatica_toda_trilha():
    from conteudo.portugues_clareza_v70 import PATCHES,repair,seed_portugues_clareza_v70_once
    from conteudo.birigui_access_spec import ROLE
    from db import tx
    assert len(PATCHES)==len({p["title"] for p in PATCHES})==39
    assert seed_portugues_clareza_v70_once()["installed"] is False
    with tx() as db:
        rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",
                   (ROLE,"Prefeitura de Birigui/SP"))
        rows=db.q("""SELECT t.name,l.id,l.body FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
                     JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id
                     WHERE rt.role_id=? AND s.name='Língua Portuguesa' AND l.status='publicado'""",(rid,))
        # Exercita a revisão V70 em seu estado original, antes da reescrita integral V73.
        from conteudo.portugues_iniciantes_v73 import PATCHES as BEGINNER
        prior={p["title"]:p for p in BEGINNER}
        by_title={r["name"]:dict(r) for r in rows}
        for title,p in prior.items():
            row=by_title[title]
            assert row["body"]==p["new"],title
            db.x("UPDATE lessons SET body=? WHERE id=?",(p["old"],row["id"]))
            row["body"]=p["old"]
        assert set(by_title)=={p["title"] for p in PATCHES}
        for p in PATCHES:
            row=by_title[p["title"]]
            assert row["body"].count(p["new"])==1,p["title"]
            assert p["old"] not in row["body"],p["title"]
            assert len(p["new"])>=250 and "\n\n" in p["new"]
        stats=repair(db)
        assert stats=={"updated":0,"already_reviewed":39,"missing_or_changed":0}
        p=PATCHES[0]
        row=by_title[p["title"]]
        original=row["body"].replace(p["new"],p["old"],1)
        db.x("UPDATE lessons SET body=? WHERE id=?",(original,row["id"]))
        assert repair(db)["updated"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(row["id"],))==row["body"]
        customized=original.replace(p["old"],"Explicação personalizada pelo professor.",1)
        db.x("UPDATE lessons SET body=? WHERE id=?",(customized,row["id"]))
        assert repair(db)["missing_or_changed"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(row["id"],))==customized
        db.rollback()


def test_v71_matematica_revisao_didatica_toda_trilha():
    from conteudo.matematica_clareza_v71 import PATCHES,repair,seed_matematica_clareza_v71_once
    from conteudo.birigui_access_spec import ROLE
    from db import tx
    assert len(PATCHES)==len({p["title"] for p in PATCHES})==50
    assert seed_matematica_clareza_v71_once()["installed"] is False
    with tx() as db:
        rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",
                   (ROLE,"Prefeitura de Birigui/SP"))
        rows=db.q("""SELECT t.name,l.id,l.body FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
                     JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id
                     WHERE rt.role_id=? AND s.name='Raciocínio Lógico' AND l.status='publicado'""",(rid,))
        by_title={r["name"]:r for r in rows}
        assert set(by_title)=={p["title"] for p in PATCHES}
        for p in PATCHES:
            row=by_title[p["title"]]
            assert row["body"].count(p["new"])==1,p["title"]
            assert p["old"] not in row["body"],p["title"]
            assert len(p["new"])>=250 and "\n\n" in p["new"]
        stats=repair(db)
        assert stats=={"updated":0,"already_reviewed":50,"missing_or_changed":0}
        p=PATCHES[0]
        row=by_title[p["title"]]
        original=row["body"].replace(p["new"],p["old"],1)
        db.x("UPDATE lessons SET body=? WHERE id=?",(original,row["id"]))
        assert repair(db)["updated"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(row["id"],))==row["body"]
        customized=original.replace(p["old"],"Explicação personalizada pelo professor.",1)
        db.x("UPDATE lessons SET body=? WHERE id=?",(customized,row["id"]))
        assert repair(db)["missing_or_changed"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(row["id"],))==customized
        db.rollback()


def test_v72_gerais_revisao_didatica_toda_trilha():
    from conteudo.gerais_clareza_v72 import PATCHES,repair,seed_gerais_clareza_v72_once
    from conteudo.birigui_access_spec import ROLE
    from db import tx
    assert len(PATCHES)==len({p["title"] for p in PATCHES})==19
    assert seed_gerais_clareza_v72_once()["installed"] is False
    with tx() as db:
        rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",
                   (ROLE,"Prefeitura de Birigui/SP"))
        rows=db.q("""SELECT t.name,l.id,l.body FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
                     JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id
                     WHERE rt.role_id=? AND s.name='Conhecimentos Gerais' AND l.status='publicado'""",(rid,))
        by_title={r["name"]:r for r in rows}
        assert set(by_title)=={p["title"] for p in PATCHES}
        for p in PATCHES:
            row=by_title[p["title"]]
            assert row["body"].count(p["new"])==1,p["title"]
            assert p["old"] not in row["body"],p["title"]
            assert len(p["new"])>=219 and "\n\n" in p["new"]
        stats=repair(db)
        assert stats=={"updated":0,"already_reviewed":19,"missing_or_changed":0}
        p=PATCHES[0]
        row=by_title[p["title"]]
        original=row["body"].replace(p["new"],p["old"],1)
        db.x("UPDATE lessons SET body=? WHERE id=?",(original,row["id"]))
        assert repair(db)["updated"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(row["id"],))==row["body"]
        customized=original.replace(p["old"],"Explicação personalizada pelo professor.",1)
        db.x("UPDATE lessons SET body=? WHERE id=?",(customized,row["id"]))
        assert repair(db)["missing_or_changed"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(row["id"],))==customized
        db.rollback()


def test_v73_aulas_iniciais_portugues_do_zero():
    from conteudo.portugues_iniciantes_v73 import PATCHES,repair,seed_portugues_iniciantes_v73_once
    from db import tx
    assert len(PATCHES)==2
    assert seed_portugues_iniciantes_v73_once()["installed"] is False
    with tx() as db:
        for p in PATCHES:
            row=db.one("""SELECT l.id,l.body FROM lessons l JOIN topics t ON t.id=l.topic_id
                       JOIN subjects s ON s.id=t.subject_id
                       WHERE t.name=? AND s.name='Língua Portuguesa' AND l.status='publicado'""",(p["title"],))
            assert row and row["body"]==p["new"],p["title"]
            assert "### 1. Comece aqui:" in row["body"]
            assert "## Exemplo resolvido" in row["body"] and "## Resumo para revisar" in row["body"]
        assert repair(db)=={"updated":0,"already_reviewed":2,"missing_or_changed":0}
        p=PATCHES[0]
        lid=db.val("SELECT l.id FROM lessons l JOIN topics t ON t.id=l.topic_id WHERE t.name=?",(p["title"],))
        db.x("UPDATE lessons SET body=? WHERE id=?",(p["old"],lid))
        assert repair(db)["updated"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(lid,))==p["new"]
        db.x("UPDATE lessons SET body=? WHERE id=?",("Texto personalizado pelo professor.",lid))
        assert repair(db)["missing_or_changed"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(lid,))=="Texto personalizado pelo professor."
        db.rollback()


def test_v74_portugues_iniciante_em_todas_as_aulas():
    from conteudo.portugues_iniciantes_v74 import PATCHES,repair,seed_portugues_iniciantes_v74_once
    from conteudo.portugues_iniciantes_v73 import PATCHES as FIRST
    from conteudo.portugues_clareza_v70 import PATCHES as ALL
    from db import tx
    assert len(PATCHES)==37
    assert {p["title"] for p in PATCHES+FIRST}=={p["title"] for p in ALL}
    assert seed_portugues_iniciantes_v74_once()["installed"] is False
    with tx() as db:
        for p in PATCHES:
            row=db.one("""SELECT l.id,l.body FROM lessons l JOIN topics t ON t.id=l.topic_id
                           JOIN subjects s ON s.id=t.subject_id
                           WHERE t.name=? AND s.name='Língua Portuguesa' AND l.status='publicado'""",(p["title"],))
            assert row and row["body"].startswith(p["prefix"]),p["title"]
            assert row["body"].count(p["anchor"])==1,p["title"]
            assert row["body"].count("### 1. Comece aqui:")==1
            assert "**Pergunta:**" in p["prefix"] and "**Confira:**" in p["prefix"]
        assert repair(db)=={"updated":0,"already_reviewed":37,"missing_or_changed":0}
        p=PATCHES[0]
        row=db.one("""SELECT l.id,l.body FROM lessons l JOIN topics t ON t.id=l.topic_id
                       JOIN subjects s ON s.id=t.subject_id WHERE t.name=? AND s.name='Língua Portuguesa'""",(p["title"],))
        original=row["body"][len(p["prefix"]):]
        db.x("UPDATE lessons SET body=? WHERE id=?",(original,row["id"]))
        assert repair(db)["updated"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(row["id"],))==row["body"]
        customized=original.replace(p["anchor"],"Texto personalizado pelo professor.",1)
        db.x("UPDATE lessons SET body=? WHERE id=?",(customized,row["id"]))
        assert repair(db)["missing_or_changed"]==1
        assert db.val("SELECT body FROM lessons WHERE id=?",(row["id"],))==customized
        db.rollback()


if __name__ == "__main__":
    import inspect

    fns = [(n, f) for n, f in globals().items() if n.startswith("test_") and inspect.isfunction(f)]
    for n, f in fns:
        f()
        print("ok", n)
    print(f"{len(fns)} testes passaram")
