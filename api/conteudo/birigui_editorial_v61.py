"""V61: comentários de governança e sistemas operacionais; preserva identidade e histórico."""
from db import tx, now, dumps, loads, fingerprint

KEY="content_birigui_editorial_v61"
ROWS=[
  {
    "subject": "Governança e Gestão de TI",
    "topic": "ITIL, incidentes e mudanças",
    "statement": "Um incidente de TI é tratado prioritariamente para:",
    "options": [
      "Restaurar o serviço",
      "Punir o usuário",
      "Refazer o contrato",
      "Eliminar o orçamento"
    ],
    "answer": "A",
    "explanation": "Gerenciamento de incidentes busca restaurar a operação normal.",
    "rationales": [
      "Gerenciamento de incidentes busca restaurar a operação normal.",
      "Punir pessoas não restaura o serviço.",
      "Revisar contrato é outra atividade de gestão.",
      "Eliminar orçamento não resolve a interrupção."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "ITIL, incidentes e mudanças",
    "statement": "Qual prática normalmente investiga a causa raiz de incidentes recorrentes?",
    "options": [
      "Gestão de ativos",
      "Gestão de problemas",
      "Design gráfico",
      "Controle de estoque"
    ],
    "answer": "B",
    "explanation": "Gerenciamento de problemas analisa causas e reduz recorrência.",
    "rationales": [
      "Ativos são acompanhados durante seu ciclo de vida.",
      "Gerenciamento de problemas analisa causas e reduz recorrência.",
      "Design gráfico não investiga causas operacionais.",
      "Estoque controla materiais, não causas de incidentes."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "ITIL: incidente e requisição",
    "statement": "Um pedido rotineiro de instalação de software homologado normalmente é:",
    "options": [
      "Requisição de serviço",
      "Incidente de segurança comprovado",
      "Problema de causa raiz",
      "Falha de continuidade obrigatória"
    ],
    "answer": "A",
    "explanation": "Service request é pedido predefinido de serviço.",
    "rationales": [
      "Service request é pedido predefinido de serviço.",
      "Não há indício de comprometimento de segurança.",
      "Não foi descrita investigação de uma falha.",
      "O pedido não constitui necessariamente interrupção."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "ITIL: incidente e requisição",
    "statement": "A principal prioridade do gerenciamento de incidentes costuma ser:",
    "options": [
      "Restaurar serviço rapidamente",
      "Elaborar orçamento anual",
      "Reescrever o sistema imediatamente",
      "Trocar todo o hardware"
    ],
    "answer": "A",
    "explanation": "Foco é restaurar a operação normal com segurança.",
    "rationales": [
      "Foco é restaurar a operação normal com segurança.",
      "Planejamento financeiro não restaura o serviço interrompido.",
      "Reescrita integral pode ser desnecessária e atrasar a restauração.",
      "A troca de hardware depende do diagnóstico."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "ITIL: problema, mudança e CMDB",
    "statement": "Qual prática investiga a causa raiz de incidentes recorrentes?",
    "options": [
      "Gerenciamento de requisições",
      "Gerenciamento financeiro apenas",
      "Central de impressão",
      "Gerenciamento de problemas"
    ],
    "answer": "D",
    "explanation": "Problemas foca causas e recorrência.",
    "rationales": [
      "Requisições tratam pedidos de serviço predefinidos.",
      "Gestão financeira trata custos e recursos.",
      "Central de impressão presta serviço específico.",
      "Problemas foca causas e recorrência."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "ITIL: problema, mudança e CMDB",
    "statement": "Qual ferramenta organiza itens de configuração e relações entre eles?",
    "options": [
      "Planilha de ponto",
      "DNS MX",
      "NTP exclusivamente",
      "CMDB"
    ],
    "answer": "D",
    "explanation": "Configuration Management Database registra itens de configuração.",
    "rationales": [
      "Ponto registra frequência de pessoal.",
      "MX identifica servidores de correio de um domínio.",
      "NTP sincroniza relógios.",
      "Configuration Management Database registra itens de configuração."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "ITIL: incidente, problema, mudança e serviço (aprofundamento)",
    "statement": "Qual prática de gestão de serviços visa restaurar operação normal com rapidez após interrupção?",
    "options": [
      "Gestão de incidentes",
      "Gestão de orçamento",
      "Gestão de portfólio",
      "Gestão de problemas exclusivamente"
    ],
    "answer": "A",
    "explanation": "Incidentes se concentram em restauração do serviço; problemas investigam causas subjacentes.",
    "rationales": [
      "Incidentes se concentram em restauração do serviço; problemas investigam causas subjacentes.",
      "Orçamento trata alocação financeira.",
      "Portfólio acompanha serviços e investimentos.",
      "Problemas investigam causas, sem substituir a restauração imediata."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "ITIL: incidente, problema, mudança e serviço (aprofundamento)",
    "statement": "Uma investigação da causa recorrente de falhas em um banco de dados é principalmente:",
    "options": [
      "Solicitação padrão de serviço",
      "Provisionamento de conta",
      "Gestão de problemas",
      "Gestão de capacidade humana exclusivamente"
    ],
    "answer": "C",
    "explanation": "Gestão de problemas investiga causas e reduz probabilidade/impacto de incidentes repetidos.",
    "rationales": [
      "Não se trata de solicitação rotineira.",
      "Provisionamento cria ou altera contas.",
      "Gestão de problemas investiga causas e reduz probabilidade/impacto de incidentes repetidos.",
      "Capacidade de pessoal não explica por si só a causa técnica."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "ITIL: incidente, problema e mudança",
    "statement": "Qual prática visa identificar e gerir causas de incidentes recorrentes?",
    "options": [
      "Gestão de ativos físicos apenas",
      "Gestão de impressão",
      "Gestão de problemas",
      "Gestão de acessos sem incidente"
    ],
    "answer": "C",
    "explanation": "Problemas investigam causas e erros conhecidos.",
    "rationales": [
      "Ativos físicos não abrangem toda investigação causal.",
      "Impressão é apenas um serviço.",
      "Problemas investigam causas e erros conhecidos.",
      "Controle de acesso não substitui investigação de problemas."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "PDTI e governança",
    "statement": "Qual documento costuma organizar ações de TI alinhadas às necessidades da organização?",
    "options": [
      "PDTI",
      "Nota fiscal",
      "Ata de presença",
      "Termo de férias"
    ],
    "answer": "A",
    "explanation": "O PDTI planeja necessidades, projetos e ações de tecnologia.",
    "rationales": [
      "O PDTI planeja necessidades, projetos e ações de tecnologia.",
      "Nota fiscal documenta operação comercial.",
      "Ata registra reunião ou presença.",
      "Termo de férias trata gestão de pessoal."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "PDTI e governança",
    "statement": "Qual alternativa descreve governança de TI?",
    "options": [
      "Direcionar e supervisionar decisões",
      "Trocar toner diariamente",
      "Criar somente senhas",
      "Instalar um único programa"
    ],
    "answer": "A",
    "explanation": "Governança estabelece direção e acompanhamento de resultados.",
    "rationales": [
      "Governança estabelece direção e acompanhamento de resultados.",
      "Trocar toner é atividade operacional.",
      "Criar senhas é medida operacional de acesso.",
      "Instalar software é execução, não direcionamento."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "COBIT: governança versus gestão",
    "statement": "Qual sequência é associada à governança no COBIT?",
    "options": [
      "Planejar, instalar e reiniciar",
      "Comprar, formatar e descartar",
      "Codificar, compilar e publicar",
      "Avaliar, direcionar e monitorar"
    ],
    "answer": "D",
    "explanation": "EDM corresponde a Evaluate, Direct and Monitor.",
    "rationales": [
      "Instalação e reinício são tarefas operacionais.",
      "Aquisição e descarte integram gestão de ativos.",
      "Codificação e publicação pertencem ao desenvolvimento.",
      "EDM corresponde a Evaluate, Direct and Monitor."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "COBIT: governança versus gestão",
    "statement": "O COBIT se destina principalmente a:",
    "options": [
      "Tratamento clínico",
      "Governança e gestão da informação e tecnologia",
      "Sistemas de arquivos Linux apenas",
      "Desenvolvimento de protocolos de rede"
    ],
    "answer": "B",
    "explanation": "COBIT organiza objetivos e práticas de governança/gestão.",
    "rationales": [
      "Tratamento clínico pertence ao domínio da saúde.",
      "COBIT organiza objetivos e práticas de governança/gestão.",
      "Sistemas de arquivos são apenas um assunto técnico.",
      "COBIT não é uma especificação de protocolos."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "PDTI e planejamento estratégico",
    "statement": "Qual documento estrutura iniciativas de TI alinhadas ao planejamento institucional?",
    "options": [
      "CNPJ",
      "Registro DNS",
      "RFC de roteamento",
      "PDTI"
    ],
    "answer": "D",
    "explanation": "O PDTI relaciona iniciativas de TI a objetivos institucionais.",
    "rationales": [
      "CNPJ identifica uma pessoa jurídica.",
      "DNS registra nomes e serviços de rede.",
      "RFC é documento técnico, não plano institucional.",
      "O PDTI relaciona iniciativas de TI a objetivos institucionais."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "PDTI e planejamento estratégico",
    "statement": "Qual informação é mais relevante para priorizar iniciativas no PDTI?",
    "options": [
      "Ordem alfabética dos fornecedores",
      "Impacto sobre objetivos e riscos institucionais",
      "Somente marca do equipamento",
      "Cor da interface"
    ],
    "answer": "B",
    "explanation": "Priorizar exige análise de valor, risco e dependências.",
    "rationales": [
      "Ordem alfabética não mede valor ou risco.",
      "Priorizar exige análise de valor, risco e dependências.",
      "Marca não demonstra benefício institucional.",
      "Cor da interface é aspecto visual, não critério geral de prioridade."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Governança x gestão, COBIT e PDTI (aprofundamento)",
    "statement": "No COBIT, qual domínio está associado à governança, avaliando, direcionando e monitorando?",
    "options": [
      "APO",
      "DSS",
      "EDM",
      "BAI"
    ],
    "answer": "C",
    "explanation": "EDM significa Evaluate, Direct and Monitor e trata do sistema de governança; demais domínios são de gestão.",
    "rationales": [
      "APO significa alinhar, planejar e organizar; é gestão.",
      "DSS significa entregar, servir e suportar; é gestão.",
      "EDM significa Evaluate, Direct and Monitor e trata do sistema de governança; demais domínios são de gestão.",
      "BAI significa construir, adquirir e implementar; é gestão."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Governança x gestão, COBIT e PDTI (aprofundamento)",
    "statement": "Qual exemplo caracteriza objetivo de PDTI bem formulado?",
    "options": [
      "Anotar os modelos de mouse atuais apenas",
      "Comprar computadores sem definir necessidade",
      "Aumentar disponibilidade de sistema crítico para meta mensurável com prazo",
      "Criar lista de sugestões sem responsáveis"
    ],
    "answer": "C",
    "explanation": "Um objetivo gerenciável associa resultado, indicador, prazo e responsabilidade.",
    "rationales": [
      "Inventário isolado não expressa resultado desejado.",
      "A compra sem necessidade definida não estabelece benefício.",
      "Um objetivo gerenciável associa resultado, indicador, prazo e responsabilidade.",
      "Sem responsáveis, o acompanhamento fica prejudicado."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "COBIT: objetivos de governança e gestão",
    "statement": "Qual domínio COBIT está especialmente associado à governança?",
    "options": [
      "APO",
      "DSS",
      "EDM",
      "BAI"
    ],
    "answer": "C",
    "explanation": "EDM reúne avaliação, direção e monitoramento na camada de governança.",
    "rationales": [
      "APO reúne objetivos de gestão de planejamento e organização.",
      "DSS reúne objetivos de gestão de entrega e suporte.",
      "EDM reúne avaliação, direção e monitoramento na camada de governança.",
      "BAI reúne objetivos de gestão de construção e implantação."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "PDTI e indicadores de gestão",
    "statement": "Qual é o principal objetivo de um PDTI?",
    "options": [
      "Substituir a lei de licitações",
      "Alinhar necessidades de TI aos objetivos institucionais",
      "Controlar somente senhas",
      "Eliminar toda documentação de TI"
    ],
    "answer": "B",
    "explanation": "PDTI orienta decisões e recursos de tecnologia a partir das prioridades do órgão.",
    "rationales": [
      "O PDTI não revoga nem substitui normas de contratação.",
      "PDTI orienta decisões e recursos de tecnologia a partir das prioridades do órgão.",
      "Senhas são apenas um controle de segurança.",
      "O plano depende de documentação para acompanhamento."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Oficina: Priorização de TI com risco, custo e responsabilidade",
    "statement": "Qual evidência sustenta melhor uma prioridade de investimento de TI?",
    "options": [
      "Frequência e impacto documentados de indisponibilidades críticas",
      "Número de telas que a equipe gostaria de comprar",
      "Preferência individual pelo fornecedor mais conhecido",
      "Decisão tomada sem comparar alternativas ou custos"
    ],
    "answer": "A",
    "explanation": "Impacto e recorrência demonstrados fundamentam comparação de riscos e benefícios; preferências sem critérios não bastam.",
    "rationales": [
      "Impacto e recorrência demonstrados fundamentam comparação de riscos e benefícios; preferências sem critérios não bastam.",
      "Desejo de comprar telas não demonstra impacto no serviço.",
      "Popularidade do fornecedor não comprova necessidade.",
      "Sem comparação, não há base suficiente para priorização."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Oficina: Priorização de TI com risco, custo e responsabilidade",
    "statement": "Qual afirmação diferencia governança e gestão de TI?",
    "options": [
      "Governança direciona e supervisiona; gestão planeja e executa",
      "Governança apenas instala sistemas; gestão só audita leis",
      "Governança elimina a necessidade de responsabilidade",
      "Gestão pode autorizar despesas sem competência formal"
    ],
    "answer": "A",
    "explanation": "Governança estabelece direção e prestação de contas; gestão operacionaliza decisões com competência definida.",
    "rationales": [
      "Governança estabelece direção e prestação de contas; gestão operacionaliza decisões com competência definida.",
      "A instalação é gestão operacional, não a essência da governança.",
      "Governança requer prestação de contas e responsabilidades.",
      "Gestores devem respeitar suas competências e autorizações."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Indicadores: SLA, SLO e SLI",
    "statement": "Como é chamado o indicador quantitativo observado de serviço?",
    "options": [
      "SLA",
      "PDTI",
      "ETP",
      "SLI"
    ],
    "answer": "D",
    "explanation": "Service Level Indicator corresponde à medição.",
    "rationales": [
      "SLA é acordo de nível de serviço.",
      "PDTI é plano diretor de TI.",
      "ETP é estudo técnico preliminar.",
      "Service Level Indicator corresponde à medição."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Indicadores: SLA, SLO e SLI",
    "statement": "Qual termo representa uma meta definida para desempenho de um indicador?",
    "options": [
      "SLI exclusivamente",
      "CMDB",
      "CIDR",
      "SLO"
    ],
    "answer": "D",
    "explanation": "Service Level Objective é o objetivo para um indicador.",
    "rationales": [
      "SLI é a medida observada, não o valor-alvo.",
      "CMDB registra itens de configuração.",
      "CIDR representa prefixos de endereçamento IP.",
      "Service Level Objective é o objetivo para um indicador."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "SLA, SLO e indicadores",
    "statement": "Em período de 30 dias, 99,9% de disponibilidade permite aproximadamente quantos minutos de falha?",
    "options": [
      "432 minutos",
      "4,32 horas",
      "0,432 minuto",
      "43,2 minutos"
    ],
    "answer": "D",
    "explanation": "30 dias são 43.200 minutos; 0,1% equivale a 43,2.",
    "rationales": [
      "432 minutos correspondem a 1% do mês.",
      "4,32 horas correspondem a 259,2 minutos.",
      "0,432 minuto corresponde a 0,001% do mês.",
      "30 dias são 43.200 minutos; 0,1% equivale a 43,2."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Oficina: SLA, SLI e SLO em gestão de serviços",
    "statement": "Em um mês de 30 dias, objetivo simplificado de 99,5% de disponibilidade permite até quantos minutos indisponíveis?",
    "options": [
      "216 minutos",
      "1.440 minutos",
      "43 minutos",
      "720 minutos"
    ],
    "answer": "A",
    "explanation": "0,5% de 43.200 minutos equivale a 216 minutos de indisponibilidade.",
    "rationales": [
      "0,5% de 43.200 minutos equivale a 216 minutos de indisponibilidade.",
      "1.440 minutos equivalem a um dia inteiro.",
      "43 minutos aproximam a indisponibilidade de uma meta de 99,9%.",
      "720 minutos equivalem a 12 horas, acima da tolerância."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Oficina: SLA, SLI e SLO em gestão de serviços",
    "statement": "Qual alternativa diferencia corretamente SLI e SLO?",
    "options": [
      "SLI mede um comportamento observado; SLO fixa uma meta para essa medida",
      "SLI é sempre multa contratual; SLO é inventário físico",
      "SLI substitui análise de incidentes; SLO elimina contratos",
      "SLI é serviço Windows; SLO é protocolo DNS"
    ],
    "answer": "A",
    "explanation": "SLI é indicador, SLO é objetivo; o SLA formaliza acordos conforme suas condições.",
    "rationales": [
      "SLI é indicador, SLO é objetivo; o SLA formaliza acordos conforme suas condições.",
      "Indicador não é multa e objetivo não é inventário.",
      "Indicadores e metas complementam, não dispensam gestão de incidentes ou acordos.",
      "Nenhum dos termos designa serviço Windows ou protocolo DNS."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Agilidade: Scrum e Kanban",
    "statement": "Qual conceito limita quantidade de itens executados simultaneamente no Kanban?",
    "options": [
      "SLA de backup",
      "DNS zone",
      "WIP limit",
      "TTL"
    ],
    "answer": "C",
    "explanation": "Limites WIP reduzem sobrecarga no fluxo.",
    "rationales": [
      "SLA estabelece compromissos de serviço.",
      "Zona DNS organiza registros de nomes.",
      "Limites WIP reduzem sobrecarga no fluxo.",
      "TTL define duração ou limite de vida em contextos técnicos."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Agilidade: Scrum e Kanban",
    "statement": "No Scrum, como se denomina a iteração de duração fixa?",
    "options": [
      "Sprint",
      "Rebuild",
      "Release candidate obrigatória",
      "Firewall rule"
    ],
    "answer": "A",
    "explanation": "Sprint é o ciclo de trabalho com duração definida.",
    "rationales": [
      "Sprint é o ciclo de trabalho com duração definida.",
      "Rebuild é reconstrução de um artefato ou ambiente.",
      "Release candidate é versão candidata à entrega, não iteração.",
      "Regra de firewall controla tráfego."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Ágil, Scrum, Kanban e métricas de entrega (aprofundamento)",
    "statement": "Qual prática está diretamente associada a Kanban?",
    "options": [
      "Eliminar visualização do fluxo",
      "Exigir Sprints de duração fixa",
      "Criar cargo obrigatório de gerente Scrum",
      "Limitar trabalho em progresso (WIP)"
    ],
    "answer": "D",
    "explanation": "Limites de WIP ajudam a gerenciar fluxo e exposição de gargalos; Kanban não requer Sprints.",
    "rationales": [
      "Visualizar o fluxo é prática útil de Kanban.",
      "Kanban não exige iterações fixas.",
      "Kanban não obriga a criação de gerente Scrum.",
      "Limites de WIP ajudam a gerenciar fluxo e exposição de gargalos; Kanban não requer Sprints."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Ágil, Scrum, Kanban e métricas de entrega (aprofundamento)",
    "statement": "Em Scrum, qual evento é dedicado à inspeção e adaptação da forma de trabalho da equipe?",
    "options": [
      "Sprint Review exclusivamente",
      "Sprint Retrospective",
      "Sprint Planning exclusivamente",
      "Product Backlog Refinement como evento formal obrigatório"
    ],
    "answer": "B",
    "explanation": "Retrospective inspeciona como a última Sprint ocorreu e planeja melhorias na efetividade.",
    "rationales": [
      "Review inspeciona resultados da Sprint e adapta possibilidades futuras.",
      "Retrospective inspeciona como a última Sprint ocorreu e planeja melhorias na efetividade.",
      "Planning define por que, o que e como trabalhar na Sprint.",
      "Refinamento é atividade contínua, não evento formal obrigatório."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Gestão de contratos de TI",
    "statement": "Qual prática dá suporte à fiscalização de contrato de serviço de TI?",
    "options": [
      "Eliminar especificações técnicas",
      "Deixar de registrar ocorrências",
      "Acompanhar níveis de serviço e evidências de entrega",
      "Aprovar qualquer serviço sem conferir"
    ],
    "answer": "C",
    "explanation": "Fiscalização verifica execução contratual mediante evidências.",
    "rationales": [
      "Sem especificações, fica difícil verificar conformidade.",
      "Registros de ocorrências ajudam a comprovar execução.",
      "Fiscalização verifica execução contratual mediante evidências.",
      "Aceite sem verificação compromete a fiscalização."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Gestão de contratos de TI",
    "statement": "Em requisitos de contratação, qual característica melhora a verificação?",
    "options": [
      "Ser mensurável e objetivo",
      "Ser deliberadamente ambíguo",
      "Indicar só preferência informal",
      "Evitar critérios de aceitação"
    ],
    "answer": "A",
    "explanation": "Requisitos verificáveis facilitam recebimento e fiscalização.",
    "rationales": [
      "Requisitos verificáveis facilitam recebimento e fiscalização.",
      "Ambiguidade dificulta verificar atendimento ao requisito.",
      "Preferência informal não é critério objetivo.",
      "Critérios de aceite permitem demonstrar conformidade."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Segurança por design e gestão de terceiros",
    "statement": "Qual controle ajuda a reduzir risco de fornecedores com acesso remoto?",
    "options": [
      "Senhas em texto plano",
      "Revisão e revogação de acessos ao fim do contrato",
      "Credenciais administrativas compartilhadas indefinidamente",
      "Desabilitar todos os logs"
    ],
    "answer": "B",
    "explanation": "Ciclo de vida de acesso de terceiro precisa ser controlado.",
    "rationales": [
      "Texto plano expõe credenciais.",
      "Ciclo de vida de acesso de terceiro precisa ser controlado.",
      "Credenciais compartilhadas dificultam responsabilização e revogação.",
      "Logs ajudam a identificar e investigar acessos indevidos."
    ]
  },
  {
    "subject": "Governança e Gestão de TI",
    "topic": "Segurança por design e gestão de terceiros",
    "statement": "Qual ideia descreve security by design?",
    "options": [
      "Incorporar controles desde concepção e desenvolvimento",
      "Adicionar controles somente depois de um incidente",
      "Delegar toda a segurança ao usuário",
      "Evitar avaliação de risco inicial"
    ],
    "answer": "A",
    "explanation": "Controles projetados desde o início tendem a reduzir retrabalho e riscos.",
    "rationales": [
      "Controles projetados desde o início tendem a reduzir retrabalho e riscos.",
      "Esperar um incidente caracteriza reação tardia.",
      "Segurança exige responsabilidades de projeto e operação.",
      "Avaliar riscos cedo permite definir controles adequados."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Administração Windows e Linux",
    "statement": "Qual serviço é associado ao gerenciamento centralizado de identidades em domínios Windows?",
    "options": [
      "Active Directory",
      "NTP",
      "SMTP",
      "SNMP"
    ],
    "answer": "A",
    "explanation": "Active Directory centraliza informações de usuários e computadores.",
    "rationales": [
      "Active Directory centraliza informações de usuários e computadores.",
      "NTP sincroniza relógios.",
      "SMTP transporta correio eletrônico.",
      "SNMP permite monitoramento e gerenciamento de dispositivos."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Administração Windows e Linux",
    "statement": "No Linux, qual permissão permite executar um arquivo?",
    "options": [
      "r",
      "w",
      "x",
      "s"
    ],
    "answer": "C",
    "explanation": "O bit x representa execução.",
    "rationales": [
      "r concede leitura.",
      "w concede escrita.",
      "O bit x representa execução.",
      "s representa bits especiais setuid/setgid na notação simbólica, não a permissão comum de execução."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Processos, threads e escalonamento",
    "statement": "O que threads de um mesmo processo tipicamente compartilham?",
    "options": [
      "Espaço de endereçamento",
      "Registradores individuais",
      "Pilha individual de execução",
      "Contador de programa individual"
    ],
    "answer": "A",
    "explanation": "Threads compartilham memória do processo, mas têm pilhas e contextos próprios.",
    "rationales": [
      "Threads compartilham memória do processo, mas têm pilhas e contextos próprios.",
      "Cada thread tem seu próprio contexto de registradores.",
      "Cada thread usa sua própria pilha de execução.",
      "Cada thread possui seu próprio contador de programa."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Processos, threads e escalonamento",
    "statement": "Em sistema de um único núcleo, múltiplas threads podem:",
    "options": [
      "Executar simultaneamente em múltiplos núcleos inexistentes",
      "Evitar troca de contexto em todos os casos",
      "Impedir uso de interrupções",
      "Intercalar execução por escalonamento"
    ],
    "answer": "D",
    "explanation": "Concorrência por alternância ocorre mesmo sem paralelismo físico.",
    "rationales": [
      "Um único núcleo não oferece múltiplos núcleos físicos.",
      "A alternância pode exigir troca de contexto.",
      "Interrupções podem participar do escalonamento.",
      "Concorrência por alternância ocorre mesmo sem paralelismo físico."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Linux: permissões e usuários",
    "statement": "O que chmod 750 concede ao grupo?",
    "options": [
      "Leitura e escrita",
      "Todas as permissões",
      "Nenhuma permissão",
      "Leitura e execução"
    ],
    "answer": "D",
    "explanation": "O dígito 5 representa 4+1: leitura e execução.",
    "rationales": [
      "Leitura e escrita somam 6, não 5.",
      "Todas as permissões somam 7.",
      "Nenhuma permissão é representada por 0.",
      "O dígito 5 representa 4+1: leitura e execução."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Linux: permissões e usuários",
    "statement": "Qual comando Linux costuma alterar proprietário de arquivos?",
    "options": [
      "grep",
      "ps",
      "chown",
      "chmod"
    ],
    "answer": "C",
    "explanation": "chown altera owner e opcionalmente grupo do arquivo.",
    "rationales": [
      "grep procura padrões em texto.",
      "ps mostra informações de processos.",
      "chown altera owner e opcionalmente grupo do arquivo.",
      "chmod altera bits de permissão, não proprietário."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Linux: systemd e logs",
    "statement": "Qual ferramenta consulta logs do systemd journal?",
    "options": [
      "useradd",
      "iptables-save",
      "journalctl",
      "fdisk"
    ],
    "answer": "C",
    "explanation": "journalctl lê entradas do journal.",
    "rationales": [
      "useradd cria contas locais.",
      "iptables-save exporta regras de filtragem.",
      "journalctl lê entradas do journal.",
      "fdisk administra tabelas de partições."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Linux: systemd e logs",
    "statement": "Qual comando costuma apresentar sockets TCP em escuta no Linux?",
    "options": [
      "ss -ltn",
      "ls -lah",
      "df -h",
      "whoami"
    ],
    "answer": "A",
    "explanation": "ss -ltn mostra sockets TCP listening de forma numérica.",
    "rationales": [
      "ss -ltn mostra sockets TCP listening de forma numérica.",
      "ls lista arquivos e diretórios.",
      "df mostra uso de espaço de sistemas de arquivos.",
      "whoami informa a identidade efetiva do usuário."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Linux: processos, permissões, systemd e rede (aprofundamento)",
    "statement": "O que significa chmod 640 em um arquivo comum?",
    "options": [
      "Todos podem executar",
      "Proprietário lê/escreve; grupo lê; outros não têm permissão",
      "Proprietário só executa; grupo escreve",
      "Grupo e outros têm leitura e escrita"
    ],
    "answer": "B",
    "explanation": "6 = rw-, 4 = r--, 0 = --- na representação octal.",
    "rationales": [
      "Nenhum dos dígitos 6, 4 e 0 contém o bit x.",
      "6 = rw-, 4 = r--, 0 = --- na representação octal.",
      "O dono tem leitura e escrita; o grupo só tem leitura.",
      "Grupo tem leitura e outros não recebem permissões."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Linux: processos, permissões, systemd e rede (aprofundamento)",
    "statement": "Qual comando mostra registros de um serviço gerenciado por systemd?",
    "options": [
      "journalctl -u nome.service",
      "mkdir nome.service",
      "ip link set up",
      "chmod 777 nome.service"
    ],
    "answer": "A",
    "explanation": "journalctl filtra os logs coletados pelo journal para a unidade selecionada.",
    "rationales": [
      "journalctl filtra os logs coletados pelo journal para a unidade selecionada.",
      "mkdir cria diretórios.",
      "ip link administra interfaces de rede.",
      "chmod altera permissões de arquivos."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Linux: permissões e umask",
    "statement": "Em chmod 750, qual permissão é concedida ao grupo?",
    "options": [
      "Leitura e execução",
      "Leitura e escrita",
      "Escrita apenas",
      "Controle total"
    ],
    "answer": "A",
    "explanation": "Octal 5 representa 4+1, isto é, r-x.",
    "rationales": [
      "Octal 5 representa 4+1, isto é, r-x.",
      "Leitura e escrita correspondem ao dígito 6.",
      "Escrita isolada corresponde ao dígito 2.",
      "Controle total corresponde ao dígito 7."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Oficina: Análise de logs Linux, permissões e serviços",
    "statement": "O log de um serviço Linux informa Address already in use ao iniciar. Qual investigação é mais diretamente relacionada ao erro?",
    "options": [
      "Identificar processo que ocupa a porta solicitada",
      "Alterar permissões de toda a pasta para 777",
      "Substituir DNS por endereço IP público",
      "Desabilitar todos os registros do journal"
    ],
    "answer": "A",
    "explanation": "A mensagem sugere conflito na associação de endereço/porta; é preciso confirmar o ocupante do recurso.",
    "rationales": [
      "A mensagem sugere conflito na associação de endereço/porta; é preciso confirmar o ocupante do recurso.",
      "Permissões de arquivo não resolvem necessariamente conflito de porta.",
      "Trocar DNS não libera um socket já ocupado.",
      "Desabilitar logs dificulta o diagnóstico sem liberar a porta."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Oficina: Análise de logs Linux, permissões e serviços",
    "statement": "Em Linux, qual afirmação diferencia corretamente systemctl enable de systemctl start?",
    "options": [
      "Ambos comandos obrigatoriamente reiniciam o kernel",
      "Enable configura ativação no boot; start solicita início imediato",
      "Enable consulta todos os logs; start apaga os antigos",
      "Enable altera o dono dos arquivos; start altera a senha"
    ],
    "answer": "B",
    "explanation": "Habilitação de unidade no boot e início de unidade são operações distintas.",
    "rationales": [
      "Nenhuma dessas operações exige reiniciar o kernel.",
      "Habilitação de unidade no boot e início de unidade são operações distintas.",
      "A consulta ao journal é feita com journalctl.",
      "Proprietário e senha são tratados por ferramentas distintas."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Active Directory, LDAP e Kerberos",
    "statement": "Qual protocolo é associado à autenticação por tickets em domínio AD?",
    "options": [
      "SMTP",
      "SNMP",
      "NTP como autenticação",
      "Kerberos"
    ],
    "answer": "D",
    "explanation": "Kerberos usa tickets para autenticação.",
    "rationales": [
      "SMTP transmite mensagens de e-mail.",
      "SNMP é usado para gerência e monitoramento.",
      "NTP sincroniza horários, importantes para Kerberos, mas não emite tickets de autenticação.",
      "Kerberos usa tickets para autenticação."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Active Directory, LDAP e Kerberos",
    "statement": "Qual recurso do AD centraliza políticas de configuração em computadores e usuários?",
    "options": [
      "NAT estático",
      "GPO",
      "MX DNS",
      "VLAN nativa"
    ],
    "answer": "B",
    "explanation": "Group Policy Objects aplicam políticas por escopo e precedência.",
    "rationales": [
      "NAT traduz endereços de rede.",
      "Group Policy Objects aplicam políticas por escopo e precedência.",
      "MX direciona correio eletrônico.",
      "VLAN segmenta redes no enlace."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Active Directory, DNS e políticas de acesso (aprofundamento)",
    "statement": "Qual tipo de registro DNS auxilia clientes a localizar serviços do Active Directory?",
    "options": [
      "CAA exclusivamente",
      "SRV",
      "TXT de SPF necessariamente",
      "MX"
    ],
    "answer": "B",
    "explanation": "AD utiliza registros SRV para anunciar serviços como LDAP/Kerberos e localizar controladores de domínio.",
    "rationales": [
      "CAA informa autoridades certificadoras autorizadas.",
      "AD utiliza registros SRV para anunciar serviços como LDAP/Kerberos e localizar controladores de domínio.",
      "SPF indica servidores autorizados a enviar correio de um domínio.",
      "MX identifica destinos de correio."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Active Directory, DNS e políticas de acesso (aprofundamento)",
    "statement": "Qual comando do Windows mostra informações de GPO aplicadas ao usuário/computador?",
    "options": [
      "format c:",
      "netsh winsock reset exclusivamente",
      "shutdown /r",
      "gpresult /r"
    ],
    "answer": "D",
    "explanation": "gpresult apresenta o resultado do processamento de políticas de grupo.",
    "rationales": [
      "format prepara um volume para uso e pode apagar dados.",
      "netsh winsock reset redefine catálogo Winsock, não informa GPOs.",
      "shutdown /r reinicia o sistema.",
      "gpresult apresenta o resultado do processamento de políticas de grupo."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Active Directory: OU, grupos e GPO",
    "statement": "Qual objeto normalmente agrupa computadores para aplicar políticas de configuração?",
    "options": [
      "Volume RAID",
      "Unidade organizacional (OU)",
      "Snapshot de VM",
      "Registro DNS A"
    ],
    "answer": "B",
    "explanation": "OUs permitem estruturação lógica e vínculos de GPO.",
    "rationales": [
      "RAID agrupa discos, não objetos de diretório.",
      "OUs permitem estruturação lógica e vínculos de GPO.",
      "Snapshot captura estado de uma máquina virtual.",
      "Registro A mapeia nome para endereço IPv4."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Oficina: Troubleshooting de domínio Windows, DNS e GPO",
    "statement": "Uma GPO de computador está vinculada somente à OU Financeiro, mas o computador foi movido para Recepção. Qual é uma causa plausível da política não aplicar?",
    "options": [
      "Toda mudança de OU elimina o endereço DNS",
      "GPOs funcionam apenas com contas locais",
      "Usuários do domínio jamais podem usar GPOs",
      "O computador não está no escopo do vínculo da GPO"
    ],
    "answer": "D",
    "explanation": "A vinculação à OU delimita escopo; mover o objeto pode tirá-lo da área de aplicação.",
    "rationales": [
      "Mover objeto no diretório não elimina necessariamente configuração DNS.",
      "GPO é amplamente usada com computadores e usuários do domínio.",
      "Usuários de domínio podem receber políticas de grupo.",
      "A vinculação à OU delimita escopo; mover o objeto pode tirá-lo da área de aplicação."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Oficina: Troubleshooting de domínio Windows, DNS e GPO",
    "statement": "Qual ordem básica de processamento de GPO é ensinada pela Microsoft, ressalvadas exceções?",
    "options": [
      "Unidade organizacional, domínio, site e local",
      "Usuário, rede pública, impressora e BIOS",
      "Local, site, domínio e unidades organizacionais",
      "DNS, DHCP, TCP e SMB"
    ],
    "answer": "C",
    "explanation": "Na ordem básica LSDOU, configurações posteriores podem prevalecer, com regras de herança e imposição.",
    "rationales": [
      "A ordem básica é local, site, domínio e OU, não a inversa.",
      "Impressora e BIOS não formam níveis de escopo LSDOU.",
      "Na ordem básica LSDOU, configurações posteriores podem prevalecer, com regras de herança e imposição.",
      "Protocolos de rede não são níveis de processamento de GPO."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Virtualização, contêineres e RAID",
    "statement": "Qual afirmação sobre RAID está correta?",
    "options": [
      "Substitui backup fora do ambiente",
      "Evita todos os tipos de perda",
      "Pode tolerar falhas conforme o nível",
      "Elimina necessidade de testes"
    ],
    "answer": "C",
    "explanation": "Dependendo do nível, RAID tolera falhas de disco, mas não substitui backup.",
    "rationales": [
      "RAID no mesmo ambiente não oferece cópia externa independente.",
      "RAID não evita corrupção lógica, exclusão ou desastre.",
      "Dependendo do nível, RAID tolera falhas de disco, mas não substitui backup.",
      "Testar restauração continua necessário."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Virtualização, contêineres e RAID",
    "statement": "Qual característica é típica de contêineres?",
    "options": [
      "Cada um exige BIOS própria",
      "Compartilham kernel do host",
      "Sempre usam hipervisor tipo 1",
      "Não oferecem isolamento"
    ],
    "answer": "B",
    "explanation": "Contêineres isolam processos compartilhando o kernel do host.",
    "rationales": [
      "Contêiner normalmente não inicializa BIOS própria.",
      "Contêineres isolam processos compartilhando o kernel do host.",
      "Não exige hipervisor bare-metal para cada contêiner.",
      "Namespaces e outros mecanismos oferecem isolamento."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Virtualização e hipervisores",
    "statement": "Qual característica descreve hipervisor de tipo 1?",
    "options": [
      "É sempre um serviço de e-mail",
      "Não executa múltiplas VMs",
      "Executa diretamente sobre o hardware de hospedagem",
      "Exige navegador para iniciar"
    ],
    "answer": "C",
    "explanation": "Hipervisor bare-metal opera diretamente na infraestrutura.",
    "rationales": [
      "Hipervisor virtualiza recursos computacionais, não e-mail.",
      "Um hipervisor pode executar diversas VMs.",
      "Hipervisor bare-metal opera diretamente na infraestrutura.",
      "Navegador é possível interface administrativa, não requisito conceitual."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Virtualização e hipervisores",
    "statement": "Por que snapshots não devem ser o único backup?",
    "options": [
      "Não têm qualquer utilidade operacional",
      "Sempre consomem zero disco",
      "São obrigatoriamente externos ao host",
      "Não são necessariamente cópias independentes e duráveis"
    ],
    "answer": "D",
    "explanation": "Snapshots podem depender do mesmo armazenamento e cadeia de discos.",
    "rationales": [
      "Snapshots são úteis para retorno temporário em cenários apropriados.",
      "Snapshots podem consumir armazenamento conforme alterações.",
      "Podem permanecer no mesmo armazenamento do host.",
      "Snapshots podem depender do mesmo armazenamento e cadeia de discos."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Contêineres e Docker",
    "statement": "Qual mecanismo Docker é apropriado para persistir dados entre recriações de contêiner?",
    "options": [
      "Tag de imagem",
      "Porta EXPOSE sozinha",
      "Camada de build sem cópia",
      "Volume"
    ],
    "answer": "D",
    "explanation": "Volumes persistem fora do filesystem efêmero do container.",
    "rationales": [
      "Tag identifica uma imagem, não preserva dados gerados pela aplicação.",
      "EXPOSE documenta portas e não cria armazenamento.",
      "Camadas de build não substituem dados persistentes em execução.",
      "Volumes persistem fora do filesystem efêmero do container."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Contêineres e Docker",
    "statement": "Em geral, um contêiner Linux compartilha com o host:",
    "options": [
      "Todos os processos sem isolamento",
      "Todos os volumes automaticamente",
      "Kernel",
      "Credenciais do administrador por definição"
    ],
    "answer": "C",
    "explanation": "Contêineres isolam processos mas compartilham o kernel Linux do host.",
    "rationales": [
      "Namespaces podem isolar processos.",
      "Volumes exigem configuração ou associação apropriada.",
      "Contêineres isolam processos mas compartilham o kernel Linux do host.",
      "Credenciais administrativas do host não são compartilhadas por definição."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "RAID e disponibilidade",
    "statement": "Qual a quantidade mínima de discos em RAID 5 convencional?",
    "options": [
      "1",
      "8",
      "3",
      "2"
    ],
    "answer": "C",
    "explanation": "RAID5 requer no mínimo três discos.",
    "rationales": [
      "Um disco não permite o arranjo convencional com paridade distribuída.",
      "Oito discos não são o mínimo exigido.",
      "RAID5 requer no mínimo três discos.",
      "Dois discos são insuficientes para RAID 5 convencional."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "RAID e disponibilidade",
    "statement": "Qual evento RAID não protege adequadamente, por si só?",
    "options": [
      "Falha de uma unidade em RAID 1 com duas unidades",
      "Falha de uma unidade em RAID 5 íntegro",
      "Continuidade durante troca de disco compatível",
      "Exclusão lógica acidental de dados"
    ],
    "answer": "D",
    "explanation": "RAID replica/grava alterações lógicas, inclusive exclusões.",
    "rationales": [
      "RAID 1 íntegro com duas unidades pode manter os dados após falha de uma.",
      "RAID 5 íntegro tolera normalmente uma falha de disco.",
      "A substituição pode ocorrer sem interrupção quando hardware e configuração suportam.",
      "RAID replica/grava alterações lógicas, inclusive exclusões."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Nuvem: IaaS, PaaS, SaaS",
    "statement": "Qual modelo de nuvem entrega aplicações prontas ao consumidor?",
    "options": [
      "SaaS",
      "IaaS",
      "PaaS",
      "Bare metal obrigatório"
    ],
    "answer": "A",
    "explanation": "Software as a Service entrega software como serviço.",
    "rationales": [
      "Software as a Service entrega software como serviço.",
      "IaaS fornece recursos de infraestrutura virtualizada.",
      "PaaS fornece plataforma para executar ou desenvolver aplicações.",
      "Bare metal não define oferta de aplicação pronta."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Nuvem: IaaS, PaaS, SaaS",
    "statement": "Em serviço IaaS, normalmente o cliente é responsável por:",
    "options": [
      "Controlar fisicamente a rede elétrica do provedor",
      "Administrar sistema operacional convidado",
      "Construir fisicamente o data center do provedor",
      "Definir toda a topologia interna do provedor"
    ],
    "answer": "B",
    "explanation": "IaaS costuma deixar OS convidado e aplicações sob o controle do cliente.",
    "rationales": [
      "A infraestrutura elétrica física é responsabilidade do provedor.",
      "IaaS costuma deixar OS convidado e aplicações sob o controle do cliente.",
      "Construção do data center cabe ao provedor.",
      "Topologia interna física do provedor não é normalmente gerenciada pelo cliente."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Virtualização, contêineres, RAID e backups (aprofundamento)",
    "statement": "Qual comando deve ser evitado ao atualizar um projeto Docker quando se deseja preservar volumes nomeados?",
    "options": [
      "docker compose ps",
      "docker compose down -v",
      "docker compose logs",
      "docker compose up -d --build"
    ],
    "answer": "B",
    "explanation": "down -v remove volumes, incluindo armazenamento persistente usado por bancos.",
    "rationales": [
      "ps lista contêineres do projeto, sem remover volumes.",
      "down -v remove volumes, incluindo armazenamento persistente usado por bancos.",
      "logs consulta registros dos serviços.",
      "up -d --build cria ou atualiza serviços sem remover volumes nomeados por padrão."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Virtualização, contêineres, RAID e backups (aprofundamento)",
    "statement": "Qual afirmativa sobre RAID 5 tradicional está correta?",
    "options": [
      "Tolera falha de qualquer quantidade de discos",
      "Substitui backup contra exclusão acidental",
      "Em condições normais, suporta falha de um disco",
      "Não utiliza paridade"
    ],
    "answer": "C",
    "explanation": "RAID 5 distribui paridade e normalmente tolera falha de um disco; não evita perda lógica nem desastres.",
    "rationales": [
      "RAID 5 tradicional não tolera duas falhas simultâneas de disco.",
      "Exclusão lógica pode afetar todos os membros do arranjo.",
      "RAID 5 distribui paridade e normalmente tolera falha de um disco; não evita perda lógica nem desastres.",
      "RAID 5 usa paridade distribuída."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Virtualização, containers e imagens",
    "statement": "O que preserva dados de aplicação entre recriações de contêineres Docker?",
    "options": [
      "Nome do contêiner",
      "Camada temporária do contêiner",
      "Variável de ambiente de sessão",
      "Volume persistente"
    ],
    "answer": "D",
    "explanation": "Volumes mantêm dados independentemente do ciclo de vida do container.",
    "rationales": [
      "Nome identifica o contêiner, não garante persistência.",
      "A camada gravável pode ser descartada ao remover o contêiner.",
      "Variável de ambiente fornece configuração, não armazenamento persistente.",
      "Volumes mantêm dados independentemente do ciclo de vida do container."
    ]
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "RAID, snapshots e backups",
    "statement": "Qual afirmação descreve melhor RAID 5?",
    "options": [
      "É sempre backup fora do servidor",
      "Exige apenas um disco físico",
      "Tolera falhas ilimitadas",
      "Usa paridade distribuída e tolera falha de um disco"
    ],
    "answer": "D",
    "explanation": "RAID5 combina striping com paridade e tolerância a uma falha.",
    "rationales": [
      "RAID 5 não é cópia independente fora do servidor.",
      "RAID 5 convencional exige três ou mais discos.",
      "Uma segunda falha durante degradação pode causar perda do arranjo.",
      "RAID5 combina striping com paridade e tolerância a uma falha."
    ]
  }
]

def repair(db):
    stats={"updated":0,"already_reviewed":0,"missing_or_changed":0}
    for q in ROWS:
        fp=fingerprint(q["statement"],q["options"])
        row=db.one("""SELECT q.id,q.statement,q.options,q.answer,q.explanation,q.rationales,q.origin,q.source,
                    t.name AS topic,s.name AS subject FROM questions q
                    JOIN topics t ON t.id=q.topic_id JOIN subjects s ON s.id=q.subject_id
                    WHERE q.fingerprint=?""",(fp,))
        if (not row or row["origin"]!="autoral" or (row["source"] or "")!="" or row["topic"]!=q["topic"]
            or row["subject"]!=q["subject"] or row["statement"]!=q["statement"] or loads(row["options"],[])!=q["options"]
            or row["answer"]!=q["answer"] or row["explanation"]!=q["explanation"]):
            stats["missing_or_changed"]+=1
            continue
        if loads(row["rationales"],[]):
            stats["already_reviewed"]+=1
            continue
        db.x("UPDATE questions SET rationales=? WHERE id=? AND fingerprint=? AND rationales=?",
             (dumps(q["rationales"]),row["id"],fp,row["rationales"]))
        stats["updated"]+=1
    return stats

def seed_editorial_v61_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
