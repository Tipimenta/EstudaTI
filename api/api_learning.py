"""Ferramentas de aprendizagem sem IA externa: recuperação, diagnóstico e biblioteca."""
from flask import Blueprint, g, request
from auth import ApiError, login_required
from db import tx, now, dumps, loads
from api_study import active_enrollment, Q_SELECT, q_public
from conteudo.conexoes_estudo import connections_for
import random
import re
import unicodedata
import planner

bp = Blueprint("learning", __name__, url_prefix="/api/study")

def plain(text):
    return " ".join(str(text or "").split())

def fold(text):
    return "".join(c for c in unicodedata.normalize("NFD", str(text or "").casefold()) if unicodedata.category(c)!="Mn")

def topics(db,rid):
    return db.q("""SELECT t.id,t.name,s.name AS subject,t.subject_id,l.body,l.summary
        FROM role_topics rt JOIN topics t ON t.id=rt.topic_id JOIN subjects s ON s.id=t.subject_id
        JOIN lessons l ON l.topic_id=t.id AND l.status='publicado' WHERE rt.role_id=?
        ORDER BY t.position,t.id""",(rid,))

def published_topic(db,rid,tid):
    row=db.one("""SELECT t.id,t.name,s.name AS subject,l.body,l.summary,l.minutes
       FROM role_topics rt JOIN topics t ON t.id=rt.topic_id JOIN subjects s ON s.id=t.subject_id
       JOIN lessons l ON l.topic_id=t.id AND l.status='publicado'
       WHERE rt.role_id=? AND t.id=?""",(rid,tid))
    if not row:
        raise ApiError(404,"Aula não publicada na trilha atual.")
    return row

@bp.get("/search")
@login_required
def search():
    term=plain(request.args.get("q",""))
    if not 2<=len(term)<=100:
        raise ApiError(400,"Digite de 2 a 100 caracteres.")
    words=fold(term).split()
    with tx() as db:
        rid=active_enrollment(db,g.user["id"])["role_id"]
        rows=topics(db,rid)
    hits=[]
    for r in rows:
        title=fold(r["name"]+" "+r["subject"])
        body=plain(r["body"])
        normalized=fold(body)
        if not all(w in title or w in normalized for w in words):
            continue
        pos=normalized.find(words[0])
        snippet=body[max(0,pos-65):max(0,pos-65)+220] if pos>=0 else plain(r["summary"])[:220]
        hits.append((sum(w in title for w in words),{"id":r["id"],"name":r["name"],"subject":r["subject"],"snippet":snippet}))
    hits.sort(key=lambda h:-h[0])
    return {"items":[h[1] for h in hits[:30]],"total":len(hits)}

@bp.get("/map/<int:tid>")
@login_required
def map_topic(tid):
    with tx() as db:
        rid=active_enrollment(db,g.user["id"])["role_id"]
        root=published_topic(db,rid,tid)
        candidates=db.q("""SELECT t.id,t.name FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
            JOIN lessons l ON l.topic_id=t.id AND l.status='publicado' WHERE rt.role_id=?""",(rid,))
    return {"root":{"id":tid,"name":root["name"]},"related":connections_for(root,candidates)["related"]}

@bp.get("/bookmarks")
@login_required
def bookmarks():
    with tx() as db:
        rid=active_enrollment(db,g.user["id"])["role_id"]
        rows=db.q("""SELECT b.id,b.topic_id,b.excerpt,b.created_at,t.name,s.name AS subject
          FROM study_bookmarks b JOIN topics t ON t.id=b.topic_id JOIN subjects s ON s.id=t.subject_id
          JOIN role_topics rt ON rt.topic_id=t.id JOIN lessons l ON l.topic_id=t.id AND l.status='publicado'
          WHERE b.user_id=? AND rt.role_id=? ORDER BY b.id DESC LIMIT 200""",(g.user["id"],rid))
    return {"items":rows}

