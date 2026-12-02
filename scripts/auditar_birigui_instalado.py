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
            for subject in sorted({r["subject"] for r in rows}):
                items=[r for r in rows if r["subject"]==subject]
                bands=Counter("0" if r["questions"]==0 else "1-4" if r["questions"]<5 else "5-14" if r["questions"]<15 else "15+" for r in items)
                print(f"\n{subject}: {len(items)} tópicos; {dict(sorted(bands.items()))}")
                for r in sorted(items,key=lambda r:(r["questions"],r["name"]))[:10]:
                    print(f"  {r['questions']:3} questões | {r['reasoned']:3} justificadas | {r['name']}")
            print("\n=== COMPONENTES SEM AULA IDENTIFICADA PELO TÍTULO ===")
            for section in result["sections"]:
                for item in section["items"]:
                    if not item["lessons"]:
                        print(f"GRUPO {item['code']} | {item['title']}")
                    for facet in item["facets"]:
                        if not facet["lessons"]:
                            print(f"{item['code']} | {facet['name']}")
            print("\nAviso:",result["notice"])

if __name__=="__main__":
    main()
