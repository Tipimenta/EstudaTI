"""V77: cobertura dos tópicos-base, instalação e preservação."""
def test_access_reforco_v77():
    import test_api
    from collections import Counter
    from conteudo.access_reforco_v77 import ROWS, KEY, SOURCE, MARKER, build, apply, seed_access_reforco_v77_once
    from conteudo.access_reforco_v76 import ROWS as PREVIOUS, SOURCE as OLD_SOURCE
    from conteudo.birigui_access_spec import ROLE
    from conteudo.birigui_portugues import LESSONS as P
    from conteudo.birigui_logica import LESSONS as M
    from conteudo.birigui_gerais import LESSONS as G
    from conteudo.birigui_auditoria import question_quality
    from db import tx
    basic = {(s,"ACCESS 2027: "+prefix+" · "+r[0])
             for s,prefix,lessons in [("Língua Portuguesa","Português",P),("Raciocínio Lógico","Matemática",M),("Conhecimentos Gerais","Atualidades",G)]
             for r in lessons}
    old = {(s,t) for s,t,*_ in PREVIOUS}
    new = {(s,t) for s,t,*_ in ROWS}
    assert len(basic)==51 and basic <= old|new
    assert not old&new
    assert len(ROWS)==len(build())==39
    assert Counter(s for s,*_ in ROWS)=={
        "Língua Portuguesa":7,"Raciocínio Lógico":13,"Conhecimentos Gerais":7,
        "Redes de Computadores":2,"Sistemas Operacionais e Virtualização":2,
        "Banco de Dados e SQL":1,"Engenharia de Software":2,
        "Segurança da Informação":2,"Governança e Gestão de TI":1,"Legislação e Governo Digital":2,
    }
    assert seed_access_reforco_v77_once()=={"installed":False}
    with tx() as db:
        assert db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,))
        rid=db.val("""SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE e.org=? AND r.name=?""",("Prefeitura de Birigui/SP",ROLE))
        assert db.val("SELECT SUM(questions) FROM role_subjects WHERE role_id=?",(rid,))==40
        indexed={(r["subject"],r["title"]):r for r in db.q("""
            SELECT s.name subject,t.name title,t.id tid,l.id,l.body
            FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
            JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id
            WHERE rt.role_id=?""",(rid,))}
        for subject,title,section,q in build():
            row=indexed[(subject,title)]
            assert row["body"].count(MARKER)==1 and section in row["body"],title
            saved=db.one("SELECT * FROM questions WHERE topic_id=? AND statement=? AND source=?",(row["tid"],q["statement"],SOURCE))
            assert saved and saved["origin"]=="autoral" and not saved["banca"]
            assert saved["answer"]==q["answer"] and question_quality(saved)==(True,True)
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(SOURCE,))==39
        assert db.val("SELECT COUNT(*) FROM questions WHERE source=?",(OLD_SOURCE,))==56
        assert apply(db)=={"updated":0,"already_reviewed":39,"questions":0,"skipped":[]}
        subject,title,section,_=build()[0]
        row=indexed[(subject,title)]
        oldbody=row["body"].split("\n\n---\n\n"+MARKER,1)[0]+"\n\nMaterial personalizado."
        db.x("UPDATE lessons SET body=? WHERE id=?",(oldbody,row["id"]))
        assert apply(db)=={"updated":1,"already_reviewed":38,"questions":0,"skipped":[]}
        newbody=db.val("SELECT body FROM lessons WHERE id=?",(row["id"],))
        assert newbody.startswith(oldbody) and section in newbody
        db.x("UPDATE lessons SET status='rascunho' WHERE id=?",(row["id"],))
        stats=apply(db)
        assert len(stats["skipped"])==1 and stats["questions"]==stats["updated"]==0
        db.rollback()
