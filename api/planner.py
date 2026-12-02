"""Progresso por tópico e plano do dia.

Estados de um tópico para o aluno:
  novo      -> ainda não leu a aula nem respondeu questões
  estudando -> começou, mas ainda não comprovou domínio
  dominado  -> aula concluída, acerto atual e evidência de prática em dias distintos
  reforco   -> pelo menos duas questões distintas e acerto abaixo de 50%
"""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone

from db import DB, today


def role_structure(db: DB, role_id: int) -> list[dict]:
    subjects = db.q(
        """SELECT s.id, s.name, s.slug, rs.weight, rs.questions, rs.position
           FROM role_subjects rs JOIN subjects s ON s.id=rs.subject_id
           WHERE rs.role_id=? ORDER BY rs.position, s.name""",
        (role_id,),
    )
    topics = db.q(
        """SELECT t.id, t.subject_id, t.name, t.position,
                  (SELECT COUNT(*) FROM lessons l WHERE l.topic_id=t.id AND l.status='publicado') AS has_lesson,
                  (SELECT l.minutes FROM lessons l WHERE l.topic_id=t.id AND l.status='publicado') AS minutes,
                  (SELECT COUNT(*) FROM questions q WHERE q.topic_id=t.id AND q.status='publicada' AND q.answer<>'X') AS n_questions,
                  (SELECT COUNT(*) FROM flashcards f WHERE f.topic_id=t.id AND f.status='publicada') AS n_cards
           FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
           WHERE rt.role_id=? ORDER BY t.position, t.id""",
        (role_id,),
    )
    by_subject: dict[int, list] = {}
    for t in topics:
        by_subject.setdefault(t["subject_id"], []).append(t)
    for s in subjects:
        s["topics"] = by_subject.get(s["id"], [])
    return subjects


