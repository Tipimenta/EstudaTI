"""Simulado adaptativo por histórico real, sem IA nem alteração do formato oficial."""
from collections import defaultdict
import random


def select_adaptive(rows, shares, n, history, rng=None):
    """Retorna IDs distintos, com cotas por matéria e diversidade por tópico.
    Prioriza último erro, depois questão inédita, depois acerto anterior.
    Em tópicos com >= 2 respostas distintas, desempenho baixo eleva prioridade.
    """
    rng = rng or random.Random()
    unique = {r["id"]: r for r in rows if r["subject_id"] in shares}
    n = min(n, len(unique))
    if n <= 0:
        return []
    evidence = defaultdict(list)
    for qid, ok in history.items():
        if qid in unique:
            evidence[unique[qid]["topic_id"]].append(bool(ok))
    pools = defaultdict(list)
    for r in unique.values():
        pools[r["subject_id"]].append(r)
    weights = {sid: max(1, float(shares[sid])) for sid in pools}
    quota = dict.fromkeys(pools, 0)
    # Maior déficit proporcional; redistribui automaticamente cotas esgotadas.
    total = sum(weights.values())
    for _ in range(n):
        eligible = [sid for sid in pools if quota[sid] < len(pools[sid])]
        sid = max(eligible, key=lambda s: (n * weights[s] / total - quota[s], weights[s], -s))
        quota[sid] += 1
    selected = []
    for sid, pool in pools.items():
        rng.shuffle(pool)
        topics = defaultdict(int)
        seen_errors = 0
        for _ in range(quota[sid]):
            def score(q):
                qid, tid = q["id"], q["topic_id"]
                ev = evidence[tid]
                weakness = (1 - sum(ev)/len(ev))*25 if len(ev)>=2 else 0
                base = 70 if history.get(qid) == 0 else 55 if qid not in history else 15
                # Não transforme um simulado inteiro em repetição de erros conhecidos.
                if history.get(qid) == 0 and seen_errors >= (quota[sid]+1)//2:
                    base = 35
                return base + weakness - 30*topics[tid]
            q = max(pool, key=score)
            pool.remove(q)
            topics[q["topic_id"]] += 1
            seen_errors += int(history.get(q["id"]) == 0)
            selected.append(q["id"])
    rng.shuffle(selected)
    return selected


def adaptive_for_role(db, uid, rid, style, shares, n):
    rows = db.q("""SELECT q.id,q.topic_id,q.subject_id FROM questions q
        JOIN role_topics rt ON rt.topic_id=q.topic_id
        WHERE rt.role_id=? AND q.status='publicada' AND q.kind=? AND q.answer<>'X'""", (rid, style))
    history = {}
    for row in db.q("""SELECT a.question_id,a.correct FROM answers a
        JOIN questions q ON q.id=a.question_id JOIN role_topics rt ON rt.topic_id=q.topic_id
        WHERE a.user_id=? AND rt.role_id=? AND q.status='publicada' ORDER BY a.id""", (uid,rid)):
        history[row["question_id"]] = row["correct"]
    return select_adaptive(rows,shares,n,history)
