"""Comentários autorais de Apiaí; fontes: caderno e gabarito definitivo da Câmara.
https://www.apiai.sp.leg.br/processo-seletivo/1
Não transcreve enunciados. Mantém o gabarito da banca mesmo com ressalvas.
"""
ROWS = [
  [
    21,
    "Dedução com restrições",
    "A quantidade total de cada cor permite deduzir a cor de quem observa os outros. Ana e Carlos veem dois vermelhos, logo são azuis. Bruno vê dois azuis, logo é vermelho. A outra pessoa necessariamente é vermelha.",
    [
      "É a única cor disponível depois de identificar os dois azuis e o primeiro vermelho.",
      "As duas posições azuis já foram identificadas pelas observações de Ana e Carlos.",
      "A informação sobre o total de chapéus torna possível uma dedução determinada.",
      "Não há contradição nas observações nem necessidade de supor uma mentira."
    ]
  ],
  [
    22,
    "Sequência de números primos",
    "Converta as letras nas posições do alfabeto de 26 letras. As posições observadas são 2, 3, 5, 7 e 11. São os primeiros primos; o próximo é 13, que corresponde a M.",
    [
      "A posição 12 é composta e não continua a sequência de números primos.",
      "A posição 13 é o próximo primo depois de 11 e corresponde à letra M.",
      "A posição 15 tem divisores 3 e 5, portanto não é número primo.",
      "A posição 18 é divisível por 2 e 3 e não satisfaz o padrão."
    ]
  ],
  [
    23,
    "Relações familiares e hipóteses implícitas",
    "A banca adotou a interpretação de que os três pertencem ao mesmo grupo de irmãos. Em lógica formal, uma relação de irmandade não é necessariamente transitiva: irmãos por parte de pais diferentes são um contraexemplo. Preserve a resposta oficial e reconheça a hipótese implícita.",
    [
      "É a conclusão esperada pela banca sob a hipótese de um mesmo grupo familiar.",
      "A negação não decorre necessariamente das duas premissas fornecidas.",
      "A relação de parentesco entre primos não foi estabelecida nas premissas.",
      "Não há informação suficiente para afirmar essa negação de parentesco."
    ],
    "A resposta oficial A pressupõe uma relação de irmandade transitiva no contexto; não generalize isso como teorema lógico."
  ],
  [
    24,
    "Alocação por capacidade",
    "Quando os tamanhos das equipes coincidem com as capacidades das salas, é possível obter ocupação integral sem exceder nenhum limite. Atribua primeiro a equipe de maior tamanho à única sala capaz de recebê-la e repita o raciocínio em ordem decrescente.",
    [
      "A sala menor receberia uma equipe de vinte pessoas e excederia sua capacidade.",
      "A equipe de quinze pessoas não cabe na primeira sala de dez lugares.",
      "Uma equipe de vinte e cinco excederia a capacidade da sala de quinze.",
      "Todos os tamanhos coincidem com as capacidades correspondentes, sem sobras."
    ]
  ],
  [
    25,
    "Ordenação de posições",
    "Fixe as posições determinadas diretamente pelas pistas. Milena é a última e Júnior está imediatamente antes dela; logo ocupam quarta e terceira posições. Amanda ocupa a primeira. A única posição livre para Paulo é a segunda.",
    [
      "A primeira posição já foi atribuída explicitamente a Amanda.",
      "É a única posição restante após aplicar todas as restrições da fila.",
      "A terceira posição é de Júnior, imediatamente antes de Milena.",
      "A quarta posição é ocupada por Milena segundo a segunda pista."
    ]
  ],
  [
    31,
    "NoSQL e distribuição",
    "Bancos NoSQL abrangem modelos de documentos, chave-valor, grafos e famílias de colunas. Muitos foram projetados para particionamento horizontal e replicação. Isso não significa que todo produto NoSQL ofereça alta disponibilidade automaticamente ou que bancos relacionais não possam distribuir dados.",
    [
      "Modelos NoSQL frequentemente permitem esquemas flexíveis, embora alguns imponham validação.",
      "SQL padronizado não é característica definidora de todos os produtos não relacionais.",
      "Distribuição de dados e replicação são características comuns de muitos sistemas NoSQL.",
      "Restrições referenciais nativas são típicas do modelo relacional, não regra universal NoSQL."
    ]
  ],
  [
    32,
    "Backup incremental",
    "Uma estratégia incremental armazena as mudanças desde a última cópia pertinente, reduzindo tempo e espaço em comparação com cópias integrais repetidas. A restauração tradicional usa a cópia completa e os incrementos necessários; teste a cadeia e sua integridade.",
    [
      "Copiar integralmente todos os dados caracteriza um backup completo.",
      "A cópia incremental registra alterações desde o último backup aplicável.",
      "O armazenamento fora do local é uma estratégia de proteção independente do tipo de cópia.",
      "A criptografia protege confidencialidade, mas não define o que será copiado."
    ]
  ],
  [
    33,
    "Análise orientada a objetos",
    "A orientação a objetos organiza o domínio em elementos que possuem estado, comportamento e relações. Encapsulamento, composição e interfaces permitem reaproveitar componentes e abstrações. A análise estruturada enfatiza processos e fluxos de dados.",
    [
      "A modelagem explícita de fluxos de dados é uma ênfase tradicional da análise estruturada.",
      "Abstrações de objetos e componentes favorecem reutilização quando bem projetadas.",
      "A simplicidade de processos depende do problema e não é vantagem exclusiva da orientação a objetos.",
      "Diagramas de fluxo de dados pertencem tradicionalmente à abordagem estruturada."
    ]
  ],
  [
    34,
    "SLA, SLO e SLI",
    "Um SLA estabelece compromissos de serviço entre provedor e cliente. Metas de disponibilidade, resposta e recuperação podem ser expressas como SLOs, acompanhadas por indicadores SLI. Um SLA não precisa necessariamente ser um contrato entre empresas distintas; pode integrar relações internas.",
    [
      "A descrição é genérica e não identifica o compromisso de nível de serviço.",
      "Uma especificação técnica descreve requisitos, não necessariamente metas acordadas de serviço.",
      "O acordo estabelece níveis esperados entre fornecedor e consumidor do serviço.",
      "Procedimentos operacionais explicam execução de tarefas, não definem por si só os níveis acordados."
    ]
  ],
  [
    35,
    "Python e corrotinas",
    "A sintaxe moderna de Python define corrotinas com async antes de def; dentro de uma corrotina, await pode suspender a execução enquanto uma operação aguardável prossegue. Essa sintaxe foi introduzida no Python 3.5, portanto não está presente em toda versão a partir de 3.0.",
    [
      "Colocar async depois de def não corresponde à gramática de definição de corrotinas.",
      "O modificador async antecede def na sintaxe introduzida em Python 3.5.",
      "O modificador não é colocado depois da lista de parâmetros da função.",
      "A ordem das palavras-chave apresentada não forma uma definição válida."
    ],
    "A banca usa uma referência de versão ampla demais: async def foi introduzido no Python 3.5."
  ],
  [
    36,
    "Tratamento de riscos",
    "Mitigar significa reduzir a chance de ocorrência ou a gravidade das consequências de um risco, por exemplo com redundância ou controles preventivos. Outras respostas incluem aceitar, evitar e compartilhar o risco. Mitigação não promete eliminar todo risco residual.",
    [
      "A aceitação mantém o risco dentro dos critérios definidos, sem caracterizar mitigação ativa.",
      "Facilidade de decisão não demonstra redução de probabilidade ou de impacto.",
      "Ações que reduzem chance ou consequência representam o tratamento por mitigação.",
      "A ordem de início de uma atividade não define uma estratégia de redução de risco."
    ]
  ],
  [
    37,
    "Bloqueios compartilhados e exclusivos",
    "Em um modelo tradicional de locks, leituras podem adquirir bloqueios compartilhados compatíveis entre si. Uma escrita requer bloqueio exclusivo incompatível com esses bloqueios enquanto estiverem mantidos. MVCC, por outro lado, permite que leitores consultem versões consistentes sem necessariamente bloquear escritores.",
    [
      "Bloqueios compartilhados são compatíveis com outras leituras, mas incompatíveis com bloqueios exclusivos.",
      "Um bloqueio exclusivo impede outros acessos incompatíveis, incluindo leituras sob o mesmo regime.",
      "MVCC utiliza versões de registros e pode permitir leitura e escrita simultâneas.",
      "Controle de deadlock trata ciclos de espera, não é a regra básica de compatibilidade entre locks."
    ]
  ],
  [
    38,
    "JavaScript: Promise e await",
    "No código apresentado, a função de busca cria uma Promise que se resolve por temporizador. A função consumidora aguarda sua resolução antes de imprimir o resultado. A chamada retorna uma Promise imediatamente, mas a impressão ocorre posteriormente, quando a operação pendente se completa.",
    [
      "A função de busca está definida no próprio programa e pode ser chamada normalmente.",
      "O await obtém o valor fornecido pela resolução da Promise, não um valor indefinido.",
      "O temporizador resolve a Promise e a continuação assíncrona imprime o valor depois do atraso.",
      "O retorno imediato de uma Promise não impede que a função imprima posteriormente."
    ],
    "O atraso de um temporizador é mínimo aproximado, não uma garantia de execução em exatamente um segundo."
  ],
  [
    39,
    "RTP e qualidade de serviço",
    "O RTP é usado no transporte de mídia em tempo real, com campos que ajudam a tratar ordem e temporização. Ele não reserva capacidade nem garante qualidade de serviço por si só. QoS efetiva depende de mecanismos como classificação, filas, priorização e provisionamento de rede.",
    [
      "HTTP é um protocolo de aplicação web, não o mecanismo de transporte de mídia procurado.",
      "FTP é destinado à transferência de arquivos, não ao transporte típico de voz em tempo real.",
      "A sigla apresentada não identifica o protocolo usual de mídia em tempo real.",
      "RTP é o protocolo de mídia dentre as opções, embora não garanta QoS sozinho."
    ],
    "O gabarito D deve ser mantido, mas RTP não garante QoS por si só."
  ],
  [
    40,
    "BGP e sistemas autônomos",
    "O BGP distribui informações de alcançabilidade entre sistemas autônomos e aplica políticas de roteamento. Também existe iBGP dentro de um AS. Ele não é um mecanismo de criptografia nem reserva de largura de banda; compare com OSPF, protocolo de roteamento interno.",
    [
      "O roteamento interno normalmente utiliza protocolos IGP, como OSPF, embora exista iBGP.",
      "Qualidade de serviço depende de políticas e recursos distintos da troca de rotas BGP.",
      "A troca de alcançabilidade e políticas entre sistemas autônomos é a finalidade central do BGP.",
      "Conexões protegidas exigem mecanismos de segurança, não são a finalidade principal do BGP."
    ]
  ],
  [
    41,
    "Disponibilidade, capacidade e jitter",
    "Disponibilidade é a proporção do intervalo avaliado em que o serviço está acessível conforme critérios definidos. Em 100 horas com uma hora indisponível, a disponibilidade observada é 99%. Vazão mede dados por tempo e jitter mede variação temporal.",
    [
      "Capacidade de tráfego é uma dimensão de desempenho diferente da disponibilidade temporal.",
      "A proporção de tempo operacional representa diretamente a métrica de disponibilidade.",
      "Dados transmitidos por unidade de tempo descrevem vazão ou taxa de transmissão.",
      "A variação do intervalo de chegada dos pacotes é relacionada ao jitter."
    ]
  ],
  [
    42,
    "Alta disponibilidade e failover",
    "Balanceamento distribui carga entre instâncias; failover redireciona o serviço para uma alternativa quando há falha. São medidas importantes para alta disponibilidade, mas precisam de monitoramento, capacidade e testes de recuperação para reduzir pontos únicos de falha.",
    [
      "Controle de acesso reduz risco de uso indevido, não fornece redundância operacional sozinho.",
      "Um IDS detecta eventos suspeitos, mas não assume o serviço de uma instância defeituosa.",
      "Distribuição de carga e comutação de contingência ajudam a manter o serviço acessível.",
      "Testes de segurança identificam vulnerabilidades, mas não substituem redundância e failover."
    ]
  ],
  [
    43,
    "Protocolos de aplicação",
    "HTTP define a comunicação de aplicações web, com requisições e respostas. HTTPS usa HTTP com proteção TLS. Outros protocolos têm propósitos diferentes: correio eletrônico, transferência de arquivos e gerenciamento de dispositivos de rede.",
    [
      "FTP transfere arquivos e não é o protocolo típico de navegação web.",
      "SMTP transporta mensagens de correio eletrônico entre sistemas.",
      "HTTP é o protocolo de aplicação usado na comunicação web; HTTPS acrescenta proteção TLS.",
      "SNMP é empregado no gerenciamento e monitoramento de dispositivos de rede."
    ]
  ],
  [
    44,
    "Criptografia simétrica e assimétrica",
    "Criptografia simétrica emprega segredo compartilhado; a assimétrica utiliza um par de chaves relacionado matematicamente. Na comunicação híbrida, operações assimétricas ajudam a estabelecer segredos e mecanismos simétricos protegem grandes volumes de dados. A chave pública precisa ter autenticidade verificada.",
    [
      "A diferença essencial está no uso de segredo comum ou de um par de chaves públicas e privadas.",
      "Operações assimétricas são geralmente mais custosas para volumes grandes de dados.",
      "A segurança depende do algoritmo, parâmetros, gestão de chaves e modelo de ameaça.",
      "Chaves públicas precisam ser distribuídas e autenticadas; não se distribui a chave privada."
    ]
  ],
  [
    45,
    "Word: localizar e substituir",
    "O editor de textos permite localizar ocorrências e trocar o conteúdo por outro, individualmente ou em lote. Antes de substituir todas as ocorrências, confira critérios como diferenciação de maiúsculas e palavras inteiras, evitando mudanças não pretendidas em palavras maiores.",
    [
      "A detecção específica de duplicidades não é o objetivo central desse recurso de edição.",
      "Encontrar arquivos no computador é uma tarefa do sistema de arquivos ou explorador.",
      "Localizar ocorrências e efetuar substituições é a finalidade direta desse recurso.",
      "A consulta de palavras semelhantes é função do dicionário de sinônimos do editor."
    ]
  ],
  [
    46,
    "Excel: funções de contagem",
    "COUNT (CONT.NÚM em Excel em português) conta células contendo valores numéricos em um intervalo. COUNTIF (CONT.SE) aplica um critério; SUM soma valores; AVERAGE calcula a média. Datas armazenadas como números podem ser contadas pela função numérica.",
    [
      "A função COUNT conta valores numéricos do intervalo conforme as regras do Excel.",
      "COUNTIF conta valores que atendem a um critério especificado, não é a função pedida.",
      "SUM produz a soma aritmética dos valores, não a quantidade de células numéricas.",
      "AVERAGE calcula a média aritmética, não a contagem solicitada."
    ]
  ],
  [
    47,
    "Ponto de acesso Wi-Fi",
    "Um ponto de acesso conecta clientes sem fio à infraestrutura de rede, tipicamente como ponte entre os meios. Um equipamento doméstico pode reunir AP, switch, roteador e firewall, mas essas funções são conceitualmente distintas e nem todo AP realiza roteamento.",
    [
      "A conectividade sem fio com a infraestrutura de rede é a função fundamental do AP.",
      "Encaminhar pacotes entre sub-redes é a função de um roteador ou dispositivo de camada três.",
      "Configurações de segurança podem existir no AP, mas não são sua finalidade principal.",
      "Conectar terminais por cabos Ethernet é a função típica de um switch cabeado."
    ]
  ]
]
EXPLANATIONS = {r[0]: {"topic":r[1],"lesson":r[2],"options":r[3],"notes":r[4] if len(r)>4 else "","reference":"https://www.apiai.sp.leg.br/arquivo/67fe43411ad4d.pdf#page="+str(7 if r[0]<=25 else 9 if r[0]<=37 else 10 if r[0]<=43 else 11)} for r in ROWS}

