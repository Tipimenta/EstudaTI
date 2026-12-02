"""Repetição espaçada no estilo SM-2 (o mesmo princípio do Anki clássico).

Notas: 0 = errei, 1 = difícil, 2 = bom, 3 = fácil.
Questões entram automaticamente: acerto = 2, erro = 0.
"""
from __future__ import annotations

from datetime import date, timedelta

from db import DB, now, today


def _plan(row, grade: int, day: str) -> dict:
    """Calcula a revisão sem gravar; usado tanto na prévia quanto na avaliação."""
    ease = row["ease"] if row else 2.5
    interval = row["interval_days"] if row else 0
    reps = row["reps"] if row else 0
    lapses = row["lapses"] if row else 0

    # Treino antecipado positivo não acelera a retenção. Erro sempre pode
    # antecipar a revisão, mas não contabiliza lapsos repetidos no mesmo dia.
    same_day = bool(row and row["last_at"] and row["last_at"][:10] == day)
    if row and row["last_at"] and grade > 0 and (same_day or row["due"] > day):
        return {"due": row["due"], "interval_days": interval, "unchanged": True}
    if grade == 0:
        lapses += 0 if same_day and reps == 0 else 1
        reps = 0
        interval = 1
        ease = max(1.3, ease - 0.2)
    else:
        reps += 1
        if reps == 1:
            interval = {1: 1, 2: 2, 3: 4}[grade]
        elif reps == 2:
            interval = {1: 3, 2: 6, 3: 9}[grade]
        else:
            factor = {1: 1.2, 2: ease, 3: ease * 1.3}[grade]
            interval = max(interval + 1, round(interval * factor))
        ease = max(1.3, ease + {1: -0.15, 2: 0.0, 3: 0.15}[grade])
    interval = min(interval, 180)
    due = (date.fromisoformat(day) + timedelta(days=interval)).isoformat()
    return {"due": due, "interval_days": interval, "ease": ease, "reps": reps, "lapses": lapses, "unchanged": False}


def _row(db: DB, user_id: int, item_type: str, item_id: int):
    return db.one("SELECT * FROM reviews WHERE user_id=? AND item_type=? AND item_id=?", (user_id, item_type, item_id))


def preview(db: DB, user_id: int, item_type: str, item_id: int) -> dict:
    row = _row(db, user_id, item_type, item_id)
    day = today()
    choices = []
    for grade in range(4):
        p = _plan(row, grade, day)
        choices.append({"grade": grade, "due": p["due"], "interval_days": p["interval_days"], "unchanged": p["unchanged"]})
    return {"today": day, "choices": choices}


def schedule(db: DB, user_id: int, item_type: str, item_id: int, grade: int) -> dict:
    p = _plan(_row(db, user_id, item_type, item_id), grade, today())
    if p["unchanged"]:
        return {"due": p["due"], "interval_days": p["interval_days"]}
    due, interval, ease, reps, lapses = (p[k] for k in ("due", "interval_days", "ease", "reps", "lapses"))
    db.x(
        """INSERT INTO reviews(user_id,item_type,item_id,due,interval_days,ease,reps,lapses,last_at)
           VALUES (?,?,?,?,?,?,?,?,?)
           ON CONFLICT(user_id,item_type,item_id) DO UPDATE SET due=excluded.due,
           interval_days=excluded.interval_days, ease=excluded.ease, reps=excluded.reps,
           lapses=excluded.lapses, last_at=excluded.last_at""",
        (user_id, item_type, item_id, due, interval, ease, reps, lapses, now()),
    )
    return {"due": due, "interval_days": interval}
