"""Trilha provisória Petrobras com reaproveitamento real do currículo comum.

Não representa edital aberto. A referência é o PSP Petrobras 2023.2, de nível
técnico, e serve apenas para antecipar Português e Matemática. Os tópicos já
existentes são ligados pelos mesmos IDs; por isso aula, notas e progresso não
são duplicados entre Birigui e Petrobras.
"""
from __future__ import annotations

from db import now, tx
from .loader import _subject, load_pack
from .birigui_logica import LESSONS as MATEMATICA_EXISTENTE
from .birigui_portugues import LESSONS as PORTUGUES_EXISTENTE

KEY = "content_petrobras_base_comum_provisoria_v1"
ORG = "Petrobras"
EXAM = "Preparação pré-edital — base comum"
ROLE = "Base comum provisória — Português e Matemática"
OFFICIAL_PAGE = "https://petrobras.com.br/quem-somos/concursos"
HISTORICAL_NOTICE = "PSP RH 2023.2 (referência histórica; não é novo edital)"


LACUNAS = [
    (
        "Funções e equações exponenciais",
        "Em uma função exponencial f(x)=aˣ, a base satisfaz a>0 e a≠1. "
        "Quando a>1 a função cresce; quando 0<a<1 ela decresce. Em equações, "
        "reescrever os membros na mesma base permite comparar os expoentes.",
        "Resolva 2^(x+1)=16. Como 16=2^4, x+1=4 e x=3. A conferência dá "
        "2^(3+1)=16.",
        "A base não pode ser negativa na definição real geral. Não confunda "
        "crescimento exponencial com crescimento linear e sempre confira o domínio.",
        "A equação 3^(x−1)=27 possui solução x=4.", "C",
        "27=3³; logo x−1=3 e x=4.",
    ),
    (
        "Funções e equações logarítmicas",
        "log_a(b)=x significa aˣ=b, com a>0, a≠1 e b>0. Produtos viram soma "
        "de logaritmos, quocientes viram diferença e potências descem como fator.",
        "log₂(32)=5 porque 2⁵=32. Em log₃(x−1)=2, passe à forma exponencial: "
        "x−1=9, portanto x=10, que respeita x−1>0.",
        "O argumento do logaritmo deve ser positivo. Uma solução algébrica que "
        "zere ou torne negativo o argumento deve ser descartada.",
        "Se log₂(x)=6, então x=64.", "C",
        "Pela definição, log₂(x)=6 equivale a x=2⁶=64.",
    ),
    (
        "Matemática financeira",
        "Juro simples usa J=C·i·t e M=C+J. Juro composto usa M=C(1+i)^t. "
        "Taxa e tempo precisam estar na mesma unidade; percentuais devem ser "
        "convertidos para forma decimal nos cálculos.",
        "R$1.000 a 2% ao mês por 3 meses gera, no regime simples, J=1000×0,02×3=60 "
        "e M=R$1.060. No composto, M=1000×1,02³=R$1.061,21.",
        "Não some percentuais sucessivos no regime composto. Diferencie capital, "
        "juros e montante e verifique se a taxa é mensal, anual ou de outro período.",
        "No juro simples, R$2.000 a 1% ao mês por 5 meses produz R$100 de juros.", "C",
        "J=2000×0,01×5=100.",
    ),
]


def _gap_pack() -> dict:
    topics = []
    for title, concept, example, pitfall, statement, answer, explanation in LACUNAS:
        body = f"""# {title}

## Conceito

{concept}

## Exemplo resolvido

{example}

## Atenção

{pitfall}

## Item no estilo certo ou errado

**{statement}**

**Gabarito:** {answer}. {explanation}

**Origem:** aula e item autorais. Conteúdo antecipatório baseado no programa
histórico do PSP Petrobras 2023.2; não indica edital novo nem garante cobrança.
"""
        topics.append({
            "name": f"Petrobras (histórico) · {title}",
            "general": True,
            "lesson": {"body": body, "summary": concept, "minutes": 25, "origin": "autoral"},
            "questions": [{
                "kind": "certo_errado", "statement": statement,
                "options": ["Certo", "Errado"], "answer": answer,
                "explanation": explanation, "origin": "autoral",
                "banca": "Cebraspe", "year": 2023,
                "source": "Inédita autoral — referência ao PSP Petrobras 2023.2 (não oficial)",
            }],
            "flashcards": [
                {"front": f"Qual é a ideia central de {title}?", "back": concept},
                {"front": f"Qual cuidado tomar em {title}?", "back": pitfall},
            ],
        })
    return {"subjects": [{"name": "Raciocínio Lógico", "topics": topics}], "exams": [], "discursives": []}


def _existing_names(prefix: str, lessons: list[list]) -> list[str]:
    return [f"ACCESS 2027: {prefix} · {row[0]}" for row in lessons]


def seed_petrobras_base_once() -> dict:
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,)):
            return {"installed": False, "reason": "already_installed"}

        added = load_pack(db, _gap_pack())
        ts = now()
        eid = db.insert("exams", {
            "org": ORG, "name": EXAM, "banca": "Cebraspe (referência histórica)",
            "year": None, "edital_url": OFFICIAL_PAGE,
            "notes": f"PRE_EDITAL_PETROBRAS; {HISTORICAL_NOTICE}. "
                     "Não existe novo edital associado a esta trilha.",
            "published": 1, "created_at": ts,
        })
        rid = db.insert("roles", {
            "exam_id": eid, "name": ROLE, "level": "provisório",
            "exam_date": None, "question_style": "certo_errado",
            "description": "Reaproveita aulas e progresso de Português e Matemática. "
                           "Conteúdos específicos serão adicionados somente após a escolha "
                           "do cargo ou publicação de novo edital oficial.",
            "created_at": ts,
        })

        selections = [
            ("Língua Portuguesa", _existing_names("Português", PORTUGUES_EXISTENTE)),
            ("Raciocínio Lógico", _existing_names("Matemática", MATEMATICA_EXISTENTE)
             + [f"Petrobras (histórico) · {row[0]}" for row in LACUNAS]),
        ]
        links = []
        reused = 0
        for position, (subject, names) in enumerate(selections):
            sid = _subject(db, subject)
            db.x("""INSERT INTO role_subjects(role_id,subject_id,weight,questions,position)
                    VALUES (?,?,?,?,?)""", (rid, sid, 1, 0, position))
            placeholders = ",".join("?" for _ in names)
            rows = db.q(
                f"SELECT id,name FROM topics WHERE subject_id=? AND name IN ({placeholders})",
                (sid, *names),
            )
            found = {row["name"] for row in rows}
            missing = set(names) - found
            if missing:
                raise ValueError(f"Tópicos compartilhados ausentes em {subject}: {sorted(missing)}")
            links.extend((rid, row["id"]) for row in rows)
            reused += sum(not row["name"].startswith("Petrobras (histórico)") for row in rows)

        db.many("INSERT INTO role_topics(role_id,topic_id) VALUES (?,?)", links)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)", (KEY, ts))
        return {"installed": True, "role_id": rid, "shared_topics": reused,
                "exclusive_topics": len(LACUNAS), "linked_topics": len(links), **added}
