"""Trilha integrada de TI e ampliação in-place da Petrobras.

Não modifica os tópicos ou matrículas de Birigui, nem cria cópias de aulas
compartilhadas. O plano integrado é uma terceira opção de matrícula, formada
pela união dos IDs existentes. Progressos, notas e revisões são por usuário/tópico.
"""
from __future__ import annotations

from collections import defaultdict
from db import now, tx
from .loader import load_pack, _subject
from .birigui_access_spec import ROLE as BIRIGUI_ROLE, EDITAL_URL, TI_SUBJECTS
from .petrobras_base_comum import ROLE as LEGACY_ROLE, ORG as PETROBRAS_ORG
from .petrobras_ti_modulos import MODULES, SHARED_DRILLS, SOURCE

KEY = "content_petrobras_ti_integrado_v91"
PETROBRAS_ROLE = "Análise de Sistemas — Infraestrutura (referência 2021)"
INTEGRATED_ORG = "Estudo integrado"
INTEGRATED_ROLE = "Birigui + Petrobras — TI integrada"
HISTORICAL = "https://cdn.cebraspe.org.br/concursos/PETROBRAS_21_NS/arquivos/ED_1_PETROBRAS_PSP1_2021_ABERTURA.PDF"
PREFIX = "Petrobras TI (2021) · "
PETROBRAS_SUBJECTS = (
    "Língua Portuguesa", "Língua Inglesa", "Raciocínio Lógico",
    *(name for name, _ in TI_SUBJECTS if name != "Legislação e Governo Digital"),
)
# Pesos didáticos, não uma distribuição oficial por disciplina.
PETROBRAS_WEIGHTS = {"Língua Portuguesa": 3, "Língua Inglesa": 2, "Raciocínio Lógico": 1,
                    "Redes de Computadores": 2, "Sistemas Operacionais e Virtualização": 2,
                    "Segurança da Informação": 2}


def _ce(statement, answer, explanation):
    return {"kind": "certo_errado", "statement": statement, "options": ["Certo", "Errado"],
            "answer": answer, "explanation": explanation, "origin": "autoral",
            "banca": "Cebraspe", "source": SOURCE}


def build_pack():
    groups = defaultdict(list)
    for i, row in enumerate(MODULES):
        subject, title, theory, example, pitfall, true, why_true, false, why_false, prompt, correct, distractors = row
        if len(theory) < 400 or len(example) < 80 or len(set([correct, *distractors])) != 4:
            raise ValueError(f"Módulo incompleto: {title}")
        options = list(distractors)
        position = i % 4
        options.insert(position, correct)
        key = "ABCD"[position]
        body = f"""# {title}

**Referência histórica:** Petrobras, PSP RH 2021.1, nível superior, ênfase Infraestrutura. Material autoral para preparação antecipada; não é um novo edital. 

## Conceitos e fundamentos

{theory}

## Exemplo desenvolvido

{example}

## Armadilhas de prova

{pitfall}

## Treino no estilo Cebraspe

**{true}** 

Gabarito: Certo. {why_true}

**{false}** 

Gabarito: Errado. {why_false}

## Exercício de aplicação

**{prompt}**

{chr(10).join(f"{letter}) {option}" for letter, option in zip("ABCD", options))}

Gabarito: {key}. {correct}

## Revisão ativa

Explique os conceitos acima com suas próprias palavras. Refaça o exemplo e justifique o gabarito antes de passar à próxima aula.

**Referência:** [Edital histórico de 2021 — Anexo III]({HISTORICAL}). Exercícios inéditos, não oficiais.
"""
        groups[subject].append({
            "name": PREFIX + title, "general": True,
            "lesson": {"body": body, "summary": theory[:360], "minutes": 30, "origin": "autoral"},
            "questions": [
                _ce(true, "C", why_true), _ce(false, "E", why_false),
                {"kind": "multipla", "statement": prompt, "options": options, "answer": key,
                 "explanation": f"{correct} {pitfall}", "origin": "autoral", "source": SOURCE},
            ],
            "flashcards": [
                {"front": true, "back": "Certo. " + why_true, "origin": "autoral"},
                {"front": false, "back": "Errado. " + why_false, "origin": "autoral"},
                {"front": prompt, "back": correct + " " + pitfall, "origin": "autoral"},
            ],
        })
    # Reutiliza as aulas explícitas já existentes, acrescentando apenas exercícios.
    for subject, title, statement, answer, explanation in SHARED_DRILLS:
        prefix = "ACCESS 2027: Português" if subject == "Língua Portuguesa" else "ACCESS 2027: Matemática"
        groups[subject].append({"name": f"{prefix} · {title}", "questions": [_ce(statement, answer, explanation)]})
    return {"subjects": [{"name": subject, "topics": topics} for subject, topics in groups.items()],
            "exams": [], "discursives": []}


def _role(db, org, name):
    return db.one("SELECT r.id, e.id AS exam_id FROM roles r JOIN exams e ON e.id=r.exam_id "
                  "WHERE e.org=? AND r.name=?", (org, name))


def _link(db, rid, sids, tids, weights=None):
    db.many("""INSERT INTO role_subjects(role_id,subject_id,weight,questions,position)
               VALUES (?,?,?,?,?) ON CONFLICT(role_id,subject_id) DO UPDATE SET
               weight=excluded.weight,questions=excluded.questions,position=excluded.position""",
            [(rid, sid, (weights or {}).get(sid, 1), 0, pos) for pos, sid in enumerate(sids)])
    db.many("INSERT INTO role_topics(role_id,topic_id) VALUES (?,?) ON CONFLICT(role_id,topic_id) DO NOTHING",
            [(rid, tid) for tid in sorted(tids)])