def topic_stats(db: DB, user_id: int, topic_ids: list[int]) -> dict[int, dict]:
    """Evidências de estudo e domínio; funciona também com 1–2 questões por tópico.

    Não marca domínio só por reler ou repetir uma questão no mesmo dia.
    Progresso existente, anotações e respostas permanecem intactos.
    """
    if not topic_ids:
        return {}
    marks = ",".join("?" for _ in topic_ids)
    stats = {tid: {
        "read": False, "answered": 0, "correct": 0, "attempts": 0,
        "study_days": 0, "stable_cards": 0, "first_correct": 0,
        "first_accuracy": None, "practice_events": 0, "retained_questions": 0
    } for tid in topic_ids}
    for r in db.q(
        f"SELECT topic_id, done_at FROM lesson_progress WHERE user_id=? "
        f"AND topic_id IN ({marks})", (user_id, *topic_ids)
    ):
        stats[r["topic_id"]]["read"] = bool(r["done_at"])

    # Mantém a última resposta por questão (domínio atual), mas exige
    # evidências em mais de um dia para não inflar progresso por repetição.
    last: dict[tuple[int, int], int] = {}
    days: dict[int, set[str]] = {tid: set() for tid in topic_ids}
    first: dict[tuple[int,int], int] = {}
    events: dict[int,set[tuple[int,str]]] = {tid:set() for tid in topic_ids}
    correct_days: dict[tuple[int,int],set[str]] = {}
    for r in db.q(
        f"""SELECT q.topic_id, a.question_id, a.correct, a.created_at
            FROM answers a JOIN questions q ON q.id=a.question_id
            WHERE a.user_id=? AND q.status='publicada' AND q.answer<>'X' AND q.topic_id IN ({marks})
            ORDER BY a.id""", (user_id, *topic_ids)
    ):
        tid = r["topic_id"]
        stats[tid]["attempts"] += 1
        key=(tid,r["question_id"])
        ok=int(r["correct"])
        first.setdefault(key,ok)
        if r["created_at"]:
            day=str(r["created_at"])[:10]
            days[tid].add(day)
            events[tid].add((r["question_id"],day))
            if ok:
                correct_days.setdefault(key,set()).add(day)
            else:
                correct_days.pop(key,None)
        last[key]=ok

    for (tid, _qid), ok in last.items():
        stats[tid]["answered"] += 1
        stats[tid]["correct"] += 1 if ok else 0
        stats[tid]["first_correct"] += first[(tid,_qid)]
        stats[tid]["retained_questions"] += int(bool(ok) and len(correct_days.get((tid,_qid),set()))>=2)

    # Cartões estabilizados: pelo menos duas avaliações positivas
    # registradas no algoritmo de repetição espaçada.
    for r in db.q(
        f"""SELECT f.topic_id, COUNT(*) AS stable
            FROM reviews rv JOIN flashcards f
              ON rv.item_type='f' AND rv.item_id=f.id
            WHERE rv.user_id=? AND f.status='publicada' AND f.topic_id IN ({marks})
              AND rv.reps>=2 AND rv.last_at IS NOT NULL
            GROUP BY f.topic_id""", (user_id, *topic_ids)
    ):
        stats[r["topic_id"]]["stable_cards"] = int(r["stable"] or 0)

    available = {r["topic_id"]: int(r["n"]) for r in db.q(
        f"""SELECT topic_id, COUNT(*) AS n FROM questions
            WHERE status='publicada' AND answer<>'X' AND topic_id IN ({marks})
            GROUP BY topic_id""", tuple(topic_ids)
    )}

    for tid, state in stats.items():
        n, c = state["answered"], state["correct"]
        state["available_questions"] = available.get(tid, 0)
        # Exceção estrita para lacuna real do acervo: não penalizar o aluno
        # que dispõe de uma única questão, nem premiar a repetição fácil
        # quando há outras questões publicadas no mesmo tópico.
        scarce = state["available_questions"] == 1
        acc = c / n if n else None
        state["accuracy"] = round(acc, 3) if acc is not None else None
        state["study_days"] = len(days[tid])
        state["first_accuracy"] = round(state["first_correct"]/n,3) if n else None
        state["practice_events"] = len(events[tid])
        enough_practice = state["practice_events"] >= 4 and state["study_days"] >= 2
        mixed_evidence = (
            n >= 2 and (state["retained_questions"] >= 1 or state["stable_cards"] >= 2)
        ) or (
            scarce and n == 1 and state["retained_questions"] == 1 and state["stable_cards"] >= 2
        )

        if state["read"] and acc is not None and acc >= 0.75 and enough_practice and mixed_evidence:
            state["status"] = "dominado"
            state["next_step"] = "Mantenha a retenção com revisões espaçadas."
        elif n >= 2 and acc is not None and acc < 0.5:
            state["status"] = "reforco"
            state["next_step"] = "Reestude o mecanismo e pratique o mesmo conceito com questões novas."
        elif state["read"] or state["attempts"]:
            state["status"] = "estudando"
            if not state["read"]:
                state["next_step"] = "Conclua a aula e retorne às questões."
            elif not n:
                state["next_step"] = "Resolva questões para verificar se compreendeu a aula."
            elif acc is not None and acc < 0.75:
                state["next_step"] = "Revise os erros e pratique para elevar o desempenho."
            elif state["study_days"] < 2:
                state["next_step"] = "Revise em outro dia: acerto imediato ainda não comprova retenção."
            elif state["practice_events"] < 4:
                state["next_step"] = "Pratique questões diferentes ou retorne em outro dia; repetir no mesmo dia não aumenta essa evidência."
            elif scarce:
                state["next_step"] = "Há apenas uma questão disponível: confirme retenção em dias diferentes e consolide dois flashcards."
            else:
                state["next_step"] = "Comprove retenção: acerte novamente uma questão em outro dia ou consolide dois flashcards, mantendo pelo menos duas questões distintas."
        else:
            state["status"] = "novo"
            state["next_step"] = "Comece pela aula: aprenda os termos antes das questões."
    return stats

