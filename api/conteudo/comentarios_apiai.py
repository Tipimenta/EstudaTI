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
