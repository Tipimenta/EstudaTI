"""Comentários didáticos completos A–E das questões 41–50 UFAC 2025, Tipo 1.
Questão 45 oficialmente anulada: sem opção correta atribuída.
"""
EXPLANATIONS = {
  "41": {
    "topic": "Fila de prioridade e estruturas de dados",
    "lesson": "A estrutura do problema deve inserir documentos em qualquer momento e sempre remover primeiro o item de maior prioridade. A fila de prioridade implementa essa regra, frequentemente usando heap, com inserção/remoção em O(log n). Uma fila FIFO e uma pilha LIFO não atendem a essa política por si mesmas.",
    "options": [
      "Pilha opera LIFO: o último a entrar é o primeiro a sair. Não prioriza automaticamente o documento mais importante.",
      "Lista duplamente encadeada facilita percorrer nós em dois sentidos, mas não ordena por prioridade sem algoritmo adicional.",
      "Fila circular organiza reutilização de espaço e políticas de fila, porém não implementa sozinha processamento por grau de prioridade.",
      "Tabela hash favorece consulta por chave, não seleção eficiente do elemento de maior prioridade para processar primeiro.",
      "Fila de prioridade ordena ou seleciona itens segundo prioridade, exatamente o requisito do sistema de tramitação."
    ],
    "notes": "",
    "editorial": "Análise didática autoral. Leia a alternativa correspondente no PDF oficial."
  },
  "42": {
    "topic": "Tratamento de exceções Python e JavaScript",
    "lesson": "A sequência é V, V, F, V. Python usa try/except para capturar erros e raise para lançar ou relançar exceção. JavaScript usa try/catch/finally inclusive em funções async com await; tratamentos excessivamente genéricos podem mascarar falhas de produção e comprometer investigação.",
    "options": [
      "Classifica incorretamente como falso o uso de try/catch/finally em código assíncrono moderno, que é suportado.",
      "Considera verdadeiro que raise ignora exceções; na verdade raise lança ou relança a exceção, não a suprime.",
      "Classifica raise como correto e afirma falso o risco de ocultar erros; ambos contrariariam boas práticas e semântica da linguagem.",
      "A sequência V, V, F, V identifica corretamente captura, tratamento async, efeito de raise e perigo de mascaramento de falhas.",
      "Marca como falsa a possibilidade de try/except em Python e como verdadeira a alegação sobre raise, contrariando as regras das linguagens."
    ],
    "notes": "",
    "editorial": "Análise didática autoral. Leia a alternativa correspondente no PDF oficial."
  },
  "43": {
    "topic": "Integração JSON e YAML via API",
    "lesson": "JSON e YAML são formatos distintos de serialização. Um componente intermediário pode interpretar a estrutura JSON e serializar os mesmos dados em YAML, com validação de esquema e tipos, para satisfazer o contrato do serviço receptor. Deve-se preservar tipos, evitar entradas YAML perigosas e respeitar Content-Type.",
    "options": [
      "Um parser/conversor intermediário na API gateway pode converter representação JSON em YAML, mantendo o contrato de cada sistema.",
      "Alterar o cliente original pode nem ser viável em sistemas de outros órgãos; a solução pedida é intermediar formatos sem exigir mudança externa.",
      "Desabilitar Content-Type enfraquece o contrato HTTP e deixar a conversão exclusivamente no frontend não atende integração servidor-servidor.",
      "Trocar o contrato para texto plano com delimitadores cria outro formato, sem resolver de modo adequado os requisitos de interoperabilidade.",
      "Usar XML como etapa intermediária acrescenta transformação desnecessária e não é requisito para converter JSON diretamente para YAML."
    ],
    "notes": "",
    "editorial": "Análise didática autoral. Leia a alternativa correspondente no PDF oficial."
  },
  "44": {
    "topic": "UML: relacionamento include e extend",
    "lesson": "No diagrama de casos de uso, «include» modela inclusão obrigatória e reutilizável de comportamento de outro caso de uso; «extend» modela extensão condicional/opcional sob condições definidas. Ator pode representar pessoa ou sistema externo. Casos de uso representam objetivos observáveis, não métodos privados.",
    "options": [
      "Casos de uso estão ligados aos requisitos funcionais e objetivos dos atores; não se restringem a fluxos de dados.",
      "«include» incorpora obrigatoriamente o comportamento do caso incluído dentro do caso base, geralmente reutilizando uma etapa comum.",
      "Detalhamento de métodos internos pertence mais a projeto de classes e implementação, não ao objetivo principal de um caso de uso.",
      "Atores podem ser humanos, sistemas externos ou outros papéis que interagem com o sistema; não são exclusivamente pessoas físicas.",
      "«extend» adiciona comportamento em pontos de extensão mediante condições, não descreve herança entre atores."
    ],
    "notes": "",
    "editorial": "Análise didática autoral. Leia a alternativa correspondente no PDF oficial."
  },
  "45": {
    "topic": "UML: associação, generalização e composição",
    "lesson": "A banca anulou esta questão. Como estudo, uma associação em UML pode expressar navegação em uma ou duas direções conforme o modelo. Generalização usa linha contínua com triângulo oco apontando para a superclasse; classes abstratas podem conter métodos implementados; composição indica relação todo-parte forte e vínculo de ciclo de vida segundo a semântica modelada.",
    "options": [
      "A sequência apresentada considera falsa a afirmação IV, embora composição geralmente expresse uma forte relação de parte e todo. Como a questão foi anulada, não se deve atribuir esta letra como gabarito.",
      "A alternativa trata como verdadeira a representação de generalização de ponta aberta e direção inadequada; herança UML utiliza triângulo oco voltado à superclasse.",
      "A sequência considera verdadeira a restrição de que classes abstratas não podem implementar métodos; isso está tecnicamente incorreto.",
      "Na leitura usual dos quatro itens, V, F, F, V é uma sequência plausível, mas a questão foi anulada. A plataforma não deve apresentá-la como gabarito oficial.",
      "A alternativa afirma como verdadeira a representação incorreta de herança; a linha com triângulo oco apontando à superclasse é a notação UML usual."
    ],
    "notes": "ANULADA PELA BANCA — comentário conceitual, sem atribuir opção correta oficial.",
    "editorial": "Análise didática autoral. Leia a alternativa correspondente no PDF oficial."
  },
  "46": {
    "topic": "Python: metaclasses e __new__",
    "lesson": "Metaclasse é uma classe cuja instância é outra classe. A metaclasse pode interferir na criação de classes por métodos como __new__, recebendo nome, bases e namespace. Decoradores de instância e sobrescrita de __init__ agem em momentos diferentes do ciclo de criação do tipo.",
    "options": [
      "Decorador de função ou classe pode alterar comportamento, mas modificar atributos de instância não é a abordagem de metaclasse que controla criação de classes solicitada.",
      "Definir uma metaclasse derivada de type e personalizar __new__ permite intervir na construção dinâmica da própria classe.",
      "Sobrescrever __init__ em instâncias inicializa objetos, mas não é a intervenção central na construção do objeto-classe por metaprogramação.",
      "Duck typing permite polimorfismo por comportamento compatível; não modifica a fábrica que cria classes em Python.",
      "Definir __call__ pode modificar chamadas de objetos e metaclasses em outros cenários, mas a combinação com múltipla herança não é a solução específica pedida."
    ],
    "notes": "",
    "editorial": "Análise didática autoral. Leia a alternativa correspondente no PDF oficial."
  },
  "47": {
    "topic": "Scrum: sprints, backlog e Daily Scrum",
    "lesson": "O cenário descreve desenvolvimento iterativo com backlog ordenado, entregas incrementais e encontros diários de alinhamento. Esses elementos são associados a Scrum, que possui papéis/responsabilidades e eventos com finalidades definidas. Um projeto pode usar aspectos de agilidade sem seguir Scrum integralmente, mas a opção correspondente é inequívoca entre as disponíveis.",
    "options": [
      "Cascata tende a organizar fases sequenciais e não caracteriza esse conjunto de sprints com backlog e entregas frequentes.",
      "Governança e marcos contratuais podem existir, mas não definem a estrutura ágil com iterações e Daily Scrum do enunciado.",
      "PMBOK oferece referenciais de gerenciamento, não descreve por si o framework ágil com sprints e eventos mencionados.",
      "Scrum corresponde a sprints, backlog priorizado, entregas incrementais e reuniões diárias de alinhamento.",
      "Modelo V enfatiza relação entre fases de desenvolvimento e testes de verificação/validação, não a estrutura descrita."
    ],
    "notes": "",
    "editorial": "Análise didática autoral. Leia a alternativa correspondente no PDF oficial."
  },
  "48": {
    "topic": "Diagrama de atividades UML: decisão, fork e concorrência",
    "lesson": "As proposições I, II e III são verdadeiras: diagramas de atividades modelam fluxos de trabalho, nós de decisão criam ramificações condicionais e fork permite atividades concorrentes. A proposição IV é falsa: a notação permite representar paralelismo e certas formas de comportamento assíncrono.",
    "options": [
      "Omitiu a afirmação II, que é verdadeira porque nós de decisão representam caminhos condicionais.",
      "Inclui a afirmação IV, falsa, pois diagramas de atividades podem representar paralelismo e concorrência.",
      "Contém IV e omite I/III; não corresponde à capacidade de modelar processos e fluxos concorrentes.",
      "Inclui IV, falsa, apesar de contemplar parcialmente a modelagem de decisões e processos.",
      "I, II e III são verdadeiras e IV é falsa; a combinação reconhece nós de decisão e fork no fluxo de atividades."
    ],
    "notes": "",
    "editorial": "Análise didática autoral. Leia a alternativa correspondente no PDF oficial."
  },
  "49": {
    "topic": "SOLID: Single Responsibility Principle",
    "lesson": "O Single Responsibility Principle (SRP) propõe que uma unidade tenha responsabilidade coesa, classicamente descrita como um único motivo relevante para mudar. Uma classe que valida cadastro, gera PDF, envia e-mail e grava auditoria pode estar acumulando responsabilidades distintas. Outros princípios SOLID tratam dependência, segregação, substituição e extensão.",
    "options": [
      "SRP favorece responsabilidades coesas e separação de motivos de mudança, correspondendo ao objetivo expresso no enunciado.",
      "Dependency Inversion relaciona dependências e abstrações; não se resume a reduzir construtores complexos ou dividir responsabilidades.",
      "Interface Segregation evita forçar clientes a depender de interfaces que não utilizam, não exige herança múltipla por contrato.",
      "Liskov Substitution trata da substituição comportamental entre tipos derivados e tipos base, não é o princípio específico que divide responsabilidades.",
      "Open/Closed visa extensão sem modificar código existente desnecessariamente; não garante herança dinâmica de métodos."
    ],
    "notes": "",
    "editorial": "Análise didática autoral. Leia a alternativa correspondente no PDF oficial."
  },
  "50": {
    "topic": "Docker Compose e orquestração local",
    "lesson": "Docker Compose descreve aplicações de múltiplos serviços em arquivo YAML, com redes, volumes, variáveis, dependências e comandos. É recurso conveniente para replicar ambientes de desenvolvimento ou operação em host, mas não substitui automaticamente plataformas de orquestração distribuída com escalonamento avançado.",
    "options": [
      "Dockerfile define como construir imagem de um serviço, não descreve por si todas as relações de execução, redes e volumes de vários contêineres.",
      "Docker Compose permite declarar serviços múltiplos, dependências, volumes e redes num arquivo YAML, atendendo ao cenário.",
      "docker export e snapshots não registram convenientemente a topologia completa com redes e dependências para replicar o ambiente.",
      "Scripts Bash podem iniciar contêineres mas exigem codificação manual de dependências; não são a configuração declarativa indicada como melhor solução.",
      "Concentrar todos os volumes e serviços em um único contêiner elimina isolamento e não corresponde ao cenário de vários contêineres."
    ],
    "notes": "",
    "editorial": "Análise didática autoral. Leia a alternativa correspondente no PDF oficial."
  }
}
