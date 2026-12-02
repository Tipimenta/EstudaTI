"""Cristais virtuais e sequência diária; nenhuma compra com dinheiro real."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from auth import ApiError

MAX_LIVES=2
LIFE_COST=30
DAILY_TARGET=3
DAILY_BONUS=10
REWARDS={"lesson":10,"question":2,"card":1,"association":5}
def local_day():
    return datetime.now(ZoneInfo("America/Sao_Paulo")).date()
def lock_wallet(db,uid):
    day=local_day().isoformat()
    db.x("INSERT INTO study_wallet(user_id,life_day) VALUES (?,?) ON CONFLICT(user_id) DO NOTHING",(uid,day))
    # A atualização adquire o bloqueio de escrita/linha nos dois bancos.
    db.x("UPDATE study_wallet SET life_day=life_day WHERE user_id=?",(uid,))
    w=db.one("SELECT * FROM study_wallet WHERE user_id=?",(uid,))
    if w["life_day"]!=day:
        db.x("UPDATE study_wallet SET lives=?,life_day=? WHERE user_id=?",(MAX_LIVES,day,uid))
        w["lives"],w["life_day"]=MAX_LIVES,day
    return w
def snapshot(db,uid,w=None):
    w=w or lock_wallet(db,uid)
    day=local_day()
    n=db.val("SELECT COUNT(*) FROM study_rewards WHERE user_id=? AND day=? AND kind IN ('lesson','question','card','association')",(uid,day.isoformat()),0)
    streak=w["streak"] if w["last_day"] in (day.isoformat(),(day-timedelta(days=1)).isoformat()) else 0
    return {"crystals":w["crystals"],"lives":w["lives"],"max_lives":MAX_LIVES,"life_cost":LIFE_COST,
            "streak":streak,"best_streak":w["best_streak"],"daily_count":n,"daily_target":DAILY_TARGET,
            "daily_done":w["last_day"]==day.isoformat(),"day":day.isoformat()}
def reward(db,uid,kind,item):
    """Um prêmio por item por dia; aulas apenas na primeira conclusão."""
    w=lock_wallet(db,uid)
    day=local_day().isoformat()
    if kind not in REWARDS:
        return snapshot(db,uid,w)
    key=str(item)
    if db.one("SELECT item_key FROM study_rewards WHERE user_id=? AND kind=? AND item_key=? AND day=?",(uid,kind,key,day)):
        return snapshot(db,uid,w)
    amount=REWARDS[kind]
    db.x("INSERT INTO study_rewards(user_id,kind,item_key,day,amount) VALUES (?,?,?,?,?)",(uid,kind,key,day,amount))
    w["crystals"]+=amount
    n=db.val("SELECT COUNT(*) FROM study_rewards WHERE user_id=? AND day=? AND kind IN ('lesson','question','card','association')",(uid,day),0)
    if n>=DAILY_TARGET and w["last_day"]!=day:
        yesterday=(local_day()-timedelta(days=1)).isoformat()
        w["streak"]=w["streak"]+1 if w["last_day"]==yesterday else 1
        w["best_streak"]=max(w["best_streak"],w["streak"])
        w["last_day"]=day
        w["crystals"]+=DAILY_BONUS
        db.x("INSERT INTO study_rewards(user_id,kind,item_key,day,amount) VALUES (?,?,?,?,?)",(uid,"daily","bonus",day,DAILY_BONUS))
    db.x("UPDATE study_wallet SET crystals=?,streak=?,best_streak=?,last_day=? WHERE user_id=?",(w["crystals"],w["streak"],w["best_streak"],w["last_day"],uid))
    return snapshot(db,uid,w)
def challenge_before(db,uid):
    w=lock_wallet(db,uid)
    if w["lives"]<=0:
        raise ApiError(409,"Sem vidas para o desafio. Recupere uma com cristais ou continue estudando no modo livre.")
    return w
def challenge_error(db,uid):
    w=lock_wallet(db,uid)
    db.x("UPDATE study_wallet SET lives=? WHERE user_id=?",(max(0,w["lives"]-1),uid))
def recover(db,uid):
    w=lock_wallet(db,uid)
    if w["lives"]>=MAX_LIVES:
        raise ApiError(409,"Suas vidas já estão completas.")
    if w["crystals"]<LIFE_COST:
        raise ApiError(409,"Você precisa de 30 cristais para recuperar uma vida.")
    db.x("UPDATE study_wallet SET crystals=crystals-?,lives=lives+1 WHERE user_id=?",(LIFE_COST,uid))
    return snapshot(db,uid)
