"""UFJ 2023, Sistemas: questões 31–55, caderno e gabarito definitivo."""
EXPLANATIONS = {
  "31": {
    "topic": "Discos rígidos: latência e transferência",
    "lesson": "Em discos magnéticos, seek é o deslocamento da cabeça até a trilha. Latência rotacional é a espera pelo setor correto; tempo de transferência depende da quantidade de dados e da taxa efetiva.",
    "options": [
      "Seek mede deslocamento da cabeça, não a espera pela rotação; latência não mede a transferência.",
      "Tempo de acesso abrange posicionamento e espera, enquanto latência não designa a transferência de dados.",
      "Latência é adequada para o primeiro parâmetro, mas acesso não é sinônimo de transferência dos bits.",
      "Transferência está correta, mas seek diz respeito à busca da trilha, não à rotação.",
      "Identifica corretamente a espera rotacional e o tempo de movimentação dos dados."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=8"
  },
  "32": {
    "topic": "Processamento online e em lotes",
    "lesson": "Processamento online trata transações conforme chegam; batch reúne tarefas para execução posterior. Offline significa ausência de conexão ou operação independente, não necessariamente processamento em lote.",
    "options": [
      "Pipeline divide operações em etapas; big data refere-se a conjuntos de dados e técnicas de processamento.",
      "Batch corresponde ao processamento posterior, não à primeira situação; pipeline não define processamento em lotes.",
      "Big data não implica processamento imediato, embora batch corresponda à segunda descrição.",
      "Online corresponde à primeira situação, mas offline não é sinônimo preciso de batch.",
      "Inverte a primeira situação e não identifica a segunda como processamento em lote."
    ],
    "notes": "Anulada no gabarito definitivo. A dupla online e batch não está entre as opções; não foi recuperada a justificativa oficial da anulação.",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=8"
  },
  "33": {
    "topic": "Conversão decimal, binária e hexadecimal",
    "lesson": "Decomponha 223 em 128 + 64 + 16 + 8 + 4 + 2 + 1. O resultado binário é 11011111; separando em grupos de quatro bits, 1101 e 1111 correspondem a D e F.",
    "options": [
      "O binário representa 223, mas BC hexadecimal representa 188 em decimal.",
      "Ambas as representações são equivalentes a 223: 11011111 e DF.",
      "11011011 representa 219, enquanto BF representa 191, não 223.",
      "DF representa 223, mas 10111101 representa 189 em decimal.",
      "10111101 representa 189 e BC representa 188; nenhuma representação equivale a 223."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=8"
  },
  "34": {
    "topic": "Dispositivos de entrada e saída",
    "lesson": "Teclados enviam dados ao computador, impressoras produzem saída e unidades flash permitem leitura e escrita. Classifique cada dispositivo pela direção de fluxo de informação, não apenas pelo tipo de conexão.",
    "options": [
      "Roteador e multifuncional podem receber e enviar dados; scanner é predominantemente entrada.",
      "Disco SATA opera em leitura e escrita, não exclusivamente na entrada; o monitor HDMI é dispositivo de saída.",
      "Bluetooth é tecnologia de comunicação e a webcam é predominantemente de entrada, não de entrada e saída.",
      "Teclado é entrada, impressora a laser é saída e pendrive permite leitura e gravação.",
      "Plotter é saída e mouse é entrada; a ordem inicial está invertida."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=8"
  },
  "35": {
    "topic": "Redes: half-duplex e full-duplex",
    "lesson": "Half-duplex permite comunicação nos dois sentidos, mas não simultaneamente. Full-duplex permite transmissão simultânea nas duas direções. Simplex admite fluxo em apenas um sentido.",
    "options": [
      "Identifica corretamente a comunicação alternada e a comunicação simultânea nos dois sentidos.",
      "Inverte as modalidades: full-duplex não exige alternância entre os interlocutores.",
      "Simplex não admite transmissão bidirecional e multiplexação não é sinônimo de full-duplex.",
      "Duplex isoladamente não distingue as duas modalidades e diplex não é a classificação solicitada.",
      "Diplex não caracteriza a comunicação bidirecional alternada; duplex sozinho é insuficiente."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=8"
  },
  "36": {
    "topic": "Arquitetura TCP/IP: IP e ARP",
    "lesson": "IP fornece endereçamento e encaminhamento de pacotes. ARP resolve endereços IPv4 em endereços de enlace no segmento local; sua posição varia conforme o modelo didático adotado.",
    "options": [
      "RARP atua na resolução de endereços, mas FTP é protocolo da camada de aplicação.",
      "TCP pertence ao transporte; SMTP pertence à aplicação e é usado para envio de mensagens.",
      "UDP pertence ao transporte, apesar de ICMP integrar a camada de internet.",
      "RIP é protocolo de roteamento; SNMP é protocolo de aplicação para gerenciamento.",
      "É a dupla esperada pela banca, que agrupa IP e ARP na camada de rede."
    ],
    "notes": "ARP opera na interface entre enlace e rede; alguns modelos classificam-no na camada de acesso à rede. A resposta oficial é E.",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=8"
  },
  "37": {
    "topic": "Endereçamento IPv4: classes históricas",
    "lesson": "Na classificação histórica, classe A usa primeiro octeto de 1 a 126 para redes usuais; classe B usa 128 a 191; classe C, 192 a 223. Cada octeto deve estar entre 0 e 255.",
    "options": [
      "O primeiro endereço contém 257, inválido; o segundo inicia na faixa multicast.",
      "255 não é classe A utilizável e 127 pertence ao bloco reservado para loopback.",
      "126 pertence à classe A e 190 à classe B; todos os octetos são válidos.",
      "191 pertence à classe B, não A, e 256 torna o segundo endereço inválido.",
      "192 é classe C; 224 pertence à faixa multicast, não à classe B."
    ],
    "notes": "A internet moderna utiliza CIDR, que não depende das classes A, B e C para definir prefixos.",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=9"
  },
  "38": {
    "topic": "Sub-redes IPv4: CIDR /27",
    "lesson": "IPv4 tem 32 bits. Para obter 32 endereços, reserve cinco bits para hosts, pois 2 elevado a 5 é 32. O prefixo é /27; o bloco vai de .192 a .223.",
    "options": [
      "O prefixo /27 deixa cinco bits disponíveis e o endereço .192 está alinhado ao bloco.",
      "O prefixo /25 oferece 128 endereços totais, em vez dos 32 solicitados.",
      "O prefixo /24 oferece 256 endereços e não representa o tamanho informado.",
      "O prefixo /16 disponibiliza 65536 endereços, muito acima da quantidade exigida.",
      "O prefixo /19 disponibiliza 8192 endereços, incompatíveis com a sub-rede."
    ],
    "notes": "Em uma sub-rede /27 convencional, 30 endereços podem ser atribuídos a hosts, descontando rede e broadcast.",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=9"
  },
  "39": {
    "topic": "Windows: Wi-Fi, Fast e Gigabit Ethernet",
    "lesson": "O ícone de Wi-Fi representa conectividade sem fio, diferentemente de Bluetooth e volume. Fast Ethernet tem taxa nominal de 100 Mb/s e Gigabit Ethernet de 1 Gb/s.",
    "options": [
      "As taxas estão corretas, mas o ícone representa Bluetooth e não a rede Wi-Fi.",
      "Combina o símbolo de Wi-Fi com as taxas nominais corretas dos dois padrões Ethernet.",
      "As taxas estão corretas, porém o símbolo representa configuração de áudio.",
      "O ícone é adequado, mas 512 Mb/s e 10 Gb/s não são as taxas dos padrões solicitados.",
      "O símbolo representa Bluetooth e ambas as taxas estão incorretas para os padrões citados."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=9"
  },
  "40": {
    "topic": "Linux: shebang e Bash",
    "lesson": "A primeira linha de um script executável pode indicar o interpretador usando a sequência cerquilha e exclamação, seguida do caminho absoluto. Para Bash no caminho informado, usa-se #!/bin/bash.",
    "options": [
      "O ponto de interrogação não inicia a diretiva de seleção de interpretador.",
      "O sinal de porcentagem não corresponde ao marcador reconhecido pelo sistema.",
      "O caractere comercial não substitui a cerquilha na identificação do interpretador.",
      "O arroba não é o primeiro caractere válido da diretiva shebang.",
      "A sequência #! seguida de /bin/bash identifica o interpretador solicitado."
    ],
    "notes": "O gabarito definitivo alterou a resposta para E. A execução direta também exige permissão de execução.",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=9"
  },
  "41": {
    "topic": "PHP e MySQL: conexão legada",
    "lesson": "A API antiga do PHP usava mysql_connect para conectar e mysql_select_db para selecionar o banco. Essa extensão foi removida no PHP 7; aplicações atuais devem usar mysqli ou PDO.",
    "options": [
      "Usa mysql.connection e bd_select_db, que não são os nomes das funções da extensão legada.",
      "A seleção mysql_select_db tem o nome correto, mas bd_connection não é função padrão.",
      "php.connection não é a função de conexão MySQL; a seleção isolada não resolve o problema.",
      "É a opção oficial; a seleção está correta, porém mysql.connection não é sintaxe válida da API.",
      "As duas funções apresentadas com prefixo bd não pertencem à extensão padrão mysql."
    ],
    "notes": "Erro técnico: nenhuma alternativa contém mysql_connect. O gabarito definitivo marca D; não copie esse código. Prefira PDO ou mysqli com consultas parametrizadas.",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=9"
  },
  "42": {
    "topic": "PHP: estrutura condicional if",
    "lesson": "Em PHP, uma estrutura condicional pode usar if seguido de condição entre parênteses e bloco entre chaves. O delimitador de abertura usual é <?php; a sintaxe alternativa usa dois-pontos e endif.",
    "options": [
      "Mistura a palavra then com endif; PHP não usa then nessa estrutura.",
      "Apresenta abertura PHP e estrutura condicional com parênteses e chaves válidos.",
      "O bloco condicional está estruturado, mas os delimitadores # não abrem e fecham PHP.",
      "A estrutura interna é plausível, porém o delimitador <%php não é a abertura padrão válida.",
      "Combina delimitadores inválidos e a palavra then, que não pertence à sintaxe do if em PHP."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=10"
  },
  "43": {
    "topic": "HTML e cores RGB hexadecimais",
    "lesson": "No formato RGB de seis dígitos, os pares representam vermelho, verde e azul. Amarelo combina vermelho e verde máximos (#FFFF00); verde intenso utiliza apenas o canal verde (#00FF00).",
    "options": [
      "FF00FF produz magenta; 0000FF produz azul, não as cores solicitadas.",
      "FF00FF é magenta, ainda que 00FF00 represente o verde intenso.",
      "FFFF00 é amarelo, mas 0000FF representa azul, não verde.",
      "FFFF00 e 00FF00 representam respectivamente amarelo e verde intenso.",
      "FFFF00 é amarelo, porém FF0000 corresponde ao vermelho puro."
    ],
    "notes": "Gabarito definitivo alterado para D. A opção usa uma representação legada de bgcolor; prefira CSS background-color. O nome CSS green corresponde a #008000; #00FF00 é lime.",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=10"
  },
  "44": {
    "topic": "JavaScript: operadores lógicos",
    "lesson": "Para x = 17 e y = 10, x == 10 é falso e y < 10 também. A conjunção é falsa, a disjunção com y == 10 é verdadeira e a negação de x == y é verdadeira.",
    "options": [
      "A primeira e terceira avaliações estão corretas, mas a disjunção é verdadeira.",
      "A conjunção e disjunção estão corretas; a negação é verdadeira, não falsa.",
      "Reproduz os três resultados na ordem: falso, verdadeiro e verdadeiro.",
      "A conjunção não pode ser verdadeira porque ambas as comparações são falsas.",
      "A conjunção é falsa e a negação é verdadeira, ao contrário da sequência apresentada."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=10"
  },
  "45": {
    "topic": "HTML: hiperlinks e abertura em nova aba",
    "lesson": "O elemento a usa href para definir o endereço e conteúdo entre as tags para formar o texto clicável. Para solicitar outro contexto de navegação, usa-se target com valor _blank.",
    "options": [
      "Identifica corretamente o atributo href e o texto clicável, mas falta target para abrir em novo contexto.",
      "O atributo www não define o destino de navegação de uma âncora HTML.",
      "O atributo link não substitui href para indicar o endereço de um hiperlink.",
      "O atributo www é inadequado e o texto fica fora da âncora, sem área clicável correspondente.",
      "O atributo href é adequado, mas o texto está fora da âncora vazia e não será o link."
    ],
    "notes": "A banca marcou A. Nenhuma opção inclui target=\"_blank\"; portanto A não garante a abertura em nova janela ou aba.",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=10"
  },
  "46": {
    "topic": "Engenharia de software: modelagem e construção",
    "lesson": "Modelagem representa requisitos e soluções antes da implementação, por exemplo com diagramas. Construção reúne a programação e testes destinados a detectar defeitos no código produzido.",
    "options": [
      "Planejamento organiza trabalho e implantação disponibiliza o produto, não descrevem as atividades solicitadas.",
      "Construção corresponde à segunda atividade; planejamento não é a criação dos modelos descritos.",
      "Relaciona corretamente representação dos requisitos e projeto com implementação e testes.",
      "Comunicação apoia levantamento de requisitos e modelagem não é geração de código e testes.",
      "Comunicação e planejamento não correspondem à atividade de implementação e testes."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=10"
  },
  "47": {
    "topic": "Análise estruturada: diagrama de fluxo de dados",
    "lesson": "Um DFD representa processos que transformam informações, entidades externas, depósitos de dados e fluxos entre esses elementos. A figura apresenta precisamente esses tipos de componentes.",
    "options": [
      "Identifica o diagrama pelos processos, depósitos e setas que representam fluxos informacionais.",
      "Modelos de negócios podem representar atividades, mas o símbolo de depósito de dados é típico do DFD.",
      "Fluxos de transações podem descrever eventos, mas a notação apresentada enfatiza dados e processos.",
      "Requisitos funcionais descrevem serviços esperados, não designam essa notação gráfica específica.",
      "Requisitos comportamentais tratam de reações e estados, mas não são o nome do diagrama apresentado."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=10"
  },
  "48": {
    "topic": "UML: diagrama de atividades",
    "lesson": "Diagramas de atividades descrevem fluxos de trabalho, incluindo ações, decisões, estados inicial e final. O desenho da questão mostra um processo de cadastro com desvio condicional.",
    "options": [
      "Pacotes agrupam elementos do modelo; não representam principalmente decisões de um processo.",
      "Ações, nó inicial, decisão e nós finais são elementos característicos do diagrama de atividades.",
      "Sequência enfatiza mensagens temporais entre participantes, normalmente representados por linhas de vida.",
      "Comunicação ou colaboração enfatiza relações e mensagens entre objetos, não esse fluxo de ações.",
      "Componentes representam módulos e interfaces de software, não as etapas operacionais desenhadas."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=11"
  },
  "49": {
    "topic": "UML: modelo de visões 4+1",
    "lesson": "A visão de processos aborda concorrência, sincronização, paralelismo e desempenho em execução. Outras perspectivas descrevem estrutura lógica, organização do código, distribuição física e cenários.",
    "options": [
      "Implantação trata da distribuição de componentes e artefatos pelos nós físicos de execução.",
      "Implementação enfatiza organização de módulos e componentes no ambiente de desenvolvimento.",
      "Casos de uso representam objetivos dos atores e cenários que articulam as outras visões.",
      "Processo é a visão que trata explicitamente de concorrência, sincronização e desempenho.",
      "Projeto descreve estruturas e responsabilidades lógicas; não é a perspectiva concorrente solicitada."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=11"
  },
  "50": {
    "topic": "Qualidade de software: usabilidade",
    "lesson": "Usabilidade diz respeito ao esforço e à experiência de utilização por usuários em determinado contexto. Na classificação histórica de qualidade, distingue-se de funcionalidade, portabilidade e confiabilidade.",
    "options": [
      "Funcionalidade diz respeito às capacidades fornecidas e à adequação das funções às necessidades.",
      "Corresponde à facilidade de uso, ao esforço de utilização e à avaliação pelos usuários.",
      "Portabilidade aborda a transferência do produto entre ambientes, não o esforço de uso.",
      "Acessibilidade trata do uso por pessoas com diferentes capacidades, aspecto relacionado mas mais específico.",
      "Confiabilidade diz respeito ao funcionamento consistente e tolerância a falhas, não à facilidade de uso."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=11"
  },
  "51": {
    "topic": "Estruturas de dados: pilha e fila",
    "lesson": "Pilha segue LIFO: o último elemento inserido sai primeiro, como uma pilha de pratos. Fila segue FIFO: o primeiro inserido sai primeiro, como pessoas aguardando atendimento.",
    "options": [
      "Árvore é estrutura hierárquica; lista não implica necessariamente uma ordem FIFO de remoção.",
      "Lista é genérica e pilha segue LIFO, não FIFO na segunda posição.",
      "Identifica respectivamente a pilha LIFO e a fila FIFO, conforme as duas definições.",
      "Fila segue FIFO, não LIFO; matriz é coleção indexada e não define a política de saída.",
      "Matriz e árvore não designam especificamente as disciplinas de remoção LIFO e FIFO."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=11"
  },
  "52": {
    "topic": "Algoritmos: repita, para e enquanto",
    "lesson": "Com N inicial igual a 2, o corpo incrementa antes de imprimir. O resultado é 3, 4, 5, 6 e 7. O para começa em 3 e o enquanto testa N menor que 7 antes do incremento.",
    "options": [
      "O enquanto funciona, mas o para começa em 2 e imprime um valor adicional.",
      "O para funciona, mas a condição N maior que 7 é falsa desde o início.",
      "O para imprime 2 indevidamente e o enquanto não executa com N inicial igual a 2.",
      "O para está correto, mas a condição de igualdade com 7 impede a primeira execução do enquanto.",
      "Ambas as estruturas produzem exatamente os valores de 3 a 7, na mesma ordem."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=11"
  },
  "53": {
    "topic": "Banco de dados: arquitetura ANSI/SPARC",
    "lesson": "A arquitetura de três esquemas separa o nível interno, que descreve armazenamento físico; o conceitual, que descreve o modelo global; e o externo, que oferece visões específicas a usuários.",
    "options": [
      "Associa corretamente armazenamento físico, esquema lógico global e visões dos usuários.",
      "Troca o nível conceitual pelo externo e o externo pelo conceitual.",
      "Troca interno e conceitual, apesar de identificar corretamente as visões externas.",
      "Classifica armazenamento físico como externo e visões de usuários como internas, invertendo os extremos.",
      "Atribui visões externas ao armazenamento e troca os outros níveis da arquitetura."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=12"
  },
  "54": {
    "topic": "SQL: DDL, DML e DCL",
    "lesson": "DCL controla privilégios de acesso: GRANT concede e REVOKE revoga. DDL define estruturas com comandos como DROP; DML manipula registros com DELETE, e SELECT realiza consultas.",
    "options": [
      "DROP é DDL e DELETE é DML; nenhum dos dois controla privilégios.",
      "REVOKE é DCL, mas DELETE remove registros e pertence à manipulação de dados.",
      "Ambos são comandos de controle de acesso: REVOKE revoga e GRANT concede permissões.",
      "GRANT é DCL, porém SELECT consulta dados e não altera privilégios.",
      "SELECT consulta dados e DROP exclui objetos; não correspondem ao controle de acesso."
    ],
    "notes": "SELECT é classificado como DQL em algumas referências e como DML em outras.",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=12"
  },
  "55": {
    "topic": "Business intelligence: Data Mart e Data Warehouse",
    "lesson": "Data Warehouse integra dados para análise organizacional ampla. Data Mart concentra-se em uma área ou assunto, como vendas ou finanças, podendo derivar do warehouse ou de fontes independentes.",
    "options": [
      "Ter mais fontes não é característica definidora do Data Mart de escopo departamental.",
      "Data Marts tendem a ter escopo menor; não são necessariamente maiores que o warehouse.",
      "A granularidade depende do projeto, portanto maior detalhamento não é característica geral.",
      "Dados de várias unidades de negócios caracterizam o escopo integrado de um Data Warehouse.",
      "O foco em uma unidade ou domínio de negócio diferencia o Data Mart do repositório global."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral, conferido no caderno e gabarito definitivo.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100648/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-sistemas-prova.pdf#page=12"
  }
}
