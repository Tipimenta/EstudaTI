"""Relações didáticas autorais: apenas títulos reais de tópicos publicados do cargo ativo."""
from .associacoes_access import ACTIVITIES
from .associacoes_v2 import ACTIVITIES_V2
from .associacoes_v3 import ACTIVITIES_V3
from .associacoes_v4 import ACTIVITIES_V4

GROUPS = [
  [
    "Regência e crase",
    "p-crase",
    [
      "Regência verbal e nominal",
      "Crase: fusão da preposição com artigo",
      "Predicação verbal e complementos"
    ]
  ],
  [
    "Estrutura da oração",
    "p-sintaxe",
    [
      "Concordância verbal",
      "Concordância nominal",
      "Predicação verbal e complementos",
      "Período composto: coordenação e subordinação",
      "Classes de palavras: substantivo, adjetivo e advérbio"
    ]
  ],
  [
    "Compreensão do texto",
    "p-interpretacao",
    [
      "Tema, tese, argumentos e conclusão",
      "Inferência, pressuposição e subentendido",
      "Texto verbal, não verbal e multimodal",
      "Tipologia e gênero textual"
    ]
  ],
  [
    "Sentido e conectivos",
    "p-conectivos",
    [
      "Coesão e coerência textual",
      "Período composto: coordenação e subordinação",
      "Pontuação da oração e do período",
      "Inferência, pressuposição e subentendido"
    ]
  ],
  [
    "Escrita e acentuação",
    None,
    [
      "Ortografia oficial e emprego de letras",
      "Acentuação: oxítonas, paroxítonas e proparoxítonas",
      "Pontuação da oração e do período"
    ]
  ],
  [
    "Raciocínio lógico",
    "m-contrapositiva",
    [
      "Proposição, sentença aberta e valor lógico",
      "Implicação, recíproca, inversa e contrapositiva",
      "Equivalências, tautologia e contradição",
      "Negação de universal e existencial",
      "Negação de conjunção e disjunção"
    ]
  ],
  [
    "Equações e gráficos",
    "m-inequacao",
    [
      "Equações do 1º grau",
      "Equações do 2º grau",
      "Inequações do 1º grau",
      "Inequações do 2º grau",
      "Função do 1º grau",
      "Função do 2º grau"
    ]
  ],
  [
    "Proporções e cálculos",
    "m-produtividade",
    [
      "Regra de três simples e composta",
      "Razões especiais",
      "Razões, taxas e percentuais sucessivos"
    ]
  ],
  [
    "Contagem e conjuntos",
    "m-conjuntos",
    [
      "Operações, diagramas e inclusão-exclusão",
      "Conjuntos: pertinência, inclusão e operações",
      "Análise combinatória",
      "Probabilidade",
      "Eventos independentes e probabilidade condicional"
    ]
  ],
  [
    "Comunicação em rede",
    "t-camadas",
    [
      "Quadro Ethernet: MAC, EtherType, dados e FCS",
      "MAC: OUI, U/L e I/G no primeiro octeto",
      "ARP, gateway padrão e comunicação entre sub-redes",
      "TCP: handshake, sequência, ACK e retransmissão",
      "UDP, ICMP e escolha de transporte",
      "Switch, roteador, ponto de acesso e firewall"
    ]
  ],
  [
    "Endereçamento e roteamento",
    "t-subrede",
    [
      "IPv4: máscaras binárias, CIDR e VLSM",
      "Rota mais específica, rotas estáticas e OSPF",
      "ARP, gateway padrão e comunicação entre sub-redes",
      "VLAN, trunk e roteamento inter-VLAN",
      "DNS, DHCP e sequência de diagnóstico"
    ]
  ],
  [
    "Identidade e proteção",
    "t-identidade",
    [
      "Confidencialidade, integridade, disponibilidade e autenticidade",
      "MFA, TOTP e FIDO2/WebAuthn",
      "AD DS, DNS SRV e Kerberos",
      "Cifra simétrica, AES e modos autenticados",
      "Assinatura digital, PKI e certificados"
    ]
  ],
  [
    "Recuperação de dados",
    "t-contingencia",
    [
      "RAID, hot spare, rebuild e backup",
      "BIA, RTO, RPO e teste de recuperação",
      "Backup lógico, WAL, PITR e replicação"
    ]
  ],
  [
    "Bancos de dados",
    None,
    [
      "Modelo entidade-relacionamento e cardinalidade",
      "Dependências funcionais e normalização 1FN/2FN/3FN",
      "DDL, DML, DCL e transações",
      "JOIN: INNER, LEFT e cardinalidade de relatórios",
      "GROUP BY, HAVING e agregações",
      "ACID, isolamento e concorrência MVCC"
    ]
  ],
  [
    "Engenharia de software",
    None,
    [
      "Elicitação, requisitos funcionais e não funcionais",
      "UML: classes, sequência, casos de uso e atividades",
      "Coesão, acoplamento e SOLID",
      "Monólitos, microsserviços e comunicação assíncrona",
      "Testes de unidade, integração, E2E e aceitação"
    ]
  ],
  [
    "Gestão de serviços",
    "t-atendimento",
    [
      "ITIL 4: incidente, problema, mudança e requisição",
      "ITIL 4: SLA, SLO, SLI e melhoria contínua",
      "Governança versus gestão de TI",
      "COBIT 2019: EDM, APO, BAI, DSS e MEA"
    ]
  ],
  [
    "Proteção de dados e transparência",
    None,
    [
      "LGPD: conceitos de dado pessoal e sensível",
      "LGPD: bases legais e dados sensíveis",
      "LGPD: papéis de controlador, operador e encarregado",
      "LGPD: direitos, retenção e eliminação",
      "LAI: transparência ativa, passiva e restrições"
    ]
  ],
  [
    "Ambiente e energia",
    "g-sustentabilidade",
    [
      "Meio ambiente: desenvolvimento sustentável",
      "Meio ambiente: clima e eventos extremos",
      "Energia: matriz elétrica e matriz energética",
      "Energia: eficiência e consumo"
    ]
  ],
  [
    "Cidadania e instituições",
    "g-politica",
    [
      "Política: organização federativa brasileira",
      "Política: Executivo, Legislativo e Judiciário",
      "Política: eleições e cidadania",
      "Birigui: população e indicadores municipais"
    ]
  ]
]

def connections_for(topic, candidates):
    title = topic["name"].split(" · ",1)[-1]
    linked = {}
    activities = {}
    catalog = {a["id"]: a for a in ACTIVITIES}
    for label, activity_id, names in GROUPS:
        if title not in names:
            continue
        for row in candidates:
            if row["id"] == topic["id"] or row["name"].partition(" · ")[2] not in names:
                continue
            if row["name"].partition(" · ")[2] == title:
                continue
            linked.setdefault(row["id"], {"id": row["id"], "name": row["name"], "reason": label})
        if activity_id in catalog:
            a = catalog[activity_id]
            activities[activity_id] = {"id": activity_id, "title": a["title"]}
    for a in ACTIVITIES_V4+ACTIVITIES_V2+ACTIVITIES_V3:
        if title in a["topics"]:
            activities[a["id"]] = {"id":a["id"],"title":a["title"]}
            for row in candidates:
                other = row["name"].split(" · ",1)[-1]
                if row["id"] != topic["id"] and other != title and other in a["topics"]:
                    linked.setdefault(row["id"],{"id":row["id"],"name":row["name"],"reason":a["title"]})
    return {"related": list(linked.values())[:6], "associations": list(activities.values())[:5]}
