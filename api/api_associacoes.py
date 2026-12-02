"""Atividades de aprendizagem ativa da trilha Birigui/ACCESS.

Propostas e respostas de exercícios autorais. O frontend não recebe o gabarito
antes da tentativa. Resultado por usuário é persistido no schema do Estuda.
"""
from __future__ import annotations

from flask import Blueprint, g, request
import hashlib
import random

from auth import ApiError, login_required
from db import now, tx
from conteudo.associacoes_access import ACTIVITIES
from conteudo.associacoes_v2 import ACTIVITIES_V2
from conteudo.associacoes_v3 import ACTIVITIES_V3
from conteudo.associacoes_v4 import ACTIVITIES_V4
from conteudo.birigui_access_sim import is_birigui_role
from conteudo.pmsp_2027_seed import is_pmsp_role

bp = Blueprint("associacoes", __name__, url_prefix="/api")
PERM = (2, 0, 3, 1)
ALL_ACTIVITIES = ACTIVITIES + ACTIVITIES_V2 + ACTIVITIES_V3 + ACTIVITIES_V4
INDEXED = {a["id"]: a for a in ALL_ACTIVITIES}

if len(INDEXED) != len(ALL_ACTIVITIES):
    raise ValueError("Há identificadores duplicados nas atividades de associação.")


PM_LEGACY = {"p-conectivos","p-sintaxe","p-interpretacao","p-crase","p-inferencia","p-analogia","m-operacoes","m-produtividade","m-contrapositiva","g-sustentabilidade","g-indicador","g-organismos"}

def available_activities(db, uid):
    e = db.one("SELECT role_id FROM enrollments WHERE user_id=? AND active=1",(uid,))
    if not e:
        return []
    rid = e["role_id"]
    names = {r["name"].split(" · ",1)[-1] for r in db.q("SELECT t.name FROM topics t JOIN role_topics rt ON rt.topic_id=t.id WHERE rt.role_id=?",(rid,))}
    legacy = ACTIVITIES if is_birigui_role(db,rid) else [a for a in ACTIVITIES if a["id"] in PM_LEGACY] if is_pmsp_role(db,rid) else []
    return legacy + [a for a in ACTIVITIES_V2+ACTIVITIES_V3+ACTIVITIES_V4 if names.intersection(a["topics"])]

def permutation(a, uid):
    if not a["id"].startswith(("v2-","v3-","v4-")):
        return PERM
    seed = hashlib.sha256(f"{uid}:{a['id']}".encode()).digest()
    return tuple(random.Random(seed).sample(range(4),4))

def _task(a: dict, uid: int) -> dict:
    perm = permutation(a,uid)
    data = {key: a[key] for key in ("id", "area", "mode", "title", "prompt")}
    if a["mode"] == "ligar":
        data["left"] = [item[0] for item in a["pairs"]]
        data["right"] = [a["pairs"][i][1] for i in perm]
    elif a["mode"] == "ordem":
        data["steps"] = [a["steps"][i] for i in perm]
    else:
        data["options"] = a["options"]
    return data


@bp.get("/associacoes")
@login_required
def list_associations():
    with tx() as db:
        available = available_activities(db,g.user["id"])
        progress = db.q(
            "SELECT activity_id, tries, best_score, last_score, last_at "
            "FROM association_results WHERE user_id=?",
            (g.user["id"],)
        )
    allowed = {a["id"] for a in available}
    by_id = {item["activity_id"]: item for item in progress if item["activity_id"] in allowed}
    return {
        "activities": [_task(a,g.user["id"]) for a in available],
        "progress": by_id,
        "total": len(available),
        "mastered": sum(float(p["best_score"]) >= 0.999 for p in by_id.values()),
        "notice": "Exercícios autorais de raciocínio e associação, não itens oficiais de banca. "
                  "O domínio é medido por tentativa, não equivale à aprovação.",
    }


@bp.post("/associacoes/answer")
@login_required
def answer_association():
    data = request.get_json(silent=True) or {}
    a = INDEXED.get(data.get("id")) if isinstance(data, dict) and isinstance(data.get("id"), str) else None
    with tx() as db:
        allowed = {x["id"] for x in available_activities(db,g.user["id"])}
    if not a or a["id"] not in allowed:
        raise ApiError(404, "Atividade não encontrada na trilha ativa.")
    if a["mode"] in ("ligar", "ordem"):
        raw = data.get("answers")
        if not isinstance(raw, list) or len(raw) != 4 or any(type(v) is not int or v not in range(4) for v in raw) or set(raw) != set(range(4)):
            raise ApiError(400, "Associe todos os quatro itens, uma vez cada, antes de conferir.")
        solution = [permutation(a,g.user["id"]).index(i) for i in range(4)]
        score = sum(chosen == correct for chosen, correct in zip(raw, solution)) / 4.0
    else:
        chosen = data.get("choice")
        if type(chosen) is not int or chosen not in range(4):
            raise ApiError(400, "Escolha uma das quatro alternativas antes de conferir.")
        solution = a["answer"]
        score = float(chosen == solution)
    passed = score >= 0.999
    with tx() as db:
        db.x("""
            INSERT INTO association_results(user_id,activity_id,tries,best_score,last_score,last_at)
            VALUES (?,?,1,?,?,?)
            ON CONFLICT(user_id,activity_id) DO UPDATE SET
              tries=association_results.tries+1,
              best_score=CASE WHEN excluded.best_score > association_results.best_score
                              THEN excluded.best_score ELSE association_results.best_score END,
              last_score=excluded.last_score,
              last_at=excluded.last_at
        """, (g.user["id"], a["id"], score, score, now()))
        if passed:
            import game
            game.reward(db,g.user["id"],"association",a["id"])
        progress = db.one(
            "SELECT tries,best_score,last_score,last_at FROM association_results "
            "WHERE user_id=? AND activity_id=?",
            (g.user["id"], a["id"])
        )
    return {
        "correct": passed, "score": score, "solution": solution,
        "explanation": a["why"], "progress": progress,
        "next_tip": "Revise a regra e refaça sem consultar a solução." if not passed
                    else "Ótimo. Use outro contexto para testar transferência de aprendizagem.",
    }
