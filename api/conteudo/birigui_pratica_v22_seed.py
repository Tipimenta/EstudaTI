"""Instala exclusivamente exercícios V22 nas aulas existentes da trilha ativa."""
from db import tx,now
from .loader import load_pack
from .birigui_access_spec import ROLE
from .birigui_pratica_v22 import build,SOURCE
KEY="content_birigui_pratica_2027_v22"

def seed_birigui_pratica_v22_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",(ROLE,"Prefeitura de Birigui/SP"))
        topics={r["name"]:r for r in db.q("""SELECT t.id,t.name,s.name AS subject FROM role_topics rt
            JOIN topics t ON t.id=rt.topic_id JOIN subjects s ON s.id=t.subject_id
            JOIN lessons l ON l.topic_id=t.id AND l.status='publicado' WHERE rt.role_id=?""",(rid,))}
        grouped={}
        for title,q in build():
            if title not in topics:
                raise ValueError("Tópico de prática ausente: "+title)
            group=grouped.setdefault(topics[title]["subject"],{})
            group.setdefault(title,{"name":title,"questions":[]})["questions"].append(q)
        stats=load_pack(db,{"subjects":[{"name":s,"topics":list(ts.values())} for s,ts in grouped.items()]})
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}

def seed_birigui_pratica_v22_repair_once():
    """Complementa instalações antigas nas quais a questão duplicada foi ignorada."""
    repair_key=KEY+"_repair"
    from db import fingerprint
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(repair_key,)):
            return {"installed":False}
        title,q=next((title,q) for title,q in build() if q["statement"].startswith("Se A={2,4,6,8,10}"))
        row=db.one("""SELECT t.id,s.name AS subject FROM topics t
            JOIN subjects s ON s.id=t.subject_id JOIN role_topics rt ON rt.topic_id=t.id
            JOIN roles r ON r.id=rt.role_id JOIN exams e ON e.id=r.exam_id
            WHERE t.name=? AND r.name=? AND e.org=?""",(title,ROLE,"Prefeitura de Birigui/SP"))
        if not row:
            raise ValueError("Tópico de correção V22 ausente")
        fp=fingerprint(q["statement"],q["options"])
        existing=db.one("SELECT topic_id,source FROM questions WHERE fingerprint=?",(fp,))
        if existing and (existing["topic_id"]!=row["id"] or existing["source"]!=SOURCE):
            raise ValueError("Nova colisão na correção V22")
        stats=load_pack(db,{"subjects":[{"name":row["subject"],"topics":[{"name":title,"questions":[q]}]}]})
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(repair_key,now()))
        return {"installed":True,**stats}
