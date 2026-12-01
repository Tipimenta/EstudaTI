"""Preparação direcionada para Birigui 220/2026 — diagnóstico sem falsas promessas."""
from __future__ import annotations

from datetime import date
from flask import Blueprint, g

from auth import login_required
from db import tx
from conteudo.birigui_access_spec import (
    EDITAL_URL, PUBLICATIONS_URL, ROLE, EXAM_DATE, TIME, OFFICIAL_SECTIONS, TI_SUBJECTS,
)
from conteudo.birigui_access_sim import is_birigui_role
from conteudo.birigui_auditoria import audit_items

bp = Blueprint("birigui", __name__, url_prefix="/api")


@bp.get("/birigui/overview")
@login_required
def overview():
    expected = [
        ("Língua Portuguesa", ["Língua Portuguesa"]),
        ("Raciocínio Lógico e Matemático", ["Raciocínio Lógico"]),
        ("Conhecimentos Gerais", ["Conhecimentos Gerais"]),
        ("Conhecimentos Específicos - TI", [name for name, _ in TI_SUBJECTS]),
    ]
    with tx() as db:
        role = db.one("""
            SELECT r.id, r.name, e.org, e.banca, e.edital_url
            FROM roles r JOIN exams e ON e.id=r.exam_id
            WHERE r.name=? AND e.org=?
        """, (ROLE, "Prefeitura de Birigui/SP"))
        active = db.one("SELECT role_id FROM enrollments WHERE user_id=? AND active=1",
                        (g.user["id"],))
        groups = []
        for label, names in expected:
            ph = ",".join("?" for _ in names)
            sidrows = db.q(f"SELECT id FROM subjects WHERE name IN ({ph})", tuple(names))
            ids = [s["id"] for s in sidrows]
            if not ids:
                groups.append({"name": label, "questions_target": 10,
                               "lessons": 0, "questions": 0, "flashcards": 0,
                               "completed": 0, "topics": 0})
                continue
            sid_ph = ",".join("?" for _ in ids)
            role_join = "JOIN role_topics rt ON rt.topic_id=t.id AND rt.role_id=?"
            stats = db.one(f"""
                SELECT COUNT(DISTINCT t.id) AS topics,
                       COUNT(DISTINCT l.id) AS lessons,
                       COUNT(DISTINCT q.id) AS questions,
                       COUNT(DISTINCT f.id) AS flashcards,
                       COUNT(DISTINCT CASE WHEN lp.done_at IS NOT NULL
                         AND lp.done_at<>'' THEN lp.topic_id END) AS completed
                FROM topics t
                {role_join}
                LEFT JOIN lessons l ON l.topic_id=t.id AND l.status='publicado'
                LEFT JOIN questions q ON q.topic_id=t.id
                      AND q.kind='multipla' AND q.status='publicada'
                LEFT JOIN flashcards f ON f.topic_id=t.id AND f.status='publicada'
                LEFT JOIN lesson_progress lp ON lp.topic_id=t.id
                      AND lp.user_id=?
                WHERE t.subject_id IN ({sid_ph})
            """, (role["id"] if role else -1, g.user["id"], *ids))
            groups.append({
                "name": label, "questions_target": 10,
                "topics": stats["topics"] or 0,
                "lessons": stats["lessons"] or 0,
                "questions": stats["questions"] or 0,
                "flashcards": stats["flashcards"] or 0,
                "completed": stats["completed"] or 0,
            })
        valid_role = bool(role and is_birigui_role(db, role["id"]))
        audit = audit_items(db, role["id"]) if role else None
    days_left = max(0, (date.fromisoformat(EXAM_DATE) - date.today()).days)
    return {
        "exam": "Prefeitura de Birigui/SP — Analista de Tecnologia da Informação",
        "banca": "Instituto ACCESS",
        "edital": "220/2026 — consolidado após retificações I e II",
        "edital_url": EDITAL_URL,
        "publications_url": PUBLICATIONS_URL,
        "exam_date": EXAM_DATE,
        "time": TIME,
        "days_left": days_left,
        "role_id": role["id"] if role else None,
        "active": bool(role and active and active["role_id"] == role["id"]),
        "valid_blueprint": valid_role,
        "format": {"total": 40, "alternatives": 4, "duration_minutes": 240,
                   "approval_minimum": 20, "min_each_group": 1},
        "groups": groups,
        "audit": audit,
        "syllabus": [
            {"name": name, "items": [{"code": code, "title": title} for code, title in items]}
            for name, items in OFFICIAL_SECTIONS.items()
        ],
        "recommendation": "Meta de treino sugerida: 36 ou mais acertos em 40, "
            "com evolução sustentada em simulados diferentes. "
            "Essa meta não garante classificação ou aprovação.",
        "caveat": "Contagens de aulas/questões não comprovam cobertura pedagógica integral "
            "de todos os itens. Questões de treino são autorais; provas oficiais "
            "anteriores devem ter origem e gabarito verificados.",
    }
