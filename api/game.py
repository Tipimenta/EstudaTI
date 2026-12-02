"""Economia virtual de estudo. Vidas permanentes protegem a sequência contra faltas."""
from datetime import datetime, timedelta, date
from zoneinfo import ZoneInfo
from auth import ApiError

MAX_LIVES=2
LIFE_COST=100
DAILY_BONUS=10
REWARDS={"lesson":10,"question":2,"card":1,"association":5}

def local_day():
    return datetime.now(ZoneInfo("America/Sao_Paulo")).date()

def lock_wallet(db,uid,day=None):
    day=day or local_day()
    key=day.isoformat()
    db.x("INSERT INTO study_wallet(user_id,life_day) VALUES (?,?) ON CONFLICT(user_id) DO NOTHING",(uid,key))
    # Serializa alterações concorrentes, inclusive compras e viradas de dia.
    db.x("UPDATE study_wallet SET life_day=life_day WHERE user_id=?",(uid,))
    w=db.one("SELECT * FROM study_wallet WHERE user_id=?",(uid,))
    previous=date.fromisoformat(w["life_day"])
    if previous<day:
        completed=db.val("SELECT COUNT(*) FROM study_rewards WHERE user_id=? AND kind='daily' AND day>=? AND day<?",(uid,previous.isoformat(),key),0)
        missed=max(0,(day-previous).days-int(completed))
        lives=max(0,w["lives"]-missed)
        # Uma falta gasta uma vida. Ao esgotar as duas, a sequência termina.
        streak=0 if missed and lives==0 else w["streak"]
        db.x("UPDATE study_wallet SET lives=?,life_day=?,streak=? WHERE user_id=?",(lives,key,streak,uid))
        w.update(lives=lives,life_day=key,streak=streak)
    return w

def counts(db,uid,day):
    n={k:0 for k in REWARDS}
    for row in db.q("SELECT kind,COUNT(*) AS n FROM study_rewards WHERE user_id=? AND day=? AND kind<>'daily' GROUP BY kind",(uid,day)):
        if row["kind"] in n:
            n[row["kind"]]=int(row["n"])
    return n

def goals(n):
    return [
        {"id":"practice","label":"Acertar 5 questões distintas","done":min(5,n["question"]),"target":5},
        {"id":"cards","label":"Recordar 10 flashcards distintos","done":min(10,n["card"]),"target":10},
        {"id":"lesson","label":"Concluir uma aula nova e acertar 3 questões","done":min(1,n["lesson"])+min(3,n["question"]),"target":4},
        {"id":"association","label":"Concluir 2 associações sem erros","done":min(2,n["association"]),"target":2},
    ]

def snapshot(db,uid,w=None):
    w=w or lock_wallet(db,uid)
    day=w["life_day"]
    n=counts(db,uid,day)
    return {"crystals":w["crystals"],"lives":w["lives"],"max_lives":MAX_LIVES,"life_cost":LIFE_COST,
            "streak":w["streak"],"best_streak":w["best_streak"],"goals":goals(n),"counts":n,
            "daily_done":w["last_day"]==day,"day":day,"daily_bonus":DAILY_BONUS}

