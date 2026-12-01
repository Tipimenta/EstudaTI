"""Importação gratuita assistida: prévia sem IA, pedido privado e revisão administrativa."""
from flask import Blueprint, g, request
from auth import ApiError, login_required, admin_required, rate_limit
from db import dumps, loads, now, tx, slugify
from importers import pdf_text
from local_edital import parse_edital_local
from api_admin import norm

bp = Blueprint("edital_requests", __name__, url_prefix="/api")

def annotate(db, proposal):
    known = {r["slug"]: r for r in db.q("SELECT id,slug FROM subjects")}
    for subject in proposal["subjects"]:
        k = known.get(slugify(subject["name"]))
        subject["existing_id"] = k["id"] if k else None
        rows = db.q("SELECT t.name FROM topics t JOIN lessons l ON l.topic_id=t.id WHERE t.subject_id=? AND l.status='publicado'",(k["id"],)) if k else []
        full = {norm(r["name"]) for r in rows}
        suffix = {}
        for r in rows:
            name = r["name"]
            if " · " in name and not any(x in name.upper() for x in ("ACCESS","PM-SP","VUNESP")):
                key = norm(name.split(" · ",1)[1])
                suffix[key] = suffix.get(key,0)+1
        subject["existing_topics"] = sum(norm(t) in full or suffix.get(norm(t))==1 for t in subject["topics"])
    return proposal

@bp.post("/edital/preview")
@login_required
def preview():
    rate_limit(f"edital-preview:{g.user['id']}",limit=8,window=3600)
    text = request.form.get("text","")
    if "file" in request.files:
        raw = request.files["file"].read(8*1024*1024+1)
        if len(raw)>8*1024*1024:
            raise ApiError(413,"Envie um PDF de até 8 MiB.")
        text = pdf_text(raw,max_pages=160)
    if len(text.strip())<60 or len(text)>500_000:
        raise ApiError(400,"Envie o conteúdo programático em PDF ou texto (até 500 mil caracteres).")
    proposal = parse_edital_local(text, request.form.get("role_hint",""))
    with tx() as db:
        return annotate(db,proposal)

def clean_proposal(body):
    if not isinstance(body,dict):
        raise ApiError(400,"Proposta inválida.")
    org,role = str(body.get("org","")).strip()[:140],str(body.get("role","")).strip()[:140]
    if not org or not role:
        raise ApiError(400,"Informe órgão e cargo.")
    subjects = body.get("subjects")
    if not isinstance(subjects,list) or not 1<=len(subjects)<=30:
        raise ApiError(400,"Informe de 1 a 30 matérias.")
    clean = []
    for s in subjects:
        if not isinstance(s,dict) or not isinstance(s.get("topics"),list):
            raise ApiError(400,"Matéria inválida.")
        name = str(s.get("name","")).strip()[:120]
        topics = list(dict.fromkeys(str(t).strip()[:300] for t in s["topics"] if isinstance(t,str) and t.strip()))
        if not name or not 1<=len(topics)<=80:
            raise ApiError(400,"Cada matéria precisa de 1 a 80 tópicos.")
        clean.append({"name":name,"topics":topics,"weight":1,"questions":0})
    if sum(len(s["topics"]) for s in clean)>400:
        raise ApiError(400,"Limite de 400 tópicos por pedido.")
    return {"org":org,"role":role,"banca":str(body.get("banca","")).strip()[:100],
            "exam_date":"","style":"multipla","subjects":clean,"analysis_method":"local_sem_ia",
            "warning":"Pedido de aluno; confira o PDF oficial, as datas, os pesos e o nível antes de publicar."}

@bp.post("/edital/requests")
@login_required
def submit():
    rate_limit(f"edital-request:{g.user['id']}",limit=5,window=86400)
    b = request.get_json(silent=True) or {}
    p = clean_proposal(b.get("proposal"))
    source = str(b.get("source_note","")).strip()[:300]
    with tx() as db:
        if db.val("SELECT COUNT(*) FROM edital_requests WHERE user_id=? AND status='pendente'",(g.user["id"],),0)>=3:
            raise ApiError(409,"Você já tem três pedidos pendentes de revisão.")
        rid = db.insert("edital_requests",{"user_id":g.user["id"],"proposal":dumps(p),"source_note":source,"created_at":now()})
    return {"id":rid,"status":"pendente"}

@bp.get("/edital/requests")
@login_required
def mine():
    with tx() as db:
        rows = db.q("SELECT id,proposal,status,role_id,created_at FROM edital_requests WHERE user_id=? ORDER BY id DESC LIMIT 20",(g.user["id"],))
    return {"items":[{**{k:v for k,v in r.items() if k!="proposal"},"org":loads(r["proposal"])["org"],"role":loads(r["proposal"])["role"]} for r in rows]}

@bp.get("/admin/edital/requests")
@admin_required
def pending():
    with tx() as db:
        rows = db.q("SELECT er.id,er.proposal,er.source_note,er.created_at,u.name FROM edital_requests er JOIN users u ON u.id=er.user_id WHERE er.status='pendente' ORDER BY er.id DESC LIMIT 50")
    return {"items":[{**{k:v for k,v in r.items() if k!="proposal"},"org":loads(r["proposal"])["org"],"role":loads(r["proposal"])["role"]} for r in rows]}

@bp.get("/admin/edital/requests/<int:rid>")
@admin_required
def review(rid):
    with tx() as db:
        r = db.one("SELECT proposal,source_note FROM edital_requests WHERE id=? AND status='pendente'",(rid,))
        if not r:
            raise ApiError(404,"Pedido pendente não encontrado.")
        return {"proposal":annotate(db,loads(r["proposal"])),"source_note":r["source_note"]}

@bp.post("/admin/edital/requests/<int:rid>/reject")
@admin_required
def reject(rid):
    with tx() as db:
        if not db.one("SELECT id FROM edital_requests WHERE id=? AND status='pendente'",(rid,)):
            raise ApiError(404,"Pedido pendente não encontrado.")
        db.x("UPDATE edital_requests SET status='recusado',reviewed_at=? WHERE id=?",(now(),rid))
    return {"ok":True}
