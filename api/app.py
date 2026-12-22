"""Estuda — plataforma de preparação para concursos.

Executar localmente:  python app.py   (abre em http://localhost:8000)
Produção:            gunicorn -w 2 -k gthread --threads 8 -b 0.0.0.0:$PORT app:app
"""
from __future__ import annotations

import os

from flask import Flask, jsonify, request, send_from_directory
from werkzeug.exceptions import HTTPException

import ai
from auth import ApiError, secret_key, check_password, clear_rate, current_user, hash_password, login_required, make_token, rate_limit
from db import close_cached, now, tx
from schema import migrate
from version import APP_SECRET_MIN_LENGTH, VERSION, EDITORIAL_REVISION

STATIC_DIR = os.getenv("STATIC_DIR", os.path.join(os.path.dirname(__file__), "..", "web", "dist"))


def create_app() -> Flask:
    app = Flask(__name__, static_folder=None)
    app.config["SECRET_FROM_ENV"] = len(os.getenv("APP_SECRET", "")) >= APP_SECRET_MIN_LENGTH
    if not app.config["SECRET_FROM_ENV"]:
        print(f"AVISO: defina APP_SECRET ({APP_SECRET_MIN_LENGTH}+ caracteres). Sem ela, todos saem da conta a cada reinício.", flush=True)
    secret_key()  # gera antes dos workers se APP_SECRET faltar, para todos usarem a mesma chave
    app.config["MAX_CONTENT_LENGTH"] = int(os.getenv("MAX_UPLOAD_MB", "40")) * 1024 * 1024

    with tx() as db:
        migrate(db)
    if os.getenv("SEED_ON_START", "1") == "1":
        from conteudo.loader import seed_if_empty, seed_expansion_once, seed_extensive_once

        seed_if_empty()
        # Trilha extra usa o schema estuda já configurado e somente insere
        # o que falta. A transação é revertida por inteiro se ocorrer erro.
        seed_expansion_once()
        seed_extensive_once()
        from conteudo.birigui_access_seed import seed_birigui_access_once
        seed_birigui_access_once()
        from conteudo.birigui_access_casos_seed import seed_cases_once
        seed_cases_once()
        from conteudo.birigui_access_casos_ii_seed import seed_cases_ii_once
        seed_cases_ii_once()
        from conteudo.birigui_lacunas_ti_seed import seed_lacunas_once
        seed_lacunas_once()
        from conteudo.flashcards_extra_seed import seed_flashcards_extra_once
        seed_flashcards_extra_once()
        from conteudo.flashcards_v2_seed import seed_flashcards_v2_once
        flashcards_v2 = seed_flashcards_v2_once()
        if flashcards_v2["installed"]:
            print(f"Flashcards Birigui v2: +{flashcards_v2['added']} novos; total publicado={flashcards_v2['total_birigui']}", flush=True)
        from conteudo.flashcards_v3_seed import seed_flashcards_v3_once
        flashcards_v3 = seed_flashcards_v3_once()
        if flashcards_v3["installed"]:
            print(f"Flashcards Birigui v3: +{flashcards_v3['added']} novos; total publicado={flashcards_v3['total_birigui']}", flush=True)
    from conteudo.migracao_editorial import migrate_editorial_once
    migrate_editorial_once()
    if os.getenv("SEED_ON_START", "1") == "1":
        from conteudo.pmsp_2027_seed import seed_pmsp_once
        pmsp = seed_pmsp_once()
        if pmsp["installed"]:
            print(f"PM-SP: {pmsp}", flush=True)
        from conteudo.pmsp_2027_deep import seed_pmsp_deep_once
        deep=seed_pmsp_deep_once()
        if deep["installed"]:
            print(f"PM-SP aprofundamento: {deep}",flush=True)
        from conteudo.birigui_pratica_seed import seed_birigui_pratica_once
        practice=seed_birigui_pratica_once()
        if practice["installed"]:
            print(f"Birigui prática v1: {practice}",flush=True)
        from conteudo.birigui_atualidades_v1 import seed_birigui_atualidades_once
        current=seed_birigui_atualidades_once()
        if current["installed"]:
            print(f"Birigui atualidades v1: {current}",flush=True)
        from conteudo.birigui_pratica_v2_seed import seed_birigui_pratica_v2_once
        practice_v2=seed_birigui_pratica_v2_once()
        if practice_v2["installed"]:
            print(f"Birigui prática v2: {practice_v2}",flush=True)
        from conteudo.birigui_pratica_v3_seed import seed_birigui_pratica_v3_once
        practice_v3=seed_birigui_pratica_v3_once()
        if practice_v3["installed"]:
            print(f"Birigui prática v3: {practice_v3}",flush=True)
        from conteudo.birigui_pratica_v4_seed import seed_birigui_pratica_v4_once
        practice_v4=seed_birigui_pratica_v4_once()
        if practice_v4["installed"]:
            print(f"Birigui prática v4: {practice_v4}",flush=True)
        from conteudo.birigui_pratica_v5_seed import seed_birigui_pratica_v5_once
        practice_v5=seed_birigui_pratica_v5_once()
        if practice_v5["installed"]:
            print(f"Birigui prática v5: {practice_v5}",flush=True)
        from conteudo.birigui_pratica_v6_seed import seed_birigui_pratica_v6_once
        practice_v6=seed_birigui_pratica_v6_once()
        if practice_v6["installed"]:
            print(f"Birigui prática v6: {practice_v6}",flush=True)
        from conteudo.birigui_pratica_v7_seed import seed_birigui_pratica_v7_once
        practice_v7=seed_birigui_pratica_v7_once()
        if practice_v7["installed"]:
            print(f"Birigui prática v7: {practice_v7}",flush=True)
        from conteudo.birigui_pratica_v8_seed import seed_birigui_pratica_v8_once
        practice_v8=seed_birigui_pratica_v8_once()
        if practice_v8["installed"]:
            print(f"Birigui prática v8: {practice_v8}",flush=True)
        from conteudo.birigui_pratica_v9_seed import seed_birigui_pratica_v9_once
        practice_v9=seed_birigui_pratica_v9_once()
        if practice_v9["installed"]:
            print(f"Birigui prática v9: {practice_v9}",flush=True)
        from conteudo.birigui_pratica_v10_seed import seed_birigui_pratica_v10_once
        practice_v10=seed_birigui_pratica_v10_once()
        if practice_v10["installed"]:
            print(f"Birigui prática v10: {practice_v10}",flush=True)
        from conteudo.aulas_math_precision_seed import seed_math_precision_once
        math_precision=seed_math_precision_once()
        if math_precision["installed"]:
            print(f"Precisão matemática: {math_precision}",flush=True)
        from conteudo.birigui_pratica_v11_seed import seed_birigui_pratica_v11_once
        practice_v11=seed_birigui_pratica_v11_once()
        if practice_v11["installed"]:
            print(f"Birigui prática v11: {practice_v11}",flush=True)
        from conteudo.birigui_pratica_v12_seed import seed_birigui_pratica_v12_once
        practice_v12=seed_birigui_pratica_v12_once()
        if practice_v12["installed"]:
            print(f"Birigui prática v12: {practice_v12}",flush=True)
        from conteudo.birigui_pratica_v13_seed import seed_birigui_pratica_v13_once
        practice_v13=seed_birigui_pratica_v13_once()
        if practice_v13["installed"]:
            print(f"Birigui prática v13: {practice_v13}",flush=True)
        from conteudo.birigui_pratica_v14_seed import seed_birigui_pratica_v14_once
        practice_v14=seed_birigui_pratica_v14_once()
        if practice_v14["installed"]:
            print(f"Birigui prática v14: {practice_v14}",flush=True)
        from conteudo.birigui_pratica_v15_seed import seed_birigui_pratica_v15_once
        practice_v15=seed_birigui_pratica_v15_once()
        if practice_v15["installed"]:
            print(f"Birigui prática v15: {practice_v15}",flush=True)
        from conteudo.birigui_lacunas_ti_v2_seed import seed_lacunas_v2_once
        lacunas_v2=seed_lacunas_v2_once()
        if lacunas_v2["installed"]:
            print(f"Birigui lacunas v2: {lacunas_v2}",flush=True)
        from conteudo.birigui_pratica_v16_seed import seed_birigui_pratica_v16_once
        practice_v16=seed_birigui_pratica_v16_once()
        if practice_v16["installed"]:
            print(f"Birigui prática v16: {practice_v16}",flush=True)
        from conteudo.birigui_pratica_v17_seed import seed_birigui_pratica_v17_once
        practice_v17=seed_birigui_pratica_v17_once()
        if practice_v17["installed"]:
            print(f"Birigui prática v17: {practice_v17}",flush=True)
        from conteudo.birigui_pratica_v18_seed import seed_birigui_pratica_v18_once
        practice_v18=seed_birigui_pratica_v18_once()
        if practice_v18["installed"]:
            print(f"Birigui prática v18: {practice_v18}",flush=True)
        from conteudo.birigui_pratica_v19_seed import seed_birigui_pratica_v19_once
        practice_v19=seed_birigui_pratica_v19_once()
        if practice_v19["installed"]:
            print(f"Birigui prática v19: {practice_v19}",flush=True)
        from conteudo.birigui_editorial_v38 import seed_editorial_v38_once
        editorial_v38=seed_editorial_v38_once()
        if editorial_v38["installed"]:
            print(f"Birigui editorial v38: {editorial_v38}",flush=True)
        from conteudo.birigui_pratica_v20_seed import seed_birigui_pratica_v20_once
        practice_v20=seed_birigui_pratica_v20_once()
        if practice_v20["installed"]:
            print(f"Birigui prática v20: {practice_v20}",flush=True)
        from conteudo.birigui_pratica_v21_seed import seed_birigui_pratica_v21_once
        practice_v21=seed_birigui_pratica_v21_once()
        if practice_v21["installed"]:
            print(f"Birigui prática v21: {practice_v21}",flush=True)
        from conteudo.birigui_pratica_v22_seed import seed_birigui_pratica_v22_once
        practice_v22=seed_birigui_pratica_v22_once()
        if practice_v22["installed"]:
            print(f"Birigui prática v22: {practice_v22}",flush=True)
        from conteudo.birigui_pratica_v23_seed import seed_birigui_pratica_v23_once
        practice_v23=seed_birigui_pratica_v23_once()
        if practice_v23["installed"]:
            print(f"Birigui prática v23: {practice_v23}",flush=True)
        from conteudo.birigui_pratica_v22_seed import seed_birigui_pratica_v22_repair_once
        practice_v22_repair=seed_birigui_pratica_v22_repair_once()
        if practice_v22_repair["installed"]:
            print(f"Birigui correção v22: {practice_v22_repair}",flush=True)
        from conteudo.birigui_pratica_v24_seed import seed_birigui_pratica_v24_once
        practice_v24=seed_birigui_pratica_v24_once()
        if practice_v24["installed"]:
            print(f"Birigui prática v24: {practice_v24}",flush=True)
        from conteudo.birigui_pratica_v25_seed import seed_birigui_pratica_v25_once
        practice_v25=seed_birigui_pratica_v25_once()
        if practice_v25["installed"]:
            print(f"Birigui prática v25: {practice_v25}",flush=True)
        from conteudo.birigui_pratica_v26_seed import seed_birigui_pratica_v26_once
        practice_v26=seed_birigui_pratica_v26_once()
        if practice_v26["installed"]:
            print(f"Birigui prática v26: {practice_v26}",flush=True)
        from conteudo.birigui_pratica_v27_seed import seed_birigui_pratica_v27_once
        practice_v27=seed_birigui_pratica_v27_once()
        if practice_v27["installed"]:
            print(f"Birigui prática v27: {practice_v27}",flush=True)
        from conteudo.birigui_pratica_v28_seed import seed_birigui_pratica_v28_once
        practice_v28=seed_birigui_pratica_v28_once()
        if practice_v28["installed"]:
            print(f"Birigui prática v28: {practice_v28}",flush=True)
        from conteudo.birigui_pratica_v29_seed import seed_birigui_pratica_v29_once
        practice_v29=seed_birigui_pratica_v29_once()
        if practice_v29["installed"]:
            print(f"Birigui prática v29: {practice_v29}",flush=True)
        from conteudo.birigui_editorial_v56 import seed_editorial_v56_once
        editorial_v56=seed_editorial_v56_once()
        if editorial_v56["installed"]:
            print(f"Birigui revisão v56: {editorial_v56}",flush=True)
        from conteudo.birigui_editorial_v57 import seed_editorial_v57_once
        editorial_v57=seed_editorial_v57_once()
        if editorial_v57["installed"]:
            print(f"Birigui revisão v57: {editorial_v57}",flush=True)
        from conteudo.birigui_editorial_v58 import seed_editorial_v58_once
        editorial_v58=seed_editorial_v58_once()
        if editorial_v58["installed"]:
            print(f"Birigui revisão v58: {editorial_v58}",flush=True)
        from conteudo.birigui_editorial_v59 import seed_editorial_v59_once
        editorial_v59=seed_editorial_v59_once()
        if editorial_v59["installed"]:
            print(f"Birigui revisão v59: {editorial_v59}",flush=True)
        from conteudo.birigui_editorial_v60 import seed_editorial_v60_once
        editorial_v60=seed_editorial_v60_once()
        if editorial_v60["installed"]:
            print(f"Birigui revisão v60: {editorial_v60}",flush=True)
        from conteudo.birigui_editorial_v61 import seed_editorial_v61_once
        editorial_v61=seed_editorial_v61_once()
        if editorial_v61["installed"]:
            print(f"Birigui revisão v61: {editorial_v61}",flush=True)
        from conteudo.birigui_editorial_v62 import seed_editorial_v62_once
        editorial_v62=seed_editorial_v62_once()
        if editorial_v62["installed"]:
            print(f"Birigui revisão v62: {editorial_v62}",flush=True)
        from conteudo.birigui_editorial_v63 import seed_editorial_v63_once
        editorial_v63=seed_editorial_v63_once()
        if editorial_v63["installed"]:
            print(f"Birigui revisão v63: {editorial_v63}",flush=True)
        from conteudo.birigui_pratica_v30_seed import seed_birigui_pratica_v30_once
        practice_v30=seed_birigui_pratica_v30_once()
        if practice_v30["installed"]:
            print(f"Birigui prática v30: {practice_v30}",flush=True)
        from conteudo.birigui_editorial_v66 import seed_editorial_v66_once
        editorial_v66=seed_editorial_v66_once()
        if editorial_v66["installed"]:
            print(f"Birigui revisão v66: {editorial_v66}",flush=True)
        from conteudo.aulas_clareza_v69 import seed_clarity_v69_once
        clarity_v69=seed_clarity_v69_once()
        if clarity_v69["installed"]:
            print(f"Birigui clareza v69: {clarity_v69}",flush=True)
        from conteudo.portugues_clareza_v70 import seed_portugues_clareza_v70_once
        portugues_v70=seed_portugues_clareza_v70_once()
        if portugues_v70["installed"]:
            print(f"Birigui Português v70: {portugues_v70}",flush=True)
        from conteudo.matematica_clareza_v71 import seed_matematica_clareza_v71_once
        matematica_v71=seed_matematica_clareza_v71_once()
        if matematica_v71["installed"]:
            print(f"Birigui Matemática v71: {matematica_v71}",flush=True)
        from conteudo.gerais_clareza_v72 import seed_gerais_clareza_v72_once
        gerais_v72=seed_gerais_clareza_v72_once()
        if gerais_v72["installed"]:
            print(f"Birigui Gerais v72: {gerais_v72}",flush=True)
        from conteudo.portugues_iniciantes_v73 import seed_portugues_iniciantes_v73_once
        iniciantes_v73=seed_portugues_iniciantes_v73_once()
        if iniciantes_v73["installed"]:
            print(f"Birigui iniciantes v73: {iniciantes_v73}",flush=True)
        from conteudo.portugues_iniciantes_v74 import seed_portugues_iniciantes_v74_once
        iniciantes_v74=seed_portugues_iniciantes_v74_once()
        if iniciantes_v74["installed"]:
            print(f"Birigui iniciantes v74: {iniciantes_v74}",flush=True)
        from conteudo.access_reforco_v76 import seed_access_reforco_v76_once
        access_v76=seed_access_reforco_v76_once()
        if access_v76["installed"]:
            print(f"Birigui revisão ACCESS v76: {access_v76}",flush=True)
        from conteudo.access_reforco_v77 import seed_access_reforco_v77_once
        access_v77=seed_access_reforco_v77_once()
        if access_v77["installed"]:
            print(f"Birigui revisão ACCESS V77: {access_v77}",flush=True)
        from conteudo.access_pratica_v78 import seed_access_pratica_v78_once
        access_v78=seed_access_pratica_v78_once()
        if access_v78["installed"]:
            print(f"Birigui prática ACCESS V78: {access_v78}",flush=True)
        from conteudo.access_casos_v82 import seed_access_casos_v82_once
        access_v82=seed_access_casos_v82_once()
        if access_v82["installed"]:
            print(f"Birigui aplicação ACCESS V82: {access_v82}",flush=True)
        from conteudo.access_casos_v83 import seed_access_casos_v83_once
        access_v83=seed_access_casos_v83_once()
        if access_v83["installed"]:
            print(f"Birigui aplicação ACCESS V83: {access_v83}",flush=True)
        from conteudo.access_casos_v84 import seed_access_casos_v84_once
        access_v84=seed_access_casos_v84_once()
        if access_v84["installed"]:
            print(f"Birigui aplicação ACCESS V84: {access_v84}",flush=True)
        from conteudo.access_casos_v85 import seed_access_casos_v85_once
        access_v85=seed_access_casos_v85_once()
        if access_v85["installed"]:
            print(f"Birigui aplicação ACCESS V85: {access_v85}",flush=True)
        from conteudo.petrobras_base_comum import seed_petrobras_base_once
        petrobras=seed_petrobras_base_once()
        if petrobras["installed"]:
            print(f"Petrobras base comum provisória: {petrobras}",flush=True)
        from conteudo.petrobras_ti_integrado import seed_petrobras_ti_integrado_once
        ti_integrado=seed_petrobras_ti_integrado_once()
        if ti_integrado["installed"]:
            print(f"TI integrada Birigui/Petrobras V91: {ti_integrado}",flush=True)

    close_cached()  # com --preload, o processo principal não deve repassar a conexão aos workers

    from api_admin import bp as admin_bp
    from api_edital import bp as edital_bp
    from api_learning import bp as learning_bp
    from api_study import bp as study_bp
    from api_discovery import bp as discovery_bp
    from api_birigui import bp as birigui_bp
    from api_associacoes import bp as associacoes_bp
    from api_provas_access import bp as provas_access_bp

    app.register_blueprint(study_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(edital_bp)
    app.register_blueprint(learning_bp)
    app.register_blueprint(discovery_bp)
    app.register_blueprint(birigui_bp)
    app.register_blueprint(associacoes_bp)
    app.register_blueprint(provas_access_bp)

    @app.errorhandler(ApiError)
    def api_error(e: ApiError):
        return jsonify({"error": e.message}), e.status

    @app.errorhandler(HTTPException)
    def http_error(e: HTTPException):
        if request.path.startswith("/api/"):
            msg = {404: "Não encontrado.", 405: "Método não permitido.", 413: "Arquivo grande demais."}.get(e.code, e.description)
            return jsonify({"error": msg}), e.code
        return e

    @app.errorhandler(Exception)
    def unexpected(e: Exception):
        app.logger.exception("Erro inesperado")
        return jsonify({"error": "Algo deu errado no servidor. Tente de novo; se continuar, veja os logs."}), 500

    @app.after_request
    def headers(resp):
        resp.headers.setdefault("X-Content-Type-Options", "nosniff")
        resp.headers.setdefault("Referrer-Policy", "same-origin")
        if request.path.startswith("/api/"):
            resp.headers["Cache-Control"] = "no-store"
        return resp

    @app.get("/api/health")
    def health():
        """Verifica conexão, esquema e contagens, sem retornar credenciais."""
        try:
            with tx() as db:
                counts = {name: db.val(f"SELECT COUNT(*) FROM {name}", (), 0)
                          for name in ("users", "exams", "roles", "topics", "lessons", "questions", "flashcards")}
            import db as dbmod
            from conteudo.migracao_editorial import EDITORIAL_MIGRATION
            with tx() as db:
                migrated_count = db.val(
                    "SELECT COUNT(*) FROM lessons WHERE body LIKE ?",
                    ("%## Aprofundamento%",), 0)
                migration_ok = bool(db.one(
                    "SELECT version FROM schema_migrations WHERE version=?",
                    (EDITORIAL_MIGRATION,)))
            return {"ok": True, "version": VERSION,
                    "editorial": {"revision": EDITORIAL_REVISION,
                                  "supplements": migrated_count,
                                  "storage": "database", "migration_applied": migration_ok},
                    "database": "postgres" if dbmod.is_postgres() else "sqlite",
                    "schema": dbmod.pg_schema() if dbmod.is_postgres() else None,
                    "counts": counts, "ai": ai.status()["enabled"],
                    "secret_ok": app.config["SECRET_FROM_ENV"]}
        except Exception as exc:
            app.logger.exception("Falha no health")
            return jsonify({"ok": False, "version": VERSION,
                            "error": type(exc).__name__}), 503

    @app.get("/api/config")
    def config():
        with tx() as db:
            has_users = bool(db.val("SELECT COUNT(*) FROM users", (), 0))
        return {"ai": ai.status(), "has_users": has_users,
                "signup": os.getenv("ALLOW_SIGNUP", "1") == "1" or not has_users}

    @app.post("/api/auth/register")
    def register():
        body = request.get_json(force=True, silent=True) or {}
        name = str(body.get("name", "")).strip()[:80]
        email = str(body.get("email", "")).strip().lower()[:160]
        password = str(body.get("password", ""))
        rate_limit("reg:" + (request.remote_addr or ""), 20, 3600)
        if not name or "@" not in email or len(password) < 8:
            raise ApiError(400, "Informe nome, um e-mail válido e uma senha com pelo menos 8 caracteres.")
        with tx() as db:
            first = not db.val("SELECT COUNT(*) FROM users", (), 0)
            admin_email = os.getenv("ADMIN_EMAIL", "").strip().lower()
            if admin_email:
                # Com ADMIN_EMAIL definido, só esse e-mail vira administrador (protege o site recém-publicado).
                first = email == admin_email and not db.one("SELECT id FROM users WHERE is_admin=1")
            if not first and os.getenv("ALLOW_SIGNUP", "1") != "1":
                raise ApiError(403, "Novos cadastros estão fechados. Peça acesso ao administrador.")
            if db.one("SELECT id FROM users WHERE email=?", (email,)):
                raise ApiError(409, "Já existe uma conta com esse e-mail. Entre com sua senha.")
            uid = db.insert("users", {"email": email, "name": name, "password_hash": hash_password(password),
                                      "is_admin": 1 if first else 0, "created_at": now()})
        return {"token": make_token(uid), "user": {"id": uid, "name": name, "email": email, "is_admin": first}}

    @app.post("/api/auth/login")
    def login():
        body = request.get_json(force=True, silent=True) or {}
        email = str(body.get("email", "")).strip().lower()
        key = "login:" + (request.remote_addr or "") + email
        rate_limit(key)
        with tx() as db:
            user = db.one("SELECT * FROM users WHERE email=?", (email,))
        if not user or not check_password(str(body.get("password", "")), user["password_hash"]):
            raise ApiError(401, "E-mail ou senha incorretos.")
        clear_rate(key)
        return {"token": make_token(user["id"]),
                "user": {"id": user["id"], "name": user["name"], "email": user["email"], "is_admin": bool(user["is_admin"])}}

    @app.get("/api/me")
    @login_required
    def me():
        user = current_user()
        with tx() as db:
            enrollments = db.q(
                """SELECT e.id, e.role_id, e.exam_date, e.minutes_per_day, e.active, r.name AS role, r.question_style,
                          x.org, x.name AS exam, x.banca
                   FROM enrollments e JOIN roles r ON r.id=e.role_id JOIN exams x ON x.id=r.exam_id
                   WHERE e.user_id=? ORDER BY e.active DESC, e.id DESC""",
                (user["id"],),
            )
        return {"user": {**user, "is_admin": bool(user["is_admin"])}, "enrollments": enrollments,
                "active": next((e for e in enrollments if e["active"]), None), "ai": ai.status()}

    # Front-end (build do Vite) servido pelo mesmo processo: um só endereço, um só deploy.
    @app.get("/")
    @app.get("/<path:path>")
    def spa(path: str = ""):
        if path.startswith("api/"):
            raise ApiError(404, "Não encontrado.")
        full = os.path.join(STATIC_DIR, path)
        if path and os.path.isfile(full):
            resp = send_from_directory(STATIC_DIR, path)
            if path.startswith("assets/"):
                resp.headers["Cache-Control"] = "public, max-age=31536000, immutable"
            return resp
        if not os.path.isfile(os.path.join(STATIC_DIR, "index.html")):
            return ("Interface não compilada. Rode 'npm run build' em web/ ou use o Docker.", 503)
        resp = send_from_directory(STATIC_DIR, "index.html")
        resp.headers["Cache-Control"] = "no-cache"
        return resp

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")), debug=os.getenv("FLASK_DEBUG") == "1")
