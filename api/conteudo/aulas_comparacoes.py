"""Quadros comparativos autorais, por termos explícitos no título."""
TABLES = [
 (["DNS","DHCP"],"Configuração e resolução",[
 ["DHCP","Fornece parâmetros de rede","Cliente recebe IP, gateway e DNS"],
 ["DNS","Consulta registros de nomes","Nome não resolve, mas IP é acessível"],
 ["ARP","Relaciona IPv4 ao endereço de enlace local","Descobrir MAC do gateway"]]),
 (["TCP","UDP","Modelo OSI"],"Transporte e controle",[
 ["TCP","Fluxo confiável e ordenado","ACK, sequência e retransmissão"],
 ["UDP","Datagramas sem garantia nativa de entrega","Aplicação controla suas necessidades"],
 ["ICMP","Mensagens de controle IP","Diagnóstico e sinalização de erros"]]),
 (["RAID","backup","RTO","RPO"],"Redundância e recuperação",[
 ["RAID","Tolera falhas conforme o nível","Não preserva versões por si só"],
 ["Backup","Cópia para recuperação","Teste de restauração"],
 ["RTO","Tempo para retomar serviço","Retorno em minutos"],
 ["RPO","Perda temporal de dados","Último dado recuperável"]]),
 (["criptografia","PKI","TLS","assinatura digital"],"Objetivos criptográficos",[
 ["Cifra","Confidencialidade","Dados ilegíveis sem chave adequada"],
 ["Hash criptográfico","Resumo para verificação","Não é reversível por definição de uso"],
 ["Assinatura","Integridade e autenticidade vinculada à chave","Verificação com chave pública"],
 ["TLS","Proteção de comunicação","Não substitui autorização da aplicação"]]),
 (["ITIL","incidente","SLA","SLO","SLI"],"Gestão de serviços",[
 ["Incidente","Restaurar serviço","Sistema parou"],
 ["Problema","Investigar causas","Falha recorrente"],
 ["Requisição","Atender pedido predefinido","Instalação autorizada"],
 ["Mudança","Controlar alteração e risco","Implantação de correção"],
 ["SLI / SLO / SLA","Indicador / objetivo / acordo","Medida / meta / compromisso"]]),
 (["JOIN","GROUP BY","HAVING","SELECT"],"SQL: etapas lógicas simplificadas",[
 ["FROM / JOIN","Obter linhas relacionadas","Escolher granularidade"],
 ["WHERE","Filtrar linhas","Antes de formar grupos"],
 ["GROUP BY","Agrupar","Por setor, por exemplo"],
 ["HAVING","Filtrar grupos","COUNT(*) > 5"],
 ["SELECT / ORDER BY","Projetar e ordenar","Ordenação explícita quando necessária"]]),
 (["ACID","transações","isolamento"],"Quatro garantias ACID",[
 ["Atomicidade","Tudo ou nada","Débito e crédito juntos"],
 ["Consistência","Invariantes preservados","Restrições e regras válidas"],
 ["Isolamento","Interferência concorrente","Visibilidade entre transações"],
 ["Durabilidade","Persistência após confirmação","Conforme garantias e configuração"]]),
 (["crase","regência","concordância"],"Três perguntas da análise sintática",[
 ["Regência","Qual complemento e preposição?","Obedecer a"],
 ["Crase","Há fusão de dois a?","Obedecer às normas"],
 ["Concordância","Qual termo determina flexão?","Os técnicos chegaram"]]),
 (["combinatória","permutação","arranjos","combinação"],"Ordem e contagem",[
 ["Permutação","Ordenar todos os distintos","n!"],
 ["Arranjo simples","Escolher e ordenar k entre n","n!/(n−k)!"],
 ["Combinação simples","Escolher k sem ordenar","n!/[k!(n−k)!]"]]),
 (["progressões","sequências"],"PA versus PG",[
 ["PA","Diferença constante r","a_n = a_1 + (n−1)r"],
 ["PG","Multiplicador constante q","a_n = a_1 × q^(n−1)"]]),
 (["LGPD","LAI","transparência"],"Proteção e acesso",[
 ["LGPD","Tratamento de dados pessoais","Finalidade, necessidade e base legal"],
 ["LAI ativa","Divulgação proativa","Portal de transparência"],
 ["LAI passiva","Resposta a pedido","Avaliar acesso e restrições"]]),
 (["Lei 14.133","ETP","termo de referência","contratações"],"Planejar, especificar e fiscalizar",[
 ["ETP","Fundamentar solução e viabilidade","Comparar alternativas"],
 ["TR","Descrever objeto e condições","Requisitos e aceite"],
 ["Fiscalização","Acompanhar execução","Comparar evidências e contrato"]]),
 (["Scrum","Kanban","WIP"],"Eventos e fluxo",[
 ["Planning","Planejar Sprint","Por que, o que e como"],
 ["Daily","Inspecionar progresso","Adaptar plano dos Developers"],
 ["Review","Inspecionar resultado","Adaptar trabalho com interessados"],
 ["Retrospective","Melhorar eficácia","Ajustar modo de trabalho"],
 ["WIP","Trabalho em andamento","Limitar simultaneidade conforme política"]]),
 (["autenticação","autorização","MFA","BOLA","IDOR"],"Identidade e permissões",[
 ["Autenticação","Verificar identidade","Login"],
 ["MFA","Fatores de categorias diferentes","Conhecimento e posse"],
 ["Autorização","Verificar direito sobre ação e objeto","Pode consultar este registro?"]]),
 (["IaaS","PaaS","SaaS","nuvem"],"Modelos de serviço",[
 ["IaaS","Infraestrutura","Cliente usualmente administra SO convidado"],
 ["PaaS","Plataforma de execução","Cliente administra aplicação e dados"],
 ["SaaS","Aplicação pronta","Cliente usa e configura conforme contrato"]]),
]

