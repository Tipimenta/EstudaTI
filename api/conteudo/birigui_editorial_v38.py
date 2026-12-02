"""Correções pontuais de conteúdo original, sem recriar IDs nem alterar gabaritos."""
from db import tx,now,dumps,loads,fingerprint
from .birigui_pratica_v14 import build,SOURCE
from .birigui_access_seed import build_pack

KEY="content_birigui_editorial_v38"
OLD="Substitua: 3×7+4=25 e 18+7=25."
NEW="Substitua x=9: 3×(9−2)+4=25 e 2×9+7=25."
TOPIC="ACCESS 2027: Matemática · Equações do 1º grau"

def repair(db):
    stats={"lessons":0,"flashcards":0,"questions":0}
    topic=next(t for s in build_pack()["subjects"] for t in s["topics"] if t["name"]==TOPIC)
    tid=db.val("SELECT t.id FROM topics t JOIN subjects s ON s.id=t.subject_id WHERE t.name=? AND s.name=?",(TOPIC,"Raciocínio Lógico"))
    if tid:
        body=topic["lesson"]["body"]
        old_body=body.replace(NEW,OLD)
        for row in db.q("SELECT id,body FROM lessons WHERE topic_id=? AND origin='autoral'",(tid,)):
            if row["body"]==old_body and old_body!=body:
                db.x("UPDATE lessons SET body=?,updated_at=? WHERE id=? AND body=?",(body,now(),row["id"],old_body))
                stats["lessons"]+=1
        for card in topic["flashcards"]:
            back=card["back"]
            old_back=back.replace(NEW,OLD)
            if old_back==back:
                continue
            for row in db.q("SELECT id FROM flashcards WHERE topic_id=? AND front=? AND back=? AND origin='autoral'",(tid,card["front"],old_back)):
                db.x("UPDATE flashcards SET back=? WHERE id=? AND back=?",(back,row["id"],old_back))
                stats["flashcards"]+=1
    for title,q in build():
        options=q["options"]
        reasons=q["rationales"]
        old_options=["200 m" if o=="20 km" and "Multiplicou o resultado por dez." in reasons else o for o in options]
        old_reasons=[{"Multiplicou o resultado por dez.":"Faltou fator dez.","Satisfaz a soma, mas a diferença seria 23.":"Não satisfaz a soma."}.get(r,r) for r in reasons]
        if old_options==options and old_reasons==reasons:
            continue
        old_fp=fingerprint(q["statement"],old_options)
        new_fp=fingerprint(q["statement"],options)
        for row in db.q("""SELECT q.id,q.options,q.rationales,q.answer,q.explanation,q.fingerprint
            FROM questions q JOIN topics t ON t.id=q.topic_id
            WHERE q.source=? AND t.name=? AND q.statement=? AND q.fingerprint=?""",(SOURCE,title,q["statement"],old_fp)):
            if (loads(row["options"],[])!=old_options or loads(row["rationales"],[])!=old_reasons
                or row["answer"]!=q["answer"] or row["explanation"]!=q["explanation"]):
                continue
            if new_fp!=old_fp and db.one("SELECT id FROM questions WHERE fingerprint=? AND id<>?",(new_fp,row["id"])):
                raise ValueError("Conflito de fingerprint na correção editorial V38")
            db.x("UPDATE questions SET options=?,rationales=?,fingerprint=? WHERE id=? AND fingerprint=?",
                 (dumps(options),dumps(reasons),new_fp,row["id"],old_fp))
            stats["questions"]+=1
    return stats

def seed_editorial_v38_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        result=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**result}
