"""Prática V25: aplicação de engenharia de software em dez tópicos de baixa cobertura."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v25 (engenharia de software e APIs)"
CASES=[
  [
    "API REST e controle de versão",
    "Duas versões de uma API precisam coexistir porque clientes antigos ainda utilizam campos que serão removidos. Qual abordagem reduz o risco de quebra?",
    [
      [
        "Disponibilizar uma versão identificável da interface e manter a anterior durante a transição",
        "Versionar o contrato e definir transição permite que clientes migrem de modo planejado."
      ],
      [
        "Remover os campos imediatamente sem avisar",
        "Remoção imediata pode interromper clientes existentes."
      ],
      [
        "Alterar apenas a senha do banco",
        "Senha não resolve incompatibilidade de contrato."
      ],
      [
        "Usar o mesmo contrato incompatível e omitir documentação",
        "Um contrato incompatível sem comunicação aumenta o risco de quebra."
      ]
    ]
  ],
  [
    "API REST e controle de versão",
    "Uma equipe utiliza Git para implementar uma alteração na API sem interromper a linha principal. Qual procedimento é adequado?",
    [
      [
        "Criar uma branch, registrar commits, revisar a alteração e integrá-la após testes",
        "A branch isola mudanças e os commits preservam histórico; revisão e testes antecedem integração."
      ],
      [
        "Apagar o histórico da linha principal",
        "Apagar histórico prejudica rastreabilidade."
      ],
      [
        "Enviar arquivos alterados diretamente sem controle de versão",
        "Arquivos soltos não preservam controle da alteração."
      ],
      [
        "Usar tags para substituir a revisão do código",
        "Tags identificam versões, mas não substituem revisão."
      ]
    ]
  ],
  [
    "API REST e controle de versão",
    "A versão atual de uma API devolve um campo obrigatório de texto. A nova versão pretende devolvê-lo como objeto. Qual avaliação é correta?",
    [
      [
        "É potencialmente incompatível com clientes que esperam texto",
        "A mudança do tipo altera o contrato esperado pelos consumidores."
      ],
      [
        "É necessariamente compatível porque o nome do campo não mudou",
        "O tipo também faz parte do contrato."
      ],
      [
        "Só afeta o servidor de banco de dados",
        "A alteração afeta consumidores da API."
      ],
      [
        "A alteração nunca precisa de teste de integração",
        "Testes ajudam a identificar quebra de contrato."
      ]
    ]
  ],
  [
    "API: autenticação e autorização",
    "Uma API identifica corretamente o usuário, mas permite que ele leia registros pertencentes a outra conta sem permissão. Qual controle falhou?",
    [
      [
        "Autorização no nível do objeto",
        "A identidade foi confirmada, mas não se verificou se ela podia acessar aquele registro."
      ],
      [
        "Autenticação exclusivamente",
        "O cenário informa autenticação bem-sucedida."
      ],
      [
        "Resolução DNS",
        "DNS resolve nomes."
      ],
      [
        "Compactação HTTP",
        "Compactação não controla permissão."
      ]
    ]
  ],
  [
    "API: autenticação e autorização",
    "Um usuário acessa um serviço com token de acesso expirado. Qual resposta HTTP é geralmente apropriada quando faltam credenciais válidas?",
    [
      [
        "401 Unauthorized",
        "401 indica ausência de credenciais de autenticação válidas."
      ],
      [
        "403 Forbidden obrigatoriamente",
        "403 é apropriado quando o servidor recusa a operação, por exemplo por autorização insuficiente; não é obrigatório para token expirado."
      ],
      [
        "201 Created",
        "201 indica criação."
      ],
      [
        "204 No Content",
        "204 indica sucesso sem corpo."
      ]
    ]
  ],
  [
    "API: autenticação e autorização",
    "Uma API oferece permissões específicas de leitura e escrita. Um cliente que apenas consulta informações deve receber qual acesso?",
    [
      [
        "Escopo de leitura necessário à sua finalidade",
        "O menor privilégio limita permissões às operações necessárias."
      ],
      [
        "Escopo administrativo global",
        "Administração global é excessiva."
      ],
      [
        "Escopo de escrita permanente",
        "Escrita não é necessária para consulta."
      ],
      [
        "Acesso irrestrito a todos os recursos",
        "Acesso irrestrito aumenta a superfície de risco."
      ]
    ]
  ],
  [
    "CI/CD e análise de código",
    "A equipe deseja verificar automaticamente cada alteração proposta antes da integração à branch principal. Qual prática atende a esse objetivo?",
    [
      [
        "Executar pipeline de integração contínua com compilação e testes",
        "CI fornece retorno frequente sobre compilação, integração e testes."
      ],
      [
        "Aguardar a publicação manual para começar a testar",
        "Detectar erros apenas após publicar aumenta o impacto."
      ],
      [
        "Executar somente uma cópia de segurança mensal",
        "Backup tem finalidade de recuperação, não validação de código."
      ],
      [
        "Dispensar testes quando a alteração for pequena",
        "Alterações pequenas também podem introduzir regressões."
      ]
    ]
  ],
  [
    "CI/CD e análise de código",
    "Qual distinção entre análise estática e teste dinâmico está correta?",
    [
      [
        "A análise estática examina artefatos sem executar o programa; o teste dinâmico observa sua execução",
        "São abordagens complementares para identificar problemas por diferentes mecanismos."
      ],
      [
        "A análise estática sempre executa o sistema em produção",
        "Executar o programa caracteriza análise dinâmica."
      ],
      [
        "O teste dinâmico nunca utiliza entradas",
        "Entradas são fundamentais em muitos testes."
      ],
      [
        "Ambas garantem ausência absoluta de defeitos",
        "Nenhuma técnica garante ausência absoluta de falhas."
      ]
    ]
  ],
  [
    "CI/CD e análise de código",
    "Uma pipeline produz artefato aprovado por testes e permite publicação sob aprovação manual. Qual conceito é mais diretamente representado?",
    [
      [
        "Entrega contínua com etapa de aprovação",
        "Entrega contínua mantém o artefato apto à publicação e pode incluir aprovação."
      ],
      [
        "Implantação contínua totalmente automática em produção",
        "Implantação contínua dispensa a aprovação manual por mudança aprovada."
      ],
      [
        "Ausência de automação de entrega",
        "O cenário apresenta pipeline automatizada."
      ],
      [
        "Controle de versão sem integração contínua",
        "O processo vai além do versionamento."
      ]
    ]
  ],
  [
    "Git: commits, branches e merges",
    "Dois desenvolvedores alteram a mesma linha de um arquivo em branches diferentes. Durante o merge, Git não consegue combinar as mudanças automaticamente. O que deve ser feito?",
    [
      [
        "Resolver o conflito, revisar o resultado, testar e concluir o merge",
        "O conflito requer decidir o conteúdo final antes de concluir a integração."
      ],
      [
        "Apagar sempre toda a branch de um deles",
        "Apagar a branch pode descartar trabalho válido."
      ],
      [
        "Executar commit sem resolver o conteúdo marcado",
        "Conflitos precisam ser resolvidos."
      ],
      [
        "Excluir obrigatoriamente o repositório remoto",
        "Excluir o remoto não é necessário."
      ]
    ]
  ],
  [
    "Git: commits, branches e merges",
    "Um desenvolvedor precisa desfazer um commit já compartilhado, preservando o histórico. Qual comando é normalmente apropriado?",
    [
      [
        "git revert",
        "Revert cria um novo commit com efeito inverso, mantendo histórico."
      ],
      [
        "git reset --hard seguido de reescrita forçada obrigatória",
        "Reset e reescrita podem alterar histórico compartilhado."
      ],
      [
        "git clone",
        "Clone cria uma cópia do repositório."
      ],
      [
        "git status",
        "Status informa o estado da árvore de trabalho."
      ]
    ]
  ],
  [
    "Git: commits, branches e merges",
    "Qual finalidade principal de uma tag Git associada a uma versão liberada?",
    [
      [
        "Identificar um ponto específico do histórico",
        "A tag referencia um objeto do histórico, normalmente um commit de versão."
      ],
      [
        "Criar automaticamente uma cópia completa independente do repositório",
        "A tag não realiza backup independente."
      ],
      [
        "Executar testes unitários",
        "Testes exigem ferramentas ou automação próprias."
      ],
      [
        "Impedir toda alteração nas demais branches",
        "Tags não bloqueiam outras branches."
      ]
    ]
  ],
  [
    "Modelagem · UML: classes, sequência, casos de uso e atividades",
    "Para representar mensagens trocadas entre objetos ao longo de uma operação, em ordem temporal, qual diagrama UML é mais adequado?",
    [
      [
        "Diagrama de sequência",
        "Sequência destaca participantes e ordem das mensagens."
      ],
      [
        "Diagrama de classes",
        "Classes representa estrutura estática."
      ],
      [
        "Diagrama de implantação",
        "Implantação representa nós e artefatos."
      ],
      [
        "Diagrama de pacotes",
        "Pacotes organiza elementos do modelo."
      ]
    ]
  ],
  [
    "Modelagem · UML: classes, sequência, casos de uso e atividades",
    "Um analista deseja mostrar a interação entre um ator externo e funcionalidades oferecidas pelo sistema, sem detalhar a implementação interna. Qual diagrama é adequado?",
    [
      [
        "Diagrama de casos de uso",
        "Casos de uso descrevem objetivos de atores e funcionalidades percebidas."
      ],
      [
        "Diagrama de objetos",
        "Objetos mostram instâncias e ligações."
      ],
      [
        "Diagrama de implantação",
        "Implantação descreve infraestrutura de execução."
      ],
      [
        "Diagrama de componentes exclusivamente",
        "Componentes representam organização estrutural de software."
      ]
    ]
  ],
  [
    "Modelagem · UML: classes, sequência, casos de uso e atividades",
    "Um processo de aprovação possui uma decisão, dois caminhos alternativos e posterior reunião do fluxo. Qual diagrama UML evidencia melhor essa dinâmica?",
    [
      [
        "Diagrama de atividades",
        "Atividades modela fluxo de ações, decisões e caminhos."
      ],
      [
        "Diagrama de classes",
        "Classes descreve tipos e relacionamentos estruturais."
      ],
      [
        "Diagrama de pacotes",
        "Pacotes organiza elementos."
      ],
      [
        "Diagrama de implantação",
        "Implantação não representa diretamente fluxo de trabalho."
      ]
    ]
  ],
  [
    "REST, HTTP, APIs e autenticação web (aprofundamento)",
    "Uma aplicação usa PUT para definir o nome de um recurso como 'Ana'. A mesma solicitação é executada duas vezes com sucesso. Qual propriedade semântica do método está demonstrada?",
    [
      [
        "Idempotência quanto ao efeito pretendido",
        "Repetir PUT com a mesma representação pretende produzir o mesmo estado do recurso."
      ],
      [
        "Segurança no sentido de ausência de modificação",
        "PUT pode modificar estado e não é método seguro no sentido HTTP."
      ],
      [
        "Criptografia ponta a ponta obrigatória",
        "Criptografia depende de mecanismos como TLS."
      ],
      [
        "Garantia de resposta HTTP idêntica em todas as chamadas",
        "Idempotência não exige respostas idênticas."
      ]
    ]
  ],
  [
    "REST, HTTP, APIs e autenticação web (aprofundamento)",
    "Um cliente envia If-None-Match com o ETag da representação armazenada. O servidor confirma que a representação não mudou em uma requisição GET condicional. Qual resposta permite reutilizar o cache?",
    [
      [
        "304 Not Modified",
        "304 informa que a representação previamente armazenada pode ser reutilizada."
      ],
      [
        "201 Created",
        "201 indica criação."
      ],
      [
        "409 Conflict",
        "409 sinaliza conflito."
      ],
      [
        "500 Internal Server Error",
        "500 informa erro interno."
      ]
    ]
  ],
  [
    "REST, HTTP, APIs e autenticação web (aprofundamento)",
    "Um aplicativo web utiliza cookie de sessão enviado automaticamente pelo navegador. Qual defesa é diretamente relevante para impedir requisições de alteração de estado originadas de sites externos não autorizados?",
    [
      [
        "Proteção contra CSRF, com token apropriado e política de cookies",
        "Tokens anti-CSRF e atributos de cookies adequados reduzem o risco de requisições forjadas."
      ],
      [
        "Apenas aumentar o tamanho do identificador da página",
        "Tamanho do identificador não resolve CSRF."
      ],
      [
        "Desabilitar validação da origem e confiar no cookie",
        "O cookie automático não prova intenção do usuário."
      ],
      [
        "Armazenar a senha no parâmetro de URL",
        "Senha em URL introduz exposição adicional."
      ]
    ]
  ],
  [
    "REST: recursos e métodos HTTP",
    "Um cliente solicita a criação de um novo recurso dentro de uma coleção e o servidor define o identificador. Qual método é usual nesse desenho de API?",
    [
      [
        "POST na coleção",
        "POST pode solicitar processamento que cria um novo recurso na coleção."
      ],
      [
        "GET na coleção",
        "GET tem semântica de leitura."
      ],
      [
        "HEAD na coleção",
        "HEAD solicita metadados equivalentes aos de GET sem corpo."
      ],
      [
        "OPTIONS na coleção",
        "OPTIONS consulta opções de comunicação."
      ]
    ]
  ],
  [
    "REST: recursos e métodos HTTP",
    "Um recurso é criado com sucesso e sua URI pode ser informada ao cliente. Qual código de resposta representa especificamente a criação?",
    [
      [
        "201 Created",
        "201 é o código de sucesso destinado à criação de recurso; Location pode indicar a URI."
      ],
      [
        "304 Not Modified",
        "304 trata validação condicional de cache."
      ],
      [
        "404 Not Found",
        "404 indica recurso não encontrado ou indisponível para divulgação."
      ],
      [
        "405 Method Not Allowed",
        "405 indica método não permitido para o recurso."
      ]
    ]
  ],
  [
    "REST: recursos e métodos HTTP",
    "Uma requisição HTTP é direcionada a um recurso existente, mas utiliza um método não aceito por esse recurso. Qual resposta é apropriada?",
    [
      [
        "405 Method Not Allowed",
        "405 indica método conhecido que não é permitido para o recurso; Allow identifica métodos aceitos."
      ],
      [
        "301 Moved Permanently",
        "301 indica redirecionamento permanente."
      ],
      [
        "200 OK obrigatoriamente",
        "Não houve sucesso na operação solicitada."
      ],
      [
        "422 Unprocessable Content obrigatoriamente",
        "422 trata conteúdo compreendido, mas que não pode ser processado conforme sua semântica."
      ]
    ]
  ],
  [
    "Requisitos funcionais e não funcionais",
    "Um sistema deve permitir que o usuário exporte o relatório de atendimentos em formato CSV. Como classificar essa exigência?",
    [
      [
        "Requisito funcional",
        "A exigência descreve uma funcionalidade que o sistema deve oferecer."
      ],
      [
        "Restrição exclusivamente de disponibilidade",
        "Disponibilidade mede acesso ao serviço."
      ],
      [
        "Requisito exclusivamente de latência",
        "Latência é medida de tempo de resposta."
      ],
      [
        "Indicador de confiabilidade do hardware",
        "Hardware não define a função de exportação."
      ]
    ]
  ],
  [
    "Requisitos funcionais e não funcionais",
    "Uma exigência estabelece que 95% das consultas devem responder em até dois segundos sob 100 usuários simultâneos. Qual natureza predomina?",
    [
      [
        "Requisito não funcional de desempenho",
        "A exigência estabelece limite mensurável de desempenho sob condição definida."
      ],
      [
        "Requisito funcional de cadastro",
        "Não descreve a funcionalidade de cadastrar."
      ],
      [
        "Modelo conceitual do banco",
        "Não define entidades ou relacionamentos."
      ],
      [
        "Caso de teste de interface exclusivamente visual",
        "Pode originar teste, mas não é restrita à aparência."
      ]
    ]
  ],
  [
    "Requisitos funcionais e não funcionais",
    "Qual requisito está mais bem formulado para verificação objetiva de disponibilidade?",
    [
      [
        "Disponibilidade mensal de 99,9%, com método de cálculo e exclusões explicitados",
        "A meta e o método permitem determinar se o requisito foi atendido."
      ],
      [
        "O sistema deve ser sempre perfeito",
        "Perfeição não é mensurável de forma clara."
      ],
      [
        "O sistema deve parecer rápido",
        "Parecer rápido é subjetivo e refere-se a desempenho."
      ],
      [
        "O fornecedor deve gostar da solução",
        "Preferência do fornecedor não mede disponibilidade."
      ]
    ]
  ],
  [
    "Requisitos, histórias de usuário e modelagem (aprofundamento)",
    "Uma história de usuário apresenta papel, objetivo e benefício. Qual elemento adicional ajuda a definir condições observáveis para sua conclusão?",
    [
      [
        "Critérios de aceitação",
        "Critérios de aceitação tornam o comportamento esperado verificável."
      ],
      [
        "Apenas o nome do desenvolvedor",
        "Autoria não define aceitação."
      ],
      [
        "Quantidade de commits obrigatoriamente fixa",
        "Número de commits não demonstra atendimento."
      ],
      [
        "Lista de senhas utilizadas",
        "Senhas não pertencem à história como critério."
      ]
    ]
  ],
  [
    "Requisitos, histórias de usuário e modelagem (aprofundamento)",
    "Um requisito conflita com uma restrição de segurança. Qual atitude é mais apropriada durante a análise?",
    [
      [
        "Identificar o conflito, avaliar alternativas com os interessados e registrar a decisão",
        "Negociar e documentar a resolução reduz ambiguidade e preserva rastreabilidade."
      ],
      [
        "Ignorar a restrição sem consultar ninguém",
        "Ignorar segurança pode gerar riscos."
      ],
      [
        "Implementar ambos sem analisar a compatibilidade",
        "Requisitos conflitantes exigem resolução."
      ],
      [
        "Eliminar automaticamente a necessidade do usuário",
        "Necessidades devem ser avaliadas, não descartadas automaticamente."
      ]
    ]
  ],
  [
    "Requisitos, histórias de usuário e modelagem (aprofundamento)",
    "Uma regra de negócio estabelece que um pedido só pode ser confirmado se tiver ao menos um item. Qual critério de aceitação testa diretamente a condição inválida?",
    [
      [
        "Dado um pedido vazio, ao tentar confirmá-lo, a confirmação deve ser impedida",
        "O cenário explicita pré-condição, ação e resultado esperado para impedir a violação."
      ],
      [
        "Dado um pedido com itens, alterar a cor do botão",
        "A cor não testa a regra."
      ],
      [
        "Dado qualquer pedido, confirmar sem validar o conteúdo",
        "Essa ação ignora a condição."
      ],
      [
        "Dado um pedido vazio, confirmar sempre",
        "Confirmar pedido vazio contraria a regra."
      ]
    ]
  ],
  [
    "Requisitos, testes e versionamento",
    "Uma alteração corrige uma falha de cálculo. Qual teste deve ser incluído para aumentar a confiança de que o defeito não retornará?",
    [
      [
        "Teste que reproduz o caso anteriormente incorreto e verifica o resultado esperado",
        "Um teste de regressão associado ao defeito verifica o comportamento corrigido."
      ],
      [
        "Teste sem relação com o cálculo alterado",
        "Não comprova a correção."
      ],
      [
        "Apenas verificação do número da versão",
        "A versão não comprova comportamento."
      ],
      [
        "Somente revisão ortográfica dos comentários",
        "Ortografia não valida a lógica de cálculo."
      ]
    ]
  ],
  [
    "Requisitos, testes e versionamento",
    "Uma equipe precisa identificar quais alterações compõem uma versão entregue. Qual conjunto favorece rastreabilidade?",
    [
      [
        "Versão identificada por tag, histórico de commits e registros dos requisitos e testes associados",
        "Identificar artefato, mudanças e evidências permite reconstruir o conteúdo da versão."
      ],
      [
        "Somente o nome comercial do produto",
        "Nome comercial não identifica mudanças."
      ],
      [
        "Apenas arquivos compilados sem identificação",
        "Sem identificação é difícil associar artefatos ao código."
      ],
      [
        "Somente a data da reunião de entrega",
        "A data isolada não demonstra conteúdo da entrega."
      ]
    ]
  ],
  [
    "Requisitos, testes e versionamento",
    "Um teste de integração falha ao comunicar dois módulos que passaram nos testes unitários. Qual conclusão é tecnicamente adequada?",
    [
      [
        "Os módulos isolados podem funcionar, mas sua interação ainda precisa ser corrigida",
        "Testes de integração verificam interfaces e comportamento conjunto, distintos dos testes isolados."
      ],
      [
        "Testes unitários garantem que toda integração funciona",
        "Testes unitários não cobrem necessariamente interações reais."
      ],
      [
        "Toda falha de integração é necessariamente falha física do servidor",
        "A falha pode estar em contratos, configuração ou lógica."
      ],
      [
        "É suficiente remover o teste de integração para concluir que a versão está correta",
        "Remover a verificação não corrige a falha."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,44000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==30
    return out
