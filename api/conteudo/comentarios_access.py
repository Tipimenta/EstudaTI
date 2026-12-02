"""Comentários pedagógicos baseados nos cadernos ACCESS cadastrados.

Só publica comentário quando:
- a prova corresponde ao identificador exato;
- a questão foi efetivamente concluída pelo aluno;
- há razões para todas as alternativas individualizadas e conceito explicativo;
- o gabarito não é confundido com anotação editorial.
"""
from __future__ import annotations

from .comentarios_ufac_ti_a import EXPLANATIONS as A
from .comentarios_ufac_ti_b import EXPLANATIONS as B
from .comentarios_ufac_ti_c import EXPLANATIONS as C
from .comentarios_ufac_gerais_a import EXPLANATIONS as D
from .comentarios_ufac_gerais_b import EXPLANATIONS as E
from .comentarios_unipampa_ti import EXPLANATIONS as U
from .comentarios_unipampa_gerais_a import EXPLANATIONS as UG
from .comentarios_unipampa_gerais_b import EXPLANATIONS as UG2
from .comentarios_ufj_ti import EXPLANATIONS as J
from .comentarios_ufj_gerais import EXPLANATIONS as JG
from .provas_access_oficiais import PAPERS
from .comentarios_crmpa import EXPLANATIONS as CRM
from .comentarios_apiai import EXPLANATIONS as APIAI
from .comentarios_ufj_redes import EXPLANATIONS as REDES

OFFICIAL_SLUG = "ufac-2025-analista-ti-tipo1"
UFAC = next(p for p in PAPERS if p["slug"] == OFFICIAL_SLUG)
EXPLANATIONS = {}
for part in (A, B, C, D, E):
    for number, item in part.items():
        n = int(number)
        if n in EXPLANATIONS:
            raise ValueError(f"Comentário duplicado: {n}")
        EXPLANATIONS[n] = item

assert set(EXPLANATIONS) == set(range(1, 61))
for number, item in EXPLANATIONS.items():
    assert len(item["options"]) == UFAC["options"] == 5
    assert len(item["lesson"]) >= 120
    assert all(len(v) >= 55 for v in item["options"])
    assert UFAC["answer_key"][number-1] in "ABCDEX"


UNIPAMPA_SLUG = "unipampa-2026-ti-tipo1"
PAPERS_BY_SLUG = {p["slug"]: p for p in PAPERS}
UFJ_SLUG = "ufj-2023-analista-ti-sistemas"
BY_PAPER = {OFFICIAL_SLUG: EXPLANATIONS, UNIPAMPA_SLUG: {int(n): v for part in (U, UG, UG2) for n, v in part.items()}, UFJ_SLUG: {int(n): v for part in (J, JG) for n, v in part.items()}, "crm-pa-2026-analista-ti-tipo1": CRM, "apiai-2024-assistente-ti": APIAI, "ufj-2023-analista-ti-redes": {**{int(n): {**v, "reference": v.get("reference", "").replace("100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf", "100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf")} for n,v in JG.items()}, **{int(n): v for n,v in REDES.items()}}}
for slug, items in BY_PAPER.items():
    paper = PAPERS_BY_SLUG[slug]
    for number, item in items.items():
        assert 1 <= number <= len(paper["answer_key"])
        assert len(item["options"]) == paper["options"]
        assert len(item["lesson"]) >= 120
        assert all(len(v) >= 55 for v in item["options"])
        assert len(set(item["options"])) == paper["options"]
        assert paper["answer_key"][number-1] in "ABCD" + ("E" if paper["options"] == 5 else "") + "X"


def coverage(paper_slug: str) -> dict:
    matched = BY_PAPER.get(paper_slug, {})
    total = len(PAPERS_BY_SLUG[paper_slug]["answer_key"])
    return {
        "commented": len(matched),
        "total": total,
        "status": "parcial" if matched and len(matched) < total
                  else "pendente" if not matched else "completo",
        "scope": "comentários autorais de teoria e alternativas, somente após entrega",
    }


def get_explanation(paper_slug: str, question: int, answer: str) -> dict | None:
    item = BY_PAPER.get(paper_slug, {}).get(question)
    if item is None:
        return None
    paper = PAPERS_BY_SLUG[paper_slug]
    annulled = answer == "X"
    return {
        "question": question,
        "topic": item["topic"],
        "theory": item["lesson"],
        "alternatives": [
            {
                "letter": chr(65 + idx),
                "reason": reason,
                "officially_correct": not annulled and chr(65 + idx) == answer,
            }
            for idx, reason in enumerate(item["options"])
        ],
        "answer": "ANULADA" if annulled else answer,
        "annulled": annulled,
        "caution": item.get("notes", ""),
        "source": paper["exam"],
        "official_key": paper["key_url"],
        "question_reference": item.get("reference", paper["exam"]),
        "editorial_status": "autoral — baseado na prova real e gabarito, não é comentário oficial da banca",
    }