def trail(db: DB, user_id: int, role_id: int) -> dict:
    subjects = role_structure(db, role_id)
    ids = [t["id"] for s in subjects for t in s["topics"]]
    stats = topic_stats(db, user_id, ids)
    total_w = sum(s["weight"] * max(1, len(s["topics"])) for s in subjects) or 1
    weighted = 0.0
    counts = {"novo": 0, "estudando": 0, "dominado": 0, "reforco": 0}
    for s in subjects:
        done = 0.0
        for t in s["topics"]:
            t.update(stats.get(t["id"], {}))
            counts[t["status"]] += 1
            done += {"dominado": 1, "estudando": 0.4, "reforco": 0.25}.get(t["status"], 0)
        n = len(s["topics"]) or 1
        s["progress"] = round(done / n, 3)
        s["mastered"] = sum(1 for t in s["topics"] if t["status"] == "dominado")
        weighted += s["weight"] * done
    return {"subjects": subjects, "progress": round(weighted / total_w, 3), "counts": counts, "total_topics": len(ids)}


def readiness(trail: dict) -> list[dict]:
    """Indicadores observáveis; não representam chance de aprovação."""
    out = []
    for s in trail["subjects"]:
        ts = s["topics"]
        if not ts:
            continue
        read = sum(bool(t["read"]) for t in ts if t["has_lesson"])
        lessons = sum(bool(t["has_lesson"]) for t in ts)
        answered = sum(t["answered"] for t in ts)
        correct = sum(t["correct"] for t in ts)
        total_q = sum(t["n_questions"] for t in ts)
        total_f = sum(t["n_cards"] for t in ts)
        stable = sum(t["stable_cards"] for t in ts)
        mastered = sum(t["status"]=="dominado" for t in ts)
        candidate = next((t for t in ts if t["has_lesson"] and not t["read"]),None)
        if candidate:
            action, tab = "Estudar aula", "aula"
        else:
            candidate = next((t for t in ts if t["n_questions"] and t["status"]!="dominado" and (not t["answered"] or (t["accuracy"] or 0)<.75)),None)
            if candidate:
                action, tab = "Praticar questões", "questoes"
            else:
                candidate = next((t for t in ts if t["n_cards"] and t["stable_cards"]<t["n_cards"]),None)
                action, tab = ("Revisar flashcards","flashcards") if candidate else ("Continuar trilha","aula")
                if not candidate:
                    candidate = next((t for t in ts if t["status"]!="dominado" and t["n_questions"]),None)
                    if candidate:
                        action,tab="Consolidar com questões","questoes"
        out.append({"id":s["id"],"name":s["name"],"weight":s["weight"],"topics":len(ts),"lessons":lessons,
                    "read":read,"questions":total_q,"answered":answered,"correct":correct,
                    "cards":total_f,"stable":stable,"mastered":mastered,
                    "next_topic":candidate["id"] if candidate else None,"next_action":action,"next_tab":tab})
    return out

def due_reviews(db: DB, user_id: int, role_id=None) -> dict:
    if role_id is None:
        e=db.one("SELECT role_id FROM enrollments WHERE user_id=? AND active=1",(user_id,))
        role_id=e["role_id"] if e else None
    if role_id is None:
        return {"questions":0,"cards":0,"total":0}
    counts = {}
    for kind,table in (("q","questions"),("f","flashcards")):
        counts[kind]=db.val(f"""SELECT COUNT(*) FROM reviews rv JOIN {table} it ON it.id=rv.item_id
            JOIN role_topics rt ON rt.topic_id=it.topic_id
            WHERE rv.user_id=? AND rv.item_type=? AND rv.due<=? AND rt.role_id=? AND it.status='publicada'""",(user_id,kind,today(),role_id),0)
    return {"questions":counts["q"],"cards":counts["f"],"total":counts["q"]+counts["f"]}


