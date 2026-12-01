"""Comentários pedagógicos verificados no PDF UFAC/ACCESS 2025, Tipo 1.

Só publica comentário quando:
- a prova corresponde ao identificador exato;
- a questão foi efetivamente concluída pelo aluno;
- há 5 razões individualizadas e conceito explicativo;
- o gabarito não é confundido com anotação editorial.
"""
from __future__ import annotations

from .comentarios_ufac_ti_a import EXPLANATIONS as A
from .comentarios_ufac_ti_b import EXPLANATIONS as B
from .comentarios_ufac_ti_c import EXPLANATIONS as C
from .comentarios_ufac_gerais_a import EXPLANATIONS as D
from .comentarios_ufac_gerais_b import EXPLANATIONS as E
from .provas_access_oficiais import PAPERS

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


def coverage(paper_slug: str) -> dict:
    matched = EXPLANATIONS if paper_slug == OFFICIAL_SLUG else {}
    return {
        "commented": len(matched),
        "total": len(next(p["answer_key"] for p in PAPERS if p["slug"] == paper_slug)),
        "status": "parcial" if matched and len(matched) < len(UFAC["answer_key"])
                  else "pendente" if not matched else "completo",
        "scope": "comentários autorais de teoria e alternativas, somente após entrega",
    }


def get_explanation(paper_slug: str, question: int, answer: str) -> dict | None:
    if paper_slug != OFFICIAL_SLUG:
        return None
    item = EXPLANATIONS.get(question)
    if item is None:
        return None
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
        "source": UFAC["exam"],
        "official_key": UFAC["key_url"],
        "editorial_status": "autoral — baseado na prova real e gabarito, não é comentário oficial da banca",
    }