def reward(db,uid,kind,item):
    w=lock_wallet(db,uid)
    day=w["life_day"]
    if kind not in REWARDS:
        return snapshot(db,uid,w)
    key=str(item)
    # Aulas e associações concluídas não geram novos cristais a cada dia.
    # Questões e cartões podem voltar a premiar após o intervalo mínimo.
    if kind in ("lesson","association"):
        existing=db.one("SELECT item_key FROM study_rewards WHERE user_id=? AND kind=? AND item_key=? LIMIT 1",(uid,kind,key))
    else:
        cutoff=(date.fromisoformat(day)-timedelta(days=1)).isoformat()
        existing=db.one("SELECT item_key FROM study_rewards WHERE user_id=? AND kind=? AND item_key=? AND day>=? LIMIT 1",(uid,kind,key,cutoff))
    if existing:
        return snapshot(db,uid,w)
    amount=REWARDS[kind]
    db.x("INSERT INTO study_rewards(user_id,kind,item_key,day,amount) VALUES (?,?,?,?,?)",(uid,kind,key,day,amount))
    w["crystals"]+=amount
    n=counts(db,uid,day)
    if any(g["done"]>=g["target"] for g in goals(n)) and w["last_day"]!=day:
        # Falta protegida não soma dia à sequência; a próxima meta soma um.
        w["streak"]+=1
        w["best_streak"]=max(w["best_streak"],w["streak"])
        w["last_day"]=day
        w["crystals"]+=DAILY_BONUS
        db.x("INSERT INTO study_rewards(user_id,kind,item_key,day,amount) VALUES (?,?,?,?,?)",(uid,"daily","bonus",day,DAILY_BONUS))
    db.x("UPDATE study_wallet SET crystals=?,streak=?,best_streak=?,last_day=? WHERE user_id=?",(w["crystals"],w["streak"],w["best_streak"],w["last_day"],uid))
    return snapshot(db,uid,w)

def recover(db,uid):
    w=lock_wallet(db,uid)
    if w["lives"]>=MAX_LIVES:
        raise ApiError(409,"Suas vidas já estão completas.")
    if w["crystals"]<LIFE_COST:
        raise ApiError(409,f"Você precisa de {LIFE_COST} cristais para recuperar uma vida.")
    db.x("UPDATE study_wallet SET crystals=crystals-?,lives=lives+1 WHERE user_id=?",(LIFE_COST,uid))
    w.update(crystals=w["crystals"]-LIFE_COST,lives=w["lives"]+1)
    return snapshot(db,uid,w)

def weekly(db,uid,day=None):
    day=day or local_day()
    start=(day-timedelta(days=day.weekday())).isoformat()
    end=(day+timedelta(days=7-day.weekday())).isoformat()
    counts={r["kind"]:int(r["n"]) for r in db.q("""SELECT kind,COUNT(DISTINCT item_key) AS n FROM study_rewards
      WHERE user_id=? AND day>=? AND day<? AND kind IN ('question','card','association')
      GROUP BY kind""",(uid,start,end))}
    daily=db.val("SELECT COUNT(*) FROM study_rewards WHERE user_id=? AND kind='daily' AND day>=? AND day<?",(uid,start,end),0)
    claimed={r["item_key"] for r in db.q("SELECT item_key FROM study_rewards WHERE user_id=? AND kind='weekly' AND day=?",(uid,start))}
    goals=[("days","Constância: concluir 5 diárias",daily,5,25),
           ("questions","Precisão: acertar 30 questões distintas",counts.get("question",0),30,20),
           ("cards","Memória: recordar 50 cartões distintos",counts.get("card",0),50,20),
           ("associations","Conexões: acertar 8 associações distintas",counts.get("association",0),8,15)]
    return {"start":start,"end":end,"goals":[{"id":key,"label":label,"done":min(n,target),"target":target,"reward":reward,"claimed":key in claimed} for key,label,n,target,reward in goals]}

def claim_weekly(db,uid,key):
    w=lock_wallet(db,uid)
    day=date.fromisoformat(w["life_day"])
    state=weekly(db,uid,day)
    goal=next((x for x in state["goals"] if x["id"]==key),None)
    if not goal or goal["done"]<goal["target"]:
        raise ApiError(409,"Desafio semanal ainda não concluído.")
    if not goal["claimed"]:
        db.x("INSERT INTO study_rewards(user_id,kind,item_key,day,amount) VALUES (?,?,?,?,?)",(uid,"weekly",key,state["start"],goal["reward"]))
        db.x("UPDATE study_wallet SET crystals=crystals+? WHERE user_id=?",(goal["reward"],uid))
    return weekly(db,uid,day)
