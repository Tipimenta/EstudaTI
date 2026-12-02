"""Instala exclusivamente exercícios V30 nas aulas existentes da trilha ativa."""
from db import tx,now
from .loader import load_pack
from .birigui_access_spec import ROLE
from .birigui_pratica_v30 import build,SOURCE
KEY="content_birigui_pratica_2027_v30"

def seed_birigui_pratica_v30_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",(ROLE,"Prefeitura de Birigui/SP"))
        if not rid:
            raise ValueError("Cargo de Birigui ausente")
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
        if stats["questions"] != 36:
            raise ValueError("V30: esperado instalar 36 questões novas, obtido "+str(stats["questions"]))
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
