"""Auditoria prudente por subitem do Anexo II de Birigui.

O pareamento de títulos é heurístico: sugere material e lacunas sem
declarar que uma aula cobre integralmente o edital ou que a ACCESS cobrou
determinado subitem. Só considera tópicos VINCULADOS ao cargo.
"""
from __future__ import annotations

import unicodedata

from .birigui_access_spec import OFFICIAL_SECTIONS, TI_SUBJECTS

# Termos indicativos selecionados manualmente a partir dos subitens do edital.
# Deliberadamente exigimos termos específicos (evita marcar qualquer aula de TI).
MATCH = {
    "P1": ["interpretacao", "inferencia", "semantica", "regencia", "crase",
           "coesao", "figuras", "tipologia", "genero textual", "sintaxe",
           "pontuacao", "concordancia", "morfologia"],
    "P2": ["ortografia"],
    "P3": ["acentuacao"],
    "M1": ["equacoes do 1", "equacoes do 2", "equacoes, progress", "equacao"],
    "M2": ["inequacoes"],
    "M3": ["funcao do 1", "funcao do 2"],
    "M4": ["geometria analitica"],
    "M5": ["combinatoria", "probabilidade", "permutacao", "arranjos"],
    "M6": ["regressao ou reversao"],
    "M7": ["logica dedutiva", "proposicoes", "argumentativa"],
    "M8": ["logica matematica", "tabelas-verdade", "de morgan"],
    "M9": ["regra de tres"],
    "M10": ["sequencias logicas", "progress oes", "sequencias"],
    "M11": ["conjuntos numericos"],
    "M12": ["matrizes", "determinantes", "sistemas lineares"],
    "M13": ["polinomios"],
    "M14": ["razoes especiais"],
    "M15": ["progressoes aritmetica", "progressoes e sequencias", "progressao"],
    "M16": ["conjuntos: pertinencia", "conjuntos e inclusao", "conjuntos e inclusao-exclusao"],
    "M17": ["geometria plana", "geometria espacial"],
    "M18": ["trigonometria"],
    "G1": ["birigui", "politica", "economia", "sociedade", "tecnologia",
           "energia", "meio ambiente", "relacoes internacionais",
           "seguranca publica", "arte", "noticias"],
    "1.1": ["governanca", "planejamento estrategico"],
    "1.2": ["pdti", "plano diretor"],
    "1.3": ["itil", "sla", "slo", "sli", "incidente", "nivel de servico"],
    "1.4": ["scrum", "kanban", "agilidade", "projeto", "agil"],
    "2.1": ["arquitetura de computadores", "servidores fisicos", "processadores", "hardware"],
    "2.2": ["virtualizacao", "nuvem", "docker", "conteineres", "hipervisor"],
    "2.3": ["windows", "linux", "active directory", "gpo", "systemd"],
    "2.4": ["armazenamento", "raid", "backup", "disponibilidade", "recuperacao"],
    "3.1": ["osi", "tcp/ip", "encapsulamento"],
    "3.2": ["ipv4", "ipv6", "cidr", "sub-redes", "subnetting", "roteamento"],
    "3.3": ["lan", "wlan", "wan", "vlan", "vpn", "redes locais"],
    "3.4": ["dns", "dhcp", "http", "https", "tcp", "udp"],
    "3.5": ["equipamentos", "monitoramento de redes", "diagnostico de rede", "switch"],
    "4.1": ["engenharia", "requisitos", "historias de usuario"],
    "4.2": ["ciclo de vida", "modelagem", "testes", "implantacao", "documentacao",
           "uml", "git", "ci/cd"],
    "4.3": ["orientada a objetos", "api", "rest", "integracao"],
    "4.4": ["sql", "banco", "relacional", "join", "transac", "normalizacao", "indice"],
    "5.1": ["cia", "confidencialidade", "integridade", "autenticidade"],
    "5.2": ["identidades", "controle de acesso", "autenticacao", "mfa", "zero trust"],
    "5.3": ["criptografia", "certificados", "pki", "tls"],
    "5.4": ["vulnerabilidade", "ameacas", "ransomware", "maliciosos", "incidentes"],
    "5.5": ["firewall", "endpoint", "logs", "continuidade", "rto", "rpo", "backup"],
    "6.1": ["contratacao", "licitacao", "planejamento"],
    "6.2": ["etp", "termo de referencia", "especificacao tecnica"],
    "6.3": ["fiscalizacao", "gestao de contratos", "contratos de ti"],
    "6.4": ["14.133", "licitacao"],
    "7.1": ["lgpd", "13.709"],
    "7.2": ["poder publico", "setor publico", "governanca de dados", "titulares"],
    "7.3": ["lai", "acesso a informacao", "transparencia"],
    "7.4": ["governo digital", "14.129"],
}
# Facetas editoriais independentes: indícios por título, não certificação.
FACETS = {
  "P1": [
    [
      "Interpretação e inferência",
      "interpretacao",
      "inferencia",
      "compreensao textual"
    ],
    [
      "Semântica",
      "semantica",
      "denotacao",
      "conotacao"
    ],
    [
      "Regência",
      "regencia"
    ],
    [
      "Crase",
      "crase"
    ],
    [
      "Figuras de linguagem",
      "figuras"
    ],
    [
      "Coesão",
      "coesao",
      "coerencia"
    ],
    [
      "Gêneros e tipologia",
      "genero",
      "tipologia"
    ],
    [
      "Morfossintaxe",
      "morfossintaxe",
      "morfologia",
      "sintaxe",
      "classes de palavras"
    ],
    [
      "Pontuação",
      "pontuacao"
    ],
    [
      "Concordância",
      "concordancia"
    ]
  ],
  "M1": [
    [
      "Primeiro grau",
      "equacoes do 1",
      "equacao do 1"
    ],
    [
      "Segundo grau",
      "equacoes do 2",
      "equacao do 2"
    ]
  ],
  "M2": [
    [
      "Primeiro grau",
      "inequacoes do 1"
    ],
    [
      "Segundo grau",
      "inequacoes do 2"
    ]
  ],
  "M3": [
    [
      "Primeiro grau",
      "funcao do 1"
    ],
    [
      "Segundo grau",
      "funcao do 2"
    ]
  ],
  "M5": [
    [
      "Combinatória",
      "combinatoria",
      "permutacao",
      "arranjos"
    ],
    [
      "Probabilidade",
      "probabilidade"
    ]
  ],
  "M12": [
    [
      "Matrizes",
      "matrizes"
    ],
    [
      "Determinantes",
      "determinantes"
    ],
    [
      "Sistemas lineares",
      "sistemas lineares"
    ]
  ],
  "M15": [
    [
      "PA",
      "aritmetica",
      "progressao aritmetica"
    ],
    [
      "PG",
      "geometrica",
      "progressao geometrica"
    ]
  ],
  "M17": [
    [
      "Plana",
      "geometria plana"
    ],
    [
      "Espacial",
      "geometria espacial",
      "plana e espacial"
    ]
  ],
  "G1": [
    [
      "Política",
      "politica"
    ],
    [
      "Economia",
      "economia",
      "inflacao"
    ],
    [
      "Sociedade",
      "sociedade"
    ],
    [
      "Educação",
      "educacao"
    ],
    [
      "Tecnologia",
      "tecnologia"
    ],
    [
      "Energia",
      "energia"
    ],
    [
      "Relações internacionais",
      "relacoes internacionais"
    ],
    [
      "Sustentabilidade",
      "sustentabilidade",
      "meio ambiente"
    ],
    [
      "Segurança",
      "seguranca"
    ],
    [
      "Artes e literatura",
      "arte",
      "literatura"
    ],
    [
      "Âmbito municipal",
      "birigui",
      "municipal"
    ],
    [
      "Âmbito regional",
      "regional",
      "sao paulo"
    ]
  ],
  "1.1": [
    [
      "Governança",
      "governanca"
    ],
    [
      "Gestão",
      "gestao de ti"
    ],
    [
      "Estratégia",
      "planejamento estrategico",
      "alinhamento estrategico"
    ]
  ],
  "1.3": [
    [
      "Incidentes",
      "incidente"
    ],
    [
      "Problemas",
      "problema"
    ],
    [
      "Mudanças",
      "mudanca"
    ],
    [
      "Níveis de serviço",
      "sla",
      "nivel de servico",
      "niveis de servico"
    ]
  ],
  "1.4": [
    [
      "Projetos",
      "projeto"
    ],
    [
      "Scrum",
      "scrum"
    ],
    [
      "Kanban",
      "kanban"
    ]
  ],
  "2.1": [
    [
      "Arquitetura",
      "arquitetura de computadores",
      "processadores"
    ],
    [
      "Servidores físicos",
      "servidores fisicos",
      "hardware"
    ],
    [
      "Servidores virtuais",
      "servidores virtuais",
      "virtualizacao",
      "hipervisor"
    ]
  ],
  "2.2": [
    [
      "Virtualização",
      "virtualizacao",
      "hipervisor"
    ],
    [
      "Nuvem",
      "nuvem"
    ]
  ],
  "2.3": [
    [
      "Windows",
      "windows",
      "active directory",
      "gpo"
    ],
    [
      "Linux",
      "linux",
      "systemd"
    ],
    [
      "Serviços",
      "servicos",
      "systemd",
      "active directory"
    ]
  ],
  "2.4": [
    [
      "Armazenamento",
      "armazenamento",
      "raid"
    ],
    [
      "Disponibilidade",
      "disponibilidade",
      "redundancia"
    ],
    [
      "Desempenho",
      "desempenho"
    ],
    [
      "Backup",
      "backup"
    ],
    [
      "Recuperação",
      "recuperacao",
      "pitr"
    ]
  ],
  "3.1": [
    [
      "OSI",
      "osi"
    ],
    [
      "TCP/IP",
      "tcp/ip"
    ]
  ],
  "3.2": [
    [
      "IPv4",
      "ipv4"
    ],
    [
      "IPv6",
      "ipv6"
    ],
    [
      "Sub-redes",
      "cidr",
      "sub-redes",
      "subnetting"
    ],
    [
      "Roteamento",
      "roteamento"
    ]
  ],
  "3.3": [
    [
      "LAN",
      "lan",
      "redes locais"
    ],
    [
      "WLAN",
      "wlan",
      "wi-fi",
      "wireless"
    ],
    [
      "WAN",
      "wan",
      "redes de longa distancia"
    ]
  ],
  "3.4": [
    [
      "DNS",
      "dns"
    ],
    [
      "DHCP",
      "dhcp"
    ],
    [
      "HTTP/HTTPS",
      "http"
    ],
    [
      "Serviços de rede",
      "servicos de rede",
      "dns",
      "dhcp"
    ]
  ],
  "3.5": [
    [
      "Equipamentos",
      "equipamentos",
      "switch",
      "roteador"
    ],
    [
      "Monitoramento",
      "monitoramento de redes",
      "snmp",
      "diagnostico de rede"
    ]
  ],
  "4.1": [
    [
      "Engenharia",
      "engenharia de software"
    ],
    [
      "Requisitos",
      "requisitos"
    ]
  ],
  "4.2": [
    [
      "Ciclo de vida",
      "ciclo de vida"
    ],
    [
      "Modelagem",
      "modelagem",
      "uml"
    ],
    [
      "Testes",
      "testes"
    ],
    [
      "Implantação",
      "implantacao",
      "ci/cd"
    ],
    [
      "Manutenção",
      "manutencao"
    ],
    [
      "Documentação",
      "documentacao"
    ]
  ],
  "4.3": [
    [
      "Orientação a objetos",
      "orientada a objetos",
      "poo"
    ],
    [
      "APIs",
      "api",
      "rest"
    ],
    [
      "Integração",
      "integracao"
    ]
  ],
  "4.4": [
    [
      "Relacional",
      "relacional"
    ],
    [
      "Modelagem",
      "modelagem",
      "normalizacao"
    ],
    [
      "SQL",
      "sql",
      "join"
    ],
    [
      "Transações",
      "transac"
    ],
    [
      "Integridade",
      "integridade",
      "restricoes"
    ],
    [
      "Índices",
      "indice",
      "b-tree"
    ]
  ],
  "5.1": [
    [
      "Confidencialidade",
      "confidencialidade"
    ],
    [
      "Integridade",
      "integridade"
    ],
    [
      "Disponibilidade",
      "disponibilidade"
    ],
    [
      "Autenticidade",
      "autenticidade"
    ],
    [
      "Não repúdio",
      "nao repudio"
    ]
  ],
  "5.2": [
    [
      "Identidades",
      "identidades",
      "autenticacao"
    ],
    [
      "Controle de acesso",
      "controle de acesso",
      "autorizacao"
    ]
  ],
  "5.3": [
    [
      "Criptografia",
      "criptografia",
      "cifra"
    ],
    [
      "Certificados",
      "certificados",
      "pki"
    ],
    [
      "Autenticação",
      "autenticacao",
      "mfa"
    ]
  ],
  "5.4": [
    [
      "Vulnerabilidades",
      "vulnerabilidade"
    ],
    [
      "Ameaças",
      "ameaca"
    ],
    [
      "Malware",
      "maliciosos",
      "malware",
      "ransomware"
    ],
    [
      "Incidentes",
      "incidente"
    ]
  ],
  "5.5": [
    [
      "Firewall",
      "firewall"
    ],
    [
      "Endpoints",
      "endpoint"
    ],
    [
      "Logs",
      "logs"
    ],
    [
      "Monitoramento",
      "monitoramento"
    ],
    [
      "Continuidade",
      "continuidade",
      "rto",
      "rpo"
    ],
    [
      "Recuperação",
      "recuperacao",
      "backup"
    ]
  ],
  "6.2": [
    [
      "ETP",
      "etp",
      "estudo tecnico preliminar"
    ],
    [
      "TR",
      "termo de referencia"
    ],
    [
      "Especificação",
      "especificacao tecnica"
    ]
  ],
  "6.3": [
    [
      "Gestão de contratos",
      "gestao de contratos",
      "contratos de ti"
    ],
    [
      "Fiscalização",
      "fiscalizacao"
    ]
  ],
  "7.2": [
    [
      "Poder Público",
      "poder publico",
      "setor publico",
      "administracao publica"
    ],
    [
      "Segurança de dados",
      "seguranca de dados",
      "seguranca da informacao"
    ],
    [
      "Governança de dados",
      "governanca de dados"
    ]
  ]
}

