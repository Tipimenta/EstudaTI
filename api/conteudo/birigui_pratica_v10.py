"""Prática V10: questões técnicas autorais, com casos e diagnóstico."""
from .birigui_pratica_v1 import item
SOURCE = "Birigui — prática individual v10 (engenharia, dados e infraestrutura)"
CASES = [
  [
    "Modelagem · Modelo entidade-relacionamento e cardinalidade",
    "Um chamado pertence a exatamente um setor, e um setor pode ter zero ou vários chamados. Qual estrutura relacional representa isso?",
    [
      [
        "Chave estrangeira não nula de setor na tabela de chamados",
        "Representa N:1 e garante um setor por chamado."
      ],
      [
        "Chave de chamado na tabela setor como único vínculo",
        "Limitaria o setor a um chamado por campo."
      ],
      [
        "Ausência de chave estrangeira",
        "Não preserva integridade referencial."
      ],
      [
        "Uma coluna contendo todos os chamados separados por vírgula",
        "Dificulta integridade e consultas relacionais."
      ]
    ]
  ],
  [
    "Modelagem · Modelo entidade-relacionamento e cardinalidade",
    "Um técnico pode participar de vários projetos e cada projeto pode ter vários técnicos. Qual modelagem permite registrar a função em cada participação?",
    [
      [
        "Tabela associativa com chaves de técnico e projeto e atributo função",
        "A associação N:N pode carregar atributos próprios."
      ],
      [
        "Uma chave única de técnico em projeto",
        "Representa apenas um técnico por projeto."
      ],
      [
        "Uma chave única de projeto em técnico",
        "Representa apenas um projeto por técnico."
      ],
      [
        "Guardar a função apenas na tabela técnico",
        "Não representa função diferente em cada projeto."
      ]
    ]
  ],
  [
    "SQL · DDL, DML, DCL e transações",
    "Qual comando concede permissão de leitura sobre uma tabela a uma identidade no banco?",
    [
      [
        "GRANT SELECT",
        "GRANT concede privilégio; SELECT é o privilégio de leitura."
      ],
      [
        "UPDATE",
        "Modifica dados."
      ],
      [
        "CREATE INDEX",
        "Cria estrutura de acesso."
      ],
      [
        "ROLLBACK",
        "Desfaz transação, quando aplicável."
      ]
    ]
  ],
  [
    "SQL · DDL, DML, DCL e transações",
    "Uma migração adiciona coluna à estrutura de uma tabela existente. Qual comando corresponde?",
    [
      [
        "ALTER TABLE",
        "Altera definição de tabela; é DDL."
      ],
      [
        "INSERT",
        "Insere linhas."
      ],
      [
        "SELECT",
        "Consulta dados."
      ],
      [
        "REVOKE",
        "Revoga privilégios."
      ]
    ]
  ],
  [
    "SQL · JOIN: INNER, LEFT e cardinalidade de relatórios",
    "Uma consulta LEFT JOIN de setores para chamados contém WHERE chamado.status='aberto'. O que ocorre com setores sem chamados correspondentes?",
    [
      [
        "São eliminados pelo filtro WHERE",
        "O status é NULL na linha preservada e a condição não resulta verdadeira."
      ],
      [
        "São mantidos obrigatoriamente por qualquer filtro",
        "WHERE pode eliminar linhas preservadas."
      ],
      [
        "São duplicados automaticamente",
        "Não há correspondência que produza duplicação."
      ],
      [
        "Recebem status aberto automaticamente",
        "LEFT JOIN preenche atributos ausentes com NULL."
      ]
    ]
  ],
  [
    "SQL · JOIN: INNER, LEFT e cardinalidade de relatórios",
    "Uma tabela de três clientes contém respectivamente 2, 0 e 3 pedidos. Sem outros filtros, quantas linhas gera LEFT JOIN de clientes para pedidos?",
    [
      [
        "6",
        "2+1+3: cliente sem pedido preserva uma linha."
      ],
      [
        "5",
        "É o total de pedidos e o resultado de INNER JOIN nesse caso."
      ],
      [
        "3",
        "Não considera multiplicidade dos pedidos."
      ],
      [
        "9",
        "Não há produto cartesiano de três por três."
      ]
    ]
  ],
  [
    "Operação · Backup lógico, WAL, PITR e replicação",
    "Um administrador restaura backup base e reaplica registros de log até imediatamente antes de exclusão acidental. Qual conceito descreve o procedimento?",
    [
      [
        "PITR (recuperação para um ponto no tempo)",
        "Usa histórico de alterações para alcançar instante desejado."
      ],
      [
        "Espelhamento RAID 1 apenas",
        "Não permite retornar arbitrariamente a instante anterior."
      ],
      [
        "Normalização em 3FN",
        "Trata dependências de dados."
      ],
      [
        "Criação de índice",
        "Não recupera estado histórico."
      ]
    ]
  ],
  [
    "Operação · Backup lógico, WAL, PITR e replicação",
    "Uma exclusão acidental foi replicada ao servidor secundário. Por que replicação não substitui backup histórico?",
    [
      [
        "Pode propagar alterações indesejadas ao secundário",
        "Replicação acompanha alterações; versões independentes permitem recuperação."
      ],
      [
        "Replicação nunca copia dados",
        "Copia alterações ou estados conforme tecnologia."
      ],
      [
        "Backup serve apenas para acelerar consultas",
        "Sua finalidade é recuperação."
      ],
      [
        "A réplica mantém obrigatoriamente todas as versões indefinidamente",
        "Retenção histórica depende de mecanismos específicos."
      ]
    ]
  ],
  [
    "NoSQL · Relacional, documentos, chave-valor, grafos e colunar",
    "Uma aplicação consulta caminhos de relacionamento entre pessoas, organizações e vínculos com várias travessias. Qual modelo é naturalmente adequado a esse acesso?",
    [
      [
        "Grafo",
        "Representa nós, arestas e relações navegáveis."
      ],
      [
        "Chave-valor sem modelagem adicional",
        "Acesso básico por chave não representa travessias nativamente."
      ],
      [
        "Arquivo de texto sem estrutura",
        "Não fornece operadores de relacionamento."
      ],
      [
        "Fila FIFO",
        "É estrutura de processamento, não modelo de relacionamento."
      ]
    ]
  ],
  [
    "NoSQL · Relacional, documentos, chave-valor, grafos e colunar",
    "Um catálogo possui itens com atributos variados por categoria e é consultado frequentemente como objetos completos. Qual modelo pode representar essa flexibilidade?",
    [
      [
        "Documentos",
        "Documentos podem conter campos e estruturas variáveis, conforme esquema adotado."
      ],
      [
        "Pilha LIFO",
        "Não é modelo de persistência apropriado ao catálogo."
      ],
      [
        "Fila de impressão",
        "Não representa objetos consultáveis."
      ],
      [
        "Somente modelo de grafos, obrigatoriamente",
        "Grafo não é requisito para atributos variáveis."
      ]
    ]
  ],
  [
    "Modelagem · UML: classes, sequência, casos de uso e atividades",
    "Qual diagrama UML representa mensagens entre participantes ao longo do tempo?",
    [
      [
        "Sequência",
        "Evidencia interações ordenadas entre linhas de vida."
      ],
      [
        "Classes",
        "Representa estrutura estática."
      ],
      [
        "Casos de uso",
        "Mostra funcionalidades sob perspectiva de atores."
      ],
      [
        "Implantação",
        "Mostra nós e artefatos implantados."
      ]
    ]
  ],
  [
    "Modelagem · UML: classes, sequência, casos de uso e atividades",
    "Um analista deseja representar decisões e fluxo de execução de um processo com caminhos alternativos. Qual diagrama é diretamente adequado?",
    [
      [
        "Atividades",
        "Modela fluxo de ações, decisões e sincronizações."
      ],
      [
        "Classes",
        "Prioriza estrutura e relacionamentos estáticos."
      ],
      [
        "Componentes",
        "Mostra organização de componentes."
      ],
      [
        "Objetos",
        "Retrata instâncias em determinado momento."
      ]
    ]
  ],
  [
    "Arquitetura · Monólitos, microsserviços e comunicação assíncrona",
    "Uma aplicação envia um evento a uma fila para processamento posterior. Qual característica é central dessa comunicação?",
    [
      [
        "Produtor e consumidor não precisam executar simultaneamente",
        "A fila desacopla temporalmente, conforme garantias do sistema."
      ],
      [
        "A entrega é sempre exatamente uma vez",
        "Garantias dependem do mecanismo e configuração."
      ],
      [
        "Não existe necessidade de tratar falhas",
        "Falhas e duplicações precisam ser consideradas."
      ],
      [
        "O produtor obrigatoriamente espera conclusão do consumidor",
        "Isso seria uma dependência síncrona."
      ]
    ]
  ],
  [
    "Arquitetura · Monólitos, microsserviços e comunicação assíncrona",
    "Um consumidor recebe duas vezes o mesmo evento de pagamento após uma falha de confirmação. Qual estratégia reduz efeitos duplicados?",
    [
      [
        "Processamento idempotente com identificador persistido e transação apropriada",
        "Reconhece reentrega e evita repetir o efeito."
      ],
      [
        "Aplicar novamente todo pagamento sem conferir",
        "Pode duplicar cobrança."
      ],
      [
        "Ignorar todas as mensagens futuras",
        "Perde eventos legítimos."
      ],
      [
        "Aumentar apenas memória RAM",
        "Não resolve a semântica de reentrega."
      ]
    ]
  ],
  [
    "Paradigmas · Orientação a objetos, herança e polimorfismo",
    "Um método recebe uma interface Notificador e diferentes implementações enviam e-mail ou mensagem. Qual conceito permite invocar a mesma operação com comportamentos diferentes?",
    [
      [
        "Polimorfismo",
        "A chamada usa contrato comum e a implementação determina comportamento."
      ],
      [
        "Normalização de banco",
        "Trata dependências de dados."
      ],
      [
        "Duplicação de código",
        "Não é necessária para usar contrato comum."
      ],
      [
        "Criptografia assimétrica",
        "Não se relaciona a despacho de métodos."
      ]
    ]
  ],
  [
    "Paradigmas · Orientação a objetos, herança e polimorfismo",
    "Uma classe protege seu saldo de alterações arbitrárias e expõe métodos para operações válidas. Qual conceito predomina?",
    [
      [
        "Encapsulamento",
        "Restringe acesso ao estado interno e preserva invariantes."
      ],
      [
        "Herança múltipla obrigatória",
        "Não é exigida."
      ],
      [
        "Recursão",
        "É chamada de função a si mesma."
      ],
      [
        "Ordenação",
        "É organização de elementos."
      ]
    ]
  ],
  [
    "Processos · Scrum: papéis, eventos, incremento e DoD",
    "Uma equipe quer adaptar a forma de trabalho após problemas de comunicação durante a Sprint. Qual evento é diretamente destinado a melhorar qualidade e eficácia?",
    [
      [
        "Sprint Retrospective",
        "Inspeciona como a Sprint ocorreu e planeja melhorias."
      ],
      [
        "Sprint Review",
        "Inspeciona resultados com partes interessadas e adapta o trabalho futuro."
      ],
      [
        "Sprint Planning",
        "Planeja trabalho da Sprint."
      ],
      [
        "Daily Scrum",
        "Inspeciona progresso em direção ao Sprint Goal e adapta plano imediato."
      ]
    ]
  ],
  [
    "Processos · Scrum: papéis, eventos, incremento e DoD",
    "Um item não atende à Definition of Done ao final da Sprint. Qual interpretação é adequada?",
    [
      [
        "Não integra o Incremento considerado Done",
        "A DoD descreve o estado necessário de qualidade do incremento."
      ],
      [
        "É automaticamente concluído por ter sido iniciado",
        "Início não atende à DoD."
      ],
      [
        "O Scrum Master deve aprová-lo isoladamente",
        "A aprovação individual não substitui a DoD."
      ],
      [
        "O Sprint Goal muda automaticamente para acomodar qualquer falha",
        "Não é uma consequência automática."
      ]
    ]
  ],
  [
    "Programação · Concorrência, sincronização e condições de corrida",
    "Duas threads leem contador=10, calculam contador+1 e escrevem 11. Qual fenômeno explica o resultado em vez de 12?",
    [
      [
        "Atualização perdida por condição de corrida",
        "Leitura-modificação-escrita não ocorreu atomicamente."
      ],
      [
        "Recursão infinita",
        "Não há chamada recursiva."
      ],
      [
        "Erro de sintaxe",
        "As operações são válidas, mas intercaladas."
      ],
      [
        "Normalização de dados",
        "Não trata diretamente concorrência de threads."
      ]
    ]
  ],
  [
    "Programação · Concorrência, sincronização e condições de corrida",
    "Duas threads adquirem recursos em ordem oposta e cada uma espera indefinidamente o recurso da outra. Qual problema?",
    [
      [
        "Deadlock",
        "Há espera circular por recursos retidos."
      ],
      [
        "Cache miss isolado",
        "Não implica espera circular."
      ],
      [
        "Polimorfismo",
        "É comportamento via abstrações."
      ],
      [
        "Compactação de memória",
        "Não descreve a situação."
      ]
    ]
  ],
  [
    "Algoritmos · Complexidade Big-O: constante, linear e quadrática",
    "Um algoritmo percorre todos os n registros uma vez, realizando trabalho constante em cada. Qual complexidade temporal assintótica?",
    [
      [
        "O(n)",
        "Número de operações cresce linearmente."
      ],
      [
        "O(1)",
        "Trabalho cresce com n."
      ],
      [
        "O(n²)",
        "Não há dois percursos aninhados dependentes de n."
      ],
      [
        "O(2ⁿ)",
        "Não há crescimento exponencial."
      ]
    ]
  ],
  [
    "Algoritmos · Complexidade Big-O: constante, linear e quadrática",
    "Um algoritmo executa para cada um dos n registros uma comparação com todos os outros n registros, em custo constante. Qual ordem de crescimento?",
    [
      [
        "O(n²)",
        "Há aproximadamente n×n comparações."
      ],
      [
        "O(log n)",
        "Não há divisão sucessiva do problema."
      ],
      [
        "O(n)",
        "Não é um único percurso."
      ],
      [
        "O(1)",
        "Não é independente de n."
      ]
    ]
  ],
  [
    "Estruturas · Pilhas, filas e deques",
    "Um histórico de desfazer retira sempre a operação mais recente que ainda pode ser desfeita. Qual estrutura representa a ordem?",
    [
      [
        "Pilha LIFO",
        "Último elemento inserido é o primeiro retirado."
      ],
      [
        "Fila FIFO",
        "Retira primeiro o mais antigo."
      ],
      [
        "Árvore de pesquisa obrigatória",
        "Ordenação por chave não é requisito."
      ],
      [
        "Tabela hash sem ordem",
        "Não preserva necessariamente a sequência."
      ]
    ]
  ],
  [
    "Estruturas · Pilhas, filas e deques",
    "Uma fila de atendimento sem prioridades recebe A, depois B e C. Após atender A e inserir D, quem deve sair a seguir?",
    [
      [
        "B",
        "FIFO mantém a ordem de chegada dos restantes."
      ],
      [
        "D",
        "Seria tratamento do item mais recente."
      ],
      [
        "C",
        "B chegou antes."
      ],
      [
        "A",
        "Já foi removido."
      ]
    ]
  ],
  [
    "Estruturas · Tabelas hash e colisões",
    "Duas chaves distintas resultam no mesmo índice calculado por uma função hash. Como se chama essa situação?",
    [
      [
        "Colisão",
        "Chaves diferentes podem mapear para a mesma posição."
      ],
      [
        "Ordenação estável",
        "Não descreve mapeamento de hash."
      ],
      [
        "Deadlock obrigatório",
        "Colisão não implica espera circular."
      ],
      [
        "Normalização",
        "Não é uma transformação de relações."
      ]
    ]
  ],
  [
    "Estruturas · Tabelas hash e colisões",
    "Uma tabela hash usa encadeamento separado. Como trata chaves que caem no mesmo bucket?",
    [
      [
        "Mantém entradas distintas no mesmo bucket e compara chaves",
        "A estrutura do bucket distingue chaves mesmo com hash igual."
      ],
      [
        "Descarta obrigatoriamente a chave anterior",
        "Perderia dados válidos."
      ],
      [
        "Converte automaticamente ambas em mesma chave",
        "Hash igual não implica chave igual."
      ],
      [
        "Ordena toda a tabela a cada consulta obrigatoriamente",
        "Não é a técnica descrita."
      ]
    ]
  ],
  [
    "Programação · Recursão e caso base",
    "Uma função f(n) chama f(n−1) para n>0 e retorna 1 em n=0. Qual papel da condição n=0?",
    [
      [
        "Caso base que encerra a cadeia de chamadas",
        "A progressão chega ao ponto de retorno sem nova chamada."
      ],
      [
        "Requisito de chamar f indefinidamente",
        "O caso base evita isso."
      ],
      [
        "Condição de corrida",
        "Não envolve concorrência."
      ],
      [
        "Índice de banco",
        "Não pertence ao algoritmo."
      ]
    ]
  ],
  [
    "Programação · Recursão e caso base",
    "Uma função recursiva para n positivo chama a si mesma com n+1 e só termina quando n=0. Qual problema lógico?",
    [
      [
        "A chamada se afasta do caso base",
        "Pode não terminar e esgotar a pilha."
      ],
      [
        "A função termina imediatamente",
        "n positivo não satisfaz o caso base."
      ],
      [
        "O caso base é atingido após uma chamada",
        "n+1 permanece positivo."
      ],
      [
        "Complexidade constante garantida",
        "A sequência de chamadas não está limitada."
      ]
    ]
  ],
  [
    "Estruturas · Arrays e listas encadeadas",
    "Em um array convencional de elementos de tamanho fixo, qual propriedade favorece acesso por índice?",
    [
      [
        "Posições contíguas permitem calcular endereço a partir da base e do índice",
        "Acesso direto pode ser constante."
      ],
      [
        "Cada elemento exige percorrer a lista desde o início",
        "Isso é típico de lista encadeada."
      ],
      [
        "Os elementos necessariamente são ordenados pelo valor",
        "Contiguidade não implica ordenação."
      ],
      [
        "O array usa uma tabela hash para cada índice obrigatoriamente",
        "Não é necessário."
      ]
    ]
  ],
  [
    "Estruturas · Arrays e listas encadeadas",
    "Uma lista simplesmente encadeada já tem referência ao nó anterior ao ponto de inserção. Qual ação basta para inserir um novo nó depois dele?",
    [
      [
        "Ajustar o próximo do novo nó e o próximo do nó anterior",
        "Mantém a ligação ao restante da lista com alterações locais."
      ],
      [
        "Deslocar todos os elementos para endereços contíguos",
        "Isso é típico de array."
      ],
      [
        "Reordenar todos os valores",
        "Inserção não exige ordenação."
      ],
      [
        "Destruir o sucessor original",
        "Perderia parte da lista."
      ]
    ]
  ],
  [
    "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "O acesso a um sistema parou. Uma solução temporária restabelece a operação, enquanto a causa continua em investigação. Como distinguir as duas atividades?",
    [
      [
        "Gerenciamento de incidente restaura serviço; gerenciamento de problema investiga causas",
        "Têm objetivos relacionados, mas distintos."
      ],
      [
        "Problema significa apenas solicitação rotineira",
        "Não corresponde à definição."
      ],
      [
        "Incidente precisa sempre esperar causa raiz para ser encerrado",
        "Restauração pode anteceder resolução definitiva."
      ],
      [
        "Mudança e incidente são necessariamente a mesma prática",
        "São práticas diferentes."
      ]
    ]
  ],
  [
    "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "Um usuário solicita instalação de software previamente autorizado pelo catálogo. Qual prática trata tipicamente essa demanda?",
    [
      [
        "Gerenciamento de requisições de serviço",
        "Solicitação predefinida e iniciada pelo usuário."
      ],
      [
        "Gerenciamento de incidente crítico obrigatoriamente",
        "Não há falha descrita."
      ],
      [
        "Análise de causa raiz obrigatória",
        "Não é um problema técnico descrito."
      ],
      [
        "Recuperação de desastre",
        "Não há interrupção grave."
      ]
    ]
  ],
  [
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "Durante o rebuild de RAID 5 degradado, outro disco ativo falha antes da reconstrução. Qual risco existe?",
    [
      [
        "Perda do conjunto, pois a redundância simples já estava comprometida",
        "RAID 5 tolera uma falha de disco; segunda pode inviabilizar reconstrução."
      ],
      [
        "Nenhum risco porque o rebuild cria paridade dupla",
        "RAID 5 não se torna RAID 6."
      ],
      [
        "O hot spare é backup histórico automático",
        "Reserva substitui membro, não mantém versões."
      ],
      [
        "O sistema ganha capacidade útil após a falha",
        "Falha não aumenta capacidade."
      ]
    ]
  ],
  [
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "Qual distinção entre snapshot no próprio armazenamento e backup independente é correta?",
    [
      [
        "Snapshot pode depender do armazenamento original; backup independente reduz falhas comuns",
        "A proteção depende da arquitetura e do domínio de falha."
      ],
      [
        "Todo snapshot sobrevive à perda física total do storage",
        "Pode desaparecer junto com o storage."
      ],
      [
        "Backup dispensa testes de restauração",
        "Recuperabilidade precisa ser comprovada."
      ],
      [
        "RAID substitui ambos automaticamente",
        "RAID protege principalmente contra falhas de discos conforme nível."
      ]
    ]
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "A análise identifica que um serviço tolera até duas horas de indisponibilidade e a equipe adota meta de recuperação em 90 minutos. Qual interpretação?",
    [
      [
        "RTO de 90 minutos é uma meta inferior à tolerância indicada",
        "Meta operacional deve ser compatível com impacto e limites do negócio."
      ],
      [
        "RPO de 90 minutos é obrigatoriamente o tempo de retorno",
        "RPO trata perda temporal de dados."
      ],
      [
        "BIA é sinônimo de backup",
        "BIA analisa impactos."
      ],
      [
        "A meta comprova que a recuperação ocorrerá em 90 minutos",
        "É objetivo, não evidência de teste."
      ]
    ]
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "Uma restauração abre o banco, mas a aplicação não autentica usuários nem conclui transações. O teste pode ser considerado funcionalmente completo?",
    [
      [
        "Não; precisa validar serviços e dependências de ponta a ponta",
        "Restaurar dados não comprova retomada de processos."
      ],
      [
        "Sim, porque abrir banco sempre equivale a serviço funcional",
        "A aplicação ainda falha."
      ],
      [
        "Sim, desde que o arquivo de backup tenha nome correto",
        "Nome não comprova integridade nem uso."
      ],
      [
        "Não é necessário testar a aplicação em nenhuma circunstância",
        "Validação funcional é parte importante da recuperação."
      ]
    ]
  ],
  [
    "IP · IPv4: máscaras binárias, CIDR e VLSM",
    "Uma rede precisa suportar 100 hosts utilizáveis em uma sub-rede IPv4 convencional. Qual menor bloco entre as opções atende?",
    [
      [
        "/25",
        "128 endereços, 126 hosts utilizáveis."
      ],
      [
        "/26",
        "64 endereços, 62 hosts utilizáveis."
      ],
      [
        "/27",
        "32 endereços, 30 hosts utilizáveis."
      ],
      [
        "/28",
        "16 endereços, 14 hosts utilizáveis."
      ]
    ]
  ],
  [
    "IP · IPv4: máscaras binárias, CIDR e VLSM",
    "Uma rede 192.168.1.0/24 é dividida em sub-redes /27 de mesmo tamanho. Quantas sub-redes surgem?",
    [
      [
        "8",
        "Foram emprestados 3 bits: 2³=8."
      ],
      [
        "32",
        "É o tamanho de cada bloco."
      ],
      [
        "30",
        "É a quantidade de hosts utilizáveis por bloco."
      ],
      [
        "4",
        "Corresponderia a emprestar dois bits."
      ]
    ]
  ],
  [
    "Protocolos · TCP: handshake, sequência, ACK e retransmissão",
    "Um emissor TCP envia segmento com sequência 4000 e 300 bytes de dados, sem lacuna anterior. Qual ACK cumulativo o receptor deve indicar após receber esses bytes?",
    [
      [
        "4300",
        "ACK indica o próximo byte esperado: 4000+300."
      ],
      [
        "4299",
        "É a sequência do último byte recebido."
      ],
      [
        "4001",
        "Seria avanço de um byte, não de 300."
      ],
      [
        "300",
        "É o tamanho, não o número de sequência esperado."
      ]
    ]
  ],
  [
    "Protocolos · TCP: handshake, sequência, ACK e retransmissão",
    "Uma aplicação usa TCP, mas recebe parte de uma mensagem em uma leitura e o restante na seguinte. Qual interpretação?",
    [
      [
        "TCP entrega fluxo de bytes, não preserva fronteiras de mensagens da aplicação",
        "A aplicação deve definir seu próprio enquadramento."
      ],
      [
        "O TCP falhou porque cada envio deve corresponder a uma leitura",
        "Não há essa garantia."
      ],
      [
        "É necessário substituir TCP por HTTP sem qualquer outra mudança",
        "HTTP é protocolo de aplicação e pode usar TCP."
      ],
      [
        "A leitura parcial comprova corrupção dos dados",
        "Segmentação e buffers não significam corrupção."
      ]
    ]
  ]
]
NOTES = [
  [
    "SQL · JOIN: INNER, LEFT e cardinalidade de relatórios",
    "",
    "### Oficina: relatórios sem perder os registros vazios\nPara listar todos os setores com a quantidade de chamados abertos, use LEFT JOIN de setor para chamado e aplique o filtro de status na condição ON, não em WHERE. Agrupe pelo identificador do setor e use COUNT(chamado.id), pois COUNT(*) conta também a linha preservada sem chamado. Em relações 1:N, a junção multiplica linhas; somar valores da tabela pai depois da junção pode duplicar totais. Pré-agregue a tabela filha quando necessário."
  ],
  [
    "Operação · Backup lógico, WAL, PITR e replicação",
    "",
    "### Oficina: recuperar o instante anterior a uma alteração\nBackup lógico exporta estruturas e dados em formato interpretável pelo SGBD; backup físico copia estruturas de armazenamento com os cuidados do produto. WAL registra alterações para recuperação. PITR combina backup base e logs contínuos para recuperar um ponto compatível. Replicação pode propagar exclusões e corrupção lógica. Defina retenção independente, teste a sequência de restauração e confirme a integridade funcional."
  ],
  [
    "Arquitetura · Monólitos, microsserviços e comunicação assíncrona",
    "",
    "### Oficina: mensagens e duplicações\nEm uma fila com entrega pelo menos uma vez, a reentrega é esperada se o consumidor concluiu um efeito mas falhou antes de confirmar a mensagem. Utilize uma chave de idempotência, com unicidade e registro atômico do efeito quando possível. Retentativas devem ser limitadas e acompanhadas de observabilidade. Microsserviços não eliminam falhas: acrescentam dependências de rede, consistência distribuída e custos operacionais."
  ],
  [
    "Programação · Concorrência, sincronização e condições de corrida",
    "",
    "### Oficina: intercalamento de operações\nUm incremento em memória pode ser decomposto em ler, somar e gravar. Se duas threads lerem 10 antes de qualquer gravação, ambas podem gravar 11. Proteja a seção crítica ou use operação atômica adequada. Deadlock é distinto de corrida: duas threads podem aguardar recursos em ciclo. Uma ordem consistente de aquisição de locks reduz esse risco. Segurança concorrente e desempenho devem ser avaliados juntos."
  ],
  [
    "Modelagem · Modelo entidade-relacionamento e cardinalidade",
    "",
    "### Oficina: transformar o modelo em tabelas\nNo relacionamento 1:N, a chave estrangeira fica no lado N. Em N:N, uma relação associativa contém as chaves dos dois participantes e atributos da participação; a chave composta pode evitar duplicidade quando cada par deve ser único. Cardinalidade mínima zero indica participação opcional. Chave estrangeira não nula pode representar participação obrigatória do lado que referencia, mas não garante que cada registro pai tenha pelo menos um filho."
  ],
  [
    "IP · IPv4: máscaras binárias, CIDR e VLSM",
    "",
    "### Oficina: dimensionar uma sub-rede\nPara IPv4 convencional, encontre o menor h tal que 2^h−2 comporte os hosts. O prefixo é 32−h. Para 100 hosts, h=7, /25, 126 hosts. Dividir /24 em /27 empresta 3 bits, gerando 8 blocos de 32 endereços, com 30 hosts por bloco. /31 e /32 têm usos especiais e não seguem a regra convencional de sub-rede com broadcast. No VLSM, comece pelos maiores blocos e respeite alinhamento."
  ],
  [
    "Processos · Scrum: papéis, eventos, incremento e DoD",
    "",
    "### Oficina: diferenciar eventos\nSprint Planning define por que, o que e como trabalhar; Daily Scrum inspeciona progresso em direção ao Sprint Goal; Sprint Review inspeciona o resultado e adapta próximos passos com stakeholders; Sprint Retrospective busca qualidade e eficácia. Definition of Done descreve a qualidade exigida para que trabalho faça parte de um Incremento. Não confunda critérios de aceitação de um item com a DoD comum do produto."
  ],
  [
    "Algoritmos · Complexidade Big-O: constante, linear e quadrática",
    "",
    "### Oficina: contar operações\nUm percurso por n elementos com custo constante por elemento é linear. Dois laços independentes sequenciais de n iterações ainda são O(n), pois 2n cresce linearmente. Dois laços aninhados, cada um com n iterações, são O(n²). Busca binária em dados ordenados divide a região de busca sucessivamente, O(log n) em acesso aleatório apropriado. Big-O descreve limite assintótico, não segundos exatos de execução."
  ]
]
def calculation_cases():
    """4 parâmetros por modelo, com resolução calculada; não são provas oficiais."""
    from ipaddress import IPv4Network
    from fractions import Fraction
    out=[]
    def add(topic, statement, correct, reason, errors):
        out.append([topic,statement,[[str(correct),reason]]+[[str(a),b] for a,b in errors]])
    for k in range(2,6):
        # Exercícios de conceitos diferentes dos lotes de endereços de rede
        # e quantidade de hosts: último host utilizável, tamanho de bloco e alinhamento.
        prefix=24+k
        base=IPv4Network(f"172.20.{k}.0/{prefix}")
        add("IP · IPv4: máscaras binárias, CIDR e VLSM",
            f"Em {base}, considerando uma sub-rede IPv4 convencional, qual é o último endereço utilizável por host?",
            base.broadcast_address-1,f"O broadcast é {base.broadcast_address}; o último host é uma unidade anterior.",
            [(base.broadcast_address,"Este é o broadcast, reservado."),(base.network_address,"Identifica a rede."),(base.network_address+1,"É o primeiro host, não o último.")])
        # Transmissão com perdas: ACK cumulativo não avança sobre uma lacuna.
        start=1000*k
        length=100+k*10
        add("Protocolos · TCP: handshake, sequência, ACK e retransmissão",
            f"Um receptor TCP espera o byte {start}. O segmento de {length} bytes iniciado nesse número se perde; chega o segmento seguinte de {length} bytes, iniciado em {start+length}. Qual ACK cumulativo ainda representa o primeiro byte ausente?",
            start,f"O receptor ainda espera {start}; receber dados posteriores não preenche a lacuna.",
            [(start+length,"É o início do segmento posterior, não o primeiro byte ausente."),(start+2*length,"Só seria cumulativo após receber todos os bytes anteriores."),(start-1,"ACK aponta o próximo byte esperado, não o último recebido.")])
        # Cardinalidade e duplicação de agregação.
        a,b=k+1,k+3
        add("SQL · JOIN: INNER, LEFT e cardinalidade de relatórios",
            f"Um pedido A vale R$ 120 e tem {a} itens; um pedido B vale R$ 90 e tem {b} itens. Uma consulta junta pedido e item por ID e soma pedido.total em todas as linhas. Qual resultado incorreto será produzido por essa consulta?",
            120*a+90*b,f"Aparecem {a} cópias de 120 e {b} cópias de 90: {120*a+90*b}. O total verdadeiro dos pedidos seria 210.",
            [(210,"É o total correto antes de multiplicar linhas pela junção."),(120*a+90,"Considera a multiplicidade apenas do pedido A."),(120+90*b,"Considera a multiplicidade apenas do pedido B.")])
        # Disponibilidade: orçamento de interrupção, não cálculo da disponibilidade observada.
        window=1000*k
        budget=window//200
        add("Serviços · ITIL 4: incidente, problema, mudança e requisição",
            f"Em uma janela de {window} minutos, um serviço tem meta de disponibilidade de 99,5%, sem exclusões. Qual o máximo de minutos indisponíveis permitido pela meta?",
            budget,f"A indisponibilidade máxima é 0,5% de {window}, isto é, {budget} minutos.",
            [(2*budget,"Corresponde a 1% da janela."),(window-budget,"É o tempo mínimo disponível, não indisponível."),(window//20,"Corresponde a 5%, dez vezes o limite.")])
        # Recuperação: comparar dois objetivos de maneira independente.
        restore=15*k
        loss=5*k
        add("Continuidade · BIA, RTO, RPO e teste de recuperação",
            f"Em um teste, o retorno funcional ocorre {restore} minutos após a falha e o último dado recuperado é de {loss} minutos antes da falha. O RTO é {restore+10} min e o RPO é {loss-5} min. Qual avaliação?",
            "RTO atendido; RPO não atendido",f"Retorno {restore} ≤ {restore+10}; perda {loss} > {loss-5}. Os limites são independentes.",
            [("Ambos atendidos","A perda temporal excede o RPO."),("RTO não atendido; RPO atendido","Inverte as duas comparações."),("Nenhum atendido","O retorno está dentro do RTO.")])
        # Probabilidade condicional sobre um grupo, sem reposição implícita.
        good=k+4
        bad=k
        add("ACCESS 2027: Matemática · Probabilidade",
            f"Uma caixa tem {good} peças aprovadas e {bad} reprovadas. Retira-se uma peça e constata-se que ela é aprovada. Sem repor essa peça, qual a probabilidade de a próxima retirada ser reprovada?",
            Fraction(bad,good+bad-1),f"Restam {bad} reprovadas entre {good+bad-1} peças.",
            [(Fraction(bad,good+bad),"Mantém o denominador anterior à retirada."),(Fraction(good-1,good+bad-1),"É a probabilidade de aprovada."),(Fraction(bad-1,good+bad-1),"Desconta peça da categoria errada.")])
        # Sistema com soma e diferença: valores calculados a partir de preços.
        cheap=7*k
        expensive=cheap+13
        total=3*cheap+2*expensive
        add("ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares",
            f"Três unidades de A e duas de B custam R$ {total}. Uma unidade de B custa R$ 13 a mais que A. Qual o preço unitário de B?",
            expensive,f"3a+2(a+13)={total}; a={cheap}; b={expensive}.",
            [(cheap,"É o preço de A."),(total,"É o valor de todas as unidades."),(expensive+13,"Acrescenta a diferença duas vezes.")])
        # Análise de eficiência: tempo de funcionamento variável entre alternativas.
        power=50*k
        hours=k+2
        saving=Fraction(power*hours,2000)
        add("ACCESS 2027: Atualidades · Energia: eficiência e consumo",
            f"Um equipamento de {power} W funciona {hours} horas por dia. Outro realiza o mesmo trabalho usando metade dessa potência no mesmo tempo. Qual economia diária de energia em kWh?",
            saving,f"A economia é ({power}/2)×{hours}/1000 = {saving} kWh.",
            [(2*saving,"É a energia original, não a economia."),(saving/2,"Reduz duas vezes pela metade."),(saving*1000,"É a economia em Wh, não kWh.")])
    assert len(out)==32
    return out


def build():
    out=[]
    for title,statement,pairs in CASES+calculation_cases():
        title,q=item(title,statement,pairs,29000+len(out))
        q["source"]=SOURCE
        out.append((title,q))
    assert len(out)==72 and len({q["statement"] for _,q in out})==72
    return out