def streak(db: DB, user_id: int) -> int:
    days = {r["day"] for r in db.q("SELECT day FROM study_log WHERE user_id=? AND items>0", (user_id,))}
    d = datetime.now(timezone.utc).date()
    if d.isoformat() not in days:
        d -= timedelta(days=1)
    n = 0
    while d.isoformat() in days:
        n += 1
        d -= timedelta(days=1)
    return n


def log_activity(db: DB, user_id: int, items: int = 1, minutes: int = 1):
    db.x(
        """INSERT INTO study_log(user_id, day, minutes, items) VALUES (?,?,?,?)
           ON CONFLICT(user_id, day) DO UPDATE SET minutes=study_log.minutes+excluded.minutes,
           items=study_log.items+excluded.items""",
        (user_id, today(), minutes, items),
    )


def exam_strategy(tr: dict, enrollment: dict, as_of=None) -> dict:
    """Projeção por carga horária, sem confundir estimativa com garantia."""
    day = as_of or date.today()
    try:
        left = (date.fromisoformat(enrollment.get("exam_date") or "") - day).days
    except (ValueError, TypeError):
        left = None
    daily = max(1,int(enrollment.get("minutes_per_day") or 90))
    unread = [t for s in tr["subjects"] for t in s["topics"] if t["has_lesson"] and not t["read"]]
    missing = sum(not t["has_lesson"] for s in tr["subjects"] for t in s["topics"])
    minutes = sum(int(t["minutes"] or 20) for t in unread)
    if left is None or left < 0:
        phase, label, share = "fundamentos","Fundamentação",.65
        reserve = None
    elif left <= 7:
        phase,label,share,reserve = "reta_final","Reta final",.20,0
    elif left <= 21:
        phase,label,share,reserve = "intensificacao","Intensificação",.35,min(7,left)
    elif left <= 45:
        phase,label,share,reserve = "consolidacao","Consolidação",.55,min(14,left)
    else:
        phase,label,share,reserve = "fundamentos","Fundamentação",.70,min(21,left)
    study_days = max(0,left-reserve) if reserve is not None else None
    capacity = int(study_days*daily*share) if study_days is not None else None
    return {"phase":phase,"label":label,"days_left":left,"unread":len(unread),"missing_lessons":missing,
            "reading_minutes":minutes,"reading_capacity_minutes":capacity,
            "daily_reading_minutes":round(daily*share),"reserve_days":reserve,
            "at_risk":capacity is not None and minutes>capacity,
            "topics_per_day":round(len(unread)/max(1,study_days),1) if study_days is not None else None}

