"""Simulado oficial de TREINO para Birigui: 10/10/10/10, quatro alternativas.

Questões autorais, não questões de prova oficial. Prioriza questões inéditas
para o usuário; não repete questão dentro de uma tentativa.
"""
from __future__ import annotations

import random

from auth import ApiError
from db import loads
from .birigui_access_spec import ROLE, TI_SUBJECTS, EXAM_MINUTES


def is_birigui_role(db, role_id: int) -> bool:
    r = db.one("""
        SELECT r.name, e.org, e.notes
        FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.id=?
    """, (role_id,))
    return bool(r and r["name"] == ROLE and r["org"] == "Prefeitura de Birigui/SP"
                and "BIRIGUI_ACCESS_220_2026" in r["notes"])


def build_official_format(db, user_id: int, role_id: int) -> tuple[list[int], dict]:
    if not is_birigui_role(db, role_id):
        raise ApiError(400, "Trilha atual não é o cargo de Analista TI de Birigui.")
    answered = {r["question_id"] for r in db.q(
        "SELECT DISTINCT question_id FROM answers WHERE user_id=?", (user_id,))}
    pools: dict[str, list[int]] = {}
    names = ["Língua Portuguesa", "Raciocínio Lógico", "Conhecimentos Gerais"]
    names += [s for s, _ in TI_SUBJECTS]
    for name in names:
        rows = db.q("""
            SELECT q.id, q.options FROM questions q
            JOIN subjects s ON s.id=q.subject_id
            JOIN role_topics rt ON rt.topic_id=q.topic_id
            WHERE rt.role_id=? AND s.name=?
              AND q.status='publicada' AND q.kind='multipla'
        """, (role_id, name))
        valid = [r["id"] for r in rows if len(loads(r["options"], [])) == 4]
        random.shuffle(valid)
        valid.sort(key=lambda qid: qid in answered)
        pools[name] = valid

    selected = []
    groups: dict[str, list[int]] = {}
    for name in names[:3]:
        pool = pools[name]
        if len(pool) < 10:
            raise ApiError(409, f"Faltam questões com quatro alternativas em {name}: "
                                f"disponíveis {len(pool)}, exigidas 10.")
        groups[name] = pool[:10]
        selected.extend(groups[name])

    # Rodízio entre as sete áreas TI para que as dez questões não
    # fiquem concentradas só em redes ou segurança. Distribuição é
    # didática, não uma cota oficial interna por área.
    ti_names = [s for s, _ in TI_SUBJECTS]
    ti = []
    while len(ti) < 10:
        progressed = False
        for name in ti_names:
            if len(ti) >= 10:
                break
            if pools[name]:
                ti.append(pools[name].pop(0))
                progressed = True
        if not progressed:
            break
    if len(ti) != 10:
        raise ApiError(409, "Faltam questões técnicas para compor o simulado de 40 itens.")
    groups["Conhecimentos Específicos - TI"] = ti
    selected.extend(ti)
    if len(selected) != 40 or len(set(selected)) != 40:
        raise ValueError("O simulado ACCESS precisa ter exatamente 40 questões distintas.")
    # Mantém as quatro áreas em blocos de 10, como no edital.
    return selected, {
        "title": "Simulado Birigui/ACCESS 2027 — 40 questões (autoral)",
        "style": "multipla", "minutes": EXAM_MINUTES, "groups": groups,
    }