@bp.post("/bookmarks")
@login_required
def add_bookmark():
    b=request.get_json(silent=True) or {}
    try:
        tid=int(b.get("topic_id") or 0)
    except (ValueError,TypeError):
        raise ApiError(400,"Tópico inválido.")
    excerpt=plain(b.get("excerpt",""))
    if len(excerpt)>500:
        raise ApiError(400,"Selecione até 500 caracteres.")
    uid=g.user["id"]
    with tx() as db:
        rid=active_enrollment(db,uid)["role_id"]
        published_topic(db,rid,tid)
        if db.val("SELECT COUNT(*) FROM study_bookmarks WHERE user_id=?",(uid,),0)>=200:
            raise ApiError(409,"Limite de 200 favoritos. Remova algum antes.")
        db.x("""INSERT INTO study_bookmarks(user_id,topic_id,excerpt,created_at) VALUES (?,?,?,?)
             ON CONFLICT(user_id,topic_id,excerpt) DO NOTHING""",(uid,tid,excerpt,now()))
    return {"ok":True}

@bp.delete("/bookmarks/<int:bid>")
@login_required
def delete_bookmark(bid):
    with tx() as db:
        db.x("DELETE FROM study_bookmarks WHERE id=? AND user_id=?",(bid,g.user["id"]))
    return {"ok":True}

@bp.get("/offline/<int:tid>")
@login_required
def offline(tid):
    with tx() as db:
        rid=active_enrollment(db,g.user["id"])["role_id"]
        return published_topic(db,rid,tid)

@bp.get("/mission")
@login_required
def mission():
    uid=g.user["id"]
    with tx() as db:
        rid=active_enrollment(db,uid)["role_id"]
        trail=planner.trail(db,uid,rid)
        all_topics=[(s,t) for s in trail["subjects"] for t in s["topics"] if t["has_lesson"] and t["n_questions"] and t["n_cards"]]
        if not all_topics:
            raise ApiError(409,"Ainda não há aulas com questões e flashcards nesta trilha.")
        # Reforço quando há evidência de dificuldade, depois aulas começadas e novas.
        def priority(pair):
            s,t=pair
            return ({"reforco":0,"estudando":1,"novo":2,"dominado":3}.get(t["status"],3),-s["weight"],t["position"])
        tid=request.args.get("topic_id",type=int)
        picked=next((pair for pair in all_topics if pair[1]["id"]==tid),None) if tid else min(all_topics,key=priority)
        if not picked:
            raise ApiError(404,"Tópico sem todos os recursos para uma missão.")
        _,t=picked
        lesson=published_topic(db,rid,t["id"])
        cards=db.q("""SELECT f.id,f.front,f.back FROM flashcards f
              LEFT JOIN reviews rv ON rv.item_id=f.id AND rv.item_type='f' AND rv.user_id=?
              WHERE f.topic_id=? AND f.status='publicada'
              ORDER BY CASE WHEN rv.last_at IS NULL THEN 0 ELSE 1 END,rv.due,f.id LIMIT 3""",(uid,t["id"]))
        qs=db.q(Q_SELECT+" WHERE q.topic_id=? AND q.status='publicada' AND q.answer<>'X'",(t["id"],))
        random.shuffle(qs)
        seen={r["question_id"] for r in db.q("SELECT DISTINCT question_id FROM answers WHERE user_id=?",(uid,))}
        qs.sort(key=lambda q:q["id"] in seen)
        if not qs or not cards:
            raise ApiError(409,"Este tópico precisa de questões válidas e cartões para a missão.")
    return {"lesson":lesson,"cards":cards,"questions":[q_public(q) for q in qs[:3]],"read":t["read"],"status":t["status"]}