def plan_today(db: DB, user_id: int, enrollment: dict) -> dict:
    role_id = enrollment["role_id"]
    tr = trail(db, user_id, role_id)
    done_today = db.one("SELECT minutes, items FROM study_log WHERE user_id=? AND day=?", (user_id, today())) or {"minutes": 0, "items": 0}
    target = int(enrollment.get("minutes_per_day") or 90)
    remaining = max(0, target - int(done_today["minutes"] or 0))
    budget = remaining
    strategy = exam_strategy(tr,enrollment)
    reading_budget = min(budget,strategy["daily_reading_minutes"])
    tasks: list[dict] = []
    reviews = due_reviews(db, user_id, role_id)
    if reviews["total"] and budget > 0:
        mins = min(budget, max(5, round(reviews["total"] * 0.6)), max(1,round(remaining*.4)))
        tasks.append({"type": "revisao", "title": "Revisar o que está vencendo",
                      "detail": _plural(reviews["questions"], "questão", "questões") + " e " +
                                _plural(reviews["cards"], "flashcard", "flashcards"),
                      "minutes": mins, "count": reviews["total"]})
        budget -= mins

    weak = [(s, t) for s in tr["subjects"] for t in s["topics"] if t["status"] == "reforco"]
    if weak and budget > 0:
        s, t = weak[0]
        mins = min(15, budget)
        tasks.append({"type": "reforco", "title": f"Reforçar {t['name']}", "detail": s["name"],
                      "topic_id": t["id"], "subject": s["name"], "minutes": mins,
                      "accuracy": t.get("accuracy")})
        budget -= mins

    last_sim = db.one("SELECT started_at FROM attempts WHERE user_id=? AND role_id=? AND finished_at IS NOT NULL ORDER BY id DESC LIMIT 1", (user_id,role_id))
    answered = db.val("SELECT COUNT(DISTINCT a.question_id) FROM answers a JOIN questions q ON q.id=a.question_id JOIN role_topics rt ON rt.topic_id=q.topic_id WHERE a.user_id=? AND rt.role_id=?", (user_id,role_id), 0)
    cadence = 3 if strategy["phase"] == "intensificacao" else 7
    if budget >= 60 and answered >= 40 and (not last_sim or last_sim["started_at"][:10] <= (date.today() - timedelta(days=cadence)).isoformat()):
        tasks.append({"type": "simulado", "title": "Fazer um simulado da semana",
                      "detail": "Mede seu nível com o peso real de cada matéria", "minutes": 60})
        budget -= 60

    # Escolhe a próxima matéria pelo menor progresso relativo ao peso, para avançar em todas ao mesmo tempo.
    picked: set[int] = {t["id"] for _, t in weak[:1]}
    guard = 0
    while budget > 0 and guard < 6:
        guard += 1
        candidates = []
        for s in tr["subjects"]:
            pending = [t for t in s["topics"] if t["status"] in ("estudando", "novo") and t["id"] not in picked and (t["has_lesson"] or t["n_questions"]) and ((t["has_lesson"] and not t["read"] and reading_budget>0) or t["n_questions"])]
            if not pending:
                continue
            pending.sort(key=lambda t: (0 if (t["read"] or not t["has_lesson"]) and strategy["phase"] in ("intensificacao","reta_final") else 1, 0 if t["status"] == "estudando" else 1, t["position"], t["id"]))
            candidates.append(((s["progress"] + 0.05) / max(s["weight"], 0.1), s, pending[0]))
        if not candidates:
            break
        candidates.sort(key=lambda x: x[0])
        _, s, t = candidates[0]
        picked.add(t["id"])
        # para não repetir a mesma matéria em sequência, reduz a prioridade dela neste plano
        s["progress"] += 0.15
        if not t["read"] and t["has_lesson"] and reading_budget > 0:
            mins = min(budget, reading_budget, int(t.get("minutes") or 20))
            reading_budget -= mins
            tasks.append({"type": "aula", "title": t["name"], "detail": s["name"], "topic_id": t["id"],
                          "subject": s["name"], "minutes": mins})
            budget -= mins
        elif not t["has_lesson"] and not t["n_questions"]:
            tasks.append({"type": "gerar", "title": t["name"], "detail": s["name"], "topic_id": t["id"],
                          "subject": s["name"], "minutes": min(20, budget)})
            budget -= min(20, budget)
            continue
        if budget > 0 and t["n_questions"]:
            mins = min(15, budget)
            tasks.append({"type": "questoes", "title": f"Questões de {t['name']}", "detail": s["name"],
                          "topic_id": t["id"], "subject": s["name"], "minutes": mins,
                          "count": min(10, t["n_questions"])})
            budget -= mins

    days_left = None
    if enrollment.get("exam_date"):
        try:
            days_left = (date.fromisoformat(enrollment["exam_date"]) - date.today()).days
        except ValueError:
            days_left = None
    return {"tasks": tasks, "reviews": reviews, "progress": tr["progress"], "counts": tr["counts"],
            "total_topics": tr["total_topics"], "streak": streak(db, user_id), "days_left": days_left,
            "today": done_today, "minutes_per_day": target, "remaining_minutes": remaining,"strategy":strategy}


def _plural(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"
