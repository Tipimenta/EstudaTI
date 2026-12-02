"""Prática V16: reforço dirigido a sete tópicos com uma única questão no inventário V33."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v16 (SQL e redes)"
CASES=[
  [
    "ACID e isolamento transacional",
    "Uma transferência debita a conta A e, antes do crédito na conta B, ocorre uma falha. A transação inteira é desfeita. Qual propriedade está diretamente demonstrada?",
    [
      [
        "Atomicidade",
        "As operações da transação são concluídas em conjunto ou desfeitas."
      ],
      [
        "Isolamento",
        "Isolamento trata a interação entre transações concorrentes."
      ],
      [
        "Durabilidade",
        "Durabilidade preserva alterações confirmadas."
      ],
      [
        "Disponibilidade",
        "Disponibilidade trata a acessibilidade do serviço."
      ]
    ]
  ],
  [
    "ACID e isolamento transacional",
    "Uma transação lê um valor alterado por outra que ainda não executou COMMIT. Como se denomina essa anomalia?",
    [
      [
        "Leitura suja",
        "Uma leitura suja observa uma alteração não confirmada."
      ],
      [
        "Leitura fantasma",
        "Fantasma envolve alterações no conjunto de linhas que satisfazem um predicado."
      ],
      [
        "Deadlock",
        "Deadlock envolve espera circular entre operações."
      ],
      [
        "Leitura repetível",
        "Leitura repetível é uma garantia ou nível de isolamento, não a anomalia descrita."
      ]
    ]
  ],
  [
    "ACID e isolamento transacional",
    "Após confirmar uma transação, o banco sofre reinicialização e recupera o registro confirmado. Qual propriedade ACID está em evidência?",
    [
      [
        "Durabilidade",
        "A durabilidade preserva transações confirmadas conforme as garantias do banco."
      ],
      [
        "Atomicidade",
        "Atomicidade trata execução integral ou reversão."
      ],
      [
        "Isolamento",
        "Isolamento trata interferência entre transações."
      ],
      [
        "Normalização",
        "Normalização é uma técnica de modelagem."
      ]
    ]
  ],
  [
    "ACID e isolamento transacional",
    "Duas sessões executam operações concorrentes. Qual nível padronizado de isolamento impede também anomalias de serialização?",
    [
      [
        "SERIALIZABLE",
        "SERIALIZABLE exige resultado equivalente a alguma execução serial das transações confirmadas."
      ],
      [
        "READ UNCOMMITTED",
        "READ UNCOMMITTED permite garantias mais fracas pelo padrão."
      ],
      [
        "READ COMMITTED",
        "READ COMMITTED não garante serialização."
      ],
      [
        "REPEATABLE READ",
        "REPEATABLE READ não garante serialização em geral."
      ]
    ]
  ],
  [
    "Junções e agregações SQL",
    "Uma tabela Cliente possui três registros. Apenas dois têm pedidos. Qual junção preserva todos os clientes, mesmo sem pedidos?",
    [
      [
        "Cliente LEFT JOIN Pedido",
        "LEFT JOIN mantém as linhas da tabela à esquerda, preenchendo ausências com NULL."
      ],
      [
        "Cliente INNER JOIN Pedido",
        "INNER JOIN mantém somente correspondências."
      ],
      [
        "Cliente CROSS JOIN Pedido",
        "CROSS JOIN gera produto cartesiano."
      ],
      [
        "Pedido LEFT JOIN Cliente",
        "Preservaria todos os pedidos, não necessariamente todos os clientes."
      ]
    ]
  ],
  [
    "Junções e agregações SQL",
    "Uma consulta agrupa vendas por filial. Qual cláusula filtra somente filiais com SUM(valor) superior a 1000?",
    [
      [
        "HAVING SUM(valor) > 1000",
        "HAVING filtra grupos após a agregação."
      ],
      [
        "WHERE SUM(valor) > 1000",
        "WHERE filtra linhas antes da agregação no mesmo nível da consulta."
      ],
      [
        "ORDER BY SUM(valor) > 1000",
        "ORDER BY ordena resultados, não elimina grupos."
      ],
      [
        "GROUP BY SUM(valor) > 1000",
        "GROUP BY define agrupamento, não a condição de filtro agregado."
      ]
    ]
  ],
  [
    "Junções e agregações SQL",
    "Uma tabela possui cinco linhas, duas com valor NULL na coluna telefone. O que retorna COUNT(telefone)?",
    [
      [
        "3",
        "COUNT(coluna) conta valores não nulos."
      ],
      [
        "5",
        "COUNT(*) retornaria cinco."
      ],
      [
        "2",
        "Dois é a quantidade de valores nulos."
      ],
      [
        "0",
        "Existem três valores não nulos."
      ]
    ]
  ],
  [
    "Junções e agregações SQL",
    "Um cliente possui dois pedidos e três endereços. Uma consulta junta ambas as tabelas ao cliente sem outras restrições. Quantas linhas esse cliente produz?",
    [
      [
        "6",
        "Cada pedido combina com cada endereço: 2 × 3."
      ],
      [
        "5",
        "Não se somam as cardinalidades."
      ],
      [
        "3",
        "Três considera somente os endereços."
      ],
      [
        "2",
        "Dois considera somente os pedidos."
      ]
    ]
  ],
  [
    "Normalização e dependências funcionais",
    "Uma relação possui chave composta (pedido, produto), e nome_produto depende somente de produto. Qual problema ocorre?",
    [
      [
        "Dependência parcial de atributo não chave",
        "Um atributo depende de apenas parte da chave composta, contrariando a 2FN."
      ],
      [
        "Dependência transitiva obrigatoriamente",
        "O caso não exige dependência intermediária entre atributos não chave."
      ],
      [
        "Violação exclusiva da quarta forma normal",
        "A 4FN trata dependências multivaloradas."
      ],
      [
        "Ausência de chave primária",
        "A chave composta foi explicitamente fornecida."
      ]
    ]
  ],
  [
    "Normalização e dependências funcionais",
    "Em Funcionario(id, id_departamento, nome_departamento), id é a chave e id_departamento determina nome_departamento. Qual abordagem reduz redundância?",
    [
      [
        "Separar Departamento e referenciá-lo por chave estrangeira",
        "A separação elimina a dependência transitiva descrita, preservando a relação."
      ],
      [
        "Duplicar nome_departamento em novas colunas",
        "Duplicar aumenta redundância."
      ],
      [
        "Remover a chave de Funcionario",
        "Remover a chave não elimina a dependência."
      ],
      [
        "Armazenar todos os departamentos numa única célula",
        "Valores múltiplos em uma célula prejudicam a modelagem relacional."
      ]
    ]
  ],
  [
    "Normalização e dependências funcionais",
    "Qual é o significado de X → Y em uma dependência funcional?",
    [
      [
        "Tuplas com o mesmo X necessariamente têm o mesmo Y",
        "O valor de X determina univocamente o valor de Y."
      ],
      [
        "Y é sempre chave primária",
        "Y não precisa identificar a tupla inteira."
      ],
      [
        "X e Y precisam ter valores iguais",
        "Os atributos podem ter valores e domínios diferentes."
      ],
      [
        "X determina Y apenas quando X é numérico",
        "Dependências não se restringem a tipos numéricos."
      ]
    ]
  ],
  [
    "Normalização e dependências funcionais",
    "Uma relação armazena vários telefones de um cliente em uma única coluna de texto separada por vírgulas. Qual solução facilita tratar cada telefone como dado individual?",
    [
      [
        "Criar relação ClienteTelefone com uma linha por telefone",
        "Uma relação dependente permite consultar e restringir cada telefone individualmente."
      ],
      [
        "Criar uma cópia completa do cliente para cada atualização",
        "Duplicar dados completos introduz redundância desnecessária."
      ],
      [
        "Concatenar todos os telefones sem separador",
        "Concatenar dificulta a manipulação individual."
      ],
      [
        "Retirar a identificação do cliente",
        "Sem identificação perde-se o vínculo."
      ]
    ]
  ],
  [
    "Índices, B-tree e custo de consulta",
    "Qual índice convencional é especialmente adequado para consultas por intervalo ordenado, como data BETWEEN a AND b?",
    [
      [
        "B-tree",
        "B-tree mantém ordenação que permite percorrer faixas de chaves."
      ],
      [
        "Hash simples",
        "Hash convencional favorece igualdade, não ordenação por intervalo."
      ],
      [
        "Índice de bitmap obrigatoriamente",
        "Bitmap não é condição necessária."
      ],
      [
        "Nenhum índice pode atender intervalos",
        "Índices ordenados podem atender intervalos."
      ]
    ]
  ],
  [
    "Índices, B-tree e custo de consulta",
    "Uma tabela recebe muitas inserções. Qual custo normalmente acompanha a criação de índices adicionais?",
    [
      [
        "Manutenção dos índices nas escritas e espaço adicional",
        "Inserções e alterações relevantes precisam manter as estruturas de índice."
      ],
      [
        "Eliminação de toda manutenção do banco",
        "Índices exigem manutenção."
      ],
      [
        "Redução garantida do tempo de todas as escritas",
        "Não existe essa garantia."
      ],
      [
        "Impossibilidade de realizar SELECT",
        "SELECT continua disponível."
      ]
    ]
  ],
  [
    "Índices, B-tree e custo de consulta",
    "Um filtro retorna quase todas as linhas de uma tabela pequena. Por que o otimizador pode preferir varredura sequencial?",
    [
      [
        "Ler a tabela diretamente pode custar menos que acessar índice e registros",
        "O custo estimado depende da seletividade, tamanho e padrão de acesso."
      ],
      [
        "Índices são proibidos em tabelas pequenas",
        "Não há proibição geral."
      ],
      [
        "O filtro necessariamente contém erro sintático",
        "A escolha do plano não indica erro de sintaxe."
      ],
      [
        "Toda consulta que retorna muitas linhas deve usar hash",
        "Hash não é uma exigência."
      ]
    ]
  ],
  [
    "Índices, B-tree e custo de consulta",
    "Um índice composto ordenado por (departamento, data) pode favorecer qual consulta que utiliza seu prefixo inicial?",
    [
      [
        "WHERE departamento = 4 AND data >= '2026-01-01'",
        "A igualdade no primeiro campo seguida do intervalo no segundo pode delimitar a faixa do índice."
      ],
      [
        "WHERE LOWER(nome) = 'ana', sem coluna nome indexada",
        "O índice descrito não contém nome."
      ],
      [
        "WHERE salario > 5000, sem coluna salario indexada",
        "O índice descrito não contém salário."
      ],
      [
        "Qualquer filtro arbitrário com igual eficiência",
        "A utilidade depende dos predicados e do plano."
      ]
    ]
  ],
  [
    "ARP, tabela MAC e encaminhamento",
    "Um host IPv4 precisa enviar um pacote a um destino externo à sua sub-rede. Para qual endereço IP ele normalmente consulta ARP?",
    [
      [
        "Endereço do próximo salto na rede local",
        "ARP resolve o endereço de enlace do próximo salto local."
      ],
      [
        "Endereço do destino remoto em qualquer rede",
        "ARP não resolve diretamente hosts remotos através de roteadores."
      ],
      [
        "Endereço do servidor DNS obrigatoriamente",
        "DNS não é necessariamente o próximo salto."
      ],
      [
        "Endereço de broadcast da internet",
        "Não existe broadcast universal da internet para esse fim."
      ]
    ]
  ],
  [
    "ARP, tabela MAC e encaminhamento",
    "Um switch Ethernet aprende sua tabela de endereços MAC principalmente observando qual campo dos quadros recebidos?",
    [
      [
        "MAC de origem",
        "O switch associa o MAC de origem à porta de entrada."
      ],
      [
        "IP de destino",
        "O aprendizado Ethernet não depende do IP de destino."
      ],
      [
        "Porta TCP de origem",
        "Portas TCP pertencem à camada de transporte."
      ],
      [
        "TTL do pacote IP",
        "TTL pertence ao cabeçalho IP."
      ]
    ]
  ],
  [
    "ARP, tabela MAC e encaminhamento",
    "Um quadro unicast chega a um switch cuja tabela ainda não contém o MAC de destino. Qual ação é usual em uma VLAN Ethernet?",
    [
      [
        "Difundir pelas portas elegíveis da mesma VLAN, exceto a de entrada",
        "Unknown unicast flooding permite alcançar um destino ainda não aprendido."
      ],
      [
        "Descartar obrigatoriamente o quadro",
        "O descarte não é o comportamento padrão em uma bridge comum."
      ],
      [
        "Enviar para todas as VLANs",
        "A VLAN delimita a difusão de camada 2."
      ],
      [
        "Consultar DNS para obter a porta",
        "DNS não informa portas de encaminhamento Ethernet."
      ]
    ]
  ],
  [
    "ARP, tabela MAC e encaminhamento",
    "Qual associação é mantida normalmente pelo cache ARP de um host IPv4?",
    [
      [
        "Endereço IPv4 e endereço MAC do vizinho",
        "ARP resolve IPv4 em endereços de enlace em redes compatíveis."
      ],
      [
        "Nome DNS e número de processo",
        "Não é função do ARP."
      ],
      [
        "Porta TCP e usuário de domínio",
        "Não envolve autenticação de usuários."
      ],
      [
        "Endereço IPv6 e máscara IPv4",
        "IPv6 utiliza descoberta de vizinhos, não ARP convencional."
      ]
    ]
  ],
  [
    "DNS recursivo, autoritativo e cache",
    "Qual servidor fornece respostas definitivas para os registros da zona DNS que administra?",
    [
      [
        "Servidor autoritativo",
        "O autoritativo mantém os dados oficiais da zona."
      ],
      [
        "Servidor DHCP",
        "DHCP distribui parâmetros de rede."
      ],
      [
        "Switch de acesso",
        "Switch encaminha quadros."
      ],
      [
        "Servidor NTP",
        "NTP sincroniza relógios."
      ]
    ]
  ],
  [
    "DNS recursivo, autoritativo e cache",
    "Um registro DNS permanece em cache durante seu TTL. Qual efeito se espera de reduzir o TTL antes de uma mudança planejada?",
    [
      [
        "Caches passam a renovar registros com maior frequência após expirar o TTL anterior",
        "O TTL orienta a validade dos dados armazenados; valores antigos ainda podem permanecer até expirar."
      ],
      [
        "Todos os caches são apagados instantaneamente",
        "Reduzir o TTL não invalida retroativamente caches existentes."
      ],
      [
        "O DNS deixa de utilizar endereços IP",
        "DNS continua resolvendo registros normalmente."
      ],
      [
        "O registro passa a ser criptografado automaticamente",
        "TTL não é mecanismo de criptografia."
      ]
    ]
  ],
  [
    "DNS recursivo, autoritativo e cache",
    "Qual é o papel principal de um resolvedor recursivo DNS?",
    [
      [
        "Consultar servidores e devolver ao cliente uma resposta ou erro, utilizando cache quando possível",
        "O resolvedor realiza a resolução em nome do cliente."
      ],
      [
        "Distribuir endereços IP por DHCP",
        "DHCP tem finalidade distinta."
      ],
      [
        "Encaminhar quadros conforme MAC de destino",
        "Essa é função de comutação Ethernet."
      ],
      [
        "Autenticar usuários por Kerberos",
        "Kerberos é protocolo de autenticação."
      ]
    ]
  ],
  [
    "DNS recursivo, autoritativo e cache",
    "Qual tipo de registro DNS indica o servidor de recebimento de mensagens de um domínio?",
    [
      [
        "MX",
        "MX identifica servidores de correio e suas preferências."
      ],
      [
        "AAAA",
        "AAAA associa nome a endereço IPv6."
      ],
      [
        "PTR",
        "PTR é utilizado em resolução reversa."
      ],
      [
        "TXT obrigatoriamente",
        "TXT publica texto; não substitui a função de MX."
      ]
    ]
  ],
  [
    "TCP: congestionamento vs fluxo",
    "Qual mecanismo TCP evita que o emissor envie mais dados do que o receptor anuncia poder receber?",
    [
      [
        "Janela de recepção (rwnd)",
        "A rwnd é a janela anunciada para controle de fluxo."
      ],
      [
        "Janela de congestionamento (cwnd) exclusivamente",
        "cwnd limita envio conforme condições de congestionamento."
      ],
      [
        "TTL",
        "TTL limita encaminhamentos IP."
      ],
      [
        "Tabela ARP",
        "ARP resolve vizinhos locais."
      ]
    ]
  ],
  [
    "TCP: congestionamento vs fluxo",
    "Uma conexão detecta perda interpretada como congestionamento. Qual variável do emissor é diretamente ajustada por algoritmos clássicos de controle de congestionamento?",
    [
      [
        "cwnd",
        "A janela de congestionamento controla dados em trânsito conforme as condições de rede."
      ],
      [
        "MAC de origem",
        "MAC não controla congestionamento TCP."
      ],
      [
        "TTL inicial obrigatoriamente",
        "TTL não é a variável de controle de congestionamento."
      ],
      [
        "Porta de destino",
        "A porta identifica o serviço."
      ]
    ]
  ],
  [
    "TCP: congestionamento vs fluxo",
    "Se rwnd = 8 KiB e cwnd = 12 KiB, qual limite básico de dados não confirmados deve ser respeitado, desconsiderando outros fatores?",
    [
      [
        "8 KiB",
        "O envio fica limitado pela menor das duas janelas."
      ],
      [
        "12 KiB",
        "A janela de recepção é menor."
      ],
      [
        "20 KiB",
        "As janelas não se somam."
      ],
      [
        "4 KiB",
        "Não se calcula a diferença entre janelas."
      ]
    ]
  ],
  [
    "TCP: congestionamento vs fluxo",
    "Qual situação caracteriza controle de fluxo, e não primariamente controle de congestionamento?",
    [
      [
        "Receptor anuncia janela zero porque seu buffer está cheio",
        "Janela zero sinaliza falta de espaço no receptor."
      ],
      [
        "Aumento de perdas em gargalo compartilhado",
        "Perdas no gargalo podem sinalizar congestionamento."
      ],
      [
        "Redução da cwnd após sinal de congestionamento",
        "cwnd pertence ao controle de congestionamento."
      ],
      [
        "Ajuste da taxa pelo congestionamento observado no caminho",
        "Essa descrição é de controle de congestionamento."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,35000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==28
    return out
