"""Guias específicos de governança, legislação, infraestrutura e engenharia."""
MORE_GUIDES = {
  "Governança · Governança versus gestão de TI": {
    "simple": "Governança decide a direção e acompanha resultados; gestão transforma essa direção em ações.",
    "association": "A direção define onde chegar; a equipe organiza o caminho e dirige o trabalho.",
    "steps": [
      "Identifique quem avalia necessidades e riscos.",
      "Separe a decisão de prioridade da execução.",
      "Identifique os indicadores de resultado.",
      "Use os resultados para reavaliar as decisões."
    ],
    "example": "Direção define tolerância de indisponibilidade; TI implementa redundância. Qual é qual?",
    "solution": "Definir tolerância é governança; implementar e medir a solução é gestão.",
    "trap": "Governança não é sinônimo de suporte diário nem de comprar tecnologia.",
    "recall": "Quem decide apetite a risco: governança ou execução operacional?",
    "answer": "Governança.",
    "depth": "EDM, responsabilidades, indicadores e alinhamento."
  },
  "COBIT · COBIT 2019: EDM, APO, BAI, DSS e MEA": {
    "simple": "COBIT organiza objetivos de governança e gestão da informação e tecnologia.",
    "association": "Imagine uma sequência de decisão, planejamento, construção, operação e avaliação.",
    "steps": [
      "EDM: avaliar, direcionar e monitorar a governança.",
      "APO: alinhar, planejar e organizar.",
      "BAI: construir, adquirir e implementar; DSS: entregar, prestar serviços e suportar.",
      "MEA: monitorar, avaliar e analisar no nível da gestão."
    ],
    "example": "Qual domínio trata implantação de solução?",
    "solution": "BAI.",
    "trap": "EDM e MEA incluem monitoramento, mas atuam em níveis diferentes.",
    "recall": "Qual domínio representa governança?",
    "answer": "EDM.",
    "depth": "Objetivos COBIT e exemplos integrados de decisão e execução."
  },
  "Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua": {
    "simple": "SLI é o indicador medido, SLO é a meta e SLA é o acordo de nível de serviço.",
    "association": "Um velocímetro mede, uma meta define o valor desejado e um acordo estabelece compromissos.",
    "steps": [
      "Defina o que mede o sucesso do serviço.",
      "Estabeleça meta e janela.",
      "Calcule o resultado observado.",
      "Compare com o acordo e registre desvios."
    ],
    "example": "Disponibilidade 99,9% em 1.000 minutos. Quanto de indisponibilidade é permitido?",
    "solution": "0,1%×1.000=1 minuto, sem exclusões.",
    "trap": "Disponibilidade por ping não garante que a aplicação funciona. SLA não significa ausência de falhas.",
    "recall": "Percentual observado de requisições bem-sucedidas é qual conceito?",
    "answer": "SLI.",
    "depth": "Metas, janelas, disponibilidade e melhoria contínua."
  },
  "Planejamento · PDTI/PDTIC e alinhamento estratégico": {
    "simple": "PDTI transforma objetivos institucionais em iniciativas de tecnologia priorizadas e mensuráveis.",
    "association": "Antes de comprar um equipamento, pergunte qual problema precisa resolver.",
    "steps": [
      "Identifique objetivos e necessidades.",
      "Compare soluções, custos e riscos.",
      "Defina responsáveis, prioridades e prazos.",
      "Monitore resultados e revise o plano."
    ],
    "example": "Objetivo: reduzir interrupções. Basta medir compras realizadas?",
    "solution": "Não; meça resultados como indisponibilidade, tempo de recuperação e impacto operacional.",
    "trap": "PDTI não é só inventário nem lista de compras.",
    "recall": "Qual indicador está mais ligado à continuidade: cabos comprados ou indisponibilidade mensal?",
    "answer": "Indisponibilidade mensal.",
    "depth": "Planejamento, governança e acompanhamento."
  },
  "Projetos · PMBOK, EAP, cronograma e risco": {
    "simple": "Um projeto organiza trabalho temporário para entregar um resultado. EAP divide o escopo; cronograma organiza atividades no tempo.",
    "association": "Construir uma casa exige saber o que entregar e em que ordem as etapas acontecem.",
    "steps": [
      "Defina entregas e decomponha o escopo.",
      "Identifique atividades e dependências.",
      "Estime recursos e duração.",
      "Monitore caminho crítico, riscos e mudanças."
    ],
    "example": "Backup 2h, migração 4h depois do backup, teste 3h depois da migração. Duração mínima?",
    "solution": "9h, pois as atividades são sequenciais.",
    "trap": "EAP não é cronograma. Atraso em atividade com folga pode não atrasar o projeto.",
    "recall": "O que mostra a sequência de atividades que determina a duração mínima?",
    "answer": "Caminho crítico.",
    "depth": "Escopo, dependências, riscos e gestão de mudanças."
  },
  "Ágil · Scrum, Kanban, WIP e métricas de fluxo": {
    "simple": "Scrum organiza trabalho em Sprints; Kanban ajuda a visualizar e melhorar o fluxo.",
    "association": "Um quadro de tarefas mostra o que aguarda, o que está em andamento e o que terminou.",
    "steps": [
      "Visualize o fluxo e bloqueios.",
      "Diferencie eventos e responsabilidades Scrum.",
      "Limite trabalho em andamento quando apropriado.",
      "Meça tempo e quantidade de entregas."
    ],
    "example": "Limite WIP=2 e já existem dois itens em desenvolvimento. O que fazer?",
    "solution": "Não iniciar um terceiro enquanto não houver capacidade conforme a política; ajude a concluir ou desbloquear.",
    "trap": "WIP não é quantidade concluída; story points não são horas universais.",
    "recall": "Qual medida conta itens concluídos por semana?",
    "answer": "Throughput.",
    "depth": "Lead time, cycle time, eventos Scrum e fluxo."
  },
  "Processos · Scrum: papéis, eventos, incremento e DoD": {
    "simple": "Scrum usa ciclos para produzir incrementos, inspecionar resultados e adaptar o trabalho.",
    "association": "Uma equipe trabalha em ciclos curtos, verifica o que entregou e melhora o próximo ciclo.",
    "steps": [
      "Identifique responsabilidades do Product Owner, Scrum Master e Developers.",
      "Associe Planning ao plano da Sprint.",
      "Associe Review ao resultado e Retrospective à melhoria do trabalho.",
      "Confira se o incremento atende à Definition of Done."
    ],
    "example": "A equipe quer corrigir falhas de comunicação após a Sprint. Qual evento?",
    "solution": "Sprint Retrospective.",
    "trap": "Daily Scrum não é reunião obrigatória de prestação de contas ao chefe; Review e Retrospective têm finalidades diferentes.",
    "recall": "Um item que não atende à DoD integra o incremento Done?",
    "answer": "Não.",
    "depth": "Scrum Guide, eventos, responsabilidades e artefatos."
  },
  "Contratos · Gestão de fornecedores e contratos de TI": {
    "simple": "Gerenciar contrato é acompanhar se o fornecedor entrega o que foi acordado, com evidências.",
    "association": "Não basta dizer que um serviço foi feito: compare entrega, prazo e critérios de aceite.",
    "steps": [
      "Leia obrigações e critérios do contrato.",
      "Defina indicadores e evidências verificáveis.",
      "Compare resultados e registre desvios.",
      "Trate riscos e responsabilidades conforme o contrato."
    ],
    "example": "Fornecedor declara backups feitos, mas não há teste de restauração. Isso comprova recuperação?",
    "solution": "Não. É preciso comprovar restauração conforme critérios aplicáveis.",
    "trap": "Terceirizar não elimina responsabilidades da instituição.",
    "recall": "Qual documento ou registro ajuda provar cumprimento de um SLA?",
    "answer": "Medição verificável de serviço no período e conforme as condições acordadas.",
    "depth": "Fiscalização, segurança, aceite e continuidade."
  },
  "Contratações · ETP, termo de referência e fiscalização em TI": {
    "simple": "ETP estuda a necessidade e alternativas; TR especifica o objeto; fiscalização acompanha a execução.",
    "association": "Antes de comprar, escolha a solução adequada; depois descreva o que será contratado e confira o que foi entregue.",
    "steps": [
      "Defina o problema público.",
      "Compare alternativas e viabilidade.",
      "Especifique requisitos e critérios de aceite.",
      "Acompanhe execução e registre evidências."
    ],
    "example": "Contrato prevê resolução em 4h e resposta em 30 min. Respondeu em 20 min e resolveu em 6h. Resultado?",
    "solution": "Cumpriu a resposta, descumpriu a resolução, conforme as condições dadas.",
    "trap": "Não confunda ETP, TR e fiscalização; a exigência de documentos varia conforme a hipótese legal.",
    "recall": "Qual etapa verifica a entrega após contratar?",
    "answer": "Fiscalização contratual.",
    "depth": "Planejamento, critérios mensuráveis e normas aplicáveis."
  },
  "Proteção de dados · LGPD: conceitos de dado pessoal e sensível": {
    "simple": "Dado pessoal se relaciona a pessoa natural identificada ou identificável; dados sensíveis são categorias específicas previstas em lei.",
    "association": "Retirar o nome de uma ficha não impede que outras informações revelem de quem ela é.",
    "steps": [
      "Identifique se é pessoa natural.",
      "Verifique possibilidade razoável de identificação.",
      "Classifique se é dado sensível.",
      "Analise a operação de tratamento."
    ],
    "example": "Uma informação de saúde está vinculada a pessoa identificável. Como classificar?",
    "solution": "Dado pessoal sensível.",
    "trap": "Retirar CPF não garante anonimização.",
    "recall": "Consultar ou armazenar um cadastro é tratamento?",
    "answer": "Sim.",
    "depth": "Conceitos e operações da LGPD; consultar o texto legal vigente."
  },
  "Proteção de dados · LGPD: bases legais e dados sensíveis": {
    "simple": "Cada finalidade de tratamento precisa de enquadramento legal e respeito aos princípios; consentimento é apenas uma hipótese.",
    "association": "Ter autorização para usar uma informação em um serviço não autoriza automaticamente usá-la em qualquer outro.",
    "steps": [
      "Classifique o dado.",
      "Identifique finalidade e necessidade.",
      "Examine a hipótese legal aplicável.",
      "Avalie segurança, transparência e compartilhamentos."
    ],
    "example": "A coleta para atendimento autoriza automaticamente publicidade com os mesmos dados?",
    "solution": "Não; é preciso analisar a nova finalidade e a base legal aplicável.",
    "trap": "Base legal válida não autoriza coleta ilimitada.",
    "recall": "Consentimento é a única base legal da LGPD?",
    "answer": "Não.",
    "depth": "Arts. 7º e 11, princípios e hipóteses aplicáveis ao Poder Público."
  },
  "Proteção de dados · LGPD: papéis de controlador, operador e encarregado": {
    "simple": "Controlador toma decisões sobre o tratamento; operador trata dados em seu nome; encarregado exerce função de comunicação conforme regras aplicáveis.",
    "association": "Quem decide o serviço e quem executa uma operação contratada podem ter papéis diferentes.",
    "steps": [
      "Identifique quem define finalidade e elementos essenciais.",
      "Confira quem executa instruções.",
      "Observe a função do encarregado.",
      "Verifique a operação real, não só o nome no contrato."
    ],
    "example": "Órgão define finalidade; fornecedor hospeda dados seguindo instruções. Papéis típicos?",
    "solution": "Órgão controlador; fornecedor pode ser operador, conforme a operação concreta.",
    "trap": "Nomear encarregado não transfere toda responsabilidade da organização.",
    "recall": "Quem define finalidade do tratamento?",
    "answer": "Controlador.",
    "depth": "Agentes, responsabilidades e comunicação."
  },
  "Proteção de dados · LGPD: direitos, retenção e eliminação": {
    "simple": "Titular tem direitos sobre seus dados, mas pedidos de eliminação exigem avaliar limites e deveres legais.",
    "association": "Corrigir um telefone e apagar um registro sujeito à retenção são pedidos diferentes.",
    "steps": [
      "Receba o pedido por canal adequado.",
      "Verifique identidade proporcionalmente.",
      "Localize dados e finalidade.",
      "Analise o direito e eventuais deveres de retenção."
    ],
    "example": "Titular pede exclusão de documento que tem retenção legal obrigatória. Deve apagar automaticamente?",
    "solution": "Não; deve analisar a obrigação e responder fundamentadamente.",
    "trap": "Acesso do titular não significa divulgação irrestrita a terceiros.",
    "recall": "Qual direito se relaciona a dado cadastral incorreto?",
    "answer": "Correção.",
    "depth": "Direitos, bases de retenção e procedimentos legais."
  },
  "Transparência · LAI: transparência ativa, passiva e restrições": {
    "simple": "Transparência ativa divulga informações sem pedido; passiva responde solicitações.",
    "association": "Um portal público publica contratos; um cidadão também pode pedir informação específica.",
    "steps": [
      "Identifique o documento ou informação.",
      "Separe divulgação espontânea e pedido.",
      "Verifique restrições e proteção de dados.",
      "Avalie resposta parcial ou fundamentação de restrição."
    ],
    "example": "Portal publica gastos antes de qualquer requerimento. Qual tipo?",
    "solution": "Transparência ativa.",
    "trap": "LAI não torna todo dado pessoal livremente divulgável; LGPD não impede toda transparência.",
    "recall": "Responder requerimento de acesso é qual tipo?",
    "answer": "Transparência passiva.",
    "depth": "LAI, hipóteses de restrição e coexistência com LGPD."
  },
  "Transparência · Governo Digital: simplificação e acesso": {
    "simple": "Governo digital busca facilitar serviços, mantendo acessibilidade, segurança e inclusão.",
    "association": "Um serviço online que ainda obriga a levar papel pode não ter eliminado o retrabalho.",
    "steps": [
      "Mapeie a jornada do cidadão.",
      "Elimine etapas desnecessárias quando permitido.",
      "Integre informações com segurança.",
      "Meça acesso, conclusão e qualidade."
    ],
    "example": "Digitalizar um formulário mas manter impressão e ida presencial sem motivo resolve toda a jornada?",
    "solution": "Não necessariamente; o processo pode continuar fragmentado.",
    "trap": "Portal disponível não garante inclusão ou acessibilidade.",
    "recall": "Qual indicador ajuda medir facilidade real de um serviço?",
    "answer": "Taxa de conclusão ou tempo de atendimento, com contexto.",
    "depth": "Lei 14.129, interoperabilidade e acesso."
  },
  "Contratações públicas · Lei 14.133: fases e planejamento": {
    "simple": "Contratação pública exige planejamento, seleção e execução conforme a hipótese legal aplicável.",
    "association": "Comprar um servidor envolve necessidade, requisitos, seleção e conferência da entrega.",
    "steps": [
      "Identifique a necessidade pública.",
      "Planeje e avalie alternativas.",
      "Defina objeto e critérios mensuráveis.",
      "Observe fases legais e acompanhe contrato."
    ],
    "example": "Menor preço sem especificar requisitos de disponibilidade é comparação suficiente?",
    "solution": "Não; preços só são comparáveis de forma útil quando requisitos e condições estão adequadamente definidos.",
    "trap": "Modalidade e critério de julgamento não são sinônimos.",
    "recall": "O planejamento vem antes de definir uma solução às cegas?",
    "answer": "Sim; deve partir da necessidade e alternativas.",
    "depth": "Fases legais, ETP, TR e contratação de TI."
  },
  "Contratações públicas · ETP, termo de referência e fiscalização": {
    "simple": "O ETP analisa viabilidade; TR descreve requisitos e condições; fiscalização verifica cumprimento.",
    "association": "Imagine especificar e comprar uma solução de backup: decidir o que atende é diferente de exigir e testar o que foi contratado.",
    "steps": [
      "Defina necessidade.",
      "Compare alternativas e riscos.",
      "Escreva requisitos e aceite verificáveis.",
      "Meça a execução e registre desvios."
    ],
    "example": "RTO contratado 2h; teste retorna em 3h. Houve cumprimento?",
    "solution": "Não quanto ao RTO, nas condições dadas.",
    "trap": "Executar backup não comprova recuperar no prazo.",
    "recall": "Qual documento descreve objeto e condições de execução, quando aplicável?",
    "answer": "Termo de Referência.",
    "depth": "Normas de contratação aplicáveis e evidências."
  },
  "Fundamentos SO · Kernel, espaço de usuário e chamadas de sistema": {
    "simple": "O kernel gerencia recursos e controla operações privilegiadas; aplicativos usam serviços do sistema operacional.",
    "association": "Um programa comum solicita acesso ao disco por uma interface controlada, como um balcão autorizado.",
    "steps": [
      "Identifique o recurso solicitado.",
      "Separe código de usuário e kernel.",
      "Reconheça a chamada de sistema.",
      "Observe verificações de acesso e isolamento."
    ],
    "example": "Aplicativo quer abrir um arquivo. Como solicita operação ao sistema?",
    "solution": "Por interfaces que chegam a chamadas de sistema, sujeitas à autorização do kernel.",
    "trap": "Aplicativo comum não pode executar livremente instruções privilegiadas.",
    "recall": "Qual componente gerencia isolamento entre processos?",
    "answer": "Kernel, com apoio do hardware.",
    "depth": "Chamadas de sistema, privilégios e proteção de memória."
  },
  "Processos · Processos, threads e escalonamento": {
    "simple": "Processo é um programa em execução; threads são fluxos de execução dentro de um processo.",
    "association": "Um restaurante tem uma cozinha e vários trabalhadores que compartilham recursos, mas fazem tarefas distintas.",
    "steps": [
      "Identifique processo e recursos associados.",
      "Diferencie threads e compartilhamento.",
      "Observe estados de execução e espera.",
      "Analise o escalonamento e concorrência."
    ],
    "example": "Duas threads do mesmo processo acessam um contador. Podem compartilhar memória?",
    "solution": "Sim; por isso acesso concorrente pode exigir sincronização.",
    "trap": "Concorrência não exige execução simultânea em múltiplos núcleos.",
    "recall": "Qual componente decide quando uma tarefa recebe CPU?",
    "answer": "Escalonador.",
    "depth": "Estados, context switch e concorrência."
  },
  "Memória · Memória virtual, páginas e page fault": {
    "simple": "Memória virtual dá a processos espaços de endereçamento que o sistema mapeia para memória física.",
    "association": "Um catálogo de endereços indica onde está o conteúdo, mesmo que a posição física mude.",
    "steps": [
      "Separe endereço virtual e físico.",
      "Identifique página e quadro.",
      "Entenda tradução e permissões.",
      "Quando houver page fault, avalie a causa e o tratamento."
    ],
    "example": "Um processo acessa página ainda não residente na RAM. O que pode ocorrer?",
    "solution": "Page fault; o sistema pode trazer a página ou tratar o acesso conforme a validade.",
    "trap": "Page fault nem sempre é erro fatal; memória virtual não significa apenas swap.",
    "recall": "Qual estrutura guarda mapeamentos virtuais para físicos?",
    "answer": "Tabela de páginas, com apoio de mecanismos como TLB.",
    "depth": "Paginação, TLB, swap e proteção."
  },
  "Windows · GPO, unidades organizacionais e aplicação de políticas": {
    "simple": "GPO permite aplicar configurações a usuários e computadores conforme escopo e regras.",
    "association": "Em vez de configurar cada estação manualmente, uma política pode ser vinculada a uma unidade organizacional.",
    "steps": [
      "Identifique se a configuração é de usuário ou computador.",
      "Verifique OU, domínio e vínculos.",
      "Confira filtros e permissões de aplicação.",
      "Use diagnóstico para observar a política efetiva."
    ],
    "example": "Uma configuração de computador está vinculada à OU errada. Será necessariamente aplicada?",
    "solution": "Não; escopo e filtros precisam alcançar o computador.",
    "trap": "OU organiza objetos e escopo; grupo de segurança tem outra finalidade.",
    "recall": "Qual ferramenta Windows pode mostrar políticas resultantes?",
    "answer": "gpresult.",
    "depth": "Escopo, herança, precedência e diagnóstico."
  },
  "Serviços · systemd, journalctl e diagnósticos Linux": {
    "simple": "systemd gerencia unidades e serviços; journalctl consulta registros.",
    "association": "O gerente de operação mostra se o serviço está rodando; o diário registra o que ocorreu.",
    "steps": [
      "Consulte status da unidade.",
      "Leia registros da unidade.",
      "Verifique configuração e dependências.",
      "Escolha iniciar, reiniciar ou habilitar conforme a necessidade."
    ],
    "example": "Qual comando consulta registros de exemplo.service?",
    "solution": "journalctl -u exemplo.service.",
    "trap": "systemctl enable configura ativação futura; não necessariamente inicia agora.",
    "recall": "Qual comando inicia imediatamente um serviço?",
    "answer": "systemctl start nome.service.",
    "depth": "Unidades, dependências, logs e diagnóstico."
  },
  "Virtualização · Hipervisor, vCPU, memória e migração P2V": {
    "simple": "Virtualização apresenta hardware virtual a máquinas convidadas sobre recursos físicos.",
    "association": "Um servidor físico hospeda ambientes separados, mas capacidade e falhas do host ainda importam.",
    "steps": [
      "Identifique hipervisor, host e guest.",
      "Dimensione vCPU, RAM e armazenamento.",
      "Verifique compatibilidade e dependências.",
      "Planeje migração e validação funcional."
    ],
    "example": "Converter um servidor físico em VM é qual migração?",
    "solution": "P2V (physical to virtual).",
    "trap": "Snapshot de VM não é necessariamente backup independente.",
    "recall": "VM com 4 vCPUs possui quatro núcleos físicos exclusivos?",
    "answer": "Não necessariamente; depende da alocação e do hipervisor.",
    "depth": "Hipervisores, virtualização e migração."
  },
  "Cloud · IaaS, PaaS, SaaS e responsabilidade compartilhada": {
    "simple": "Na nuvem, o fornecedor gerencia diferentes camadas conforme o modelo de serviço.",
    "association": "Alugar infraestrutura é diferente de alugar plataforma pronta ou usar software completo.",
    "steps": [
      "Identifique o que o cliente recebe.",
      "Verifique quem administra sistema operacional e runtime.",
      "Identifique responsabilidade por dados e acessos.",
      "Confira condições contratuais e segurança."
    ],
    "example": "Usar aplicação pronta via web, sem administrar SO, corresponde tipicamente a quê?",
    "solution": "SaaS.",
    "trap": "Nuvem não transfere automaticamente toda responsabilidade de segurança ao fornecedor.",
    "recall": "Em IaaS, quem geralmente administra o SO convidado?",
    "answer": "Cliente, conforme serviço contratado.",
    "depth": "Modelos de serviço, compartilhamento e disponibilidade."
  },
  "Fundamentos · Confidencialidade, integridade, disponibilidade e autenticidade": {
    "simple": "Segurança protege acesso, correção, disponibilidade e identidade da informação.",
    "association": "Uma gaveta trancada protege leitura; um selo indica alteração; uma cópia recuperável ajuda a restabelecer acesso.",
    "steps": [
      "Identifique o impacto principal.",
      "Separe acesso indevido, alteração e indisponibilidade.",
      "Verifique origem e identidade.",
      "Escolha controle correspondente ao risco."
    ],
    "example": "Um documento foi alterado sem autorização. Qual propriedade foi comprometida?",
    "solution": "Integridade.",
    "trap": "Uma falha de disponibilidade pode ocorrer sem ataque. Autenticidade não equivale a confidencialidade.",
    "recall": "Sistema caiu e ninguém consegue acessar dados necessários: qual propriedade?",
    "answer": "Disponibilidade.",
    "depth": "Tríade CID, autenticidade e não repúdio."
  },
  "Criptografia · Cifra simétrica, AES e modos autenticados": {
    "simple": "Cifra simétrica usa segredo compartilhado; modos autenticados também verificam integridade dos dados.",
    "association": "Uma caixa trancada com chave compartilhada protege o conteúdo; um mecanismo adicional verifica adulteração.",
    "steps": [
      "Identifique o objetivo de sigilo e integridade.",
      "Escolha algoritmo e modo adequados.",
      "Proteja chaves e respeite requisitos de nonce.",
      "Verifique autenticidade antes de aceitar dados."
    ],
    "example": "Qual é o objetivo de AEAD?",
    "solution": "Combinar confidencialidade e autenticação/integridade dos dados.",
    "trap": "Reutilizar nonce com mesma chave em AES-GCM pode comprometer segurança.",
    "recall": "Criptografia simétrica usa segredo compartilhado ou par público-privado?",
    "answer": "Segredo compartilhado.",
    "depth": "AES, GCM, gestão de chaves e modos."
  },
  "Aplicações · BOLA/IDOR, controle de acesso e API": {
    "simple": "Autenticar identifica o usuário; autorizar verifica se pode acessar aquele objeto específico.",
    "association": "Ter crachá de funcionário não dá direito de abrir toda gaveta da instituição.",
    "steps": [
      "Identifique identidade autenticada.",
      "Determine objeto e operação solicitados.",
      "Verifique autorização no servidor.",
      "Registre e teste tentativas de acesso incompatíveis."
    ],
    "example": "API recebe ID de documento. Basta verificar que o usuário está logado?",
    "solution": "Não; é preciso verificar permissão sobre o documento.",
    "trap": "UUID aleatório e ocultar botões não substituem autorização.",
    "recall": "Qual controle diferencia documentos de usuários diferentes?",
    "answer": "Autorização por objeto.",
    "depth": "Controle de acesso, testes de autorização e APIs."
  },
  "Aplicações · SQL Injection, XSS e validação contextual": {
    "simple": "Injeções ocorrem quando dados são interpretados como instruções em contexto inadequado.",
    "association": "Um formulário deve tratar a resposta do usuário como dado, não como novo comando.",
    "steps": [
      "Identifique onde o dado será interpretado.",
      "Separe instruções SQL de parâmetros.",
      "Aplique codificação de saída conforme contexto de HTML.",
      "Combine validação, autorização e testes."
    ],
    "example": "Qual controle principal para texto de busca usado em SQL?",
    "solution": "Consulta parametrizada com parâmetros vinculados.",
    "trap": "HTTPS protege transporte, não elimina SQL Injection ou XSS.",
    "recall": "Para exibir comentário como texto HTML, qual cuidado?",
    "answer": "Codificação de saída adequada ao contexto.",
    "depth": "Validação contextual, parametrização e segurança web."
  },
  "Governança · Inventário de ativos, classificação e riscos": {
    "simple": "Inventário identifica recursos; risco combina possibilidade de evento e consequências para objetivos.",
    "association": "Uma lista de equipamentos só é útil para risco se mostrar que serviço depende deles e o impacto da falha.",
    "steps": [
      "Identifique ativo e responsável.",
      "Classifique criticidade e dependências.",
      "Avalie probabilidade e impacto.",
      "Trate, meça e registre risco residual."
    ],
    "example": "Matriz usa probabilidade 2×impacto 5. Após controle, probabilidade 1. Risco residual?",
    "solution": "1×5=5, nessa escala didática.",
    "trap": "Risco residual não é automaticamente zero após controle.",
    "recall": "Qual informação conecta um servidor ao impacto de falha?",
    "answer": "Serviço dependente e criticidade.",
    "depth": "Tratamento, controles, inventário e evidências."
  },
  "Governança · NIST CSF 2.0: Govern, Identify, Protect, Detect, Respond, Recover": {
    "simple": "O CSF organiza resultados de cibersegurança em seis funções que se complementam.",
    "association": "Preparar regras, conhecer recursos, proteger, detectar, responder e recuperar são atividades conectadas.",
    "steps": [
      "Govern define estratégia e supervisão.",
      "Identify conhece ativos e riscos; Protect aplica salvaguardas.",
      "Detect identifica eventos; Respond trata incidentes.",
      "Recover restabelece capacidades e aprende com o ocorrido."
    ],
    "example": "Equipe valida serviço restaurado após incidente. Qual função predomina?",
    "solution": "Recover.",
    "trap": "As funções não são uma sequência rígida executada uma única vez.",
    "recall": "Definir apetite a risco e responsabilidades pertence principalmente a qual função?",
    "answer": "Govern.",
    "depth": "Funções, perfis e gestão de risco."
  },
  "IP · ARP, gateway padrão e comunicação entre sub-redes": {
    "simple": "ARP descobre o MAC associado a um IPv4 no enlace local. O gateway encaminha para outras redes.",
    "association": "Para entregar fora do condomínio, leve primeiro a mensagem ao ponto de saída local.",
    "steps": [
      "Compare destino com prefixo local.",
      "Escolha destino local ou próximo salto.",
      "Resolva MAC do próximo salto via ARP no IPv4.",
      "Encaminhe o quadro e acompanhe a rota."
    ],
    "example": "PC 192.168.1.5/24 envia a 192.168.2.8 via 192.168.1.1. ARP procura qual IP?",
    "solution": "192.168.1.1, o gateway.",
    "trap": "Tabela ARP relaciona IPv4 a MAC; tabela do switch relaciona MAC e porta/VLAN.",
    "recall": "IPv6 usa ARP?",
    "answer": "Não; usa Neighbor Discovery.",
    "depth": "ARP, roteamento e endereços em cada salto."
  },
  "Fundamentos Ethernet · Quadro Ethernet: MAC, EtherType, dados e FCS": {
    "simple": "Ethernet organiza dados em quadros para transmissão no enlace local.",
    "association": "Uma embalagem contém endereços de entrega local, tipo do conteúdo e uma verificação de erros.",
    "steps": [
      "Identifique MAC origem e destino.",
      "Leia EtherType para identificar protocolo encapsulado.",
      "Reconheça os dados.",
      "Use FCS para detecção de erros."
    ],
    "example": "FCS incorreto indica principalmente o quê?",
    "solution": "Possível corrupção do quadro durante transmissão.",
    "trap": "FCS não é criptografia nem assinatura digital.",
    "recall": "Qual campo Ethernet II identifica IPv4 ou IPv6?",
    "answer": "EtherType.",
    "depth": "Campos, enquadramento e encaminhamento."
  },
  "Fundamentos Ethernet · MAC: OUI, U/L e I/G no primeiro octeto": {
    "simple": "MAC Ethernet tem 48 bits. Dois bits menos significativos do primeiro octeto distinguem grupo e administração local.",
    "association": "Leia o primeiro octeto como oito posições binárias; os dois últimos bits têm funções específicas.",
    "steps": [
      "Converta o primeiro octeto hexadecimal em binário.",
      "Veja o bit menos significativo I/G.",
      "Veja o bit seguinte U/L.",
      "Interprete sem presumir fabricante ou identidade pessoal."
    ],
    "example": "Primeiro octeto 02 = 00000010. I/G e U/L?",
    "solution": "I/G=0 individual; U/L=1 local.",
    "trap": "Os primeiros três octetos nem sempre identificam fabricante; existem diferentes alocações e MAC local.",
    "recall": "Primeiro octeto 01 tem I/G igual a quanto?",
    "answer": "1, grupo.",
    "depth": "IEEE, alocações e endereços locais."
  },
  "Protocolos · UDP, ICMP e escolha de transporte": {
    "simple": "UDP envia datagramas sem garantia de entrega; ICMP comunica condições e erros da rede IP.",
    "association": "Uma mensagem rápida sem confirmação de entrega difere de um aviso sobre a condição do caminho.",
    "steps": [
      "Identifique se a aplicação precisa de fluxo confiável ou datagramas.",
      "Diferencie funções de transporte e controle.",
      "Considere latência e perdas.",
      "Verifique garantias da aplicação sobre o protocolo."
    ],
    "example": "Qual protocolo é associado a mensagens de eco usadas pelo ping?",
    "solution": "ICMP (ou ICMPv6 no IPv6).",
    "trap": "UDP não é sinônimo de ausência total de controle na aplicação; aplicações podem implementar mecanismos próprios.",
    "recall": "Qual transporte não estabelece conexão como TCP?",
    "answer": "UDP.",
    "depth": "TCP/UDP, ICMP e aplicações."
  },
  "Requisitos · Elicitação, requisitos funcionais e não funcionais": {
    "simple": "Requisito define o que o sistema precisa oferecer ou como deve atender condições de qualidade.",
    "association": "Uma aplicação precisa permitir cadastro e também responder em prazo aceitável.",
    "steps": [
      "Entenda a necessidade do usuário.",
      "Separe comportamento de qualidade ou restrição.",
      "Escreva critérios verificáveis.",
      "Valide conflitos e prioridades."
    ],
    "example": "95% das consultas em até 2s sob 200 usuários: qual tipo?",
    "solution": "Não funcional de desempenho.",
    "trap": "Ser rápido é vago sem medida e condições.",
    "recall": "Permitir registrar chamado é funcional ou não funcional?",
    "answer": "Funcional.",
    "depth": "Elicitação, aceitação e rastreabilidade."
  },
  "Modelagem · UML: classes, sequência, casos de uso e atividades": {
    "simple": "UML oferece diagramas para representar diferentes aspectos de sistemas.",
    "association": "Uma planta mostra estrutura; um roteiro mostra a ordem de interações. São visões distintas.",
    "steps": [
      "Identifique se quer estrutura ou comportamento.",
      "Para entidades e relações, examine classes.",
      "Para mensagens no tempo, use sequência.",
      "Para fluxos ou objetivos de atores, atividades ou casos de uso."
    ],
    "example": "Qual diagrama mostra mensagens entre participantes ao longo do tempo?",
    "solution": "Sequência.",
    "trap": "Diagrama de classes não descreve por si só a ordem de mensagens.",
    "recall": "Qual representa fluxos e decisões de um processo?",
    "answer": "Atividades.",
    "depth": "UML, relacionamentos e leitura de diagramas."
  },
  "Modelagem · Modelo entidade-relacionamento e cardinalidade": {
    "simple": "Entidades representam fatos ou objetos, relacionamentos mostram vínculos, cardinalidade diz quantos podem participar.",
    "association": "Uma ficha de cliente pode estar vinculada a muitos pedidos; cada pedido aponta para um cliente.",
    "steps": [
      "Identifique entidades e atributos.",
      "Defina identificadores e chaves.",
      "Determine cardinalidades mínimas e máximas.",
      "Transforme relações em tabelas e restrições."
    ],
    "example": "Um setor tem muitos chamados; cada chamado pertence a um setor. Onde fica a chave estrangeira?",
    "solution": "No chamado, lado N, apontando ao setor.",
    "trap": "Chave estrangeira não é o mesmo que índice; uma relação N:N costuma usar tabela associativa.",
    "recall": "Como representar técnicos que participam de vários projetos e vice-versa?",
    "answer": "Tabela associativa.",
    "depth": "Modelo ER, chaves e integridade."
  },
  "Desempenho · Índices B-tree, composto e EXPLAIN": {
    "simple": "Índice facilita algumas buscas, mas custa espaço e manutenção; EXPLAIN ajuda entender o plano de consulta.",
    "association": "Um índice de livro evita ler todas as páginas quando você procura determinado assunto.",
    "steps": [
      "Identifique filtros e ordenação.",
      "Observe seletividade e colunas do índice.",
      "Consulte o plano de execução.",
      "Compare ganho de leitura e custo de escrita."
    ],
    "example": "Uma tabela recebe muitas inserções e tem índices não usados. Qual custo possível?",
    "solution": "Mais manutenção de escrita e armazenamento.",
    "trap": "Índice não garante que o otimizador o usará; EXPLAIN ANALYZE pode executar a consulta.",
    "recall": "Qual comando mostra o plano de consulta?",
    "answer": "EXPLAIN.",
    "depth": "B-tree, índices compostos e planos."
  },
  "Operação · Backup lógico, WAL, PITR e replicação": {
    "simple": "Backup preserva recuperação; WAL registra alterações; PITR usa logs e base para retornar a ponto temporal.",
    "association": "Uma fotografia e um diário de mudanças ajudam reconstruir um estado anterior.",
    "steps": [
      "Identifique o tipo de backup e seus limites.",
      "Garanta cadeia de logs necessária.",
      "Escolha instante anterior à perda.",
      "Restaure e valide integridade e aplicação."
    ],
    "example": "Exclusão acidental foi copiada para réplica. O que pode ajudar recuperar estado anterior?",
    "solution": "Backup histórico e PITR quando há base e logs adequados.",
    "trap": "Replicação não é automaticamente backup histórico.",
    "recall": "PITR significa recuperar para quê?",
    "answer": "Um ponto no tempo.",
    "depth": "Backup lógico/físico, WAL, retenção e testes."
  },
  "SQL · DDL, DML, DCL e transações": {
    "simple": "SQL inclui comandos para estrutura, dados, permissões e controle transacional.",
    "association": "Criar armário é diferente de inserir fichas nele e de entregar chaves de acesso.",
    "steps": [
      "Classifique se a operação altera estrutura.",
      "Identifique consulta ou mudança de dados.",
      "Separe concessão/revogação de privilégios.",
      "Reconheça commit e rollback."
    ],
    "example": "Qual comando altera estrutura de tabela existente?",
    "solution": "ALTER TABLE.",
    "trap": "SELECT pode ser classificado separadamente como DQL conforme a literatura.",
    "recall": "Qual comando concede privilégio de leitura?",
    "answer": "GRANT SELECT.",
    "depth": "DDL, DML, DCL, TCL e diferenças de SGBD."
  },
  "Morfologia · Classes de palavras: substantivo, adjetivo e advérbio": {
    "simple": "Classe de palavra depende de sua função no contexto: substantivo nomeia, adjetivo caracteriza, advérbio modifica sentido.",
    "association": "Na frase 'servidor rápido', rápido caracteriza o servidor; em 'responde rapidamente', modifica o verbo.",
    "steps": [
      "Identifique a palavra no contexto.",
      "Pergunte que elemento ela modifica ou nomeia.",
      "Observe flexão e função.",
      "Compare alternativas sem depender só do formato."
    ],
    "example": "Em 'a equipe respondeu rapidamente', qual classe de rapidamente?",
    "solution": "Advérbio, modificando respondeu.",
    "trap": "Uma palavra pode exercer funções distintas conforme o contexto.",
    "recall": "Em 'sistema estável', estável caracteriza qual termo?",
    "answer": "Sistema, como adjetivo.",
    "depth": "Classes, flexão e análise contextual."
  },
  "Sintaxe · Predicação verbal e complementos": {
    "simple": "O verbo pode exigir complementos ou relacionar sujeito a uma característica.",
    "association": "Pense no verbo como uma peça que pode pedir encaixes diferentes.",
    "steps": [
      "Localize o verbo e seu sentido.",
      "Identifique sujeito.",
      "Confira se exige objeto direto ou preposicionado.",
      "Diferencie complemento e predicativo."
    ],
    "example": "Em 'a equipe necessita de autorização', qual função de 'de autorização'?",
    "solution": "Objeto indireto.",
    "trap": "Nem toda expressão com preposição é objeto indireto: examine a regência.",
    "recall": "Em 'os computadores permaneceram desligados', desligados é o quê?",
    "answer": "Predicativo do sujeito.",
    "depth": "Transitividade, predicativo e complementos."
  },
  "Sintaxe · Período composto: coordenação e subordinação": {
    "simple": "Um período composto tem mais de uma oração. Elas podem se coordenar ou uma depender sintaticamente de outra.",
    "association": "Duas ideias podem ficar lado a lado ou uma funcionar como parte da outra.",
    "steps": [
      "Localize verbos e orações.",
      "Identifique conectivos.",
      "Observe dependência sintática.",
      "Classifique a relação de sentido."
    ],
    "example": "Em 'estudou, mas não passou', qual relação coordenativa?",
    "solution": "Adversativa.",
    "trap": "A conjunção deve ser analisada no contexto; nem toda oração iniciada por que é igual.",
    "recall": "Em 'estudou porque queria passar', qual relação de sentido?",
    "answer": "Causa.",
    "depth": "Coordenação, subordinação e conectivos."
  }
}