@bp.post("/diagnostic")
@login_required
def diagnostic():
    uid=g.user["id"]
    with tx() as db:
        e=active_enrollment(db,uid)
        rid=e["role_id"]
        role=db.one("SELECT name,question_style FROM roles WHERE id=?",(rid,))
        rows=db.q("""SELECT q.id,q.subject_id,q.topic_id FROM questions q JOIN role_topics rt ON rt.topic_id=q.topic_id
            WHERE rt.role_id=? AND q.status='publicada' AND q.kind=? AND q.answer<>'X'""",(rid,role["question_style"]))
        subjects=db.q("SELECT subject_id FROM role_subjects WHERE role_id=? ORDER BY position",(rid,))
        seen={r["question_id"] for r in db.q("SELECT DISTINCT question_id FROM answers WHERE user_id=?",(uid,))}
        ids=[]
        missing=[]
        for s in subjects:
            pool=[r for r in rows if r["subject_id"]==s["subject_id"]]
            random.shuffle(pool)
            pool.sort(key=lambda q:q["id"] in seen)
            selected=[]
            for q in pool:
                if q["topic_id"] not in {x["topic_id"] for x in selected}:
                    selected.append(q)
                if len(selected)==3:
                    break
            if len(selected)<3:
                selected += [q for q in pool if q["id"] not in {x["id"] for x in selected}][:3-len(selected)]
            ids += [q["id"] for q in selected]
            if len(selected)<3:
                missing.append(s["subject_id"])
        if not ids:
            raise ApiError(409,"Não há questões suficientes para diagnóstico.")
        aid=db.insert("attempts",{"user_id":uid,"role_id":rid,"prior_exam_id":None,"title":"Diagnóstico de preparação — "+role["name"],
             "style":role["question_style"],"question_ids":dumps(ids),"responses":"{}","duration_min":max(10,3*len(ids)),"started_at":now()})
    return {"id":aid,"questions":len(ids),"incomplete_subject_ids":missing}


@bp.get("/game")
@login_required
def game_state():
    import game
    with tx() as db:
        return game.snapshot(db,g.user["id"])

@bp.post("/game/recover")
@login_required
def game_recover():
    import game
    with tx() as db:
        return game.recover(db,g.user["id"])

@bp.get("/game/weekly")
@login_required
def game_weekly():
    import game
    with tx() as db:
        return game.weekly(db,g.user["id"])

@bp.post("/game/weekly/claim")
@login_required
def game_weekly_claim():
    import game
    key=str((request.get_json(silent=True) or {}).get("id",""))
    with tx() as db:
        return game.claim_weekly(db,g.user["id"],key)

@bp.post("/visual/answer")
@login_required
def visual_answer():
    from conteudo.visual_rewards import CATALOG
    import game
    b=request.get_json(silent=True) or {}
    key,chosen=b.get("id"),b.get("chosen")
    if not isinstance(key,str) or type(chosen) is not int or chosen not in range(4):
        raise ApiError(400,"Resposta visual inválida.")
    q=CATALOG.get(key)
    if not q:
        raise ApiError(404,"Desafio não encontrado.")
    uid=g.user["id"]
    with tx() as db:
        rid=active_enrollment(db,uid)["role_id"]
        names={r["name"].split(" · ")[-1] for r in db.q("""SELECT t.name FROM role_topics rt JOIN topics t ON t.id=rt.topic_id JOIN lessons l ON l.topic_id=t.id AND l.status='publicado' WHERE rt.role_id=?""",(rid,))}
        if not names.intersection(q["topics"]):
            raise ApiError(404,"Desafio indisponível na trilha atual.")
        game.lock_wallet(db,uid)
        correct=chosen==q["correct"]
        earned=0
        if correct and not db.one("SELECT item_key FROM study_rewards WHERE user_id=? AND kind='visual' AND item_key=?",(uid,key)):
            earned=3
            db.x("INSERT INTO study_rewards(user_id,kind,item_key,day,amount) VALUES (?,?,?,?,?)",(uid,"visual",key,game.local_day().isoformat(),earned))
            db.x("UPDATE study_wallet SET crystals=crystals+? WHERE user_id=?",(earned,uid))
        return {"correct":correct,"answer":q["correct"],"explanation":q["explanation"],"earned":earned}
