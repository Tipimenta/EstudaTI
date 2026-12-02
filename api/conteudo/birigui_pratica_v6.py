"""Prática técnica aplicada à trilha Birigui; questões autorais."""
from .birigui_pratica_v1 import item
SOURCE = "Birigui — prática individual v6 (TI aplicada)"
CASES = [
  [
    "Governança · Governança versus gestão de TI",
    "O comitê define o apetite a risco e monitora resultados; a equipe executa o plano. Como classificar?",
    [
      [
        "Governança e gestão, respectivamente",
        "Governança avalia, direciona e monitora; gestão planeja e executa."
      ],
      [
        "Gestão e governança",
        "Inverte as responsabilidades."
      ],
      [
        "Ambos são gestão operacional",
        "O comitê exerce direção e monitoramento."
      ],
      [
        "Ambos são auditoria",
        "Auditoria avalia evidências, não necessariamente dirige ou executa."
      ]
    ]
  ],
  [
    "Governança · Governança versus gestão de TI",
    "Qual evidência mostra melhor alinhamento de um projeto de TI com objetivos institucionais?",
    [
      [
        "Indicador de resultado vinculado a uma meta institucional",
        "Relaciona benefício ao objetivo de negócio."
      ],
      [
        "Número de cabos comprados",
        "Mede insumo, não resultado."
      ],
      [
        "Quantidade de reuniões",
        "Mede atividade, não alinhamento."
      ],
      [
        "Modelo do servidor",
        "Especificação isolada não comprova benefício."
      ]
    ]
  ],
  [
    "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "O serviço voltou após reinício, mas a falha se repete. Qual atividade investiga a causa?",
    [
      [
        "Gestão de problemas",
        "Busca causas reais ou potenciais de incidentes."
      ],
      [
        "Gestão de requisições",
        "Trata solicitações predefinidas."
      ],
      [
        "Catálogo de serviços",
        "Descreve serviços disponíveis."
      ],
      [
        "Gestão de acesso apenas",
        "Não resolve a causa de falhas recorrentes."
      ]
    ]
  ],
  [
    "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "Uma atualização urgente corrige falha crítica. O que distingue mudança emergencial de mudança sem controle?",
    [
      [
        "Avaliação e autorização adaptadas à urgência",
        "Urgência não elimina controle de risco."
      ],
      [
        "Ausência de registro",
        "Prejudica rastreabilidade."
      ],
      [
        "Dispensa de avaliação em todos os casos",
        "Risco permanece relevante."
      ],
      [
        "Proibição de testes",
        "Testes proporcionais continuam úteis."
      ]
    ]
  ],
  [
    "Ágil · Scrum, Kanban, WIP e métricas de fluxo",
    "O time inicia muitas demandas e termina poucas. Qual ação Kanban ajuda a revelar gargalos?",
    [
      [
        "Limitar trabalho em progresso",
        "Reduz acúmulo e evidencia restrições de fluxo."
      ],
      [
        "Aumentar sempre o WIP",
        "Pode aumentar filas."
      ],
      [
        "Medir apenas horas individuais",
        "Não revela fluxo completo."
      ],
      [
        "Excluir demandas bloqueadas do quadro",
        "Oculta o gargalo."
      ]
    ]
  ],
  [
    "Ágil · Scrum, Kanban, WIP e métricas de fluxo",
    "Do início efetivo de uma tarefa até sua conclusão passaram 4 dias; desde a solicitação passaram 9. Qual medida representa os 4 dias?",
    [
      [
        "Cycle time",
        "Mede tempo entre início do trabalho e conclusão, conforme limites definidos."
      ],
      [
        "Lead time desde solicitação",
        "Nesse recorte são 9 dias."
      ],
      [
        "Throughput",
        "É quantidade concluída por período."
      ],
      [
        "WIP",
        "É quantidade em andamento."
      ]
    ]
  ],
  [
    "Windows · AD DS, DNS SRV e Kerberos",
    "Uma estação consegue resolver sites públicos, mas não encontra controlador de domínio. Qual consulta é particularmente relevante?",
    [
      [
        "Registros SRV do domínio no DNS interno",
        "O localizador de DC usa registros SRV."
      ],
      [
        "Somente MX do domínio",
        "MX indica servidores de correio."
      ],
      [
        "Somente PTR do IP público",
        "DNS reverso público não localiza DC."
      ],
      [
        "TXT SPF",
        "SPF está relacionado ao envio de e-mail."
      ]
    ]
  ],
  [
    "Windows · AD DS, DNS SRV e Kerberos",
    "Autenticação Kerberos falha após grande desvio de horário da estação. Qual é a medida inicial mais pertinente?",
    [
      [
        "Verificar sincronização de relógios com fonte confiável",
        "Kerberos depende de validade temporal de tickets."
      ],
      [
        "Alterar máscara de sub-rede aleatoriamente",
        "Não trata desvio de tempo."
      ],
      [
        "Excluir todas as contas",
        "Medida destrutiva e sem relação causal."
      ],
      [
        "Desativar DNS permanentemente",
        "Prejudica serviços do domínio."
      ]
    ]
  ],
  [
    "Arquivos · Sistemas de arquivos, permissões e ACL",
    "Um arquivo Linux tem modo 640. Sem ACL adicional, qual permissão possui o grupo?",
    [
      [
        "Somente leitura",
        "6=rw-, 4=r--, 0=---."
      ],
      [
        "Leitura e escrita",
        "Corresponde ao proprietário."
      ],
      [
        "Execução apenas",
        "O bit x tem valor 1."
      ],
      [
        "Nenhuma",
        "Corresponde aos outros."
      ]
    ]
  ],
  [
    "Arquivos · Sistemas de arquivos, permissões e ACL",
    "Em diretório Linux, qual permissão é necessária para atravessá-lo e acessar um nome conhecido, além das demais condições de acesso?",
    [
      [
        "Execução (x)",
        "Em diretórios x permite busca/travessia."
      ],
      [
        "Somente leitura (r)",
        "r permite listar nomes, não substitui x."
      ],
      [
        "Somente escrita (w)",
        "w não substitui busca."
      ],
      [
        "Permissão setuid obrigatória",
        "Não é requisito geral para travessia."
      ]
    ]
  ],
  [
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "RAID 5 com cinco discos de 4 TB iguais oferece qual capacidade útil nominal?",
    [
      [
        "16 TB",
        "(5−1)×4 TB; desconsidera overhead."
      ],
      [
        "20 TB",
        "Capacidade bruta."
      ],
      [
        "12 TB",
        "Equivale a duas unidades de paridade."
      ],
      [
        "4 TB",
        "Seria espelhamento integral."
      ]
    ]
  ],
  [
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "Um arquivo é apagado acidentalmente em um volume espelhado. Qual recurso deve permitir recuperar uma versão anterior?",
    [
      [
        "Backup ou snapshot independente e adequado",
        "Espelhamento replica alterações, inclusive exclusões."
      ],
      [
        "RAID 1 por si só",
        "Não preserva versões históricas."
      ],
      [
        "Hot spare vazio",
        "Reserva para reconstrução, não histórico."
      ],
      [
        "Mais memória RAM",
        "Não recupera arquivo apagado."
      ]
    ]
  ],
  [
    "Roteamento · Rota mais específica, rotas estáticas e OSPF",
    "Rotas disponíveis: 10.0.0.0/8 via A, 10.20.0.0/16 via B e 10.20.30.0/24 via C. Para 10.20.30.40, qual é usada?",
    [
      [
        "Via C",
        "O prefixo /24 é o mais específico que corresponde."
      ],
      [
        "Via A",
        "/8 é menos específico."
      ],
      [
        "Via B",
        "/16 é menos específico."
      ],
      [
        "Rota padrão obrigatoriamente",
        "Há rotas específicas correspondentes."
      ]
    ]
  ],
  [
    "Roteamento · Rota mais específica, rotas estáticas e OSPF",
    "Qual propriedade caracteriza OSPF?",
    [
      [
        "Protocolo de estado de enlace que calcula caminhos de menor custo",
        "Usa base de estado de enlace e SPF."
      ],
      [
        "Protocolo de tradução de nomes",
        "Essa é função DNS."
      ],
      [
        "Protocolo de transporte sem conexão",
        "Isso descreve UDP."
      ],
      [
        "Distribuição de endereços a clientes",
        "Isso descreve DHCP."
      ]
    ]
  ],
  [
    "Segurança de redes · VLAN, trunk e roteamento inter-VLAN",
    "Dois dispositivos estão em VLANs distintas e sub-redes distintas. O que permite comunicação autorizada entre eles?",
    [
      [
        "Roteamento de camada 3 com política adequada",
        "Um roteador ou switch L3 encaminha entre redes."
      ],
      [
        "Somente um switch L2 sem roteamento",
        "Não encaminha IP entre VLANs."
      ],
      [
        "Somente aumentar velocidade do trunk",
        "Capacidade não cria roteamento."
      ],
      [
        "Alterar a cor dos cabos",
        "Não altera topologia lógica."
      ]
    ]
  ],
  [
    "Segurança de redes · VLAN, trunk e roteamento inter-VLAN",
    "Um enlace 802.1Q transporta tráfego de várias VLANs. Qual é sua função?",
    [
      [
        "Identificar VLANs por tags conforme configuração",
        "Permite multiplexar VLANs em enlace comum."
      ],
      [
        "Cifrar todos os quadros",
        "802.1Q não é criptografia."
      ],
      [
        "Substituir o endereço IP",
        "A tag pertence ao enlace."
      ],
      [
        "Eliminar necessidade de controle de acesso",
        "Segmentação não substitui política."
      ]
    ]
  ],
  [
    "Protocolos · TCP: handshake, sequência, ACK e retransmissão",
    "TCP envia bytes 1000 a 1499 e o receptor recebeu todos em ordem. Qual ACK cumulativo indica o próximo byte esperado?",
    [
      [
        "1500",
        "ACK aponta próximo número de sequência esperado."
      ],
      [
        "1499",
        "É o último byte recebido."
      ],
      [
        "500",
        "É a quantidade de bytes, não número de sequência."
      ],
      [
        "1000",
        "É o primeiro byte do segmento."
      ]
    ]
  ],
  [
    "Protocolos · TCP: handshake, sequência, ACK e retransmissão",
    "Uma aplicação precisa preservar fronteiras de mensagens sobre TCP. O que deve fazer?",
    [
      [
        "Definir enquadramento no protocolo de aplicação",
        "TCP entrega fluxo de bytes, não registros de mensagem."
      ],
      [
        "Presumir um recv por cada send",
        "Segmentação e coalescência podem alterar fronteiras."
      ],
      [
        "Usar o ACK como delimitador de aplicação",
        "ACK pertence ao transporte."
      ],
      [
        "Desabilitar a ordenação TCP",
        "Não resolve enquadramento."
      ]
    ]
  ],
  [
    "Criptografia · Assinatura digital, PKI e certificados",
    "A assinatura digital de um documento valida corretamente. O que isso não garante por si só?",
    [
      [
        "Confidencialidade do conteúdo",
        "Assinatura não cifra necessariamente a mensagem."
      ],
      [
        "Integridade do conteúdo assinado",
        "A verificação detecta alteração conforme algoritmo."
      ],
      [
        "Vínculo com a chave de verificação",
        "A assinatura é verificável pela chave correspondente."
      ],
      [
        "Autenticidade da origem quando identidade e chave são confiáveis",
        "É uma finalidade da assinatura, sujeita à confiança."
      ]
    ]
  ],
  [
    "Criptografia · Assinatura digital, PKI e certificados",
    "Um certificado TLS válido para a.example é apresentado ao acessar b.example, sem incluir b.example nos nomes autorizados. Qual o problema?",
    [
      [
        "Incompatibilidade de nome do servidor",
        "A identidade apresentada não corresponde ao destino."
      ],
      [
        "Ausência obrigatória de chave pública",
        "Certificados contêm chave pública."
      ],
      [
        "Falha de DHCP necessariamente",
        "Não decorre da divergência de nome."
      ],
      [
        "HTTPS não usa certificados",
        "Certificados são comuns na autenticação TLS."
      ]
    ]
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "Meta RTO 90 minutos e RPO 20 minutos. Restauro levou 75 minutos e recuperou dados até 30 minutos antes da falha. Resultado?",
    [
      [
        "RTO atendido, RPO não atendido",
        "75≤90; 30>20."
      ],
      [
        "Ambos atendidos",
        "A perda temporal excede RPO."
      ],
      [
        "Ambos não atendidos",
        "O tempo de retorno cumpre RTO."
      ],
      [
        "RTO não atendido, RPO atendido",
        "Inverte os critérios."
      ]
    ]
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "Qual evidência é mais forte de que um backup permite continuidade?",
    [
      [
        "Restauração testada com integridade e validação funcional",
        "Comprova recuperabilidade no cenário testado."
      ],
      [
        "Somente log de cópia concluída",
        "Não comprova restauração."
      ],
      [
        "Somente espaço livre no destino",
        "Mede capacidade, não recuperabilidade."
      ],
      [
        "Somente existência de RAID",
        "Não equivale a backup."
      ]
    ]
  ],
  [
    "SQL · GROUP BY, HAVING e agregações",
    "Uma tabela contém valores de 10, NULL e 30 na coluna valor. Quais resultados de COUNT(*) e COUNT(valor)?",
    [
      [
        "3 e 2",
        "COUNT(*) conta linhas; COUNT(coluna) ignora NULL."
      ],
      [
        "2 e 3",
        "Inverte as regras."
      ],
      [
        "3 e 3",
        "COUNT(valor) ignora NULL."
      ],
      [
        "2 e 2",
        "COUNT(*) não exclui linha com NULL."
      ]
    ]
  ],
  [
    "SQL · GROUP BY, HAVING e agregações",
    "Para listar setores com mais de cinco chamados após agrupar por setor, qual cláusula filtra COUNT(*) > 5?",
    [
      [
        "HAVING",
        "Filtra grupos após agregação."
      ],
      [
        "WHERE COUNT(*) > 5",
        "WHERE atua antes da agregação."
      ],
      [
        "ORDER BY COUNT(*) > 5",
        "Ordenação não filtra."
      ],
      [
        "JOIN COUNT(*) > 5",
        "JOIN não é cláusula de filtro agregado."
      ]
    ]
  ],
  [
    "Transações · ACID, isolamento e concorrência MVCC",
    "Uma transferência debita uma conta e falha antes de creditar a outra. Qual propriedade exige desfazer a operação parcial?",
    [
      [
        "Atomicidade",
        "Todas as operações da transação são confirmadas ou desfeitas."
      ],
      [
        "Durabilidade",
        "Trata persistência após commit."
      ],
      [
        "Disponibilidade",
        "Não é a propriedade ACID em questão."
      ],
      [
        "Normalização",
        "Trata estrutura relacional."
      ]
    ]
  ],
  [
    "Transações · ACID, isolamento e concorrência MVCC",
    "Uma transação lê alteração ainda não confirmada por outra. Que fenômeno é esse?",
    [
      [
        "Leitura suja",
        "Leitura de dado não confirmado."
      ],
      [
        "Leitura fantasma",
        "Relacionada ao conjunto de linhas de uma consulta repetida."
      ],
      [
        "Deadlock",
        "Espera circular por recursos."
      ],
      [
        "Duplicação física",
        "Não descreve isolamento."
      ]
    ]
  ],
  [
    "Desempenho · Índices B-tree, composto e EXPLAIN",
    "Uma tabela recebe muitas escritas e possui numerosos índices não utilizados. Qual efeito é plausível?",
    [
      [
        "Aumento do custo de escrita e armazenamento",
        "Índices também precisam de manutenção."
      ],
      [
        "Custo de escrita sempre zero",
        "Cada índice pode exigir atualização."
      ],
      [
        "Eliminação de todos os locks",
        "Índices não eliminam bloqueios."
      ],
      [
        "Consultas necessariamente mais rápidas em todos os casos",
        "O otimizador pode preferir outro plano."
      ]
    ]
  ],
  [
    "Desempenho · Índices B-tree, composto e EXPLAIN",
    "Qual ferramenta permite inspecionar o plano escolhido para uma consulta SQL?",
    [
      [
        "EXPLAIN",
        "Mostra estratégia de execução estimada; variantes podem executar a consulta."
      ],
      [
        "DROP TABLE",
        "Remove tabela."
      ],
      [
        "COMMIT",
        "Confirma transação."
      ],
      [
        "GRANT",
        "Concede privilégios."
      ]
    ]
  ],
  [
    "APIs · HTTP, REST, idempotência e erros",
    "Um cliente repete a mesma requisição PUT para definir um recurso com os mesmos dados. Qual característica HTTP é esperada da operação?",
    [
      [
        "Idempotência do efeito pretendido",
        "Repetir a mesma operação deve produzir o mesmo efeito pretendido."
      ],
      [
        "Criação obrigatória de nova cópia a cada chamada",
        "Isso contraria a idempotência pretendida."
      ],
      [
        "Ausência de corpo obrigatória",
        "PUT pode ter representação."
      ],
      [
        "Resposta sempre 200",
        "Códigos podem variar conforme contexto."
      ]
    ]
  ],
  [
    "APIs · HTTP, REST, idempotência e erros",
    "Um usuário autenticado não possui autorização para um recurso. Qual código HTTP é o mais diretamente associado a essa recusa?",
    [
      [
        "403",
        "Forbidden indica recusa de autorização."
      ],
      [
        "401",
        "Indica ausência de credenciais válidas para autenticação."
      ],
      [
        "201",
        "Indica criação."
      ],
      [
        "503",
        "Indica indisponibilidade do serviço."
      ]
    ]
  ],
  [
    "Testes · Testes de unidade, integração, E2E e aceitação",
    "Um teste verifica se a API grava uma linha no banco e retorna o registro correto. Qual categoria descreve melhor a interação?",
    [
      [
        "Integração",
        "Exercita comunicação entre componentes."
      ],
      [
        "Unidade isolada",
        "Não isola o componente do banco."
      ],
      [
        "Somente teste de usabilidade",
        "Não avalia interação humana."
      ],
      [
        "Somente análise estática",
        "Há execução de componentes."
      ]
    ]
  ],
  [
    "Testes · Testes de unidade, integração, E2E e aceitação",
    "Um usuário valida se o fluxo completo atende ao requisito de negócio. Qual objetivo é predominante?",
    [
      [
        "Aceitação",
        "Verifica adequação às necessidades especificadas."
      ],
      [
        "Compilação",
        "Verifica tradução do código."
      ],
      [
        "Lint",
        "Analisa padrões de código."
      ],
      [
        "Benchmark de CPU",
        "Mede desempenho de processamento."
      ]
    ]
  ]
]
NOTES = [
  [
    "Arquivos · Sistemas de arquivos, permissões e ACL",
    "",
    "Oficina Linux: cada dígito octal soma r=4, w=2 e x=1. Leia proprietário, grupo e outros nessa ordem. Em arquivo, x permite execução; em diretório, x permite travessia, r permite listar nomes, w permite alterar entradas quando combinado com as permissões necessárias. ACLs, máscara de ACL, usuário efetivo, superusuário e permissões de diretórios ancestrais podem alterar o resultado."
  ],
  [
    "SQL · GROUP BY, HAVING e agregações",
    "",
    "Oficina SQL: FROM e JOIN formam as linhas; WHERE filtra linhas; GROUP BY forma grupos; HAVING filtra grupos; SELECT projeta resultados; ORDER BY ordena. COUNT(*) conta linhas, COUNT(coluna) conta valores não nulos. SUM e AVG ignoram NULL, e AVG divide pela quantidade de valores não nulos. Use o laboratório para observar o efeito do filtro antes e depois de agrupar."
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "",
    "Oficina de continuidade: marque o momento da falha, o horário do último dado recuperável e o momento de retorno funcional. Perda temporal observada = falha menos último dado recuperável. Tempo observado = retorno menos falha. Compare cada resultado com seu próprio objetivo. Uma cópia íntegra ainda exige validar aplicação, dependências e acesso."
  ],
  [
    "Roteamento · Rota mais específica, rotas estáticas e OSPF",
    "",
    "Oficina de roteamento: converta o destino e os prefixos em bits quando necessário. Primeiro selecione rotas compatíveis, depois escolha a mais específica (maior comprimento de prefixo). Para rotas de mesmo prefixo, considere seleção de protocolo e métrica conforme a implementação. A rota padrão /0 só prevalece quando não existe rota mais específica aplicável."
  ]
]
def build():
    out=[]
    for title, statement, pairs in CASES:
        title,q=item(title,statement,pairs,21000+len(out))
        q["source"]=SOURCE
        out.append((title,q))
    assert len({q["statement"] for _,q in out})==len(out)
    return out