# V20: contrastes conceituais para revisão e recuperação ativa.
TABLES += [
  [
    [
      "normalização",
      "dependências funcionais"
    ],
    "Normalização: identifique a dependência",
    [
      [
        "1FN",
        "Valores atômicos no modelo adotado",
        "Evitar grupos repetidos"
      ],
      [
        "2FN",
        "Sem dependência parcial de atributo não primo em chave candidata",
        "Chave composta: produto depende apenas de código do produto"
      ],
      [
        "3FN",
        "Para DF não trivial X → A, X é superchave ou A é atributo primo",
        "Investigar dependências transitivas"
      ]
    ]
  ],
  [
    [
      "índices",
      "B-tree",
      "EXPLAIN"
    ],
    "Índice não é garantia de plano",
    [
      [
        "B-tree",
        "Igualdade, intervalos e ordenação compatível",
        "Escolha depende do custo"
      ],
      [
        "Índice composto",
        "Ordem das colunas influencia acesso",
        "Filtro pela coluna inicial costuma ajudar"
      ],
      [
        "EXPLAIN",
        "Mostra plano estimado",
        "EXPLAIN ANALYZE executa a consulta"
      ]
    ]
  ],
  [
    [
      "kernel",
      "chamadas de sistema"
    ],
    "Aplicação versus sistema operacional",
    [
      [
        "Espaço de usuário",
        "Execução com privilégios limitados",
        "Aplicativo solicita leitura"
      ],
      [
        "Kernel",
        "Gerencia memória, CPU e dispositivos",
        "Valida operações privilegiadas"
      ],
      [
        "Chamada de sistema",
        "Interface controlada para serviço do kernel",
        "open/read em sistemas POSIX"
      ]
    ]
  ],
  [
    [
      "GPO",
      "unidades organizacionais"
    ],
    "Escopo e resultado de políticas",
    [
      [
        "OU",
        "Organiza objetos do AD",
        "Pode receber vínculo de GPO"
      ],
      [
        "GPO",
        "Conjunto de configurações",
        "Escopo, filtros e precedência importam"
      ],
      [
        "gpresult",
        "Relatório de políticas resultantes",
        "Conferir o que foi aplicado"
      ]
    ]
  ],
  [
    [
      "VLAN",
      "trunk"
    ],
    "Segmentação Ethernet",
    [
      [
        "VLAN",
        "Domínio lógico de enlace",
        "Separar tráfego de setores"
      ],
      [
        "Porta access",
        "Normalmente associa tráfego a uma VLAN",
        "Estação final"
      ],
      [
        "Trunk",
        "Transporta múltiplas VLANs conforme configuração",
        "Ligação entre switches"
      ],
      [
        "Roteamento inter-VLAN",
        "Encaminha IP entre redes",
        "Aplicar regras de acesso"
      ]
    ]
  ],
  [
    [
      "UML",
      "modelagem"
    ],
    "Escolha do diagrama UML",
    [
      [
        "Classes",
        "Estrutura estática",
        "Atributos e relacionamentos"
      ],
      [
        "Sequência",
        "Interações ordenadas",
        "Mensagens entre objetos"
      ],
      [
        "Atividades",
        "Fluxo de ações",
        "Decisões e paralelismo"
      ],
      [
        "Casos de uso",
        "Objetivos dos atores",
        "Interações com o sistema"
      ]
    ]
  ],
  [
    [
      "testes de unidade",
      "testes de integração",
      "E2E"
    ],
    "Níveis de teste",
    [
      [
        "Unidade",
        "Componente isolado",
        "Função de cálculo"
      ],
      [
        "Integração",
        "Interação entre componentes",
        "API e banco"
      ],
      [
        "E2E",
        "Fluxo completo",
        "Login até concluir questão"
      ],
      [
        "Aceitação",
        "Critérios do usuário ou negócio",
        "Validar comportamento esperado"
      ]
    ]
  ],
  [
    [
      "HTTP",
      "REST",
      "idempotência"
    ],
    "Semântica HTTP",
    [
      [
        "GET",
        "Seguro e idempotente por semântica",
        "Consultar recurso"
      ],
      [
        "PUT",
        "Idempotente por semântica",
        "Criar ou substituir estado no URI"
      ],
      [
        "POST",
        "Não necessariamente idempotente",
        "Processar solicitação"
      ],
      [
        "DELETE",
        "Idempotente por semântica",
        "Remover associação do recurso"
      ]
    ]
  ],
  [
    [
      "Big-O",
      "complexidade"
    ],
    "Crescimento do custo",
    [
      [
        "O(1)",
        "Limite constante",
        "Acesso direto a índice de vetor"
      ],
      [
        "O(log n)",
        "Crescimento logarítmico",
        "Busca binária em vetor ordenado"
      ],
      [
        "O(n)",
        "Crescimento linear",
        "Percorrer vetor"
      ],
      [
        "O(n²)",
        "Limite quadrático",
        "Comparar todos os pares"
      ]
    ]
  ],
  [
    [
      "implicação",
      "contrapositiva",
      "equivalências"
    ],
    "Implicação e suas transformações",
    [
      [
        "P → Q",
        "Falsa somente quando P é V e Q é F",
        "Condicional"
      ],
      [
        "¬Q → ¬P",
        "Equivalente à original",
        "Contrapositiva"
      ],
      [
        "Q → P",
        "Não necessariamente equivalente",
        "Recíproca"
      ],
      [
        "P ∧ ¬Q",
        "Negação da original",
        "Contraexemplo"
      ]
    ]
  ],
  [
    [
      "função do 1º grau",
      "função do 2º grau"
    ],
    "Funções e gráficos",
    [
      [
        "Afim",
        "f(x)=ax+b",
        "Reta"
      ],
      [
        "Quadrática",
        "f(x)=ax²+bx+c, a≠0",
        "Parábola"
      ],
      [
        "Raiz",
        "Valor de x em que f(x)=0",
        "Interseção com eixo x"
      ],
      [
        "Vértice",
        "x=−b/(2a) na quadrática",
        "Máximo ou mínimo"
      ]
    ]
  ],
  [
    [
      "probabilidade"
    ],
    "Relações entre eventos",
    [
      [
        "Independentes",
        "P(A∩B)=P(A)P(B)",
        "Um não altera a chance do outro quando condicionamento definido"
      ],
      [
        "Mutuamente exclusivos",
        "A∩B=∅",
        "Não ocorrem juntos"
      ],
      [
        "Condicional",
        "P(A|B)=P(A∩B)/P(B), P(B)>0",
        "Restringir universo"
      ]
    ]
  ]
]

def comparison_for(title):
    # Prioriza o primeiro quadro mais específico por quantidade de termos no título.
    title=title.casefold()
    matches=[(sum(k.casefold() in title for k in keys),name,rows) for keys,name,rows in TABLES]
    n,name,rows=max(matches,key=lambda r:r[0])
    return {"title":name,"rows":rows} if n else None
