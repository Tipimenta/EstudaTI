"""Revisão editorial V56: comentários individuais das questões originais de SQL.
Preserva enunciado, alternativas, gabarito, identidade e respostas existentes.
"""
from db import tx, now, dumps, loads, fingerprint

KEY="content_birigui_editorial_v56"
SUBJECT="Banco de Dados e SQL"
ROWS=[
  {
    "topic": "Modelagem relacional e índices",
    "statement": "Uma foreign key geralmente serve para:",
    "options": [
      "Criptografar a coluna",
      "Relacionar tabelas",
      "Substituir backup",
      "Classificar resultados"
    ],
    "answer": "B",
    "explanation": "Chave estrangeira estabelece referência entre tabelas.",
    "rationales": [
      "Criptografia exige mecanismo de cifragem, não uma restrição referencial.",
      "Chave estrangeira estabelece referência entre tabelas.",
      "Backup cria cópias recuperáveis; a FK valida referências.",
      "Ordenação de resultados é feita por ORDER BY."
    ]
  },
  {
    "topic": "Modelagem relacional e índices",
    "statement": "Qual estrutura costuma otimizar a busca em colunas consultadas com frequência?",
    "options": [
      "Trigger obrigatória",
      "Índice",
      "View materializada sempre",
      "Comentário SQL"
    ],
    "answer": "B",
    "explanation": "Índices podem acelerar pesquisas ao custo de espaço e manutenção.",
    "rationales": [
      "Trigger executa lógica em eventos e não é requisito para indexar.",
      "Índices podem acelerar pesquisas ao custo de espaço e manutenção.",
      "Views materializadas podem acelerar consultas específicas, mas não sempre.",
      "Comentários não criam estruturas de acesso."
    ]
  },
  {
    "topic": "Normalização e integridade",
    "statement": "Qual chave identifica unicamente uma linha de tabela?",
    "options": [
      "Comentário SQL",
      "Índice opcional não único",
      "Chave primária",
      "Chave estrangeira em qualquer caso"
    ],
    "answer": "C",
    "explanation": "Primary key assegura identificação única.",
    "rationales": [
      "Comentários não impõem restrições.",
      "Índice não exclusivo aceita duplicatas.",
      "Primary key assegura identificação única.",
      "Uma FK pode se repetir em várias linhas e não identifica cada uma por si só."
    ]
  },
  {
    "topic": "Normalização e integridade",
    "statement": "Qual anomalia normalização pretende ajudar a reduzir?",
    "options": [
      "Latência física de todos os discos",
      "Falha de rede no switch",
      "Ausência de TLS",
      "Atualização inconsistente de dados repetidos"
    ],
    "answer": "D",
    "explanation": "Redundância pode provocar anomalias de atualização.",
    "rationales": [
      "Normalização não altera a latência física dos dispositivos.",
      "Falha de switch é questão de infraestrutura.",
      "TLS protege comunicação e é independente da normalização.",
      "Redundância pode provocar anomalias de atualização."
    ]
  },
  {
    "topic": "Modelagem relacional, chaves e normalização (aprofundamento)",
    "statement": "Em relacionamento muitos-para-muitos entre alunos e disciplinas, qual implementação relacional usual é adequada?",
    "options": [
      "Descartar a chave de aluno",
      "Uma única coluna contendo lista CSV de IDs",
      "Duplicar todos os registros de alunos na tabela disciplina",
      "Tabela de associação com FKs para ambas as entidades"
    ],
    "answer": "D",
    "explanation": "A tabela associativa representa cada par e preserva referências por chaves estrangeiras.",
    "rationales": [
      "Sem a chave do aluno, perde-se a referência à entidade.",
      "Uma lista CSV dificulta integridade referencial e consultas relacionais.",
      "Duplicar registros introduz redundância e anomalias.",
      "A tabela associativa representa cada par e preserva referências por chaves estrangeiras."
    ]
  },
  {
    "topic": "Modelagem relacional, chaves e normalização (aprofundamento)",
    "statement": "Qual restrição impede valores duplicados em determinada coluna ou combinação no SQL?",
    "options": [
      "UNIQUE",
      "ORDER BY",
      "CHECK sem expressão",
      "DEFAULT"
    ],
    "answer": "A",
    "explanation": "UNIQUE aplica restrição de unicidade; comportamentos com NULL dependem do SGBD e definição.",
    "rationales": [
      "UNIQUE aplica restrição de unicidade; comportamentos com NULL dependem do SGBD e definição.",
      "ORDER BY ordena resultados.",
      "CHECK exige expressão e restringe valores por condição, não garante unicidade entre linhas.",
      "DEFAULT fornece valor quando omitido."
    ]
  },
  {
    "topic": "Normalização e dependências funcionais",
    "statement": "Qual problema a normalização procura reduzir?",
    "options": [
      "Criptografia de dados em trânsito",
      "Falha física de disco",
      "Anomalias de atualização e redundância",
      "Perca de disponibilidade por queda de rede"
    ],
    "answer": "C",
    "explanation": "Normalização organiza dependências, diminuindo duplicação e anomalias.",
    "rationales": [
      "Criptografia em trânsito é tratada por mecanismos como TLS.",
      "Normalização não previne defeito físico de disco.",
      "Normalização organiza dependências, diminuindo duplicação e anomalias.",
      "Disponibilidade de rede exige controles de infraestrutura."
    ]
  },
  {
    "topic": "SQL e transações",
    "statement": "Qual cláusula SQL filtra linhas antes do agrupamento?",
    "options": [
      "ORDER BY",
      "HAVING",
      "WHERE",
      "LIMIT"
    ],
    "answer": "C",
    "explanation": "WHERE filtra linhas antes de GROUP BY.",
    "rationales": [
      "ORDER BY ordena os resultados.",
      "HAVING filtra grupos depois de agrupar.",
      "WHERE filtra linhas antes de GROUP BY.",
      "LIMIT restringe a quantidade de linhas retornadas."
    ]
  },
  {
    "topic": "SQL e transações",
    "statement": "Que propriedade ACID diz que a transação ocorre integralmente ou não ocorre?",
    "options": [
      "Isolamento",
      "Durabilidade",
      "Atomicidade",
      "Indexação"
    ],
    "answer": "C",
    "explanation": "Atomicidade garante tudo ou nada para a transação.",
    "rationales": [
      "Isolamento controla a interação entre transações concorrentes.",
      "Durabilidade protege efeitos já confirmados.",
      "Atomicidade garante tudo ou nada para a transação.",
      "Indexação otimiza determinados acessos e não é propriedade ACID."
    ]
  },
  {
    "topic": "SELECT, filtros e ordenação",
    "statement": "Qual cláusula SQL define ordenação do resultado?",
    "options": [
      "GROUP BY",
      "HAVING",
      "JOIN",
      "ORDER BY"
    ],
    "answer": "D",
    "explanation": "ORDER BY ordena linhas retornadas.",
    "rationales": [
      "GROUP BY reúne linhas em grupos.",
      "HAVING filtra grupos.",
      "JOIN combina linhas de fontes relacionadas.",
      "ORDER BY ordena linhas retornadas."
    ]
  },
  {
    "topic": "SELECT, filtros e ordenação",
    "statement": "Qual cláusula filtra linhas antes da agregação?",
    "options": [
      "HAVING",
      "ORDER BY",
      "LIMIT",
      "WHERE"
    ],
    "answer": "D",
    "explanation": "WHERE atua antes do agrupamento.",
    "rationales": [
      "HAVING filtra grupos após a agregação.",
      "ORDER BY ordena os resultados.",
      "LIMIT restringe a quantidade retornada.",
      "WHERE atua antes do agrupamento."
    ]
  },
  {
    "topic": "JOIN e cardinalidade",
    "statement": "Qual JOIN preserva linhas da tabela à esquerda mesmo sem correspondência?",
    "options": [
      "INNER JOIN",
      "CROSS JOIN com WHERE",
      "NATURAL INNER JOIN",
      "LEFT JOIN"
    ],
    "answer": "D",
    "explanation": "LEFT JOIN retorna linhas sem par com NULL na tabela direita.",
    "rationales": [
      "INNER JOIN exige correspondência.",
      "CROSS JOIN com WHERE não preserva necessariamente linhas sem par.",
      "NATURAL INNER JOIN associa colunas de mesmo nome e elimina linhas sem correspondência.",
      "LEFT JOIN retorna linhas sem par com NULL na tabela direita."
    ]
  },
  {
    "topic": "JOIN e cardinalidade",
    "statement": "Como relacionamentos N:N são comumente implementados em banco relacional?",
    "options": [
      "Uma única chave primária duplicada",
      "Remoção de todas as chaves estrangeiras",
      "Apenas índice de texto",
      "Tabela associativa"
    ],
    "answer": "D",
    "explanation": "Tabela intermediária possui referências às duas entidades.",
    "rationales": [
      "Uma chave primária não pode identificar várias linhas com o mesmo valor.",
      "Remover FKs prejudica integridade referencial.",
      "Índice de texto não modela os pares de entidades.",
      "Tabela intermediária possui referências às duas entidades."
    ]
  },
  {
    "topic": "GROUP BY e HAVING",
    "statement": "Qual cláusula filtra grupos depois da agregação?",
    "options": [
      "WHERE",
      "DISTINCT",
      "OFFSET",
      "HAVING"
    ],
    "answer": "D",
    "explanation": "HAVING filtra resultados agrupados.",
    "rationales": [
      "WHERE filtra linhas antes do agrupamento.",
      "DISTINCT elimina duplicatas do resultado selecionado.",
      "OFFSET descarta uma quantidade inicial de linhas do resultado.",
      "HAVING filtra resultados agrupados."
    ]
  },
  {
    "topic": "GROUP BY e HAVING",
    "statement": "Qual expressão SQL conta todas as linhas, inclusive quando alguma coluna é NULL?",
    "options": [
      "AVG(NULL)",
      "COUNT(*)",
      "COUNT(coluna_nula)",
      "SUM(NULL)"
    ],
    "answer": "B",
    "explanation": "COUNT(*) conta linhas independentemente de NULL nas colunas.",
    "rationales": [
      "AVG(NULL) não conta linhas; o resultado é nulo.",
      "COUNT(*) conta linhas independentemente de NULL nas colunas.",
      "COUNT(coluna_nula) ignora valores NULL nessa coluna.",
      "SUM(NULL) não conta linhas; o resultado é nulo."
    ]
  },
  {
    "topic": "SELECT, JOIN, GROUP BY e HAVING (aprofundamento)",
    "statement": "Qual cláusula SQL filtra grupos após uma agregação GROUP BY?",
    "options": [
      "WHERE",
      "ORDER BY",
      "HAVING",
      "FROM"
    ],
    "answer": "C",
    "explanation": "HAVING atua sobre grupos/valores agregados; WHERE filtra linhas antes do agrupamento.",
    "rationales": [
      "WHERE atua sobre linhas antes do agrupamento.",
      "ORDER BY ordena o resultado.",
      "HAVING atua sobre grupos/valores agregados; WHERE filtra linhas antes do agrupamento.",
      "FROM define as fontes de dados."
    ]
  },
  {
    "topic": "SELECT, JOIN, GROUP BY e HAVING (aprofundamento)",
    "statement": "Para incluir clientes sem pedidos em uma consulta com clientes à esquerda, qual operação JOIN costuma ser adequada?",
    "options": [
      "LEFT JOIN",
      "INNER JOIN obrigatório",
      "CROSS JOIN sem condição",
      "FULL JOIN sem necessidade de condição"
    ],
    "answer": "A",
    "explanation": "LEFT JOIN preserva linhas da tabela à esquerda e produz NULLs na direita quando não há correspondência.",
    "rationales": [
      "LEFT JOIN preserva linhas da tabela à esquerda e produz NULLs na direita quando não há correspondência.",
      "INNER JOIN elimina clientes sem pedidos.",
      "CROSS JOIN sem condição combina todos os pares, sem preservar clientes quando não há linhas à direita.",
      "FULL JOIN preserva ambos os lados, mas normalmente requer condição de junção; não é a escolha direta pedida."
    ]
  },
  {
    "topic": "Junções e agregações SQL",
    "statement": "Qual JOIN preserva todas as linhas da tabela à esquerda, mesmo sem correspondência?",
    "options": [
      "LEFT JOIN",
      "CROSS JOIN",
      "INNER JOIN",
      "SELF JOIN necessariamente"
    ],
    "answer": "A",
    "explanation": "LEFT JOIN preserva a tabela esquerda e preenche ausências com NULL.",
    "rationales": [
      "LEFT JOIN preserva a tabela esquerda e preenche ausências com NULL.",
      "CROSS JOIN produz o produto cartesiano.",
      "INNER JOIN mantém apenas linhas com correspondência.",
      "SELF JOIN combina uma tabela consigo mesma e pode usar vários tipos de junção."
    ]
  },
  {
    "topic": "Oficina: JOIN, agrupamento e contagem sem duplicar dados",
    "statement": "Em LEFT JOIN de clientes com pedidos, um cliente sem pedidos gera uma linha com p.id NULL. Qual expressão conta zero pedidos para ele?",
    "options": [
      "COUNT(*)",
      "COUNT(p.id)",
      "SUM(1)",
      "COUNT(c.id)"
    ],
    "answer": "B",
    "explanation": "COUNT(p.id) ignora NULL; as outras expressões contam a linha preservada pelo LEFT JOIN.",
    "rationales": [
      "COUNT(*) conta a linha preservada pelo LEFT JOIN, mesmo sem pedido.",
      "COUNT(p.id) ignora NULL; as outras expressões contam a linha preservada pelo LEFT JOIN.",
      "SUM(1) soma 1 para a linha preservada.",
      "COUNT(c.id) conta o identificador não nulo do cliente preservado."
    ]
  },
  {
    "topic": "Oficina: JOIN, agrupamento e contagem sem duplicar dados",
    "statement": "Para preservar todos os clientes e contar somente pedidos com valor >= 50, qual alternativa mantém a semântica do LEFT JOIN?",
    "options": [
      "Filtrar p.valor >= 50 na condição ON do LEFT JOIN",
      "Aplicar p.valor >= 50 exclusivamente em WHERE sem ressalvas",
      "Eliminar a cláusula GROUP BY",
      "Trocar LEFT JOIN por INNER JOIN necessariamente"
    ],
    "answer": "A",
    "explanation": "Filtrar no ON restringe pares do JOIN preservando clientes; WHERE sobre p.valor pode eliminar linhas sem correspondência.",
    "rationales": [
      "Filtrar no ON restringe pares do JOIN preservando clientes; WHERE sobre p.valor pode eliminar linhas sem correspondência.",
      "WHERE aplicado a p.valor elimina as linhas preenchidas com NULL, se não houver ressalva.",
      "Remover GROUP BY não resolve a preservação de clientes nem permite a contagem por cliente na forma usual.",
      "INNER JOIN elimina clientes sem pedidos correspondentes."
    ]
  },
  {
    "topic": "Transações ACID e isolamento",
    "statement": "Qual propriedade ACID trata de efeitos completos ou nenhum efeito?",
    "options": [
      "Durabilidade",
      "Consistência apenas",
      "Atomicidade",
      "Isolamento"
    ],
    "answer": "C",
    "explanation": "Atomicidade implementa tudo ou nada.",
    "rationales": [
      "Durabilidade preserva alterações confirmadas.",
      "Consistência exige respeito às regras e restrições aplicáveis.",
      "Atomicidade implementa tudo ou nada.",
      "Isolamento trata interferência entre transações."
    ]
  },
  {
    "topic": "Transações ACID e isolamento",
    "statement": "Qual fenômeno se relaciona a leitura de dados não confirmados por outra transação?",
    "options": [
      "DDL rollback sempre",
      "Dirty read",
      "Backup lógico",
      "Dead letter queue"
    ],
    "answer": "B",
    "explanation": "Leitura suja é exposição de alteração ainda não confirmada.",
    "rationales": [
      "DDL e rollback têm comportamento dependente do SGBD; não nomeiam essa anomalia.",
      "Leitura suja é exposição de alteração ainda não confirmada.",
      "Backup lógico exporta conteúdo ou estrutura para recuperação.",
      "Dead letter queue recebe mensagens que não puderam ser processadas, não descreve leitura concorrente."
    ]
  },
  {
    "topic": "ACID, isolamento, concorrência e índices (aprofundamento)",
    "statement": "Qual propriedade ACID assegura comportamento tudo-ou-nada de uma transação?",
    "options": [
      "Consistência de aplicação exclusivamente",
      "Isolamento",
      "Durabilidade",
      "Atomicidade"
    ],
    "answer": "D",
    "explanation": "Atomicidade exige que efeitos da transação sejam confirmados juntos ou desfeitos.",
    "rationales": [
      "Consistência trata invariantes e regras que o banco deve preservar.",
      "Isolamento controla visibilidade e interações concorrentes.",
      "Durabilidade protege alterações confirmadas.",
      "Atomicidade exige que efeitos da transação sejam confirmados juntos ou desfeitos."
    ]
  },
  {
    "topic": "ACID, isolamento, concorrência e índices (aprofundamento)",
    "statement": "Qual afirmação sobre índices B-tree é geralmente correta?",
    "options": [
      "Substituem chave estrangeira por padrão",
      "Sempre tornam qualquer consulta mais rápida",
      "Eliminam necessidade de otimização de consultas",
      "Podem acelerar buscas seletivas, com custo adicional de escrita"
    ],
    "answer": "D",
    "explanation": "Índices acrescentam estruturas mantidas nas escritas e auxiliam certos acessos; não são aceleradores universais.",
    "rationales": [
      "Índices comuns não substituem restrições de integridade referencial.",
      "Índices podem ser ignorados pelo otimizador e acrescentam custo de manutenção.",
      "Planos, seletividade e estatísticas ainda precisam ser avaliados.",
      "Índices acrescentam estruturas mantidas nas escritas e auxiliam certos acessos; não são aceleradores universais."
    ]
  },
  {
    "topic": "ACID e isolamento transacional",
    "statement": "Qual propriedade ACID exige que alterações confirmadas sobrevivam a falhas cobertas pelas garantias de persistência?",
    "options": [
      "Durabilidade",
      "Normalização",
      "Atomicidade",
      "Isolamento"
    ],
    "answer": "A",
    "explanation": "Durabilidade protege as alterações após commit.",
    "rationales": [
      "Durabilidade protege as alterações após commit.",
      "Normalização organiza dependências entre atributos.",
      "Atomicidade exige tudo ou nada.",
      "Isolamento controla interações entre transações."
    ]
  },
  {
    "topic": "Oficina: Transações concorrentes, isolamento e consistência",
    "statement": "Duas transações leem saldo=1 e tentam vender o mesmo item. Qual medida reduz risco de aceitar vendas incompatíveis com o estoque?",
    "options": [
      "Atualização atômica condicionada e verificação das linhas alteradas",
      "Executar apenas SELECT antes das vendas sem validação posterior",
      "Criar índice em coluna de nome do cliente e ignorar concorrência",
      "Retirar toda restrição de integridade da tabela"
    ],
    "answer": "A",
    "explanation": "Update condicionado ao saldo e verificação de sucesso reduz inconsistência entre leitura e escrita.",
    "rationales": [
      "Update condicionado ao saldo e verificação de sucesso reduz inconsistência entre leitura e escrita.",
      "SELECT sem proteção ou validação posterior deixa uma janela para concorrência.",
      "Índice de nome não impede que duas vendas disputem o mesmo saldo.",
      "Retirar restrições de integridade aumenta o risco de inconsistência."
    ]
  },
  {
    "topic": "Oficina: Transações concorrentes, isolamento e consistência",
    "statement": "Qual afirmação sobre EXPLAIN ANALYZE em PostgreSQL está correta?",
    "options": [
      "Nunca executa o comando descrito",
      "Garante plano idêntico em todas as execuções futuras",
      "Executa o comando e coleta informações de execução; requer cuidado com comandos que alteram dados",
      "É equivalente ao comando ROLLBACK obrigatório"
    ],
    "answer": "C",
    "explanation": "EXPLAIN ANALYZE executa a operação e coleta estatísticas, inclusive quando o comando é modificador de dados.",
    "rationales": [
      "Com ANALYZE, o PostgreSQL executa de fato o comando.",
      "Planos podem mudar com dados, estatísticas e configurações.",
      "EXPLAIN ANALYZE executa a operação e coleta estatísticas, inclusive quando o comando é modificador de dados.",
      "EXPLAIN ANALYZE não implica rollback automático."
    ]
  },
  {
    "topic": "Índices e planos de execução",
    "statement": "Qual é um custo potencial de índices em tabelas?",
    "options": [
      "Manutenção adicional em escritas",
      "Eliminação de todo consumo de disco",
      "Impossibilidade de SELECT",
      "Desativação de transações"
    ],
    "answer": "A",
    "explanation": "Escritas precisam manter estruturas de índices.",
    "rationales": [
      "Escritas precisam manter estruturas de índices.",
      "Índices ocupam espaço adicional.",
      "SELECT continua possível, com ou sem índice.",
      "Índices não desativam transações."
    ]
  },
  {
    "topic": "Índices e planos de execução",
    "statement": "Qual ferramenta auxilia a inspecionar plano de execução SQL?",
    "options": [
      "INSERT",
      "EXPLAIN",
      "COMMIT",
      "GRANT"
    ],
    "answer": "B",
    "explanation": "EXPLAIN apresenta estratégia de execução ou estimativa de plano.",
    "rationales": [
      "INSERT insere linhas.",
      "EXPLAIN apresenta estratégia de execução ou estimativa de plano.",
      "COMMIT confirma a transação.",
      "GRANT atribui privilégios."
    ]
  },
  {
    "topic": "Segurança SQL e permissões",
    "statement": "Qual comando SQL geralmente concede privilégios?",
    "options": [
      "ROLLBACK",
      "EXPLAIN",
      "GRANT",
      "SELECT"
    ],
    "answer": "C",
    "explanation": "GRANT concede direitos conforme SGBD e escopo.",
    "rationales": [
      "ROLLBACK desfaz alterações ainda não confirmadas no escopo da transação.",
      "EXPLAIN inspeciona a estratégia de execução.",
      "GRANT concede direitos conforme SGBD e escopo.",
      "SELECT consulta dados conforme os privilégios existentes."
    ]
  },
  {
    "topic": "Segurança SQL e permissões",
    "statement": "Qual medida reduz impacto de comprometimento de conta de aplicação?",
    "options": [
      "Acesso sem autenticação",
      "Privilégio mínimo",
      "Conta administrativa compartilhada",
      "Senha hardcoded no Git"
    ],
    "answer": "B",
    "explanation": "Permissões limitadas contêm ações possíveis.",
    "rationales": [
      "Sem autenticação fica mais difícil controlar identidades.",
      "Permissões limitadas contêm ações possíveis.",
      "Conta administrativa compartilhada amplia impacto e reduz rastreabilidade.",
      "Senha no código versionado pode expor credenciais."
    ]
  },
  {
    "topic": "Backup e recuperação em bancos",
    "statement": "Qual sigla representa recuperação até um instante específico?",
    "options": [
      "TTL",
      "MTU",
      "PITR",
      "NAT"
    ],
    "answer": "C",
    "explanation": "Point-in-Time Recovery restaura até ponto no tempo.",
    "rationales": [
      "TTL indica tempo de vida de dados ou pacotes em outros contextos.",
      "MTU limita tamanho de unidade de transmissão em um enlace.",
      "Point-in-Time Recovery restaura até ponto no tempo.",
      "NAT traduz endereços de rede."
    ]
  },
  {
    "topic": "Backup e recuperação em bancos",
    "statement": "Qual é o melhor sinal de que backup de banco é recuperável?",
    "options": [
      "Registro de agendamento sem conferência",
      "Teste de restauração bem-sucedido",
      "Existência de arquivo com extensão .bak",
      "Nome de pasta backup"
    ],
    "answer": "B",
    "explanation": "Restaurar de fato valida a estratégia.",
    "rationales": [
      "Agendamento indica intenção, não restauração bem-sucedida.",
      "Restaurar de fato valida a estratégia.",
      "Extensão do arquivo não comprova integridade nem recuperabilidade.",
      "Nome de pasta não demonstra conteúdo válido."
    ]
  },
  {
    "topic": "Índices, B-tree e custo de consulta",
    "statement": "Qual ferramenta PostgreSQL permite inspecionar plano de execução estimado?",
    "options": [
      "GRANT",
      "VACUUM FULL exclusivamente",
      "COMMIT",
      "EXPLAIN"
    ],
    "answer": "D",
    "explanation": "EXPLAIN exibe estimativas e passos do plano escolhido.",
    "rationales": [
      "GRANT concede privilégios.",
      "VACUUM FULL reescreve a tabela para recuperar espaço, não exibe o plano de consulta.",
      "COMMIT confirma uma transação.",
      "EXPLAIN exibe estimativas e passos do plano escolhido."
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
            or row["subject"]!=SUBJECT or row["statement"]!=q["statement"] or loads(row["options"],[])!=q["options"]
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

def seed_editorial_v56_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