def seed_petrobras_ti_integrado_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,)):
            return {"installed": False, "reason": "already_installed"}
        birigui = _role(db, "Prefeitura de Birigui/SP", BIRIGUI_ROLE)
        petrobras = _role(db, PETROBRAS_ORG, LEGACY_ROLE)
        if not birigui or not petrobras:
            raise ValueError("Trilhas originais ausentes: abortando integração para preservar dados.")
        bid, pid = birigui["id"], petrobras["id"]
        original_b = db.q("""SELECT t.id AS topic_id,t.subject_id,t.name,s.name AS subject
                            FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
                            JOIN subjects s ON s.id=t.subject_id
                            JOIN lessons l ON l.topic_id=t.id AND l.status='publicado'
                            WHERE rt.role_id=?""", (bid,))
        # Garante que exercícios compartilhados não gerem tópicos órfãos.
        existing = {(r["subject"], r["name"]) for r in original_b}
        pack = build_pack()
        for s in pack["subjects"]:
            for t in s["topics"]:
                if not t.get("lesson") and (s["name"], t["name"]) not in existing:
                    raise ValueError(f"Aula compartilhada ausente: {t['name']}")
        added = load_pack(db, pack)
        if added["lessons"] != len(MODULES):
            raise ValueError("Quantidade inesperada de módulos novos; migração cancelada.")
        sid_by_name = {n: _subject(db, n) for n in PETROBRAS_SUBJECTS}
        p_sids = [sid_by_name[n] for n in PETROBRAS_SUBJECTS]
        # Todos os tópicos comuns relevantes: português, lógica e seis áreas de TI.
        shared = {r["topic_id"] for r in original_b if r["subject"] in PETROBRAS_SUBJECTS}
        legacy = {r["topic_id"] for r in db.q("SELECT topic_id FROM role_topics WHERE role_id=?", (pid,))}
        new_topics = set()
        for s in pack["subjects"]:
            for t in s["topics"]:
                if t.get("lesson"):
                    row = db.one("SELECT id FROM topics WHERE subject_id=? AND name=?",
                                 (sid_by_name[s["name"]], t["name"]))
                    if not row:
                        raise ValueError(f"Módulo ausente: {t['name']}")
                    new_topics.add(row["id"])
        p_topics = shared | legacy | new_topics
        _link(db, pid, p_sids, p_topics, {sid_by_name[n]: w for n,w in PETROBRAS_WEIGHTS.items()})
        db.x("UPDATE exams SET name=?, banca=?, edital_url=?, notes=? WHERE id=?",
             ("Preparação pré-edital — TI nível superior", "Cebraspe (referência histórica)", HISTORICAL,
              "PRE_EDITAL_PETROBRAS; PSP RH 2021.1 nível superior, ênfase Infraestrutura; "
              "PSP 2023.2 nível técnico apenas complementar para matemática. Não existe novo edital associado. "
              "Pesos do treino são didáticos; o edital histórico previa 50 básicos e 70 específicos.",
              petrobras["exam_id"]))
        db.x("UPDATE roles SET name=?,level=?,description=? WHERE id=?",
             (PETROBRAS_ROLE, "superior (preparação)",
              "Aulas compartilhadas com Birigui, inglês, raciocínio lógico e conhecimentos específicos de TI. "
              "Referência histórica de 2021; matemática geral permanece complementar. "
              "Provas oficiais têm correção separada; o novo edital poderá mudar.", pid))
        # União: inclui também conhecimentos gerais/legislação municipal e demais conteúdos de Birigui.
        b_sids = [r["subject_id"] for r in db.q(
            "SELECT subject_id FROM role_subjects WHERE role_id=? ORDER BY position", (bid,))]
        integrated_sids = list(dict.fromkeys([*b_sids, *p_sids]))
        b_topics = {r["topic_id"] for r in db.q("SELECT topic_id FROM role_topics WHERE role_id=?", (bid,))}
        union = b_topics | p_topics
        ts = now()
        eid = db.insert("exams", {"org": INTEGRATED_ORG, "name": "Preparação TI — Birigui e Petrobras",
                                 "banca": "ACCESS + Cebraspe (treino)", "year": None, "edital_url": EDITAL_URL,
                                 "notes": "ESTUDA_INTEGRADO_V91; trilha didática, não é edital único. "
                                          "Birigui: Edital 220/2026; Petrobras: referência histórica 2021. "
                                          "Provas e critérios de pontuação separados.",
                                 "published": 1, "created_at": ts})
        rid = db.insert("roles", {"exam_id": eid, "name": INTEGRATED_ROLE, "level": "superior",
                                  "exam_date": None, "question_style": "multipla",
                                  "description": "Estude uma vez para os dois concursos: português, matemática, gerais, "
                                                 "inglês e TI. As aulas em comum têm o mesmo ID e progresso. "
                                                 "As provas e os simulados por banca mantêm critérios separados.",
                                  "created_at": ts})
        _link(db, rid, integrated_sids, union)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)", (KEY, ts))
        return {"installed": True, "petrobras_role_id": pid, "integrated_role_id": rid,
                "shared_topics": len(shared), "petrobras_topics": len(p_topics),
                "integrated_topics": len(union), "integrated_subjects": len(integrated_sids), **added}
