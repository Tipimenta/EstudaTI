"""Prática V24: casos de aplicação em dez tópicos de bancos de dados."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v24 (banco de dados e SQL)"
CASES=[
  [
    "ACID, isolamento, concorrência e índices (aprofundamento)",
    "Duas transações leem saldo 100. Uma grava 120 e confirma; a outra, ainda usando o valor lido inicialmente, grava 90 e confirma. Qual anomalia ocorreu, se ambas as alterações foram aceitas?",
    [
      [
        "Atualização perdida",
        "A segunda gravação sobrescreveu o efeito da primeira por usar uma leitura desatualizada."
      ],
      [
        "Leitura suja",
        "Leitura suja exige leitura de dados ainda não confirmados por outra transação."
      ],
      [
        "Leitura fantasma",
        "Fantasma envolve alteração do conjunto de linhas que satisfaz um predicado."
      ],
      [
        "Violação de durabilidade",
        "Durabilidade trata persistência de alterações confirmadas."
      ]
    ]
  ],
  [
    "ACID, isolamento, concorrência e índices (aprofundamento)",
    "Uma transação consulta uma mesma linha duas vezes e obtém valores distintos porque outra transação a modificou e confirmou entre as consultas. Qual fenômeno é descrito?",
    [
      [
        "Leitura não repetível",
        "A mesma linha é lida com valores diferentes após alteração confirmada concorrente."
      ],
      [
        "Leitura suja",
        "A alteração foi confirmada antes da segunda leitura."
      ],
      [
        "Leitura fantasma de conjunto",
        "O cenário não envolve novas linhas correspondentes a um filtro."
      ],
      [
        "Rollback parcial por savepoint",
        "Não houve retorno a um ponto de salvamento."
      ]
    ]
  ],
  [
    "ACID, isolamento, concorrência e índices (aprofundamento)",
    "Um índice B-tree é criado sobre (departamento, data_admissao). Em termos gerais, qual consulta aproveita melhor a ordem lexicográfica desse índice?",
    [
      [
        "Filtro por departamento e intervalo de data_admissao",
        "O filtro de igualdade na primeira coluna e de intervalo na segunda permite delimitar uma faixa do índice."
      ],
      [
        "Filtro apenas por data_admissao com desempenho obrigatoriamente idêntico ao filtro composto",
        "O prefixo inicial ausente pode reduzir a eficiência; depende do SGBD e do plano."
      ],
      [
        "Filtro por uma coluna não indexada, independentemente do plano",
        "Coluna não indexada não passa a ser indexada por essa criação."
      ],
      [
        "Consulta com transformação arbitrária de ambas as colunas, sempre sem custo adicional",
        "Funções podem impedir acesso direto pelo índice, salvo otimizações ou índices específicos."
      ]
    ]
  ],
  [
    "Backup e recuperação em bancos",
    "Uma base possui backup completo às 00h e registros de transações arquivados até 10h24. Um comando acidental foi confirmado às 10h20. Qual estratégia permite recuperar o estado imediatamente anterior ao comando, se os registros necessários estiverem íntegros?",
    [
      [
        "Restaurar o completo e reproduzir os registros até o ponto anterior ao erro",
        "A recuperação para um ponto no tempo exige uma base consistente e a cadeia de registros até o alvo escolhido."
      ],
      [
        "Restaurar o completo e aplicar obrigatoriamente todos os registros até 10h24",
        "Aplicar todos os registros também reproduziria o erro confirmado."
      ],
      [
        "Restaurar exclusivamente o último arquivo de log sem a base de referência",
        "Os registros normalmente dependem da base e da cadeia de recuperação."
      ],
      [
        "Executar ROLLBACK na sessão após o encerramento da transação confirmada",
        "ROLLBACK não desfaz uma transação já confirmada e encerrada."
      ]
    ]
  ],
  [
    "Backup e recuperação em bancos",
    "Um backup completo terminou domingo. Os backups diferenciais de segunda e terça estão disponíveis. Para recuperar a base no horário do diferencial de terça, quais cópias são normalmente necessárias?",
    [
      [
        "Completo de domingo e diferencial de terça",
        "O diferencial contém mudanças acumuladas desde o completo de referência."
      ],
      [
        "Completo de domingo e os dois diferenciais obrigatoriamente",
        "Os diferenciais intermediários não são normalmente exigidos para aplicar o mais recente."
      ],
      [
        "Somente o diferencial de terça",
        "O diferencial depende de sua base de referência."
      ],
      [
        "Completo de domingo e diferencial de segunda",
        "O diferencial de segunda não contém as mudanças acumuladas até terça."
      ]
    ]
  ],
  [
    "Backup e recuperação em bancos",
    "O backup diário termina às 02h e a falha ocorre às 19h, sem registros adicionais recuperáveis. Qual afirmação sobre o ponto de recuperação é correta?",
    [
      [
        "Podem ser perdidas alterações de até 17 horas após o backup",
        "Sem registros posteriores, recupera-se até o ponto consistente do backup; a janela aproximada é 19−2=17 horas."
      ],
      [
        "O tempo de restauração será necessariamente de 17 horas",
        "O tempo de restauração é RTO e depende do processo de recuperação."
      ],
      [
        "A perda máxima é zero porque existe backup diário",
        "O backup não contém as alterações posteriores ao ponto capturado."
      ],
      [
        "O ponto recuperável será obrigatoriamente 19h",
        "O instante da falha não se torna automaticamente recuperável."
      ]
    ]
  ],
  [
    "GROUP BY e HAVING",
    "A tabela vendas(loja, valor) contém (A,40), (A,70), (B,90), (C,120). O resultado de SELECT loja, SUM(valor) FROM vendas GROUP BY loja HAVING SUM(valor)>100 contém quais lojas?",
    [
      [
        "A e C",
        "Os totais são A=110, B=90 e C=120; HAVING seleciona A e C."
      ],
      [
        "Somente C",
        "A também ultrapassa 100 quando suas linhas são somadas."
      ],
      [
        "A e B",
        "B totaliza apenas 90."
      ],
      [
        "A, B e C",
        "B não satisfaz a condição."
      ]
    ]
  ],
  [
    "GROUP BY e HAVING",
    "Uma tabela tem coluna nota com valores 8, NULL, 6, NULL. Qual é o resultado de SELECT COUNT(*), COUNT(nota), AVG(nota) FROM resultados?",
    [
      [
        "4, 2, 7",
        "COUNT(*) inclui todas as linhas; COUNT(nota) e AVG ignoram NULL."
      ],
      [
        "4, 4, 3,5",
        "COUNT(nota) não inclui valores nulos; AVG não os considera zero."
      ],
      [
        "2, 2, 7",
        "COUNT(*) contabiliza as quatro linhas."
      ],
      [
        "4, 2, 3,5",
        "AVG divide a soma 14 por dois valores não nulos."
      ]
    ]
  ],
  [
    "GROUP BY e HAVING",
    "Para listar setores com pelo menos três funcionários ativos, qual consulta usa corretamente a ordem lógica de filtragem?",
    [
      [
        "SELECT setor FROM funcionarios WHERE ativo=1 GROUP BY setor HAVING COUNT(*)>=3",
        "WHERE elimina inativos antes de agrupar; HAVING filtra os grupos pela contagem."
      ],
      [
        "SELECT setor FROM funcionarios WHERE COUNT(*)>=3 GROUP BY setor",
        "WHERE não pode avaliar esse agregado do mesmo nível de agrupamento."
      ],
      [
        "SELECT setor FROM funcionarios GROUP BY setor HAVING COUNT(*)>=3 sem filtrar ativo",
        "A contagem incluiria funcionários inativos."
      ],
      [
        "SELECT setor FROM funcionarios WHERE ativo=1 ORDER BY setor",
        "Ordenar não agrupa nem impõe a quantidade mínima."
      ]
    ]
  ],
  [
    "Modelagem relacional e índices",
    "Uma tabela matriculas(aluno_id, disciplina_id, semestre) admite o mesmo aluno na mesma disciplina em semestres diferentes, mas não duas inscrições no mesmo semestre. Qual restrição representa a regra?",
    [
      [
        "UNIQUE(aluno_id, disciplina_id, semestre), com colunas obrigatórias",
        "A combinação completa identifica a matrícula que não pode se repetir."
      ],
      [
        "UNIQUE(aluno_id)",
        "Impediria o aluno de cursar várias disciplinas ou semestres."
      ],
      [
        "UNIQUE(disciplina_id, semestre)",
        "Impediria alunos diferentes na mesma disciplina e semestre."
      ],
      [
        "UNIQUE(semestre)",
        "Impediria todas as demais matrículas no mesmo semestre."
      ]
    ]
  ],
  [
    "Modelagem relacional e índices",
    "Uma tabela filha possui milhões de registros e uma chave estrangeira para a tabela pai. Por que pode ser conveniente criar índice na coluna da chave estrangeira, dependendo do SGBD?",
    [
      [
        "Acelerar buscas e junções por essa coluna e operações que verificam referências",
        "O índice pode facilitar a localização de registros relacionados e verificações de integridade."
      ],
      [
        "Substituir a restrição de chave estrangeira automaticamente",
        "Índice comum não impõe referência válida ao pai."
      ],
      [
        "Impedir por si só toda duplicidade da coluna",
        "Índice não exclusivo aceita valores repetidos."
      ],
      [
        "Garantir que toda consulta use esse índice",
        "O otimizador pode escolher outro plano conforme o custo."
      ]
    ]
  ],
  [
    "Modelagem relacional e índices",
    "Uma aplicação consulta frequentemente pelo campo email, que deve ser único e obrigatório. Qual definição atende à regra e também pode favorecer a busca?",
    [
      [
        "Restrição UNIQUE no email e NOT NULL, com o índice associado pelo SGBD quando aplicável",
        "Unicidade e obrigatoriedade são garantidas por restrições; o suporte de índice depende da implementação."
      ],
      [
        "Índice não exclusivo no email, sem restrição",
        "O índice não exclusivo não garante unicidade."
      ],
      [
        "Chave estrangeira no email sem tabela referenciada",
        "Chave estrangeira valida referência, não necessariamente unicidade."
      ],
      [
        "Permitir NULL e usar apenas ORDER BY email",
        "Ordenação não impõe integridade nem obrigatoriedade."
      ]
    ]
  ],
  [
    "Modelagem relacional, chaves e normalização (aprofundamento)",
    "Em ItensPedido(pedido_id, produto_id, nome_produto, quantidade), a chave é (pedido_id, produto_id) e produto_id determina nome_produto. Qual problema está presente?",
    [
      [
        "Dependência parcial de atributo não chave",
        "Nome depende de apenas uma parte da chave, contrariando a segunda forma normal."
      ],
      [
        "Dependência total de nome_produto em relação à chave composta",
        "Não depende de todos os componentes da chave para ser determinado."
      ],
      [
        "Violação de atomicidade causada pela quantidade",
        "O atributo quantidade pode ser atômico."
      ],
      [
        "Ausência obrigatória de uma chave candidata",
        "A chave composta foi explicitamente definida."
      ]
    ]
  ],
  [
    "Modelagem relacional, chaves e normalização (aprofundamento)",
    "A tabela servidor(id, setor_id, nome_setor) possui dependências id→setor_id e setor_id→nome_setor, com setor_id não sendo superchave. Qual decomposição reduz a redundância associada ao nome do setor?",
    [
      [
        "Servidor(id,setor_id) e Setor(setor_id,nome_setor)",
        "Separar setor por seu identificador elimina a dependência transitiva no cadastro do servidor e preserva o vínculo."
      ],
      [
        "Servidor(id,nome_setor) e Setor(id,setor_id) sem manter a identificação própria do setor",
        "Mantém a dependência inadequada e não modela setor por sua chave."
      ],
      [
        "Servidor(id,setor_id,nome_setor) e uma cópia idêntica",
        "Duplicar a tabela aumenta redundância."
      ],
      [
        "Servidor(id) e NomeSetor(nome_setor) sem qualquer vínculo",
        "A relação entre servidores e setores é perdida."
      ]
    ]
  ],
  [
    "Modelagem relacional, chaves e normalização (aprofundamento)",
    "Um atributo não chave depende de duas chaves candidatas diferentes, cada uma capaz de identificar toda linha. Isso, por si só, implica violação da segunda forma normal?",
    [
      [
        "Não; é preciso verificar dependência parcial em relação a alguma chave candidata",
        "A análise depende das dependências parciais e das chaves; ter mais de uma chave não é uma violação."
      ],
      [
        "Sim; múltiplas chaves candidatas violam a primeira forma normal",
        "Múltiplas chaves candidatas são permitidas."
      ],
      [
        "Sim; toda dependência funcional viola a normalização",
        "Dependências funcionais orientam a normalização, não constituem sempre defeito."
      ],
      [
        "Não; qualquer tabela com duas chaves candidatas está automaticamente em BCNF",
        "BCNF exige que determinantes de dependências não triviais sejam superchaves."
      ]
    ]
  ],
  [
    "NoSQL · Relacional, documentos, chave-valor, grafos e colunar",
    "Uma aplicação de pesquisa de vínculos entre pessoas, empresas e contratos precisa percorrer relações com profundidade variável. Qual modelo oferece representação direta de vértices e arestas?",
    [
      [
        "Banco de grafos",
        "Grafos representam entidades e relações diretamente e podem facilitar travessias."
      ],
      [
        "Armazenamento chave-valor puro",
        "Chave-valor privilegia acesso por chave, não travessia de relações."
      ],
      [
        "Banco de documentos sem referências ou consultas relacionais",
        "Documentos podem representar relações, mas a alternativa exclui os recursos necessários."
      ],
      [
        "Armazenamento de objetos binários sem metadados",
        "Objetos binários isolados não fornecem travessia de relações."
      ]
    ]
  ],
  [
    "NoSQL · Relacional, documentos, chave-valor, grafos e colunar",
    "Um sistema armazena perfis com atributos opcionais e estruturas aninhadas que variam entre categorias de usuários. Qual escolha pode representar esses agregados de maneira natural?",
    [
      [
        "Banco orientado a documentos",
        "Documentos estruturados permitem objetos aninhados e esquemas flexíveis, conforme o produto."
      ],
      [
        "Banco chave-valor que só permite buscar o valor opaco inteiro, sem consultas por atributos",
        "Valores opacos dificultam consultas por campos individuais."
      ],
      [
        "Banco de grafos usado exclusivamente para arestas sem propriedades",
        "A alternativa não descreve representação adequada dos perfis."
      ],
      [
        "Tabela relacional que obrigatoriamente repete uma coluna para cada possível atributo",
        "Relacionais podem usar normalização ou JSON, mas a abordagem proposta é inflexível."
      ]
    ]
  ],
  [
    "NoSQL · Relacional, documentos, chave-valor, grafos e colunar",
    "Qual distinção evita confundir um banco NoSQL de famílias de colunas com um banco relacional de armazenamento colunar analítico?",
    [
      [
        "Famílias de colunas organizam dados por chave e grupos de colunas; armazenamento colunar analítico organiza valores de colunas para varredura eficiente",
        "As categorias têm objetivos e estruturas distintas, embora usem a palavra coluna."
      ],
      [
        "Os dois modelos são necessariamente idênticos e possuem a mesma linguagem",
        "O termo não implica identidade de modelo ou linguagem."
      ],
      [
        "Famílias de colunas exigem armazenamento de toda linha em uma única posição física",
        "Famílias de colunas não impõem essa descrição física genérica."
      ],
      [
        "Armazenamento colunar analítico proíbe SQL",
        "Bancos analíticos colunares podem oferecer SQL."
      ]
    ]
  ],
  [
    "Normalização e integridade",
    "Uma coluna quantidade deve aceitar apenas inteiros não negativos e não pode ficar vazia. Qual conjunto de restrições representa a regra?",
    [
      [
        "NOT NULL e CHECK (quantidade >= 0), além do tipo inteiro",
        "O tipo define o domínio, NOT NULL exige valor e CHECK restringe a faixa."
      ],
      [
        "CHECK (quantidade >= 0) apenas, assumindo que rejeita qualquer NULL",
        "Em SQL, CHECK normalmente aceita resultado desconhecido para NULL, exigindo NOT NULL separadamente."
      ],
      [
        "UNIQUE(quantidade)",
        "Unicidade não proíbe negativos e impediria quantidades iguais."
      ],
      [
        "FOREIGN KEY(quantidade) sem indicar referência",
        "Chave estrangeira verifica relação com outra chave, não a faixa indicada."
      ]
    ]
  ],
  [
    "Normalização e integridade",
    "Uma chave estrangeira pedidos.cliente_id referencia clientes.id. Se a regra configurada é ON DELETE RESTRICT, o que ocorre ao tentar excluir cliente com pedidos associados?",
    [
      [
        "A exclusão é bloqueada enquanto houver referências que a restrinjam",
        "RESTRICT impede remoção que violaria referências existentes."
      ],
      [
        "Os pedidos são excluídos automaticamente",
        "Exclusão automática é comportamento de CASCADE, quando configurado."
      ],
      [
        "O identificador de todos os pedidos vira NULL automaticamente",
        "SET NULL precisaria ser configurado e permitido."
      ],
      [
        "O SGBD transfere os pedidos para outro cliente automaticamente",
        "Não há reassociação automática ao cliente."
      ]
    ]
  ],
  [
    "Normalização e integridade",
    "Uma tabela única guarda um endereço de fornecedor em cada item de compra. Atualizar alguns registros e esquecer outros gera endereços divergentes. Qual problema está evidenciado?",
    [
      [
        "Anomalia de atualização decorrente de redundância",
        "Repetir atributos do fornecedor em múltiplas linhas permite inconsistência na atualização."
      ],
      [
        "Leitura fantasma necessariamente",
        "Não há descrição de transações concorrentes e mudanças no conjunto lido."
      ],
      [
        "Violação de isolamento necessariamente",
        "A divergência pode ocorrer mesmo em operações sequenciais."
      ],
      [
        "Falha de durabilidade necessariamente",
        "Não foi descrita perda de confirmação após falha."
      ]
    ]
  ],
  [
    "SELECT, JOIN, GROUP BY e HAVING (aprofundamento)",
    "Clientes(id) contém 1 e 2. Pedidos(cliente_id) contém duas linhas com cliente_id=1. Qual é o resultado de SELECT c.id, COUNT(p.cliente_id) FROM clientes c LEFT JOIN pedidos p ON p.cliente_id=c.id GROUP BY c.id?",
    [
      [
        "(1,2) e (2,0)",
        "LEFT JOIN preserva o cliente 2; COUNT da coluna da direita ignora o NULL criado pela ausência de pedido."
      ],
      [
        "(1,2) somente",
        "Isso excluiria o cliente sem pedido."
      ],
      [
        "(1,2) e (2,1)",
        "COUNT(p.cliente_id) não contabiliza o NULL."
      ],
      [
        "(1,1) e (2,0)",
        "Há duas linhas de pedido para o primeiro cliente."
      ]
    ]
  ],
  [
    "SELECT, JOIN, GROUP BY e HAVING (aprofundamento)",
    "Qual consulta retorna departamentos sem funcionários, utilizando uma subconsulta correlacionada?",
    [
      [
        "SELECT d.id FROM departamentos d WHERE NOT EXISTS (SELECT 1 FROM funcionarios f WHERE f.depto_id=d.id)",
        "NOT EXISTS identifica departamentos para os quais não existe funcionário correspondente."
      ],
      [
        "SELECT d.id FROM departamentos d WHERE EXISTS (SELECT 1 FROM funcionarios f WHERE f.depto_id=d.id)",
        "EXISTS seleciona os que possuem ao menos um funcionário."
      ],
      [
        "SELECT d.id FROM departamentos d INNER JOIN funcionarios f ON f.depto_id=d.id",
        "INNER JOIN exclui os sem correspondência."
      ],
      [
        "SELECT d.id FROM departamentos d CROSS JOIN funcionarios f",
        "CROSS JOIN gera pares sem testar ausência de correspondência."
      ]
    ]
  ],
  [
    "SELECT, JOIN, GROUP BY e HAVING (aprofundamento)",
    "Pedidos possuem cliente_id e valor. Qual consulta retorna a média por cliente apenas para clientes com soma superior a 500?",
    [
      [
        "SELECT cliente_id, AVG(valor) FROM pedidos GROUP BY cliente_id HAVING SUM(valor)>500",
        "A agregação pedida é AVG; a condição de grupo utiliza SUM."
      ],
      [
        "SELECT cliente_id, AVG(valor) FROM pedidos WHERE valor>500 GROUP BY cliente_id",
        "Filtraria pedidos individuais antes da média e não o total do cliente."
      ],
      [
        "SELECT cliente_id, AVG(valor) FROM pedidos GROUP BY cliente_id HAVING AVG(valor)>500",
        "Filtraria pela média, não pela soma."
      ],
      [
        "SELECT cliente_id, SUM(valor) FROM pedidos GROUP BY cliente_id HAVING SUM(valor)>500",
        "Filtra corretamente, mas retorna soma em vez da média."
      ]
    ]
  ],
  [
    "SELECT, filtros e ordenação",
    "Uma coluna sobrenome pode conter NULL. Qual condição encontra somente as linhas sem sobrenome cadastrado?",
    [
      [
        "WHERE sobrenome IS NULL",
        "IS NULL testa a ausência de valor SQL."
      ],
      [
        "WHERE sobrenome = NULL",
        "Comparação comum com NULL produz valor desconhecido."
      ],
      [
        "WHERE sobrenome <> NULL",
        "Desigualdade com NULL também produz desconhecido."
      ],
      [
        "WHERE sobrenome = ''",
        "String vazia é distinta de NULL na semântica SQL usual."
      ]
    ]
  ],
  [
    "SELECT, filtros e ordenação",
    "Para obter os chamados abertos de prioridade alta ou crítica, sem incluir chamados fechados de prioridade crítica, qual filtro é apropriado?",
    [
      [
        "WHERE status='aberto' AND (prioridade='alta' OR prioridade='critica')",
        "Os parênteses garantem que o status aberto seja exigido para ambas as prioridades."
      ],
      [
        "WHERE status='aberto' AND prioridade='alta' OR prioridade='critica'",
        "AND tem precedência usual sobre OR; incluiria críticos fechados."
      ],
      [
        "WHERE status='aberto' OR prioridade IN ('alta','critica')",
        "OR aceita abertos de outras prioridades e críticos fechados."
      ],
      [
        "WHERE status='aberto' AND prioridade='alta' AND prioridade='critica'",
        "Uma única coluna não pode ser simultaneamente igual a ambos os valores distintos."
      ]
    ]
  ],
  [
    "SELECT, filtros e ordenação",
    "Uma consulta deve ordenar primeiro pela nota decrescente e, em caso de empate, pelo identificador crescente. Qual cláusula atende à regra?",
    [
      [
        "ORDER BY nota DESC, id ASC",
        "A ordem das expressões e seus sentidos definem o desempate solicitado."
      ],
      [
        "ORDER BY nota ASC, id DESC",
        "Inverte os dois sentidos."
      ],
      [
        "ORDER BY id ASC, nota DESC",
        "Prioriza o identificador em vez da nota."
      ],
      [
        "ORDER BY nota DESC sem ordenar id",
        "Não especifica ordem entre notas iguais."
      ]
    ]
  ],
  [
    "SQL e transações",
    "Uma transferência executa dois UPDATEs dentro de uma transação: debita uma conta e credita outra. O segundo comando falha; a aplicação executa ROLLBACK. Qual efeito esperado, para tabelas transacionais?",
    [
      [
        "O débito não confirmado é desfeito",
        "Atomicidade permite desfazer as mudanças não confirmadas da transação."
      ],
      [
        "O débito permanece confirmado porque o comando foi executado antes da falha",
        "Execução de comando não equivale a confirmação da transação."
      ],
      [
        "O crédito é confirmado automaticamente",
        "A falha não confirma o crédito."
      ],
      [
        "O rollback desfaz também todas as transações antigas já confirmadas",
        "ROLLBACK é limitado à transação atual."
      ]
    ]
  ],
  [
    "SQL e transações",
    "Uma transação realiza uma alteração, cria SAVEPOINT etapa1, realiza outra alteração e executa ROLLBACK TO SAVEPOINT etapa1. O que permanece pendente na transação?",
    [
      [
        "A alteração anterior ao savepoint; a posterior é desfeita",
        "O retorno ao ponto de salvamento desfaz o trabalho posterior sem confirmar o anterior."
      ],
      [
        "Todas as alterações, inclusive a posterior, são confirmadas",
        "Rollback para savepoint não confirma nenhuma alteração."
      ],
      [
        "Nenhuma alteração, pois sempre ocorre rollback integral",
        "O ponto de salvamento permite rollback parcial."
      ],
      [
        "Somente a alteração posterior ao savepoint",
        "A alteração posterior é a que deve ser desfeita."
      ]
    ]
  ],
  [
    "SQL e transações",
    "Uma rotina precisa inserir pedido e seus itens de forma indivisível. Qual sequência expressa corretamente essa intenção?",
    [
      [
        "BEGIN; inserir pedido; inserir itens; COMMIT se tudo funcionar, ROLLBACK em caso de falha",
        "Uma única transação permite que pedido e itens sejam confirmados ou desfeitos juntos."
      ],
      [
        "Confirmar o pedido antes de iniciar a transação dos itens",
        "O pedido confirmado pode permanecer sem itens em caso de falha."
      ],
      [
        "Executar cada INSERT em autocommit sem tratamento de falhas",
        "Autocommit independente não garante atomicidade do conjunto."
      ],
      [
        "Executar COMMIT antes dos INSERTs e supor que todos pertencem à transação encerrada",
        "COMMIT encerra a transação; comandos posteriores não pertencem à transação encerrada."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,43000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==30
    return out
