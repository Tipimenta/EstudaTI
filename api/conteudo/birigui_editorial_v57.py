"""Revisão editorial V57: comentários individuais das questões originais de engenharia de software.
Preserva enunciado, alternativas, gabarito, identidade e respostas existentes.
"""
from db import tx, now, dumps, loads, fingerprint

KEY="content_birigui_editorial_v57"
SUBJECT="Engenharia de Software"
ROWS=[
  {
    "topic": "Requisitos, testes e versionamento",
    "statement": "“O sistema deve responder em até 2 segundos” é requisito:",
    "options": [
      "Funcional",
      "Não funcional",
      "De domínio somente",
      "De interface gráfica somente"
    ],
    "answer": "B",
    "explanation": "Desempenho é qualidade não funcional.",
    "rationales": [
      "Não descreve uma função oferecida, mas seu tempo de resposta.",
      "Desempenho é qualidade não funcional.",
      "Uma regra de domínio descreve restrição do contexto de negócio; o enunciado especifica desempenho.",
      "Tempo de resposta não está limitado à interface gráfica."
    ]
  },
  {
    "topic": "Requisitos, testes e versionamento",
    "statement": "Qual teste avalia a interação entre módulos distintos?",
    "options": [
      "Teste unitário",
      "Teste de integração",
      "Teste de sintaxe",
      "Teste de estilo"
    ],
    "answer": "B",
    "explanation": "Integração valida o funcionamento entre componentes.",
    "rationales": [
      "Teste unitário verifica unidades individualmente.",
      "Integração valida o funcionamento entre componentes.",
      "Sintaxe trata estrutura válida do código, não integração entre módulos.",
      "Estilo trata convenções de escrita de código."
    ]
  },
  {
    "topic": "Requisitos funcionais e não funcionais",
    "statement": "\"A API deve responder em até 500 ms\" é requisito:",
    "options": [
      "Não requisito",
      "De banco de dados exclusivamente",
      "Não funcional de desempenho",
      "Funcional de emissão de boleto"
    ],
    "answer": "C",
    "explanation": "Limite de latência expressa qualidade de serviço.",
    "rationales": [
      "O limite é uma exigência verificável, portanto é requisito.",
      "O tempo de resposta da API inclui outros componentes além do banco.",
      "Limite de latência expressa qualidade de serviço.",
      "Não descreve emissão de boleto nem outra funcionalidade."
    ]
  },
  {
    "topic": "Requisitos funcionais e não funcionais",
    "statement": "Qual característica favorece teste de requisitos?",
    "options": [
      "Critério mensurável de aceitação",
      "Texto sem critério objetivo",
      "Ambiguidade intencional",
      "Ausência de rastreabilidade"
    ],
    "answer": "A",
    "explanation": "Requisito testável contém critérios verificáveis.",
    "rationales": [
      "Requisito testável contém critérios verificáveis.",
      "Sem critério objetivo, fica difícil definir aprovação.",
      "Ambiguidade permite interpretações incompatíveis.",
      "Rastreabilidade ajuda a relacionar requisitos e evidências de teste."
    ]
  },
  {
    "topic": "UML e modelagem",
    "statement": "Qual diagrama UML enfatiza troca de mensagens ao longo do tempo?",
    "options": [
      "Diagrama de sequência",
      "Diagrama de classes",
      "Diagrama de implantação",
      "Diagrama de componentes"
    ],
    "answer": "A",
    "explanation": "Sequência representa ordem temporal de interações.",
    "rationales": [
      "Sequência representa ordem temporal de interações.",
      "Classes descreve estrutura estática de tipos e relações.",
      "Implantação representa infraestrutura e distribuição de artefatos.",
      "Componentes descreve organização estrutural e interfaces de componentes."
    ]
  },
  {
    "topic": "UML e modelagem",
    "statement": "Qual diagrama representa atores e objetivos de interação com sistema?",
    "options": [
      "Atividade exclusivamente",
      "Pacotes exclusivamente",
      "Casos de uso",
      "Classes"
    ],
    "answer": "C",
    "explanation": "Use case modela serviços percebidos por atores.",
    "rationales": [
      "Atividade descreve fluxo de ações; não é a representação específica de atores e objetivos.",
      "Pacotes agrupam elementos de modelo.",
      "Use case modela serviços percebidos por atores.",
      "Classes descreve estrutura de objetos e relações entre tipos."
    ]
  },
  {
    "topic": "Requisitos, histórias de usuário e modelagem (aprofundamento)",
    "statement": "Qual é um exemplo bem especificado de requisito não funcional?",
    "options": [
      "A recepção poderá cadastrar pacientes",
      "O sistema permitirá criar agendamentos",
      "95% das requisições devem responder em até 2 segundos na carga definida",
      "O usuário poderá alterar sua senha"
    ],
    "answer": "C",
    "explanation": "Tempo de resposta mensurável com condições de carga caracteriza requisito de qualidade/performance.",
    "rationales": [
      "Cadastrar pacientes descreve função oferecida.",
      "Criar agendamentos é uma capacidade funcional.",
      "Tempo de resposta mensurável com condições de carga caracteriza requisito de qualidade/performance.",
      "Alterar senha é comportamento funcional."
    ]
  },
  {
    "topic": "Requisitos, histórias de usuário e modelagem (aprofundamento)",
    "statement": "Qual artefato liga requisitos a testes e auxilia análise de impacto de mudanças?",
    "options": [
      "Matriz de rastreabilidade",
      "Log de acesso sem relação com requisito",
      "Somente arquivo de cores CSS",
      "Tabela de usuários sem vínculo"
    ],
    "answer": "A",
    "explanation": "Rastreabilidade conecta origem, implementação e validação dos requisitos.",
    "rationales": [
      "Rastreabilidade conecta origem, implementação e validação dos requisitos.",
      "Um log isolado não estabelece correspondência entre requisitos e testes.",
      "CSS define apresentação e não registra a cadeia de rastreabilidade.",
      "Cadastro de usuários sem vínculos não comprova cobertura dos requisitos."
    ]
  },
  {
    "topic": "Oficina: Histórias de usuário, critérios de aceite e testes",
    "statement": "Qual requisito é mais verificável em teste de desempenho?",
    "options": [
      "O sistema deve ser moderno e rápido",
      "A aplicação terá ótima performance sempre",
      "95% das respostas em até 2 s sob carga e ambiente definidos",
      "O banco deve funcionar sem qualquer requisito mensurável"
    ],
    "answer": "C",
    "explanation": "Um alvo mensurável com condições declaradas permite verificar resultado de teste.",
    "rationales": [
      "Moderno e rápido são termos subjetivos sem limiar.",
      "Ótima performance não define medida ou condição verificável.",
      "Um alvo mensurável com condições declaradas permite verificar resultado de teste.",
      "Sem métrica, não há critério objetivo de aprovação."
    ]
  },
  {
    "topic": "Oficina: Histórias de usuário, critérios de aceite e testes",
    "statement": "Em um teste de integração, qual situação representa o alvo mais típico?",
    "options": [
      "Verificar fluxo entre API e banco de dados",
      "Verificar ortografia do manual sem executar sistema",
      "Verificar apenas sintaxe de uma variável isolada",
      "Verificar exclusivamente um ícone sem dependências"
    ],
    "answer": "A",
    "explanation": "Integração avalia interações entre componentes, como API e persistência.",
    "rationales": [
      "Integração avalia interações entre componentes, como API e persistência.",
      "Revisão ortográfica não testa interação de componentes.",
      "Sintaxe isolada não demonstra comunicação entre módulos.",
      "Um ícone sem dependências não testa integração."
    ]
  },
  {
    "topic": "API REST e controle de versão",
    "statement": "Qual método HTTP é normalmente usado para consultar um recurso?",
    "options": [
      "POST",
      "PATCH",
      "GET",
      "DELETE"
    ],
    "answer": "C",
    "explanation": "GET é usado para obter representações de recursos.",
    "rationales": [
      "POST solicita processamento, frequentemente criação, não é o método usual de leitura.",
      "PATCH solicita alteração parcial.",
      "GET é usado para obter representações de recursos.",
      "DELETE solicita remoção do vínculo do recurso."
    ]
  },
  {
    "topic": "API REST e controle de versão",
    "statement": "Em Git, qual comando registra mudanças previamente adicionadas ao índice?",
    "options": [
      "git commit",
      "git status",
      "git branch",
      "git fetch"
    ],
    "answer": "A",
    "explanation": "git commit cria um registro com alterações staged.",
    "rationales": [
      "git commit cria um registro com alterações staged.",
      "Status informa estado da árvore de trabalho e do índice.",
      "Branch gerencia ou lista referências de ramos.",
      "Fetch obtém objetos e referências remotas sem registrar alterações locais staged."
    ]
  },
  {
    "topic": "REST: recursos e métodos HTTP",
    "statement": "Qual método HTTP é mais indicado para atualização parcial de recurso?",
    "options": [
      "PATCH",
      "GET",
      "HEAD",
      "OPTIONS"
    ],
    "answer": "A",
    "explanation": "PATCH aplica alterações parciais a representação.",
    "rationales": [
      "PATCH aplica alterações parciais a representação.",
      "GET obtém representação, sem solicitar alteração.",
      "HEAD consulta metadados sem corpo da resposta.",
      "OPTIONS consulta opções de comunicação aceitas."
    ]
  },
  {
    "topic": "REST: recursos e métodos HTTP",
    "statement": "Qual método é considerado seguro pela semântica HTTP?",
    "options": [
      "POST",
      "GET",
      "DELETE",
      "PATCH"
    ],
    "answer": "B",
    "explanation": "GET não deveria provocar mudança de estado solicitada pelo cliente.",
    "rationales": [
      "POST pode solicitar processamento com alteração de estado.",
      "GET não deveria provocar mudança de estado solicitada pelo cliente.",
      "DELETE solicita remoção, portanto não é seguro na semântica HTTP.",
      "PATCH solicita modificação parcial e não é seguro."
    ]
  },
  {
    "topic": "API: autenticação e autorização",
    "statement": "Qual processo determina se usuário pode executar ação?",
    "options": [
      "Compressão TLS",
      "Autorização",
      "Autenticação",
      "Resolução DNS"
    ],
    "answer": "B",
    "explanation": "Autorização checa permissões.",
    "rationales": [
      "Compressão não determina permissões de usuário.",
      "Autorização checa permissões.",
      "Autenticação verifica identidade; não decide por si só todas as ações permitidas.",
      "DNS resolve nomes e não autoriza operações da aplicação."
    ]
  },
  {
    "topic": "API: autenticação e autorização",
    "statement": "Qual atributo impede leitura de cookie por JavaScript de página?",
    "options": [
      "Domain",
      "Path",
      "HttpOnly",
      "SameSite exclusivamente"
    ],
    "answer": "C",
    "explanation": "HttpOnly restringe acesso via document.cookie.",
    "rationales": [
      "Domain delimita hosts que podem receber o cookie.",
      "Path delimita caminhos associados ao envio do cookie.",
      "HttpOnly restringe acesso via document.cookie.",
      "SameSite limita envio em contextos entre sites, mas não bloqueia por si só leitura via JavaScript."
    ]
  },
  {
    "topic": "REST, HTTP, APIs e autenticação web (aprofundamento)",
    "statement": "Qual método HTTP é geralmente seguro e idempotente segundo a semântica HTTP?",
    "options": [
      "POST",
      "GET",
      "CONNECT",
      "PATCH necessariamente"
    ],
    "answer": "B",
    "explanation": "GET não deve solicitar mudança no estado da aplicação e é definido como seguro/idempotente.",
    "rationales": [
      "POST não é definido como seguro nem necessariamente idempotente.",
      "GET não deve solicitar mudança no estado da aplicação e é definido como seguro/idempotente.",
      "CONNECT estabelece túnel, não é definido como método seguro e idempotente.",
      "PATCH pode ser implementado de forma idempotente, mas não possui essas garantias gerais."
    ]
  },
  {
    "topic": "REST, HTTP, APIs e autenticação web (aprofundamento)",
    "statement": "Um usuário autenticado tenta acessar recurso para o qual não tem autorização. Qual status é normalmente adequado?",
    "options": [
      "201 Created",
      "100 Continue",
      "403 Forbidden",
      "304 Not Modified"
    ],
    "answer": "C",
    "explanation": "403 expressa recusa de autorização; 401 se relaciona a autenticação, conforme contexto.",
    "rationales": [
      "201 indica criação de recurso.",
      "100 é resposta informativa que permite continuar a requisição.",
      "403 expressa recusa de autorização; 401 se relaciona a autenticação, conforme contexto.",
      "304 informa que a representação armazenada ainda pode ser usada após validação condicional."
    ]
  },
  {
    "topic": "APIs REST, idempotência e HTTP",
    "statement": "Qual método HTTP costuma ser idempotente ao substituir um recurso com mesma representação?",
    "options": [
      "POST genérico",
      "PUT",
      "CONNECT",
      "PATCH em qualquer implementação"
    ],
    "answer": "B",
    "explanation": "PUT é definido como idempotente em sua semântica.",
    "rationales": [
      "POST genérico não possui garantia semântica de idempotência.",
      "PUT é definido como idempotente em sua semântica.",
      "CONNECT estabelece túnel e não é o método indicado para substituição de recurso.",
      "PATCH pode ser idempotente dependendo do contrato, mas não em qualquer implementação."
    ]
  },
  {
    "topic": "Oficina: API HTTP: contratos, idempotência e falhas",
    "statement": "Ao repetir duas vezes o mesmo POST para criar agendamento, o que é correto afirmar?",
    "options": [
      "POST é sempre idempotente por definição da RFC",
      "A segunda solicitação será convertida automaticamente em GET",
      "O status 201 impede qualquer repetição de rede",
      "A semântica de POST não garante por si só ausência de criação duplicada"
    ],
    "answer": "D",
    "explanation": "POST não tem idempotência garantida; a aplicação deve tratar repetição conforme seu contrato.",
    "rationales": [
      "POST não é definido pela semântica HTTP como idempotente.",
      "O protocolo não converte automaticamente a segunda solicitação em GET.",
      "201 informa criação; não impede reenvios nem duplicações.",
      "POST não tem idempotência garantida; a aplicação deve tratar repetição conforme seu contrato."
    ]
  },
  {
    "topic": "Oficina: API HTTP: contratos, idempotência e falhas",
    "statement": "Um usuário autenticado tenta ação para a qual não possui autorização. Qual código HTTP geralmente descreve melhor a recusa?",
    "options": [
      "201 Created",
      "403 Forbidden",
      "301 Moved Permanently",
      "204 No Content"
    ],
    "answer": "B",
    "explanation": "403 expressa recusa de satisfazer requisição no contexto; 401 está ligado a autenticação.",
    "rationales": [
      "201 indica criação bem-sucedida.",
      "403 expressa recusa de satisfazer requisição no contexto; 401 está ligado a autenticação.",
      "301 indica redirecionamento permanente.",
      "204 indica sucesso sem conteúdo, não recusa."
    ]
  },
  {
    "topic": "Testes: unidade, integração e aceitação",
    "statement": "Qual teste verifica cooperação entre API e banco de dados?",
    "options": [
      "Estético",
      "De ortografia",
      "Integração",
      "Unitário isolado"
    ],
    "answer": "C",
    "explanation": "Integração valida interação entre componentes.",
    "rationales": [
      "Avaliação estética não verifica a comunicação com o banco.",
      "Ortografia não verifica persistência ou troca de dados.",
      "Integração valida interação entre componentes.",
      "Teste unitário isolado pode substituir dependências e não verificar a integração real."
    ]
  },
  {
    "topic": "Testes: unidade, integração e aceitação",
    "statement": "Qual afirmação sobre cobertura de testes é correta?",
    "options": [
      "Cobertura mede satisfação do usuário",
      "Cobertura elevada não garante inexistência de bugs",
      "100% de cobertura prova software correto",
      "Cobertura dispensa teste exploratório"
    ],
    "answer": "B",
    "explanation": "Cobertura é métrica de execução e precisa de avaliação de qualidade.",
    "rationales": [
      "Cobertura mede elementos executados pelos testes, não satisfação.",
      "Cobertura é métrica de execução e precisa de avaliação de qualidade.",
      "Executar todos os elementos medidos não verifica todas as entradas, caminhos ou regras.",
      "Testes exploratórios podem revelar defeitos que a métrica não identifica."
    ]
  },
  {
    "topic": "Git: commits, branches e merges",
    "statement": "Qual comando cria um registro de mudanças staged no Git?",
    "options": [
      "git log",
      "git diff",
      "git commit",
      "git status"
    ],
    "answer": "C",
    "explanation": "Commit registra alterações preparadas para o índice.",
    "rationales": [
      "Log exibe histórico de commits.",
      "Diff apresenta diferenças entre estados.",
      "Commit registra alterações preparadas para o índice.",
      "Status mostra alterações e arquivos preparados."
    ]
  },
  {
    "topic": "Git: commits, branches e merges",
    "statement": "Qual comando usualmente integra branch no ramo atual por merge?",
    "options": [
      "git merge",
      "git init",
      "git clone",
      "git show"
    ],
    "answer": "A",
    "explanation": "git merge incorpora histórico de outro ramo.",
    "rationales": [
      "git merge incorpora histórico de outro ramo.",
      "Init cria ou inicializa um repositório.",
      "Clone copia um repositório para outro local.",
      "Show exibe informações de objetos, como commits."
    ]
  },
  {
    "topic": "CI/CD e análise de código",
    "statement": "Qual é objetivo comum de CI?",
    "options": [
      "Eliminar necessidade de versionamento",
      "Proibir testes",
      "Substituir configuração de ambiente",
      "Executar validações frequentes automaticamente"
    ],
    "answer": "D",
    "explanation": "CI integra e valida alterações regularmente.",
    "rationales": [
      "CI depende de integrar alterações versionadas regularmente.",
      "Testes automatizados são parte típica da integração contínua.",
      "Ambientes ainda precisam de configuração consistente.",
      "CI integra e valida alterações regularmente."
    ]
  },
  {
    "topic": "CI/CD e análise de código",
    "statement": "Qual etapa detecta quebra de build TypeScript?",
    "options": [
      "Consulta de DNS somente",
      "Compilação/verificação de tipos",
      "Pagamento de fatura",
      "Exportação de banco"
    ],
    "answer": "B",
    "explanation": "Build e checagem de tipos identificam inconsistências estáticas.",
    "rationales": [
      "DNS não verifica tipos do programa.",
      "Build e checagem de tipos identificam inconsistências estáticas.",
      "Fatura não valida código TypeScript.",
      "Exportar dados não verifica compilação nem tipos."
    ]
  },
  {
    "topic": "Testes, Git, CI/CD e qualidade (aprofundamento)",
    "statement": "Qual teste costuma validar a interação entre API e banco de dados real de teste?",
    "options": [
      "Teste ortográfico de comentário",
      "Teste visual de cor",
      "Somente teste unitário totalmente isolado",
      "Teste de integração"
    ],
    "answer": "D",
    "explanation": "Integração observa interação entre componentes e contratos reais.",
    "rationales": [
      "Ortografia não verifica interação executável com a persistência.",
      "Cores não verificam o contrato de comunicação.",
      "Teste isolado pode usar substitutos para o banco e não comprovar integração real.",
      "Integração observa interação entre componentes e contratos reais."
    ]
  },
  {
    "topic": "Testes, Git, CI/CD e qualidade (aprofundamento)",
    "statement": "O que uma cobertura de testes de 100% garante?",
    "options": [
      "Ausência de todos os bugs possíveis",
      "Somente que a métrica de cobertura adotada foi atingida",
      "Que o software satisfaz todas as necessidades",
      "Ausência de vulnerabilidades de negócio"
    ],
    "answer": "B",
    "explanation": "Cobertura mede execução de artefatos de código, não qualidade suficiente ou ausência de defeitos.",
    "rationales": [
      "A métrica não prova correção para todos os dados e estados possíveis.",
      "Cobertura mede execução de artefatos de código, não qualidade suficiente ou ausência de defeitos.",
      "Atendimento a necessidades exige validar requisitos, não só execução de código.",
      "Falhas de autorização ou lógica de negócio podem existir mesmo com cobertura alta."
    ]
  },
  {
    "topic": "Testes: unidade, integração e sistema",
    "statement": "Qual tipo de teste é mais diretamente voltado à interação entre componentes?",
    "options": [
      "Teste de integração",
      "Teste unitário isolado",
      "Inspeção de código sem execução",
      "Teste exclusivamente de interface visual"
    ],
    "answer": "A",
    "explanation": "Integração verifica contratos e comunicação entre partes.",
    "rationales": [
      "Integração verifica contratos e comunicação entre partes.",
      "Teste unitário isolado verifica uma unidade com dependências controladas.",
      "Inspeção sem execução é análise estática.",
      "Verificação visual isolada não examina a comunicação entre componentes."
    ]
  },
  {
    "topic": "Git: commit, branch e merge",
    "statement": "Qual comando publica commits locais em repositório remoto configurado?",
    "options": [
      "git diff",
      "git status",
      "git push",
      "git log"
    ],
    "answer": "C",
    "explanation": "Push envia commits e referências conforme configuração.",
    "rationales": [
      "Diff mostra diferenças locais ou entre referências.",
      "Status informa o estado do repositório.",
      "Push envia commits e referências conforme configuração.",
      "Log exibe o histórico de commits."
    ]
  },
  {
    "topic": "Complexidade e estruturas de dados",
    "statement": "Qual a ordem típica da busca binária em arranjo ordenado?",
    "options": [
      "O(n!)",
      "O(2^n)",
      "O(log n)",
      "O(n²)"
    ],
    "answer": "C",
    "explanation": "A cada etapa é reduzida aproximadamente metade das possibilidades.",
    "rationales": [
      "Fatorial cresce muito mais rapidamente do que o número de reduções pela metade.",
      "Exponencial caracteriza crescimento, não o número logarítmico de divisões do espaço de busca.",
      "A cada etapa é reduzida aproximadamente metade das possibilidades.",
      "Quadrático não corresponde ao descarte de aproximadamente metade a cada passo."
    ]
  },
  {
    "topic": "Complexidade e estruturas de dados",
    "statement": "Qual estrutura segue FIFO?",
    "options": [
      "Conjunto sem ordem",
      "Fila",
      "Pilha",
      "Árvore binária obrigatoriamente"
    ],
    "answer": "B",
    "explanation": "First In, First Out descreve fila.",
    "rationales": [
      "Conjunto sem ordem não garante retirada na ordem de chegada.",
      "First In, First Out descreve fila.",
      "Pilha segue LIFO, último a entrar, primeiro a sair.",
      "Árvore binária organiza relações hierárquicas, não garante FIFO por si só."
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

def seed_editorial_v57_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
