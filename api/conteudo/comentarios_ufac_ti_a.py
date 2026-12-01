"""Comentários didáticos sobre questões 31–40 da prova UFAC 2025, Tipo 1, ACCESS.
Revisados contra o texto do caderno oficial; comentários autorais, sem transcrição dos enunciados.
A questão 32 foi anulada: nenhum gabarito oficial lhe deve ser atribuído.
"""
EXPLANATIONS = {
  "31": {
    "topic": "GitLab CI/CD e pipelines declarativos",
    "lesson": "O enunciado exige identificar a ferramenta que reconhece especificamente o arquivo .gitlab-ci.yml. Esse arquivo é o padrão do GitLab CI/CD: nele se declaram stages, jobs, regras, variáveis e execução de pipelines. Outros serviços também fazem integração contínua, mas usam configurações e convenções diferentes.",
    "options": [
      "Jenkins pode definir pipelines declarativos, geralmente em Jenkinsfile, e dispõe de amplo ecossistema de plugins. Ele não usa o nome .gitlab-ci.yml como padrão próprio, por isso não atende ao identificador pedido.",
      "CircleCI utiliza configuração em YAML, tipicamente .circleci/config.yml; a descrição de que opera apenas com XML é incorreta e não identifica a ferramenta solicitada.",
      "Travis CI usa um arquivo .travis.yml, possui histórico de suporte a diversas linguagens e não se caracteriza pelo padrão de configuração do GitLab. A alegação de foco exclusivo em .NET é inadequada.",
      "GitHub Actions também usa YAML, com arquivos em .github/workflows/, ações e jobs. Não se limita a scripts Bash e não é o serviço definido pelo .gitlab-ci.yml.",
      "GitLab CI/CD define pipelines por .gitlab-ci.yml, com stages, jobs, condições e variáveis. É a correspondência exata entre ferramenta e arquivo solicitada pela banca."
    ],
    "notes": "",
    "editorial": "comentário didático autoral; conferir texto da alternativa no PDF oficial"
  },
  "32": {
    "topic": "Requisitos funcionais versus não funcionais",
    "lesson": "Um requisito funcional descreve o que o sistema faz; requisito não funcional impõe qualidades ou restrições como desempenho e segurança. No exemplo da banca, cadastro de veículos e envio de alertas são funções (I e IV); criptografia do armazenamento e resposta em até dois segundos são restrições de qualidade (II e III). A questão foi anulada: o gabarito oficial não escolhe alternativa válida.",
    "options": [
      "Esta alternativa classifica corretamente I e IV como funcionais, mas o uso de 'apenas' exige atenção: II e III de fato são não funcionais. Embora seja coerente com a classificação didática, a prova foi anulada e não recebe gabarito oficial válido.",
      "A classificação troca atributos essenciais: armazenar criptografado e responder em dois segundos não são funcionalidades como cadastrar veículos; alertas são comportamento do sistema.",
      "A alternativa classifica como funcionais exatamente os itens relativos a segurança e desempenho, invertendo as categorias adotadas em engenharia de requisitos.",
      "Cadastro e alerta descrevem comportamentos observáveis, não requisitos não funcionais. A alternativa os rotula de modo incompatível com a distinção usual.",
      "Criptografia e tempo de resposta são, pela definição usual, não funcionais. A banca anulou a questão; não se deve tratar esta opção como gabarito oficial, ainda que sua afirmação isolada pareça compatível."
    ],
    "notes": "ANULADA. Há mais de uma formulação defensável entre as alternativas e o exercício não deve atribuir uma letra como resposta oficial.",
    "editorial": "comentário didático autoral; conferir texto da alternativa no PDF oficial"
  },
  "33": {
    "topic": "UML: diagramas de casos de uso",
    "lesson": "Para mapear o que o sistema oferece a atores externos, o diagrama de casos de uso identifica atores, funcionalidades e associações. Não detalha ordenação interna de mensagens, transição de estados ou estrutura de pacotes. É especialmente apropriado ao levantamento de requisitos funcionais com analistas e operadores de um sistema público.",
    "options": [
      "Diagrama de estados descreve estados e transições de um elemento. Não é a representação principal das funcionalidades pedidas por atores externos.",
      "Diagrama de pacotes organiza dependências e agrupamentos de elementos do modelo. Não é a escolha indicada para mostrar casos de uso de analistas.",
      "Diagrama de sequência exibe trocas de mensagens entre participantes ao longo do tempo, mas não é o mapa de alto nível das funcionalidades solicitadas.",
      "Diagrama de atividades modela fluxo de ações, condições e paralelismo. Pode detalhar processos, mas não é o diagrama principal de atores versus funcionalidades.",
      "Diagrama de casos de uso apresenta atores e objetivos/funcionalidades oferecidos pelo sistema. Essa é a finalidade solicitada no enunciado."
    ],
    "notes": "",
    "editorial": "comentário didático autoral; conferir texto da alternativa no PDF oficial"
  },
  "34": {
    "topic": "GitFlow: branches feature, develop e main",
    "lesson": "No GitFlow clássico, main armazena versões estáveis; develop integra funcionalidades em desenvolvimento; cada nova funcionalidade nasce em uma branch feature, normalmente a partir de develop. Hotfix corrige urgências em produção, enquanto release prepara estabilização de uma versão.",
    "options": [
      "Desenvolver toda nova funcionalidade diretamente em main ignora a separação entre versão estável e trabalho em andamento prevista no GitFlow clássico.",
      "Branch release prepara uma versão para entrega e correções de estabilização; não é o local padrão para iniciar funcionalidades independentes.",
      "Hotfix é voltada a correções urgentes no código de produção. Usá-la para toda funcionalidade nova distorce o fluxo de trabalho proposto.",
      "Branches feature criadas a partir de develop isolam a implantação de funcionalidades e permitem a integração posterior, atendendo exatamente ao cenário.",
      "A branch support pode aparecer em variações operacionais, mas não substitui o padrão feature/develop para desenvolver novas funcionalidades."
    ],
    "notes": "",
    "editorial": "comentário didático autoral; conferir texto da alternativa no PDF oficial"
  },
  "35": {
    "topic": "Documentação de testes de software",
    "lesson": "Documentação de testes descreve casos e procedimentos, pré-condições, entradas, saídas esperadas, passos executados, evidências e resultados obtidos. Ela apoia rastreabilidade entre requisitos e defeitos e pode registrar inclusive testes que falharam, antes ou depois de releases.",
    "options": [
      "Listar correções após um commit de produção é um histórico de mudanças limitado; documentação de testes não se restringe a erros corrigidos depois do deploy.",
      "Formalizar casos, critérios de execução, dados de entrada e resultados esperados é a finalidade central da documentação de testes descrita no enunciado.",
      "Medir alto consumo de CPU é uma modalidade de teste de desempenho, não uma definição geral do que a documentação de todos os testes deve conter.",
      "Dependências e capacidade das instâncias são informações de arquitetura e desempenho, mas não substituem o registro dos testes executados e seus resultados.",
      "Planejamento de deploy e backlog podem relacionar-se à engenharia de software, porém não definem o objetivo principal de documentar testes."
    ],
    "notes": "",
    "editorial": "comentário didático autoral; conferir texto da alternativa no PDF oficial"
  },
  "36": {
    "topic": "Cascata, Kanban, Scrum e XP",
    "lesson": "A sequência verdadeira é V, F, V, V. No modelo cascata clássico as fases tendem a ser sequenciais; Kanban controla o fluxo e WIP sem impor papéis Scrum ou sprints fixas; Scrum usa iterações chamadas sprints e eventos de alinhamento; XP valoriza programação em par e TDD.",
    "options": [
      "Começa marcando cascata como falso e Kanban como verdadeiro; ambos os julgamentos contrariam as definições tradicionais dessas abordagens.",
      "Acerta cascata e a distinção Kanban/Scrum, mas trata XP como falso, apesar de práticas como programação em par e TDD serem características do XP.",
      "Considera Scrum falso; Scrum efetivamente organiza trabalho em sprints e promove entregas incrementais.",
      "Marca Kanban como verdadeiro e Scrum/XP como falsos, invertendo conceitos fundamentais do enunciado.",
      "V, F, V, V classifica corretamente os quatro itens: cascata sequencial, Kanban sem papéis fixos obrigatórios, Scrum iterativo e XP com práticas técnicas."
    ],
    "notes": "",
    "editorial": "comentário didático autoral; conferir texto da alternativa no PDF oficial"
  },
  "37": {
    "topic": "XML: XPath, XSLT, SOAP e JSONPath",
    "lesson": "XPath é uma linguagem de caminhos para localizar nós e extrair informação de documentos XML. XSLT transforma documentos XML e pode empregar XPath internamente. SOAP define estruturas de mensagens em XML; JSONPath consulta dados JSON. A pergunta exige consulta estruturada de elementos XML, não troca de formato.",
    "options": [
      "YAML é formato de serialização, não a ferramenta específica de navegação e consulta dos nós de um documento XML.",
      "XSLT não se limita a converter XML em HTML: pode transformar XML em outros formatos e usar XPath. Sua descrição é restritiva e não atende diretamente ao objetivo de consulta.",
      "SOAP é protocolo/estrutura de mensagens, não a linguagem usada para selecionar nós e valores dentro de XML.",
      "XPath seleciona nós, atributos e valores do XML por expressões de caminho. É a tecnologia diretamente adequada ao problema.",
      "JSONPath navega estruturas JSON; não é, por definição, o mecanismo de consulta de nós XML pedido."
    ],
    "notes": "",
    "editorial": "comentário didático autoral; conferir texto da alternativa no PDF oficial"
  },
  "38": {
    "topic": "Ordenação: Merge Sort e complexidade",
    "lesson": "Merge Sort divide a lista, ordena subconjuntos e intercala resultados em O(n log n), inclusive no pior caso, com estabilidade na implementação usual. Em listas grandes, isso oferece garantia de desempenho melhor que ordenações quadráticas clássicas. Counting Sort requer intervalo de chaves discreto e restrito.",
    "options": [
      "Merge Sort apresenta custo O(n log n) e pode manter estabilidade, sendo opção apropriada para listas grandes com prioridade e ordenação consistente.",
      "Counting Sort pode atingir custo linear em condições especiais de chaves inteiras delimitadas, mas não se aplica eficientemente a qualquer tipo de dado.",
      "Selection Sort compara repetidamente elementos e tem custo de tempo O(n²), mesmo fazendo poucas trocas. Não é a melhor opção geral para listas grandes.",
      "Insertion Sort é muito bom em listas pequenas ou quase ordenadas, mas tem pior caso O(n²), portanto não mantém bom desempenho em qualquer cenário.",
      "Bubble Sort tem complexidade quadrática típica e simplicidade não equivale a eficiência em grandes volumes."
    ],
    "notes": "",
    "editorial": "comentário didático autoral; conferir texto da alternativa no PDF oficial"
  },
  "39": {
    "topic": "Cache HTTP e Cache-Control",
    "lesson": "O cabeçalho HTTP Cache-Control define políticas de cache como max-age, no-store, private e public. Sua aplicação deve considerar sensibilidade da resposta e invalidação. CDN, navegador e proxies podem participar, e políticas adequadas variam por conteúdo público ou personalizado.",
    "options": [
      "É possível armazenar respostas públicas em cache quando apropriado; negar todo cache nessas rotas compromete desempenho sem ser regra geral de segurança.",
      "Cache não está restrito a CDN e existem controles granulares de expiração, revalidação, escopo e armazenamento em vários componentes.",
      "Cache-Control permite declarar como e por quanto tempo respostas HTTP podem ser reutilizadas. Essa é prática padronizada para política de expiração.",
      "Apagar cache do navegador em toda consulta anula parte dos benefícios de reutilização e não é uma política eficiente por definição.",
      "Cache pode atuar tanto no cliente quanto em camadas intermediárias e no servidor. Restringi-lo a uma única camada não é regra universal."
    ],
    "notes": "",
    "editorial": "comentário didático autoral; conferir texto da alternativa no PDF oficial"
  },
  "40": {
    "topic": "Sistemas operacionais de tempo real",
    "lesson": "Sistemas operacionais de tempo real priorizam previsibilidade temporal e atendimento de prazos. Em aplicações embarcadas de monitoramento e controle, importam latência, determinismo e comportamento sob carga, não apenas a presença de interface gráfica ou alto throughput. A palavra 'rápido' não significa exclusivamente maior frequência de CPU.",
    "options": [
      "Sistemas para mainframe atendem cargas de grande processamento, mas a questão destaca restrições e respostas temporais em dispositivo embarcado.",
      "Uma interface gráfica não estabelece previsibilidade de agendamento ou baixo consumo de recursos exigidos pelo cenário.",
      "Um sistema de tempo real é projetado para respostas dentro de requisitos temporais definidos, correspondendo à necessidade de previsibilidade.",
      "Sistema distribuído descreve coordenação entre computadores pela rede, não cumprimento automático de prazos de tempo real.",
      "Processamento batch organiza tarefas em lotes; não é a opção central para garantir reação previsível a eventos em tempo restrito."
    ],
    "notes": "",
    "editorial": "comentário didático autoral; conferir texto da alternativa no PDF oficial"
  }
}