TI_NAMES = {name for name, _ in TI_SUBJECTS}
AREA_SUBJECTS = {
    "Português": {"Língua Portuguesa"},
    "Raciocínio Lógico e Matemático": {"Raciocínio Lógico"},
    "Conhecimentos Gerais": {"Conhecimentos Gerais"},
    "Conhecimentos Específicos - TI": TI_NAMES,
}


def norm(value: str) -> str:
    s = unicodedata.normalize("NFKD", value or "")
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def question_quality(row: dict) -> tuple[bool, bool]:
    """Validação estrutural, não certificação do conteúdo ou do gabarito."""
    from db import loads

    def four_distinct(value):
        items = loads(value, [])
        return (isinstance(items, list) and len(items) == 4
                and all(isinstance(x, str) and x.strip() for x in items)
                and len({" ".join(x.split()).casefold() for x in items}) == 4)

    valid = (isinstance(row["answer"], str) and row["answer"] in ("A", "B", "C", "D")
             and bool((row["statement"] or "").strip()) and four_distinct(row["options"]))
    reasoned = (valid and bool((row["explanation"] or "").strip())
                and four_distinct(row["rationales"]))
    return valid, reasoned


def audit_items(db, role_id: int) -> dict:
    rows = db.q("""
        SELECT t.id, t.name AS topic, s.name AS subject,
               (SELECT MAX(LENGTH(COALESCE(l.body,''))) FROM lessons l
                  WHERE l.topic_id=t.id AND l.status='publicado') AS content_chars,
               (SELECT COUNT(*) FROM flashcards f WHERE f.topic_id=t.id
                  AND f.status='publicada') AS cards
        FROM role_topics rt
        JOIN topics t ON t.id=rt.topic_id
        JOIN subjects s ON s.id=t.subject_id
        WHERE rt.role_id=?
        ORDER BY t.position,t.id
    """, (role_id,))
    counts = {r["id"]: {"questions": 0, "reasoned": 0, "invalid_questions": 0} for r in rows}
    # Uma consulta para a trilha inteira, sem expor enunciados/gabaritos na resposta.
    for q in db.q("""
        SELECT q.topic_id,q.statement,q.answer,q.options,q.explanation,q.rationales
        FROM role_topics rt JOIN questions q ON q.topic_id=rt.topic_id
        WHERE rt.role_id=? AND q.kind='multipla' AND q.status='publicada'
          AND q.answer<>'X'
    """, (role_id,)):
        valid, reasoned = question_quality(q)
        bucket = counts[q["topic_id"]]
        bucket["questions"] += int(valid)
        bucket["reasoned"] += int(reasoned)
        bucket["invalid_questions"] += int(not valid)
    for r in rows:
        r.update(counts[r["id"]])
    from .birigui_pratica_v1 import NOTES
    from .birigui_atualidades_v1 import ROWS
    editorial={name:{"date":"2026-12-01","source":url,"kind":"tecnologia/legislação"} for name,code,url,note in NOTES}
    editorial.update({r["topic"]:{"date":"2026-12-01","source":r["url"],"kind":"atualidades"} for r in ROWS})
    from .aulas_guiadas import guide_for
    from .aulas_revisao_fontes import review_for
    inventory=[{"id":r["id"],"name":r["topic"],"subject":r["subject"],"questions":r["questions"],"reasoned":r["reasoned"],"invalid_questions":r["invalid_questions"],"has_lesson":bool(r["content_chars"]),"guided":bool(r["content_chars"] and guide_for(r["topic"])),"source_checked":bool(r["content_chars"] and review_for(r["topic"])),"review":editorial.get(r["topic"])} for r in rows]
    inventory.sort(key=lambda r:(r["questions"],r["subject"],r["name"]))
    sections = []
    for area, items in OFFICIAL_SECTIONS.items():
        section = {"name": area, "items": []}
        allowed = AREA_SUBJECTS[area]
        for code, title in items:
            terms = MATCH.get(code, [])
            matched = [r for r in rows if r["subject"] in allowed
                       and any(term in norm(r["topic"]) for term in terms)]
            q_count = sum(r["questions"] or 0 for r in matched)
            f_count = sum(r["cards"] or 0 for r in matched)
            if not matched or not any(r["content_chars"] for r in matched):
                label = "sem material identificado"
                urgency = "alta"
            elif q_count < 3:
                label = "reforçar questões"
                urgency = "media"
            else:
                label = "avaliar qualidade e praticar"
                urgency = "revisao"
            facets=[]
            for name,*keywords in FACETS.get(code,[]):
                candidates=[r for r in rows if r["subject"] in allowed and any(k in norm(r["topic"]) for k in keywords)]
                facets.append({"name":name,"lessons":sum(bool(r["content_chars"]) for r in candidates),
                    "questions":sum(r["questions"] or 0 for r in candidates),
                    "examples":[{"id":r["id"],"name":r["topic"],"subject":r["subject"]} for r in candidates[:3]]})
            section["items"].append({
                "facets":facets,
                "code": code, "title": title, "status": label,
                "urgency": urgency, "lessons": sum(bool(r["content_chars"]) for r in matched),
                "questions": q_count, "cards": f_count,
                "explained": sum(r["reasoned"] or 0 for r in matched),
                "examples": [{"id": r["id"], "name": r["topic"],
                              "subject": r["subject"]} for r in matched[:4]],
                "match_method": "heurístico por título, exige revisão do conteúdo",
            })
        section["missing"] = sum(it["urgency"] == "alta" for it in section["items"])
        section["weak"] = sum(it["urgency"] == "media" for it in section["items"])
        sections.append(section)
    all_items = [item for section in sections for item in section["items"]]
    result = {
        "sections": sections, "total": len(all_items), "inventory":inventory,
        "valid_questions":sum(t["questions"] for t in inventory),
        "fully_reasoned_questions":sum(t["reasoned"] for t in inventory),
        "invalid_questions":sum(t["invalid_questions"] for t in inventory),
        "incomplete_rationales":sum(t["questions"]-t["reasoned"] for t in inventory),
        "guided_lessons":sum(t["guided"] for t in inventory),
        "source_checked_lessons":sum(t["source_checked"] for t in inventory),
        "adapted_lessons":sum(bool(t["guided"] and guide_for(t["name"]).get("adapted_from")) for t in inventory),
        "published_lessons":sum(t["has_lesson"] for t in inventory), "under_15":sum(x["questions"]<15 for x in inventory),
        "without_material": sum(it["urgency"] == "alta" for it in all_items),
        "needs_questions": sum(it["urgency"] == "media" for it in all_items),
        "facets_total":sum(len(it["facets"]) for it in all_items),
        "facets_without_lesson":sum(not f["lessons"] for it in all_items for f in it["facets"]),
        "notice": "Diagnóstico preliminar de títulos e contagens. Não atesta cobertura "
                  "integral do edital, atualização legal, correção ou profundidade.",
    }

    result["readiness"] = baseline_readiness(result)
    return result


