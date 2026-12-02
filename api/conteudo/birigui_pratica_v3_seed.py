"""Reforço de prática individual, sem substituição de IDs ou histórico."""
from db import tx,now
from .loader import load_pack
from .birigui_access_spec import ROLE
from .birigui_pratica_v3 import build,NOTES,SOURCE
from .birigui_pratica_v3_aplicacao import build_application
KEY="content_birigui_pratica_2027_v3"
def seed_birigui_pratica_v3_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",(ROLE,"Prefeitura de Birigui/SP"))
        topics={r["name"]:r for r in db.q("""SELECT t.id,t.name,s.name AS subject,l.body FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
            JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id AND l.status='publicado' WHERE rt.role_id=?""",(rid,))}
        grouped={}
        for title,q in build()+build_application():
            if title not in topics:
                raise ValueError("Tópico de prática ausente: "+title)
            group=grouped.setdefault(topics[title]["subject"],{})
            group.setdefault(title,{"name":title,"questions":[]})["questions"].append(q)
        stats=load_pack(db,{"subjects":[{"name":s,"topics":list(ts.values())} for s,ts in grouped.items()]})
        revised=0
        for title,url,note in NOTES:
            topic=topics[title]
            marker="## Revisão de aplicação e legislação — 02/12/2026"
            if marker not in topic["body"]:
                db.x("UPDATE lessons SET body=?,updated_at=? WHERE topic_id=?",(topic["body"]+"\n\n"+marker+"\n\n"+note+"\n\nFonte oficial: "+url+"\n",now(),topic["id"]))
                revised+=1
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        totals=db.q("""SELECT s.name,COUNT(q.id) AS questions FROM role_topics rt JOIN topics t ON t.id=rt.topic_id JOIN subjects s ON s.id=t.subject_id
            LEFT JOIN questions q ON q.topic_id=t.id AND q.status='publicada' AND q.kind='multipla' WHERE rt.role_id=? GROUP BY s.name ORDER BY s.name""",(rid,))
        return {"installed":True,**stats,"revised":revised,"by_subject":totals}
