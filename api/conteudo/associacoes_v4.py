"""Associações técnicas autorais; vínculos por título publicado."""
ROWS = [
  [
    "linux",
    "Linux: interpretar permissões",
    [
      "Sistemas de arquivos, permissões e ACL"
    ],
    "Cada dígito octal soma leitura 4, escrita 2 e execução 1.",
    [
      [
        "Modo 7",
        "rwx"
      ],
      [
        "Modo 6",
        "rw-"
      ],
      [
        "Modo 5",
        "r-x"
      ],
      [
        "Modo 4",
        "r--"
      ]
    ]
  ],
  [
    "sql",
    "SQL: fases e filtros",
    [
      "GROUP BY, HAVING e agregações"
    ],
    "WHERE atua nas linhas antes dos grupos; HAVING filtra grupos.",
    [
      [
        "WHERE",
        "Filtrar linhas"
      ],
      [
        "GROUP BY",
        "Reunir linhas por chave"
      ],
      [
        "HAVING",
        "Filtrar grupos"
      ],
      [
        "ORDER BY",
        "Ordenar resultado"
      ]
    ]
  ],
  [
    "agg",
    "SQL: contagem e valores nulos",
    [
      "GROUP BY, HAVING e agregações"
    ],
    "COUNT(*) conta linhas, COUNT(coluna) ignora NULL; SUM e AVG ignoram NULL.",
    [
      [
        "COUNT(*) com 10, NULL, 30",
        "3 linhas"
      ],
      [
        "COUNT(valor) com 10, NULL, 30",
        "2 valores"
      ],
      [
        "SUM(valor) com 10, NULL, 30",
        "40 de soma"
      ],
      [
        "AVG(valor) com 10, NULL, 30",
        "20 de média"
      ]
    ]
  ],
  [
    "routing",
    "Roteamento: escolha do prefixo",
    [
      "Rota mais específica, rotas estáticas e OSPF"
    ],
    "Entre rotas compatíveis, prevalece o maior comprimento de prefixo.",
    [
      [
        "10.0.0.0/8 e 10.2.0.0/16; destino 10.2.1.5",
        "/16"
      ],
      [
        "192.168.1.0/24 e 192.168.1.128/25; destino 192.168.1.130",
        "/25"
      ],
      [
        "172.16.0.0/12 e 0.0.0.0/0; destino 172.18.5.1",
        "/12"
      ],
      [
        "10.0.0.0/8 e 0.0.0.0/0; destino 8.8.8.8",
        "/0"
      ]
    ]
  ],
  [
    "kerberos",
    "Diretório e autenticação",
    [
      "AD DS, DNS SRV e Kerberos"
    ],
    "Distinga descoberta, identidade, concessão de tickets e sincronização.",
    [
      [
        "DNS SRV",
        "Descoberta de serviços do domínio"
      ],
      [
        "KDC",
        "Emissão de tickets Kerberos"
      ],
      [
        "AD DS",
        "Diretório de objetos e identidades"
      ],
      [
        "NTP",
        "Sincronização do relógio"
      ]
    ]
  ],
  [
    "transport",
    "Transporte e protocolos",
    [
      "TCP: handshake, sequência, ACK e retransmissão",
      "UDP, ICMP e escolha de transporte"
    ],
    "TCP oferece fluxo confiável; UDP oferece datagramas sem garantia de entrega; ICMP informa condições de rede.",
    [
      [
        "TCP",
        "Fluxo de bytes ordenado"
      ],
      [
        "UDP",
        "Datagrama sem garantia de entrega"
      ],
      [
        "ICMP",
        "Mensagens de controle de rede"
      ],
      [
        "ACK cumulativo TCP",
        "Próximo byte esperado"
      ]
    ]
  ],
  [
    "security",
    "Segurança: controles e objetivos",
    [
      "Confidencialidade, integridade, disponibilidade e autenticidade",
      "Assinatura digital, PKI e certificados"
    ],
    "Cada controle tem finalidade principal; controles podem atender mais de um objetivo.",
    [
      [
        "Criptografia de conteúdo",
        "Restringir leitura por terceiros"
      ],
      [
        "Hash comparado com referência confiável",
        "Detectar alteração"
      ],
      [
        "Redundância de serviço",
        "Reduzir indisponibilidade"
      ],
      [
        "Certificado TLS validado",
        "Vincular identidade a chave pública"
      ]
    ]
  ],
  [
    "database",
    "Transações: propriedades ACID",
    [
      "ACID, isolamento e concorrência MVCC"
    ],
    "Atomicidade é tudo ou nada; consistência mantém invariantes; isolamento controla interferência; durabilidade preserva commits.",
    [
      [
        "Falha no meio da transferência: desfazer ambas",
        "Atomicidade"
      ],
      [
        "Restrição de integridade preservada",
        "Consistência"
      ],
      [
        "Transações concorrentes sem interferência indevida",
        "Isolamento"
      ],
      [
        "Commit confirmado sobrevive a falha conforme garantias",
        "Durabilidade"
      ]
    ]
  ],
  [
    "index",
    "Índices e integridade",
    [
      "Índices B-tree, composto e EXPLAIN",
      "Dependências funcionais e normalização 1FN/2FN/3FN"
    ],
    "Índice ajuda acesso; plano explica execução; normalização organiza dependências; restrição garante regra.",
    [
      [
        "EXPLAIN",
        "Examinar plano"
      ],
      [
        "Índice B-tree",
        "Apoiar buscas e intervalos"
      ],
      [
        "Normalização",
        "Reduzir anomalias de dependência"
      ],
      [
        "UNIQUE",
        "Impedir duplicidade conforme regra e semântica de NULL"
      ]
    ]
  ],
  [
    "test",
    "Engenharia: categorias de teste",
    [
      "Testes de unidade, integração, E2E e aceitação"
    ],
    "A categoria depende do escopo e do objetivo.",
    [
      [
        "Função isolada com dependências simuladas",
        "Unidade"
      ],
      [
        "API e banco reais em conjunto",
        "Integração"
      ],
      [
        "Fluxo no navegador do início ao fim",
        "E2E"
      ],
      [
        "Usuário confirma atendimento a critério de negócio",
        "Aceitação"
      ]
    ]
  ],
  [
    "kanban",
    "Fluxo de trabalho e métricas",
    [
      "Scrum, Kanban, WIP e métricas de fluxo"
    ],
    "Observe os limites de medição definidos pela equipe.",
    [
      [
        "Itens iniciados ainda não concluídos",
        "WIP"
      ],
      [
        "Itens concluídos por semana",
        "Throughput"
      ],
      [
        "Tempo entre início e término do trabalho",
        "Cycle time"
      ],
      [
        "Tempo da solicitação até entrega",
        "Lead time"
      ]
    ]
  ],
  [
    "service",
    "ITIL: situações práticas",
    [
      "ITIL 4: incidente, problema, mudança e requisição"
    ],
    "Restaure serviço, investigue causas, controle mudanças e atenda solicitações predefinidas.",
    [
      [
        "Serviço de rede parou inesperadamente",
        "Incidente"
      ],
      [
        "Causa de interrupções recorrentes",
        "Problema"
      ],
      [
        "Atualização de componente em produção",
        "Mudança"
      ],
      [
        "Pedido padronizado de acesso",
        "Requisição"
      ]
    ]
  ]
]
ACTIVITIES_V4 = [
    {"id":"v4-ti-"+key,"area":"Conhecimentos Específicos - TI","mode":"ligar",
     "title":title,"topics":topics,"prompt":"Associe cada situação à resposta correspondente.",
     "why":why,"pairs":pairs}
    for key,title,topics,why,pairs in ROWS
]
assert len(ACTIVITIES_V4)==12
for a in ACTIVITIES_V4:
    assert len(a["pairs"])==4 and len({p[0] for p in a["pairs"]})==4 and len({p[1] for p in a["pairs"]})==4
