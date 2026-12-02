"""Auditoria editorial da trilha instalada, sempre em banco temporário isolado."""
import os
import sys
import tempfile
from pathlib import Path
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"api"))

def main():
    with tempfile.TemporaryDirectory(prefix="birigui-audit-") as directory:
        os.environ["DATABASE_URL"]=""
        os.environ["DATABASE_PATH"]=str(Path(directory)/"audit.sqlite3")
        os.environ["APP_SECRET"]="isolated-editorial-audit-"+"0"*40
        os.environ["AI_PROVIDER"]="fake"
        from app import app
        from db import tx
        from conteudo.birigui_access_spec import ROLE
        from conteudo.birigui_auditoria import audit_items
        with app.app_context(),tx() as db:
            rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",(ROLE,"Prefeitura de Birigui/SP"))
            if not rid:
                raise RuntimeError("Cargo não instalado no banco temporário")
            result=audit_items(db,rid)
            rows=result["inventory"]
            print("=== INVENTÁRIO BIRIGUI — BANCO TEMPORÁRIO ===")
            for key in ("total","published_lessons","guided_lessons","source_checked_lessons","under_15","without_material","needs_questions","facets_total","facets_without_lesson"):
                print(f"{key}: {result[key]}")
            print("Questões válidas vinculadas:",sum(r["questions"] for r in rows))
            print("Questões com quatro justificativas distintas e explicação:",result["fully_reasoned_questions"])
            print("Questões inválidas estruturalmente:",result["invalid_questions"])
            print("Questões válidas com justificativas incompletas:",result["incomplete_rationales"])
            print("Tópicos com menos de 5 questões:",sum(r["questions"]<5 for r in rows))
            print("Tópicos com menos de 3 questões:",sum(r["questions"]<3 for r in rows))
            print("Tópicos sem nenhuma questão justificada:",sum(r["reasoned"]==0 for r in rows))
            print("Tópicos com revisão de fonte registrada:",sum(bool(r["source_checked"]) for r in rows))
            print("\n=== FILA EDITORIAL COMPLETA (não confundir com lacunas comprovadas do edital) ===")
            for r in sorted(rows,key=lambda r:(r["questions"],r["reasoned"],r["subject"],r["name"])):
                if r["questions"]<5 or r["reasoned"]<r["questions"] or r["invalid_questions"] or not r["source_checked"]:
                    print(f"{r['subject']} | {r['questions']} questões | {r['reasoned']} justificadas | inválidas={r['invalid_questions']} | fonte revisada={bool(r['source_checked'])} | {r['name']}")
            for subject in sorted({r["subject"] for r in rows}):
                items=[r for r in rows if r["subject"]==subject]
                bands=Counter("0" if r["questions"]==0 else "1-4" if r["questions"]<5 else "5-14" if r["questions"]<15 else "15+" for r in items)
                print(f"\n{subject}: {len(items)} tópicos; {dict(sorted(bands.items()))}")
                for r in sorted(items,key=lambda r:(r["questions"],r["name"]))[:10]:
                    print(f"  {r['questions']:3} questões | {r['reasoned']:3} justificadas | {r['name']}")
            print("\n=== QUESTÕES COM PENDÊNCIA ESTRUTURAL (somente banco temporário) ===")
            from conteudo.birigui_auditoria import question_quality
            import json
            for q in db.q("""SELECT q.id,q.fingerprint,q.statement,q.options,q.answer,q.explanation,
                                    q.rationales,q.source,q.origin,t.name AS topic,s.name AS subject
                             FROM role_topics rt JOIN questions q ON q.topic_id=rt.topic_id
                             JOIN topics t ON t.id=q.topic_id JOIN subjects s ON s.id=q.subject_id
                             WHERE rt.role_id=? AND q.kind='multipla' AND q.status='publicada'
                               AND q.answer<>'X' ORDER BY q.id""",(rid,)):
                valid,reasoned=question_quality(q)
                if not reasoned:
                    print("PENDENCIA_QUESTAO "+json.dumps(dict(q),ensure_ascii=False,sort_keys=True))
            print("\n=== COMPONENTES SEM AULA IDENTIFICADA PELO TÍTULO ===")
            for section in result["sections"]:
                for item in section["items"]:
                    if not item["lessons"]:
                        print(f"GRUPO {item['code']} | {item['title']}")
                    for facet in item["facets"]:
                        if not facet["lessons"]:
                            print(f"{item['code']} | {facet['name']}")
            readiness=result["readiness"]
            print("\n=== CRITÉRIOS DE ENTREGA INICIAL ===")
            for key,ok in readiness["checks"].items():
                print(f"{key}: {'OK' if ok else 'PENDENTE'}")
            print("Prontidão estrutural:",readiness["structurally_ready"])
            print("Expansão futura (não bloqueante):",readiness["topics_under_5"],"tópicos abaixo de cinco questões;",readiness["lessons_without_source_review"],"aulas sem revisão de fonte registrada.")
            print(readiness["notice"])
            print("\nAviso:",result["notice"])
            if not readiness["structurally_ready"]:
                raise SystemExit("Critérios de entrega pendentes: "+", ".join(readiness["blocking"]))

if __name__=="__main__":
    main()
