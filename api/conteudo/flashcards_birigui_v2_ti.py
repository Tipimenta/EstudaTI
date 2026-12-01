"""Flashcards autorais adicionais, TI e legislação — perguntas atômicas."""
CARDS = {
  "Fundamentos SO · Kernel, espaço de usuário e chamadas de sistema": [
    [
      "O que diferencia modo usuário de modo kernel?",
      "O modo kernel dispõe de privilégios para operações protegidas."
    ],
    [
      "Como uma aplicação solicita acesso a um arquivo ao kernel?",
      "Por uma chamada de sistema."
    ],
    [
      "Qual função o kernel exerce sobre processos?",
      "Gerencia execução, memória, recursos e proteção."
    ],
    [
      "Uma chamada de sistema é igual a uma chamada comum de função?",
      "Não; pode exigir transição controlada para modo privilegiado."
    ]
  ],
  "Arquivos · Sistemas de arquivos, permissões e ACL": [
    [
      "No Linux, o que representam r, w e x?",
      "Leitura, escrita e execução; em diretórios, x permite atravessar."
    ],
    [
      "Qual comando Linux altera permissões de modo?",
      "chmod."
    ],
    [
      "Qual comando Linux muda o proprietário?",
      "chown."
    ],
    [
      "O que uma ACL permite além das permissões tradicionais?",
      "Definir permissões específicas para usuários e grupos."
    ]
  ],
  "Serviços · systemd, journalctl e diagnósticos Linux": [
    [
      "Qual comando mostra o estado de um serviço systemd?",
      "systemctl status nome.service."
    ],
    [
      "Qual comando consulta registros de uma unidade?",
      "journalctl -u nome.service."
    ],
    [
      "Qual a diferença entre systemctl start e enable?",
      "start inicia agora; enable configura início automático."
    ],
    [
      "Qual comando lista erros recentes no journal por prioridade?",
      "journalctl -p err."
    ]
  ],
  "Identidades · MFA, TOTP e FIDO2/WebAuthn": [
    [
      "Senha e PIN constituem necessariamente dois fatores?",
      "Não; ambos são fatores de conhecimento."
    ],
    [
      "Quais são as três categorias usuais de fatores de autenticação?",
      "Conhecimento, posse e inerência."
    ],
    [
      "O que torna TOTP temporário?",
      "O código depende de uma chave compartilhada e do tempo."
    ],
    [
      "Qual característica do WebAuthn ajuda contra phishing?",
      "A credencial criptográfica é vinculada à origem do serviço."
    ]
  ],
  "Aplicações · BOLA/IDOR, controle de acesso e API": [
    [
      "O que caracteriza BOLA em uma API?",
      "Falta de autorização adequada sobre o objeto solicitado."
    ],
    [
      "Um token JWT válido garante acesso a todo registro?",
      "Não; a autorização de cada recurso deve ser verificada."
    ],
    [
      "Ocultar um botão no frontend protege o endpoint correspondente?",
      "Não; a autorização precisa ser aplicada no servidor."
    ],
    [
      "Qual diferença entre autenticação e autorização?",
      "Autenticação verifica identidade; autorização verifica permissão."
    ]
  ],
  "Aplicações · SQL Injection, XSS e validação contextual": [
    [
      "Qual defesa essencial separa valores de comandos SQL?",
      "Consultas parametrizadas."
    ],
    [
      "O que caracteriza XSS?",
      "Execução de código não confiável no navegador no contexto da aplicação."
    ],
    [
      "Por que validar entrada não substitui codificar a saída HTML?",
      "Porque a interpretação depende do contexto em que o dado é inserido."
    ],
    [
      "CORS substitui a autorização de uma API?",
      "Não; restringe determinados acessos entre origens no navegador."
    ]
  ],
  "Governança · Inventário de ativos, classificação e riscos": [
    [
      "Qual diferença entre ameaça e vulnerabilidade?",
      "Ameaça pode causar dano; vulnerabilidade é uma fraqueza explorável."
    ],
    [
      "Para que classificar informações?",
      "Definir tratamento e proteção conforme sensibilidade e criticidade."
    ],
    [
      "O que o inventário deve registrar além do nome do ativo?",
      "Responsável, dados, dependências, versões e criticidade."
    ],
    [
      "Risco residual é o risco antes ou depois dos controles?",
      "Depois dos controles considerados."
    ]
  ],
  "Governança · NIST CSF 2.0: Govern, Identify, Protect, Detect, Respond, Recover": [
    [
      "Qual função do CSF 2.0 trata de estratégia e supervisão?",
      "Govern."
    ],
    [
      "Qual função identifica ativos e riscos?",
      "Identify."
    ],
    [
      "Qual função engloba a descoberta de eventos adversos?",
      "Detect."
    ],
    [
      "Qual função trata da restauração de operações?",
      "Recover."
    ]
  ],
  "SQL · GROUP BY, HAVING e agregações": [
    [
      "Qual cláusula filtra linhas antes da agregação?",
      "WHERE."
    ],
    [
      "Qual cláusula filtra grupos após a agregação?",
      "HAVING."
    ],
    [
      "COUNT(coluna) conta valores NULL?",
      "Não; conta os valores não nulos."
    ],
    [
      "COUNT(*) conta o quê?",
      "As linhas do conjunto resultante."
    ]
  ],
  "Desempenho · Índices B-tree, composto e EXPLAIN": [
    [
      "Qual estrutura de índice é comum para consultas por intervalo?",
      "B-tree."
    ],
    [
      "Qual comando ajuda a examinar o plano de uma consulta SQL?",
      "EXPLAIN."
    ],
    [
      "Por que índices podem prejudicar escritas?",
      "Inserções e alterações também precisam manter os índices."
    ],
    [
      "Um índice composto (a,b) beneficia sempre uma busca só por b?",
      "Não; depende do SGBD, plano e seletividade."
    ]
  ],
  "Operação · Backup lógico, WAL, PITR e replicação": [
    [
      "O que é backup lógico de banco de dados?",
      "Exportação de objetos e dados em formato lógico."
    ],
    [
      "Para que serve o WAL no PostgreSQL?",
      "Registrar alterações antes da gravação dos dados, apoiando recuperação."
    ],
    [
      "O que significa PITR?",
      "Recuperação para um ponto específico no tempo."
    ],
    [
      "Replicação impede que uma exclusão acidental se propague?",
      "Não; exclusões podem ser replicadas."
    ]
  ],
  "NoSQL · Relacional, documentos, chave-valor, grafos e colunar": [
    [
      "Qual tipo NoSQL é adequado para percorrer relações entre entidades?",
      "Banco de grafos."
    ],
    [
      "Qual modelo armazena objetos estruturados como JSON?",
      "Banco de documentos."
    ],
    [
      "Qual modelo associa uma chave a um valor?",
      "Chave-valor."
    ],
    [
      "NoSQL significa necessariamente ausência de transações?",
      "Não; depende do produto e do modelo de consistência."
    ]
  ],
  "Requisitos · Elicitação, requisitos funcionais e não funcionais": [
    [
      "O que é elicitação de requisitos?",
      "Identificação das necessidades e restrições das partes interessadas."
    ],
    [
      "Permitir cadastrar usuários é requisito funcional ou não funcional?",
      "Funcional."
    ],
    [
      "Responder em até dois segundos sob carga definida é que tipo de requisito?",
      "Não funcional de desempenho."
    ],
    [
      "O que são critérios de aceitação?",
      "Condições verificáveis para considerar um requisito atendido."
    ]
  ],
  "Arquitetura · Monólitos, microsserviços e comunicação assíncrona": [
    [
      "O que caracteriza uma aplicação monolítica?",
      "Componentes implantados em uma unidade principal."
    ],
    [
      "Qual vantagem potencial de microsserviços?",
      "Implantação e escalabilidade independentes de serviços."
    ],
    [
      "O que uma fila de mensagens ajuda a desacoplar?",
      "Produtor e consumidor, inclusive no tempo de processamento."
    ],
    [
      "Microsserviços eliminam falhas de rede?",
      "Não; introduzem desafios de comunicação distribuída."
    ]
  ],
  "APIs · HTTP, REST, idempotência e erros": [
    [
      "Qual método HTTP é usualmente empregado para consultar um recurso?",
      "GET."
    ],
    [
      "Qual código HTTP indica recurso não encontrado?",
      "404."
    ],
    [
      "Qual a diferença entre 401 e 403?",
      "401 indica autenticação ausente ou inválida; 403 indica acesso recusado."
    ],
    [
      "O que significa idempotência de um método HTTP?",
      "Repetições idênticas têm o mesmo efeito pretendido no servidor."
    ]
  ],
  "Testes · Testes de unidade, integração, E2E e aceitação": [
    [
      "Qual teste verifica uma unidade isolada de código?",
      "Teste unitário."
    ],
    [
      "Qual teste examina a interação entre módulos?",
      "Teste de integração."
    ],
    [
      "Qual teste percorre uma jornada completa do usuário?",
      "Teste de ponta a ponta (E2E)."
    ],
    [
      "O que o teste de aceitação verifica?",
      "Atendimento aos requisitos e critérios acordados."
    ]
  ],
  "Processos · Scrum: papéis, eventos, incremento e DoD": [
    [
      "Quem responde pela maximização do valor do produto no Scrum?",
      "Product Owner."
    ],
    [
      "Qual evento inspeciona o progresso rumo à Meta da Sprint?",
      "Daily Scrum."
    ],
    [
      "Para que serve a Sprint Retrospective?",
      "Planejar melhorias de qualidade e eficácia do time."
    ],
    [
      "O que é Definition of Done?",
      "Descrição formal do estado de qualidade exigido para o incremento."
    ]
  ],
  "Qualidade · ISO/IEC 25010, qualidade de produto e métricas": [
    [
      "Qual característica trata da capacidade de manter o funcionamento sob condições definidas?",
      "Confiabilidade."
    ],
    [
      "Qual característica trata da facilidade de modificar e testar um produto?",
      "Manutenibilidade."
    ],
    [
      "Qual característica trata de tempo de resposta e uso de recursos?",
      "Eficiência de desempenho."
    ],
    [
      "Cobertura de testes de 100% garante ausência de defeitos?",
      "Não; cobertura mede execução de elementos, não correção integral."
    ]
  ],
  "Governança · Governança versus gestão de TI": [
    [
      "Quais são os três verbos centrais da governança no COBIT?",
      "Avaliar, direcionar e monitorar."
    ],
    [
      "Executar rotinas de backup é governança ou gestão?",
      "Gestão."
    ],
    [
      "Definir limites aceitáveis de risco é uma atividade típica de quê?",
      "Governança."
    ],
    [
      "Um indicador ruim deve ser ignorado após a aprovação do plano?",
      "Não; deve retroalimentar decisões e ações corretivas."
    ]
  ],
  "Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua": [
    [
      "O que significa SLA?",
      "Acordo de nível de serviço."
    ],
    [
      "O que é um SLI?",
      "Indicador mensurável do nível de serviço."
    ],
    [
      "O que é um SLO?",
      "Objetivo mensurável de nível de serviço."
    ],
    [
      "Disponibilidade medida de 99,8% é indicador ou meta?",
      "Indicador; a meta seria o valor desejado."
    ]
  ],
  "Planejamento · PDTI/PDTIC e alinhamento estratégico": [
    [
      "Qual a finalidade do PDTI?",
      "Planejar e alinhar ações e investimentos de TI aos objetivos institucionais."
    ],
    [
      "O PDTI é apenas uma lista de equipamentos a comprar?",
      "Não; envolve necessidades, metas, ações, recursos e acompanhamento."
    ],
    [
      "Por que incluir responsáveis e prazos no plano?",
      "Para permitir acompanhamento e responsabilização."
    ],
    [
      "Como agir quando uma prioridade institucional muda?",
      "Reavaliar o plano e formalizar os ajustes pertinentes."
    ]
  ],
  "Projetos · PMBOK, EAP, cronograma e risco": [
    [
      "O que significa EAP?",
      "Estrutura Analítica do Projeto: decomposição hierárquica do escopo."
    ],
    [
      "O que indica o caminho crítico de um projeto?",
      "Sequência que determina a menor duração possível segundo o cronograma."
    ],
    [
      "Qual diferença entre risco e problema ocorrido?",
      "Risco envolve incerteza; problema já se materializou."
    ],
    [
      "O que é uma linha de base de cronograma?",
      "Referência aprovada para comparar o desempenho do cronograma."
    ]
  ],
  "Ágil · Scrum, Kanban, WIP e métricas de fluxo": [
    [
      "O que significa WIP em Kanban?",
      "Trabalho em andamento."
    ],
    [
      "Por que limitar WIP?",
      "Reduzir multitarefa e evidenciar gargalos do fluxo."
    ],
    [
      "O que mede lead time?",
      "Tempo decorrido entre a solicitação e a entrega, conforme limites definidos."
    ],
    [
      "O que mede throughput?",
      "Quantidade de itens concluídos por unidade de tempo."
    ]
  ],
  "Contratos · Gestão de fornecedores e contratos de TI": [
    [
      "Qual documento formaliza níveis de serviço acordados?",
      "SLA, quando previsto no contrato."
    ],
    [
      "Por que registrar evidências de descumprimento contratual?",
      "Para sustentar decisões, notificações e medidas previstas no contrato."
    ],
    [
      "Aceitar entrega sem verificar requisitos é boa fiscalização?",
      "Não; a entrega precisa ser verificada conforme critérios acordados."
    ],
    [
      "Qual diferença entre gestor e fiscal do contrato?",
      "Gestor coordena a gestão; fiscal acompanha e verifica a execução conforme atribuições."
    ]
  ],
  "Auditoria · Evidências de auditoria, controle e plano de ação": [
    [
      "Qual diferença entre declaração e evidência de auditoria?",
      "Declaração é relato; evidência sustenta verificavelmente uma conclusão."
    ],
    [
      "O que é uma não conformidade?",
      "Descumprimento demonstrado de um requisito aplicável."
    ],
    [
      "O que um plano de ação deve identificar?",
      "Ação, responsável, prazo e forma de verificar eficácia."
    ],
    [
      "Um procedimento escrito comprova por si só sua execução?",
      "Não; são necessários registros ou outras evidências de execução."
    ]
  ],
  "Contratações · ETP, termo de referência e fiscalização em TI": [
    [
      "Qual documento analisa a necessidade e as alternativas de solução?",
      "Estudo Técnico Preliminar (ETP)."
    ],
    [
      "Qual documento detalha o objeto e condições da contratação?",
      "Termo de Referência, quando aplicável."
    ],
    [
      "Por que especificar critérios de aceitação?",
      "Para verificar objetivamente a conformidade da entrega."
    ],
    [
      "Qual atividade acompanha o cumprimento das obrigações contratuais?",
      "Fiscalização do contrato."
    ]
  ],
  "Proteção de dados · LGPD: conceitos de dado pessoal e sensível": [
    [
      "O que é dado pessoal?",
      "Informação relacionada a pessoa natural identificada ou identificável."
    ],
    [
      "Dado de saúde é dado pessoal sensível?",
      "Sim, quando relacionado a pessoa natural."
    ],
    [
      "Dado de empresa é sempre dado pessoal?",
      "Não; a LGPD protege dados de pessoas naturais."
    ],
    [
      "Pseudonimização equivale automaticamente a anonimização?",
      "Não; ainda pode ser possível reidentificar a pessoa com informação adicional."
    ]
  ],
  "Proteção de dados · LGPD: bases legais e dados sensíveis": [
    [
      "Consentimento é a única base legal da LGPD?",
      "Não."
    ],
    [
      "A coleta excessiva de dados viola qual princípio?",
      "Necessidade."
    ],
    [
      "Qual princípio exige informar para que os dados são tratados?",
      "Finalidade, em conjunto com transparência."
    ],
    [
      "Dados sensíveis seguem exatamente as mesmas bases do art. 7º?",
      "Não; possuem hipóteses específicas no art. 11."
    ]
  ],
  "Proteção de dados · LGPD: papéis de controlador, operador e encarregado": [
    [
      "Quem toma decisões sobre o tratamento de dados pessoais?",
      "Controlador."
    ],
    [
      "Quem realiza tratamento em nome do controlador?",
      "Operador."
    ],
    [
      "Qual papel atua como canal de comunicação com titulares e ANPD?",
      "Encarregado, conforme a disciplina aplicável."
    ],
    [
      "Um operador pode ignorar instruções lícitas do controlador?",
      "Não; deve observar as instruções e a legislação."
    ]
  ],
  "Proteção de dados · LGPD: direitos, retenção e eliminação": [
    [
      "O titular pode solicitar correção de dados inexatos?",
      "Sim, conforme a LGPD."
    ],
    [
      "A eliminação é obrigatória em qualquer pedido do titular?",
      "Não; há hipóteses legais de conservação."
    ],
    [
      "Guardar dados indefinidamente por conveniência é adequado?",
      "Não; retenção deve ter fundamento e finalidade."
    ],
    [
      "O titular pode solicitar confirmação de tratamento de seus dados?",
      "Sim."
    ]
  ],
  "Transparência · LAI: transparência ativa, passiva e restrições": [
    [
      "Qual é a diferença entre transparência ativa e passiva?",
      "Ativa divulga sem pedido; passiva responde a solicitações."
    ],
    [
      "A LAI exige que o interessado justifique seu pedido de informação pública?",
      "Não."
    ],
    [
      "Qual é a regra geral da LAI: publicidade ou sigilo?",
      "Publicidade; sigilo é exceção legal."
    ],
    [
      "Toda informação pessoal deve ser divulgada irrestritamente?",
      "Não; deve respeitar as regras de proteção e acesso."
    ]
  ],
  "Transparência · Governo Digital: simplificação e acesso": [
    [
      "Qual é a finalidade geral do governo digital?",
      "Simplificar serviços públicos e melhorar o acesso por meios digitais."
    ],
    [
      "Digitalizar um formulário sem simplificar o processo garante transformação digital?",
      "Não; é preciso repensar processos e necessidades dos usuários."
    ],
    [
      "Por que considerar acessibilidade em serviços digitais?",
      "Para permitir uso por pessoas com diferentes capacidades."
    ],
    [
      "Interoperabilidade significa o quê?",
      "Capacidade de sistemas trocarem e utilizarem informações de forma adequada."
    ]
  ],
  "Contratações públicas · Lei 14.133: fases e planejamento": [
    [
      "Qual fase inicia o procedimento licitatório na ordem geral da Lei 14.133?",
      "Preparatória."
    ],
    [
      "Qual fase verifica os requisitos de capacidade do licitante?",
      "Habilitação."
    ],
    [
      "Qual diferença entre dispensa e inexigibilidade?",
      "Dispensa depende de hipótese legal; inexigibilidade decorre de inviabilidade de competição."
    ],
    [
      "O planejamento pode ser dispensado automaticamente em toda contratação direta?",
      "Não; a contratação direta também exige instrução conforme a lei."
    ]
  ],
  "Contratações públicas · ETP, termo de referência e fiscalização": [
    [
      "O que o ETP deve ajudar a demonstrar?",
      "O problema, as alternativas e a viabilidade da solução."
    ],
    [
      "O Termo de Referência deve incluir critérios de medição e pagamento?",
      "Sim, quando aplicáveis ao objeto."
    ],
    [
      "Qual documento orienta o fiscal a verificar a entrega?",
      "Contrato e documentos que definem o objeto e suas condições."
    ],
    [
      "É suficiente escolher a solução de TI antes de analisar a necessidade?",
      "Não; a escolha deve resultar de planejamento fundamentado."
    ]
  ]
}