MORE_ROWS = [
  [
    1,
    "Compreensão literal",
    "Compare a afirmação com a informação correspondente na passagem. Inversões de direção econômica e de setores são distratores. O texto admite uma possível relação entre automação e redução de empregos, sem estabelecer causalidade universal.",
    [
      "Inverte os efeitos econômicos descritos para a inteligência artificial analítica.",
      "Troca os setores com maior e menor participação no investimento.",
      "Reconhece a possibilidade de associação entre tecnologia e redução do emprego.",
      "Confunde os riscos mencionados e inverte a questão da propriedade intelectual."
    ]
  ],
  [
    2,
    "Reescrita semântica",
    "Uma paráfrase precisa conservar o agente, a obrigação e a finalidade. Escolha palavras que sejam equivalentes no contexto; semelhança gráfica ou sonora não garante equivalência de significado.",
    [
      "Dissolver regras contradiz o dever de instituir orientações para a organização.",
      "A formulação conserva a obrigação de estabelecer regras e medidas protetivas.",
      "Dispensar princípios e agir de modo imprudente inverte o propósito original.",
      "Prescindir e enjeitar introduzem sentidos de dispensa e rejeição indevidos."
    ]
  ],
  [
    3,
    "Linguagem verbal",
    "A linguagem verbal emprega palavras escritas ou faladas. A não verbal utiliza outros signos, como gestos ou imagens. A linguagem mista combina esses recursos em uma mesma comunicação.",
    [
      "A passagem organiza suas informações por palavras escritas, portanto é verbal.",
      "A comunicação não ocorre exclusivamente por signos visuais sem palavras.",
      "Não há combinação relevante entre códigos verbal e visual no trecho apresentado.",
      "A classificação híbrida não corresponde ao predomínio de palavras escritas."
    ]
  ],
  [
    4,
    "Tipologia textual",
    "Gênero jornalístico e tipologia são classificações diferentes. O texto apresenta informações e evolução temporal, com forte componente expositivo. A banca escolheu a tipologia narrativa entre as opções, embora a categoria expositiva, ausente das alternativas, seja defensável.",
    [
      "A presença de citações não transforma a estrutura em diálogo predominante.",
      "O texto noticia dados e opiniões, sem desenvolver sobretudo uma tese própria.",
      "A banca considerou a progressão temporal dos acontecimentos como elemento narrativo.",
      "Não predomina a apresentação de comandos ou instruções para o leitor."
    ],
    "Gabarito C; a classificação expositiva é defensável e não consta nas opções."
  ],
  [
    5,
    "Inferência",
    "Uma inferência válida decorre de pistas textuais sem acrescentar conclusões absolutas. No texto, oportunidades econômicas convivem com riscos, de modo que reconhecer benefícios condicionados ao uso responsável é compatível com a mensagem.",
    [
      "Integra as oportunidades e os riscos sem exigir conclusão além da passagem.",
      "A taxa de adoção empresarial não corresponde à proporção de trabalhadores substituídos.",
      "O texto não atribui todas as demissões à adoção indiscriminada da tecnologia.",
      "O texto identifica diferentes riscos e perspectivas, não uma visão única."
    ]
  ],
  [
    6,
    "Pronomes demonstrativos",
    "Demonstrativos localizam referentes no tempo, no espaço ou no próprio texto. Aquele e este pertencem a essa classe gramatical, ao contrário dos pronomes pessoais, possessivos ou indefinidos.",
    [
      "Não são pronomes pessoais oblíquos, como as formas me, lhe ou nos.",
      "Ambos indicam referências situadas no tempo ou no contexto do discurso.",
      "Não indicam quantidade imprecisa nem identidade indeterminada do referente.",
      "Não exprimem uma relação de posse entre uma pessoa e determinado referente."
    ]
  ],
  [
    7,
    "Crase em locuções",
    "As locuções adverbiais femininas consagradas podem exigir acento grave. Compare expressões de modo e tempo com estruturas repetitivas e com construções em que o termo seguinte não aceita artigo definido feminino.",
    [
      "Na expressão repetitiva frente a frente não se emprega acento grave.",
      "Cavalo é palavra masculina e a expressão usual a cavalo não recebe crase.",
      "A locução feminina de modo segue a mesma regra da locução temporal do texto.",
      "Cada é pronome que não admite artigo feminino definido nessa construção."
    ]
  ],
  [
    8,
    "Concordância nominal",
    "Adjetivos e particípios variáveis concordam com o termo a que se referem. Menos é invariável. Identifique o gênero e o número do referente antes de escolher a flexão apropriada na norma-padrão.",
    [
      "Quite varia em número e sua forma plural concorda com o pronome nós.",
      "Menos não recebe flexão de gênero, mesmo diante de substantivo feminino.",
      "Própria precisa flexionar no plural feminino para concordar com elas.",
      "O particípio deve assumir o feminino plural para concordar com circunstâncias."
    ]
  ],
  [
    9,
    "Acentuação",
    "A grafia contemporânea distingue a flexão verbal e as regras de tonicidade. O acordo ortográfico suprimiu determinados acentos de ditongos abertos em paroxítonas e de sequências como oo, mas preservou outras regras.",
    [
      "A forma plural de conter e a acentuação de lírio estão corretas.",
      "Paranoico e voo são grafados sem os acentos apresentados nessa opção.",
      "O plural de ter exige têm; heróis também exige o acento agudo.",
      "Ideias e assembleia não recebem os antigos acentos dos ditongos abertos."
    ]
  ],
  [
    10,
    "Sujeito indeterminado",
    "Com verbo transitivo indireto, o se pode atuar como índice de indeterminação do sujeito, mantendo o verbo no singular. O complemento exigido por preposição é objeto indireto; não constitui sujeito de passiva sintética.",
    [
      "O se com verbo transitivo indireto não é partícula apassivadora nesse caso.",
      "O complemento introduzido por preposição não é o sujeito da oração.",
      "O verbo precisar exige complemento preposicionado, que é objeto indireto.",
      "Há sujeito indeterminado e o verbo permanece na terceira pessoa singular."
    ]
  ],
  [
    17,
    "Burocracia weberiana",
    "O modelo racional-legal associa hierarquia, competências definidas, regras impessoais e seleção profissional. O excesso de formalidades pode ser uma disfunção e não representa o objetivo central da burocracia ideal.",
    [
      "A impessoalidade orienta decisões por critérios objetivos em vez de favores.",
      "Nepotismo favorece vínculos pessoais e contraria a seleção por critérios técnicos.",
      "Flexibilidade não caracteriza o núcleo formal do modelo burocrático clássico.",
      "Descentralização não é o princípio fundamental dentre as alternativas oferecidas."
    ]
  ],
  [
    19,
    "Profissionalização da gestão",
    "A gestão profissional combina competência, critérios de mérito, transparência e responsabilização. Na abordagem gerencial, também importam resultados e qualidade de serviços ao cidadão, sem abandonar controle institucional.",
    [
      "A rigidez administrativa não constitui a finalidade da profissionalização.",
      "Mérito e transparência são compatíveis com a atuação profissional e responsável.",
      "Interferência política arbitrária prejudica a autonomia das decisões técnicas.",
      "Redução de eficiência e controle contradiz a busca de melhores resultados."
    ]
  ],
  [
    28,
    "Pantanal",
    "A planície pantaneira tem regime sazonal de inundação e seca associado à bacia do Paraguai. Secas intensas podem elevar a vulnerabilidade a incêndios; combine localização e dinâmica hídrica para identificar o bioma.",
    [
      "A Caatinga está relacionada principalmente ao semiárido da região Nordeste.",
      "O Pampa brasileiro localiza-se no Rio Grande do Sul, com vegetação campestre.",
      "A planície pantaneira corresponde à localização e à dinâmica hídrica descritas.",
      "A Mata Atlântica possui distribuição e dinâmica diferentes da planície descrita."
    ]
  ],
  [
    29,
    "G7",
    "O G7 reúne Alemanha, Canadá, Estados Unidos, França, Itália, Japão e Reino Unido; a União Europeia também participa. Não confunda esse fórum com G20 ou BRICS. A Rússia deixou o antigo formato G8 após a suspensão em 2014.",
    [
      "Estados Unidos e Japão pertencem ao conjunto dos sete Estados membros do G7.",
      "China e Brasil participam de outros fóruns, mas não são membros do G7.",
      "A Itália é membro, mas a Rússia não integra o atual formato do G7.",
      "O Canadá é integrante, porém a Argentina não faz parte desse fórum."
    ]
  ]
]
for r in MORE_ROWS:
    page = 3 if r[0]<=2 else 4 if r[0]<=8 else 5 if r[0]<=10 else 6 if r[0]<=19 else 8
    EXPLANATIONS[r[0]] = {"topic":r[1],"lesson":r[2],"options":r[3],"notes":r[4] if len(r)>4 else "","reference":"https://www.apiai.sp.leg.br/arquivo/67fe43411ad4d.pdf#page="+str(page)}