def baseline_readiness(audit: dict) -> dict:
    """Critérios finitos de entrega inicial. Não certifica precisão factual nem aprovação."""
    inventory = audit["inventory"]
    checks = {
        "trilha_nao_vazia": bool(inventory) and audit["total"] > 0,
        "aulas_publicadas": bool(inventory) and all(t["has_lesson"] for t in inventory),
        "aulas_guiadas": bool(inventory) and all(t["guided"] for t in inventory),
        "grupos_com_material": audit["without_material"] == 0,
        "grupos_com_pratica": audit["needs_questions"] == 0,
        "componentes_com_aula_identificada": audit["facets_without_lesson"] == 0,
        "minimo_tres_questoes_por_topico": bool(inventory) and all(t["questions"] >= 3 for t in inventory),
        "questoes_validas": audit["valid_questions"] > 0 and audit["invalid_questions"] == 0,
        "justificativas_completas": audit["incomplete_rationales"] == 0,
    }
    return {
        "structurally_ready": all(checks.values()),
        "checks": checks,
        "blocking": [key for key, ok in checks.items() if not ok],
        "topics_under_5": sum(t["questions"] < 5 for t in inventory),
        "topics_under_15": sum(t["questions"] < 15 for t in inventory),
        "lessons_without_source_review": sum(t["has_lesson"] and not t["source_checked"] for t in inventory),
        "future_question_target": 5000,
        "notice": "Prontidão estrutural da versão inicial; não atesta correção factual integral, atualização do edital ou aprovação. Publicação e verificação funcional do ambiente são etapas separadas.",
    }
