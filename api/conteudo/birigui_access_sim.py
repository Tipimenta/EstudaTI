"""Simulado oficial de TREINO para Birigui: 10/10/10/10, quatro alternativas.

Questões autorais, não questões de prova oficial. Prioriza questões inéditas
para o usuário; não repete questão dentro de uma tentativa.
"""
from __future__ import annotations

import random
from collections import Counter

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


def diverse_pick(pool, count, seen, recent, rng=random):
    """Prioriza inéditas, evita repetição do último simulado e diversifica tópicos.
    pool contém registros id/topic_id. Não modifica a lista do chamador.
    """
    candidates = list({r["id"]: r for r in pool}.values())
    rng.shuffle(candidates)
    topic_counts = Counter()
    selected = []
    for _ in range(min(count, len(candidates))):
        # Uma inédita ainda pode ser preterida por diversidade quando já
        # há várias questões do mesmo tópico nesta tentativa.
        best = min(candidates, key=lambda r: (
            4 * (r["id"] in recent) + 2 * (r["id"] in seen)
            + 3 * topic_counts[r["topic_id"]], topic_counts[r["topic_id"]]))
        candidates.remove(best)
        selected.append(best["id"])
        topic_counts[best["topic_id"]] += 1
    return selected


def build_official_format(db, user_id: int, role_id: int) -> tuple[list[int], dict]:
    if not is_birigui_role(db, role_id):
        raise ApiError(400, "Trilha atual não é o cargo de Analista TI de Birigui.")
    answered = {r["question_id"] for r in db.q(
        "SELECT DISTINCT question_id FROM answers WHERE user_id=?", (user_id,))}
    previous = db.q("""SELECT question_ids FROM attempts WHERE user_id=? AND role_id=?
        AND title LIKE ? ORDER BY id DESC LIMIT 2""",
        (user_id, role_id, "Simulado Birigui/ACCESS 2027%"))
    recent = {qid for a in previous for qid in loads(a["question_ids"], [])}
    pools = {}
    names = ["Língua Portuguesa", "Raciocínio Lógico", "Conhecimentos Gerais"]
    names += [s for s, _ in TI_SUBJECTS]
    for name in names:
        rows = db.q("""
            SELECT q.id, q.topic_id, q.options FROM questions q
            JOIN subjects s ON s.id=q.subject_id
            JOIN role_topics rt ON rt.topic_id=q.topic_id
            WHERE rt.role_id=? AND s.name=?
              AND q.status='publicada' AND q.kind='multipla' AND q.answer IN ('A','B','C','D')
        """, (role_id, name))
        pools[name] = [r for r in rows if len(loads(r["options"], [])) == 4]

    selected = []
    groups: dict[str, list[int]] = {}
    for name in names[:3]:
        pool = pools[name]
        if len(pool) < 10:
            raise ApiError(409, f"Faltam questões com quatro alternativas em {name}: "
                                f"disponíveis {len(pool)}, exigidas 10.")
        groups[name] = diverse_pick(pool, 10, answered, recent)
        selected.extend(groups[name])

    # Rodízio entre as sete áreas TI para que as dez questões não
    # fiquem concentradas só em redes ou segurança. Distribuição é
    # didática, não uma cota oficial interna por área.
    ti_names = [s for s, _ in TI_SUBJECTS]
    # Uma questão de cada área com material; as três vagas restantes
    # rodam aleatoriamente entre áreas com capacidade. Não é cota oficial.
    random.shuffle(ti_names)
    quotas = {name: int(bool(pools[name])) for name in ti_names}
    while sum(quotas.values()) < 10:
        available = [name for name in ti_names if quotas[name] < len(pools[name])]
        if not available:
            break
        fewest = min(quotas[name] for name in available)
        name = random.choice([name for name in available if quotas[name] == fewest])
        quotas[name] += 1
    ti = []
    for name in ti_names:
        ti.extend(diverse_pick(pools[name], quotas[name], answered, recent))
    random.shuffle(ti)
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
