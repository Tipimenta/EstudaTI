"""Prática V26: 51 casos de redes e segurança da informação."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v26 (redes e segurança)"
CASES=[
  [
    "DNS: registros e resolução",
    "O servidor web foi migrado para outro IPv4. Qual registro DNS deve apontar diretamente o nome do serviço para o novo IPv4?",
    [
      [
        "A",
        "O registro A associa um nome a um endereço IPv4."
      ],
      [
        "AAAA",
        "AAAA associa nomes a IPv6."
      ],
      [
        "MX",
        "MX indica servidores de correio."
      ],
      [
        "PTR",
        "PTR é normalmente utilizado na resolução reversa."
      ]
    ]
  ],
  [
    "DNS: registros e resolução",
    "Um administrador quer identificar o nome associado a 192.0.2.15 por resolução reversa. Qual tipo de registro deve consultar?",
    [
      [
        "PTR",
        "PTR é utilizado para mapear endereços a nomes nas zonas reversas."
      ],
      [
        "TXT",
        "TXT contém texto usado por diversos mecanismos."
      ],
      [
        "AAAA",
        "AAAA fornece endereço IPv6 a partir de nome."
      ],
      [
        "SRV",
        "SRV anuncia localização de serviços."
      ]
    ]
  ],
  [
    "DNS: registros e resolução",
    "Após atualizar o IP em uma zona autoritativa, alguns clientes ainda recebem o endereço anterior. Qual mecanismo pode explicar isso sem haver falha na atualização?",
    [
      [
        "Cache DNS ainda válido de acordo com o TTL anterior",
        "Respostas armazenadas podem permanecer válidas até expirar seu TTL."
      ],
      [
        "Conflito obrigatório de máscara de rede",
        "Máscara não explica por si só resposta DNS antiga."
      ],
      [
        "Conversão automática de registros A em MX",
        "Não ocorre essa conversão automática."
      ],
      [
        "Bloqueio obrigatório de todas as consultas UDP",
        "DNS pode funcionar via UDP e TCP; o caso não indica bloqueio."
      ]
    ]
  ],
  [
    "IPv4, sub-redes e DNS",
    "Um computador usa 192.168.40.35/27. Qual é o endereço de rede dessa interface?",
    [
      [
        "192.168.40.32",
        "/27 produz blocos de 32 endereços; 35 está no bloco 32–63."
      ],
      [
        "192.168.40.35",
        "35 é o endereço do host."
      ],
      [
        "192.168.40.64",
        "64 inicia o bloco seguinte."
      ],
      [
        "192.168.40.0",
        "0 inicia o primeiro bloco."
      ]
    ]
  ],
  [
    "IPv4, sub-redes e DNS",
    "Um equipamento acessa um servidor remoto pelo endereço IPv4, mas falha quando utiliza o nome. Qual verificação tem maior relação direta com esse sintoma?",
    [
      [
        "Consultar a resolução DNS e conferir o resolvedor configurado",
        "A conectividade por IP indica que a resolução de nomes merece investigação inicial."
      ],
      [
        "Substituir imediatamente a placa de rede",
        "O acesso por IP demonstra alguma conectividade."
      ],
      [
        "Alterar obrigatoriamente o tamanho do MTU",
        "MTU pode afetar tráfego, mas o sintoma não o indica diretamente."
      ],
      [
        "Remover todas as rotas do equipamento",
        "Remover rotas pode interromper a conectividade."
      ]
    ]
  ],
  [
    "IPv4, sub-redes e DNS",
    "Dois hosts usam 10.50.8.18/28 e 10.50.8.29/28. Considerando apenas o endereçamento, qual afirmação é correta?",
    [
      [
        "Estão na mesma sub-rede 10.50.8.16/28",
        "O bloco contém endereços de 16 a 31, com hosts usuais de 17 a 30."
      ],
      [
        "Estão em redes distintas porque o último octeto é diferente",
        "A máscara determina a rede, não a igualdade do endereço completo."
      ],
      [
        "29 é o broadcast da sub-rede",
        "O broadcast é 31."
      ],
      [
        "18 é o endereço de rede",
        "O endereço de rede é 16."
      ]
    ]
  ],
  [
    "NAT e redes privadas",
    "Uma empresa possui várias estações com endereços privados que acessam a internet compartilhando um único IPv4 público. Qual mecanismo diferencia as conexões simultâneas?",
    [
      [
        "PAT, mediante tradução de endereços e portas",
        "PAT pode distinguir fluxos por informações de transporte e manter mapeamentos."
      ],
      [
        "DNS reverso obrigatório",
        "DNS reverso resolve nomes, não traduz fluxos."
      ],
      [
        "ARP entre todos os computadores da internet",
        "ARP atua no enlace local."
      ],
      [
        "VLAN sem roteamento",
        "VLAN separa domínios de camada 2."
      ]
    ]
  ],
  [
    "NAT e redes privadas",
    "Qual afirmação sobre NAT e firewall é correta?",
    [
      [
        "Tradução de endereços e filtragem de tráfego são funções distintas, embora possam coexistir",
        "NAT altera informações de endereçamento; firewall aplica políticas de tráfego."
      ],
      [
        "Todo NAT garante inspeção completa de aplicações",
        "NAT não garante inspeção de aplicação."
      ],
      [
        "NAT elimina a necessidade de políticas de acesso",
        "Tradução não substitui controles de segurança."
      ],
      [
        "Firewall sempre exige traduzir todos os endereços",
        "É possível filtrar sem traduzir endereços."
      ]
    ]
  ],
  [
    "NAT e redes privadas",
    "Qual endereço pertence ao bloco privado IPv4 172.16.0.0/12?",
    [
      [
        "172.27.18.5",
        "O bloco abrange de 172.16.0.0 a 172.31.255.255."
      ],
      [
        "172.32.18.5",
        "32 está fora do intervalo."
      ],
      [
        "172.15.18.5",
        "15 está abaixo do intervalo."
      ],
      [
        "192.169.18.5",
        "192.169 não pertence ao bloco indicado."
      ]
    ]
  ],
  [
    "OSI, TCP/IP e encapsulamento (aprofundamento)",
    "Ao enviar dados de uma aplicação por TCP sobre IPv4 e Ethernet, qual sequência representa o encapsulamento do conteúdo da aplicação, do interior ao exterior?",
    [
      [
        "Dados, segmento TCP, pacote IPv4, quadro Ethernet",
        "A camada de transporte encapsula os dados, a de rede encapsula o segmento e a de enlace encapsula o pacote."
      ],
      [
        "Dados, quadro Ethernet, segmento TCP, pacote IPv4",
        "O quadro fica externamente ao pacote IP."
      ],
      [
        "Quadro Ethernet, dados, pacote IPv4, segmento TCP",
        "A sequência não corresponde às camadas."
      ],
      [
        "Pacote IPv4, dados, quadro Ethernet, segmento TCP",
        "O pacote IP não fica dentro do segmento TCP."
      ]
    ]
  ],
  [
    "OSI, TCP/IP e encapsulamento (aprofundamento)",
    "Um roteador IPv4 encaminha um pacote entre dois enlaces Ethernet sem NAT. O que normalmente é reconstruído para o próximo enlace?",
    [
      [
        "O quadro de enlace, com endereços MAC adequados ao próximo salto",
        "O roteador remove o encapsulamento de entrada e cria o de saída; o destino IP permanece, salvo outros mecanismos."
      ],
      [
        "O conteúdo da aplicação necessariamente",
        "Encaminhamento normal não reescreve o conteúdo de aplicação."
      ],
      [
        "O endereço IP de destino necessariamente",
        "Sem NAT ou outro mecanismo, o destino permanece."
      ],
      [
        "A porta TCP de destino necessariamente",
        "O roteamento normal não exige modificar portas."
      ]
    ]
  ],
  [
    "OSI, TCP/IP e encapsulamento (aprofundamento)",
    "Qual campo de um pacote IPv4 é decrementado a cada encaminhamento normal por um roteador?",
    [
      [
        "TTL",
        "TTL limita a vida do pacote em saltos e evita circulação indefinida."
      ],
      [
        "Porta de origem TCP",
        "Porta TCP pertence ao segmento."
      ],
      [
        "Número de sequência TCP",
        "Número de sequência TCP não é contador de saltos."
      ],
      [
        "Endereço MAC do destino final",
        "MAC do próximo salto pertence ao quadro, não ao cabeçalho IPv4."
      ]
    ]
  ],
  [
    "Roteamento estático e dinâmico",
    "Uma tabela possui rotas 10.0.0.0/8 pelo enlace A, 10.24.0.0/16 pelo B e 10.24.8.0/24 pelo C. Para 10.24.8.50, qual rota é selecionada pela regra do prefixo mais longo?",
    [
      [
        "A rota /24 pelo C",
        "/24 é o prefixo correspondente mais específico."
      ],
      [
        "A rota /8 pelo A",
        "/8 cobre o destino, mas é menos específico."
      ],
      [
        "A rota /16 pelo B",
        "/16 também é menos específico."
      ],
      [
        "As três obrigatoriamente em rodízio",
        "A regra não exige balancear rotas com prefixos diferentes."
      ]
    ]
  ],
  [
    "Roteamento estático e dinâmico",
    "Uma filial possui apenas uma saída para redes externas. Qual entrada representa uma rota padrão IPv4?",
    [
      [
        "0.0.0.0/0 com próximo salto adequado",
        "/0 corresponde a qualquer destino quando não houver rota mais específica."
      ],
      [
        "127.0.0.1/32",
        "Loopback não é rota padrão."
      ],
      [
        "255.255.255.255/32",
        "Esse endereço representa broadcast limitado."
      ],
      [
        "169.254.0.0/16",
        "169.254/16 é associado a endereçamento link-local."
      ]
    ]
  ],
  [
    "Roteamento estático e dinâmico",
    "Em uma malha com caminhos alternativos, deseja-se que os roteadores aprendam mudanças de topologia automaticamente. Qual abordagem é mais apropriada?",
    [
      [
        "Configurar protocolo de roteamento dinâmico adequado",
        "Protocolos dinâmicos trocam informações e recalculam rotas conforme mudanças."
      ],
      [
        "Usar somente rotas estáticas sem mecanismo de acompanhamento",
        "Rotas estáticas sem acompanhamento não aprendem topologia."
      ],
      [
        "Alterar manualmente cada endereço MAC de usuário",
        "MAC de usuário não substitui aprendizado de rotas."
      ],
      [
        "Criar registros MX para os roteadores",
        "MX é um registro DNS de correio."
      ]
    ]
  ],
  [
    "Subnetting IPv4, CIDR e VLSM (aprofundamento)",
    "Partindo de 10.80.0.0/24, qual menor bloco convencional comporta 45 hosts utilizáveis, desconsiderando usos especiais de /31 e /32?",
    [
      [
        "/26",
        "/26 oferece 64 endereços, dos quais 62 são convencionalmente utilizáveis."
      ],
      [
        "/27",
        "/27 oferece 30 hosts utilizáveis."
      ],
      [
        "/28",
        "/28 oferece 14 hosts utilizáveis."
      ],
      [
        "/25",
        "/25 comporta os hosts, mas não é o menor bloco."
      ]
    ]
  ],
  [
    "Subnetting IPv4, CIDR e VLSM (aprofundamento)",
    "Uma rede 192.168.77.0/24 precisa de sub-redes para 100, 50 e 20 hosts. Qual conjunto de prefixos atende às necessidades com menor consumo por sub-rede?",
    [
      [
        "/25, /26 e /27, respectivamente",
        "As capacidades usuais são 126, 62 e 30 hosts, respectivamente."
      ],
      [
        "/26, /27 e /28, respectivamente",
        "Cada capacidade seria insuficiente para a demanda correspondente."
      ],
      [
        "/24, /24 e /24, respectivamente",
        "Três /24 não cabem no bloco inicial e desperdiçam endereços."
      ],
      [
        "/27, /26 e /25, respectivamente",
        "A primeira sub-rede suportaria somente 30 hosts."
      ]
    ]
  ],
  [
    "Subnetting IPv4, CIDR e VLSM (aprofundamento)",
    "Qual prefixo sumariza exatamente 10.90.12.0/24 e 10.90.13.0/24, sem incluir outros blocos /24?",
    [
      [
        "10.90.12.0/23",
        "Os blocos são contíguos e alinhados; /23 cobre os terceiros octetos 12 e 13."
      ],
      [
        "10.90.12.0/22",
        "/22 também inclui 14 e 15."
      ],
      [
        "10.90.13.0/24",
        "Inclui apenas um dos blocos."
      ],
      [
        "10.90.0.0/16",
        "Inclui muitos outros endereços."
      ]
    ]
  ],
  [
    "VLAN, trunk e 802.1Q",
    "Dois switches precisam transportar tráfego de várias VLANs pelo mesmo enlace físico. Qual configuração é normalmente utilizada?",
    [
      [
        "Trunk com identificação 802.1Q das VLANs, conforme configuração",
        "802.1Q permite identificar quadros pertencentes a diferentes VLANs no enlace compartilhado."
      ],
      [
        "Porta de acesso restrita a uma única VLAN em ambas as extremidades",
        "Uma porta de acesso comum não transporta todas as VLANs dessa forma."
      ],
      [
        "Servidor DNS reverso no cabo",
        "DNS não realiza separação de quadros."
      ],
      [
        "Desativação obrigatória de todas as VLANs",
        "Desativar VLANs elimina a segmentação pretendida."
      ]
    ]
  ],
  [
    "VLAN, trunk e 802.1Q",
    "Um computador na VLAN 12 precisa comunicar-se com outro na VLAN 24, em sub-redes distintas. Qual função é necessária?",
    [
      [
        "Roteamento entre VLANs, com políticas de acesso pertinentes",
        "A comunicação entre redes IP distintas requer função de camada 3."
      ],
      [
        "Somente aumentar a velocidade da porta de acesso",
        "Velocidade não estabelece roteamento."
      ],
      [
        "Somente configurar o mesmo nome de grupo de trabalho",
        "Grupo de trabalho não determina encaminhamento IP."
      ],
      [
        "Somente renovar o registro PTR",
        "PTR trata resolução reversa."
      ]
    ]
  ],
  [
    "VLAN, trunk e 802.1Q",
    "Qual benefício decorre diretamente de separar estações em VLANs distintas em switches adequadamente configurados?",
    [
      [
        "Separação dos domínios de broadcast de camada 2",
        "Cada VLAN delimita um domínio lógico de broadcast Ethernet."
      ],
      [
        "Criptografia obrigatória de todos os quadros",
        "VLAN não cifra quadros por si só."
      ],
      [
        "Eliminação de toda necessidade de controle de acesso",
        "A comunicação entre segmentos ainda precisa de políticas."
      ],
      [
        "Garantia de que não haverá congestionamento",
        "Segmentação não elimina todos os gargalos."
      ]
    ]
  ],
  [
    "Autenticação multifator e acesso",
    "Uma aplicação solicita uma senha e uma segunda senha memorizada. Isso constitui necessariamente autenticação multifator?",
    [
      [
        "Não, ambas pertencem ao fator conhecimento",
        "MFA exige fatores de categorias distintas, não apenas duas verificações."
      ],
      [
        "Sim, porque há dois campos de senha",
        "Dois campos podem pertencer ao mesmo fator."
      ],
      [
        "Sim, porque o segundo campo é preenchido depois",
        "Ordem temporal não define categoria."
      ],
      [
        "Sim, porque as senhas possuem comprimentos diferentes",
        "Comprimento não altera a natureza do fator."
      ]
    ]
  ],
  [
    "Autenticação multifator e acesso",
    "Uma organização usa senha e uma chave física criptográfica para autenticação. Quais fatores estão combinados?",
    [
      [
        "Conhecimento e posse",
        "A senha é algo conhecido e a chave física é algo possuído."
      ],
      [
        "Conhecimento e conhecimento",
        "A chave não é outro segredo memorizado."
      ],
      [
        "Inerência e localização exclusivamente",
        "Não há característica biométrica no cenário."
      ],
      [
        "Posse e posse exclusivamente",
        "A senha representa conhecimento."
      ]
    ]
  ],
  [
    "Autenticação multifator e acesso",
    "Um funcionário muda de função e não precisa mais dos privilégios administrativos anteriores. Qual procedimento é adequado?",
    [
      [
        "Revisar permissões, retirar acessos desnecessários e registrar a alteração",
        "A gestão do ciclo de vida de acesso deve acompanhar as atribuições atuais."
      ],
      [
        "Manter todos os privilégios por tempo indeterminado",
        "Privilégios acumulados aumentam exposição."
      ],
      [
        "Criar conta administrativa compartilhada",
        "Contas coletivas prejudicam responsabilização."
      ],
      [
        "Desabilitar autenticação multifator para facilitar a mudança",
        "MFA não impede a revisão de permissões."
      ]
    ]
  ],
  [
    "CIA, controle de acesso e autenticação",
    "Uma aplicação permite consultar um registro, mas impede sua edição para usuários com perfil de leitura. Qual mecanismo está diretamente representado?",
    [
      [
        "Autorização diferenciada por operação",
        "A autorização define quais operações um usuário pode executar."
      ],
      [
        "Somente identificação do nome do usuário",
        "Identificação não determina permissões."
      ],
      [
        "Criptografia obrigatória de todos os registros",
        "Criptografia não é necessária para demonstrar essa distinção."
      ],
      [
        "Disponibilidade física do servidor",
        "Disponibilidade não estabelece perfis de leitura."
      ]
    ]
  ],
  [
    "CIA, controle de acesso e autenticação",
    "Uma instituição mantém trilhas de auditoria protegidas contra alteração para acompanhar modificações de cadastros. Qual objetivo é diretamente favorecido?",
    [
      [
        "Rastreabilidade e verificação da integridade dos registros de auditoria",
        "Registros protegidos ajudam a investigar operações e preservar evidências."
      ],
      [
        "Garantia absoluta de que não ocorrerão incidentes",
        "Auditoria não impede necessariamente todo incidente."
      ],
      [
        "Eliminação de toda necessidade de autorização",
        "A autorização continua necessária."
      ],
      [
        "Anonimato obrigatório de todos os operadores",
        "Rastreabilidade normalmente exige atribuição confiável das ações."
      ]
    ]
  ],
  [
    "CIA, controle de acesso e autenticação",
    "Em um modelo RBAC, qual critério normalmente orienta a atribuição de permissões?",
    [
      [
        "Papéis vinculados às responsabilidades de trabalho",
        "RBAC associa permissões a papéis e usuários a esses papéis."
      ],
      [
        "Somente a ordem alfabética dos nomes",
        "Ordem alfabética não define responsabilidade."
      ],
      [
        "O tamanho do endereço IP",
        "Endereço IP não representa papel de trabalho."
      ],
      [
        "O número de letras da senha",
        "Comprimento de senha não determina autorização."
      ]
    ]
  ],
  [
    "Criptografia simétrica, assimétrica e hash",
    "Uma empresa precisa cifrar grandes volumes de dados com uma chave secreta compartilhada. Qual classe de mecanismo atende diretamente ao objetivo?",
    [
      [
        "Criptografia simétrica",
        "Cifras simétricas são adequadas para proteção eficiente de grandes volumes, com gestão segura da chave."
      ],
      [
        "Função hash sem chave",
        "Hash não permite recuperar o texto original."
      ],
      [
        "Assinatura digital isolada",
        "Assinar não implica confidencialidade."
      ],
      [
        "Codificação Base64",
        "Base64 representa bytes em texto, sem sigilo."
      ]
    ]
  ],
  [
    "Criptografia simétrica, assimétrica e hash",
    "Ao comparar um hash SHA-256 calculado com um resumo esperado obtido por canal confiável, qual conclusão é razoável quando coincidem?",
    [
      [
        "Há forte evidência de integridade dos bytes, dadas as garantias do algoritmo e da referência",
        "Comparar com referência confiável permite detectar alterações com alta confiança."
      ],
      [
        "O conteúdo é necessariamente verdadeiro",
        "Hash não verifica a veracidade do conteúdo."
      ],
      [
        "O autor do arquivo foi identificado automaticamente",
        "Autoria requer evidência adicional."
      ],
      [
        "O arquivo está necessariamente cifrado",
        "Hash não implica criptografia reversível."
      ]
    ]
  ],
  [
    "Criptografia simétrica, assimétrica e hash",
    "Para enviar uma mensagem cifrada que somente o destinatário possa recuperar, em um esquema assimétrico apropriado, qual chave pública pode ser usada para proteção da mensagem ou de sua chave de sessão?",
    [
      [
        "A chave pública do destinatário",
        "A chave pública do destinatário permite proteção destinada à chave privada correspondente."
      ],
      [
        "A chave privada do destinatário divulgada a todos",
        "A chave privada deve permanecer protegida."
      ],
      [
        "A chave pública de qualquer terceiro",
        "Uma chave de terceiro não vincula a recuperação ao destinatário."
      ],
      [
        "Um hash público da mensagem como única chave secreta",
        "Hash público não oferece o segredo necessário."
      ]
    ]
  ],
  [
    "Criptografia, TLS, hashes e IAM (aprofundamento)",
    "Um cliente HTTPS recebe um certificado válido para um nome diferente daquele que solicitou. Qual comportamento preserva a autenticação do servidor?",
    [
      [
        "Rejeitar a conexão ou reportar falha de verificação de identidade",
        "A verificação precisa incluir a identidade esperada, além da cadeia e validade."
      ],
      [
        "Aceitar automaticamente porque a data do certificado é válida",
        "Validade temporal sozinha não prova identidade correta."
      ],
      [
        "Ignorar a identidade sempre que houver cifragem",
        "Cifragem sem autenticação adequada não impede intermediação indevida."
      ],
      [
        "Desabilitar todas as verificações de certificados",
        "Desabilitar verificação prejudica a autenticação."
      ]
    ]
  ],
  [
    "Criptografia, TLS, hashes e IAM (aprofundamento)",
    "Por que senhas armazenadas devem utilizar função de derivação apropriada com salt individual e custo ajustado?",
    [
      [
        "Para dificultar ataques por adivinhação e impedir reaproveitamento simples de tabelas pré-computadas",
        "Salt reduz reaproveitamento e custo configurável torna tentativas mais caras; não elimina o risco."
      ],
      [
        "Para possibilitar decifrar todas as senhas com uma chave pública",
        "A derivação de senha não tem finalidade de decifração."
      ],
      [
        "Para substituir a autenticação do usuário",
        "Verificação de credenciais continua necessária."
      ],
      [
        "Para garantir que senhas iguais tenham sempre o mesmo valor armazenado",
        "Salt individual tende a produzir valores diferentes."
      ]
    ]
  ],
  [
    "Criptografia, TLS, hashes e IAM (aprofundamento)",
    "Em um sistema IAM, qual procedimento reduz o risco de uma credencial de serviço comprometida permanecer válida indefinidamente?",
    [
      [
        "Utilizar credenciais com escopo e validade limitados, com renovação e revogação controladas",
        "Limitar escopo e duração reduz a exposição e facilita revogação."
      ],
      [
        "Conceder credencial administrativa permanente a cada serviço",
        "Credenciais permanentes privilegiadas ampliam impacto."
      ],
      [
        "Compartilhar a mesma credencial entre todos os ambientes",
        "Compartilhamento amplia o alcance do comprometimento."
      ],
      [
        "Registrar credenciais secretas em logs públicos",
        "Logs públicos podem expor segredos."
      ]
    ]
  ],
  [
    "Criptografia, backup e incidentes",
    "Uma equipe descobre que um arquivo sensível foi enviado sem proteção a destinatário não autorizado. Qual propriedade foi diretamente comprometida?",
    [
      [
        "Confidencialidade",
        "A informação foi divulgada a quem não estava autorizado."
      ],
      [
        "Disponibilidade necessariamente",
        "O arquivo pode continuar disponível."
      ],
      [
        "Integridade necessariamente",
        "Não foi descrita alteração."
      ],
      [
        "Capacidade de processamento",
        "Não se trata de desempenho."
      ]
    ]
  ],
  [
    "Criptografia, backup e incidentes",
    "Um backup cifrado será restaurado em ambiente alternativo. Além da integridade da cópia, qual recurso é essencial para recuperar dados protegidos?",
    [
      [
        "A chave ou mecanismo de recuperação autorizado correspondente",
        "A recuperação depende de acesso legítimo às chaves necessárias e dos componentes do processo."
      ],
      [
        "Somente o endereço IP do servidor original",
        "IP não decifra conteúdo."
      ],
      [
        "Somente o nome da extensão do arquivo",
        "Extensão não fornece a chave."
      ],
      [
        "A senha de um usuário sem autorização para a chave",
        "Uma senha sem acesso às chaves não basta."
      ]
    ]
  ],
  [
    "Criptografia, backup e incidentes",
    "Após detectar atividade anômala em um servidor, a equipe precisa preservar informações para investigação. Qual conduta é apropriada?",
    [
      [
        "Registrar horários, coletar evidências de forma controlada e documentar as ações",
        "Documentação e coleta controlada preservam rastreabilidade e utilidade das evidências."
      ],
      [
        "Excluir imediatamente todos os registros",
        "Excluir registros pode prejudicar investigação."
      ],
      [
        "Modificar evidências originais para simplificar o relatório",
        "Alterar originais pode comprometer integridade."
      ],
      [
        "Divulgar registros sensíveis em canais públicos",
        "Divulgação indiscriminada pode gerar novo incidente."
      ]
    ]
  ],
  [
    "Cópias de segurança e ransomware",
    "Uma organização mantém cópias de segurança no mesmo armazenamento e com as mesmas credenciais utilizadas pelos servidores de produção. Qual melhoria reduz o risco de comprometimento simultâneo?",
    [
      [
        "Manter cópia independente, isolada ou imutável, com credenciais e controles separados",
        "Separar domínios de acesso e proteger cópias contra alteração reduz falhas correlacionadas."
      ],
      [
        "Aumentar apenas a frequência de cópias no mesmo local",
        "Frequência não impede comprometimento conjunto."
      ],
      [
        "Renomear diariamente a pasta de backup",
        "Renomear não constitui isolamento."
      ],
      [
        "Desabilitar verificações de restauração",
        "Testes são importantes para confirmar recuperabilidade."
      ]
    ]
  ],
  [
    "Cópias de segurança e ransomware",
    "O painel mostra todos os backups como concluídos com sucesso. Qual evidência adicional permite avaliar melhor sua recuperabilidade?",
    [
      [
        "Teste periódico de restauração com verificação de consistência",
        "Restauração testada demonstra a capacidade de recuperar e validar informações."
      ],
      [
        "Captura de tela apenas do logotipo do software",
        "Logotipo não comprova funcionamento."
      ],
      [
        "Confirmação de compra da licença",
        "Licença não demonstra recuperação."
      ],
      [
        "Listagem de nomes dos usuários sem registros de teste",
        "Lista de usuários não comprova restauração."
      ]
    ]
  ],
  [
    "Cópias de segurança e ransomware",
    "Qual característica torna snapshots isoladamente insuficientes como estratégia completa de backup?",
    [
      [
        "Podem depender do mesmo armazenamento ou domínio de falha do ambiente original",
        "Snapshots podem compartilhar dependências com a origem; cópias independentes reduzem riscos."
      ],
      [
        "São sempre fisicamente independentes do sistema original",
        "A independência não é garantida."
      ],
      [
        "Garantem retenção infinita sem custo",
        "Capacidade e retenção têm limites."
      ],
      [
        "Eliminam toda necessidade de testes de recuperação",
        "Testes continuam necessários."
      ]
    ]
  ],
  [
    "Gestão de riscos e tratamento",
    "Uma instituição compra seguro para reduzir a exposição financeira associada a determinado incidente. Qual forma de tratamento está diretamente representada?",
    [
      [
        "Compartilhamento ou transferência contratual de parte do risco",
        "O seguro pode compartilhar consequências financeiras, mas outros riscos permanecem."
      ],
      [
        "Eliminação de toda vulnerabilidade técnica",
        "Seguro não remove necessariamente vulnerabilidades."
      ],
      [
        "Aceitação sem qualquer medida adicional",
        "Existe medida de tratamento contratual."
      ],
      [
        "Aumento obrigatório da probabilidade do evento",
        "Não há aumento obrigatório de probabilidade."
      ]
    ]
  ],
  [
    "Gestão de riscos e tratamento",
    "Uma equipe classifica um risco com impacto elevado e probabilidade baixa. Qual procedimento é adequado?",
    [
      [
        "Aplicar critérios de avaliação definidos e considerar consequências críticas antes de priorizar",
        "Avaliação considera probabilidade, consequências e critérios institucionais."
      ],
      [
        "Descartar o risco somente porque a probabilidade é baixa",
        "Consequências severas podem justificar tratamento."
      ],
      [
        "Priorizar apenas pela idade do equipamento",
        "Idade isolada não define criticidade."
      ],
      [
        "Usar uma classificação aleatória",
        "Classificação deve ser fundamentada."
      ]
    ]
  ],
  [
    "Gestão de riscos e tratamento",
    "Após implementar um controle, qual etapa permite verificar se a redução de risco estimada se mantém ao longo do tempo?",
    [
      [
        "Monitoramento e revisão da eficácia do controle e do risco residual",
        "Riscos e controles mudam; revisão periódica avalia eficácia e necessidade de ajustes."
      ],
      [
        "Exclusão de todos os registros anteriores",
        "Histórico auxilia a avaliação."
      ],
      [
        "Encerramento definitivo da gestão de riscos",
        "Gestão de riscos é contínua."
      ],
      [
        "Aceitação automática de qualquer falha futura",
        "Falhas exigem avaliação conforme critérios."
      ]
    ]
  ],
  [
    "Governança · Inventário de ativos, classificação e riscos",
    "Um inventário registra apenas número de patrimônio, sem identificar serviço associado, responsável ou criticidade. Qual complemento auxilia a gestão de riscos?",
    [
      [
        "Registrar dependências, responsabilidade, classificação e criticidade dos ativos",
        "O contexto de uso e responsabilidade permite avaliar impactos e priorizar proteção."
      ],
      [
        "Excluir a identificação patrimonial",
        "Identificação patrimonial continua útil."
      ],
      [
        "Ordenar os ativos apenas pela cor",
        "Cor não indica impacto."
      ],
      [
        "Manter informações de propriedade desconhecidas",
        "Responsabilidade clara favorece governança."
      ]
    ]
  ],
  [
    "Governança · Inventário de ativos, classificação e riscos",
    "Uma base de dados contém informações cuja exposição pode causar dano significativo. Qual uso adequado da classificação da informação?",
    [
      [
        "Definir controles proporcionais de acesso, armazenamento e compartilhamento",
        "A classificação orienta proteção conforme sensibilidade, requisitos e impactos."
      ],
      [
        "Permitir acesso livre por ser um registro digital",
        "Formato digital não determina publicidade."
      ],
      [
        "Substituir backups por etiquetas de classificação",
        "Classificar não cria cópias recuperáveis."
      ],
      [
        "Considerar todos os registros públicos automaticamente",
        "A publicidade depende do contexto e das regras aplicáveis."
      ]
    ]
  ],
  [
    "Governança · Inventário de ativos, classificação e riscos",
    "Um novo servidor virtual passa a executar processo essencial. Qual ação deve acompanhar a entrada em operação?",
    [
      [
        "Atualizar inventário, identificar responsáveis e dependências e reavaliar riscos",
        "Ativos virtuais também precisam ser governados e avaliados conforme criticidade."
      ],
      [
        "Ignorar o ativo porque não existe como equipamento físico separado",
        "Virtualização não elimina a condição de ativo."
      ],
      [
        "Cadastrar somente o nome comercial do hipervisor",
        "Nome do hipervisor não descreve dependências."
      ],
      [
        "Eliminar a documentação dos serviços antigos",
        "Documentação anterior pode continuar necessária."
      ]
    ]
  ],
  [
    "Incidentes, continuidade, RTO/RPO e recuperação (aprofundamento)",
    "Uma instituição define RPO de 30 minutos para determinada aplicação. Qual interpretação é correta?",
    [
      [
        "A perda temporal de dados aceitável deve ficar limitada a aproximadamente 30 minutos segundo o objetivo definido",
        "RPO indica o ponto temporal de recuperação desejado e a perda de dados tolerada."
      ],
      [
        "Todo incidente deve ser detectado em 30 minutos",
        "Tempo de detecção é outro indicador."
      ],
      [
        "O serviço deve voltar necessariamente em 30 minutos",
        "Tempo de restabelecimento corresponde ao RTO."
      ],
      [
        "O backup deve permanecer armazenado por apenas 30 minutos",
        "Retenção das cópias é uma política distinta."
      ]
    ]
  ],
  [
    "Incidentes, continuidade, RTO/RPO e recuperação (aprofundamento)",
    "Um serviço tem objetivo RTO de duas horas. Em uma simulação, a restauração levou três horas e os dados retornaram sem perda. Qual avaliação é adequada?",
    [
      [
        "O objetivo de tempo de recuperação não foi cumprido, apesar da recuperação integral dos dados",
        "RTO trata duração tolerada para recuperação; ausência de perda não compensa o tempo excedido."
      ],
      [
        "O RTO foi cumprido porque não houve perda de dados",
        "Confunde RTO com RPO."
      ],
      [
        "A simulação demonstra recuperação instantânea",
        "Três horas não são instantâneas."
      ],
      [
        "O RPO é necessariamente de três horas",
        "RPO não se confunde com duração da restauração."
      ]
    ]
  ],
  [
    "Incidentes, continuidade, RTO/RPO e recuperação (aprofundamento)",
    "Um plano de continuidade lista responsáveis, mas nunca foi testado e não estabelece dependências essenciais. Qual melhoria aumenta a confiança operacional?",
    [
      [
        "Mapear dependências e executar exercícios de continuidade com registro de resultados e ajustes",
        "Testes e mapeamento permitem identificar obstáculos reais e corrigir lacunas."
      ],
      [
        "Considerar o plano validado somente porque possui assinaturas",
        "Aprovação documental não comprova execução."
      ],
      [
        "Eliminar contatos alternativos",
        "Contatos alternativos apoiam resposta."
      ],
      [
        "Dispensar participação dos responsáveis pelos serviços",
        "Responsáveis ajudam a validar procedimentos e prioridades."
      ]
    ]
  ],
  [
    "NIST CSF 2.0 e governança",
    "No CSF 2.0, qual função estabelece e acompanha estratégia, expectativas e políticas de gestão de riscos cibernéticos?",
    [
      [
        "Govern (GV)",
        "Govern trata estratégia, papéis, políticas e supervisão de riscos."
      ],
      [
        "Detect (DE)",
        "Detect trata descoberta e análise de eventos."
      ],
      [
        "Recover (RC)",
        "Recover trata recuperação."
      ],
      [
        "Respond (RS)",
        "Respond trata ações diante de incidentes."
      ]
    ]
  ],
  [
    "NIST CSF 2.0 e governança",
    "Uma organização define perfil atual e perfil-alvo para comparar resultados de segurança e priorizar melhorias. Qual uso do CSF é representado?",
    [
      [
        "Comparação entre resultados atuais e desejados para orientar um plano de melhoria",
        "Perfis ajudam a organizar resultados e lacunas segundo necessidades institucionais."
      ],
      [
        "Certificação automática obrigatória de conformidade",
        "O framework não concede automaticamente certificação."
      ],
      [
        "Substituição integral de inventários e avaliação de riscos",
        "Inventários e avaliações sustentam a análise."
      ],
      [
        "Garantia de que todas as ameaças serão eliminadas",
        "Não existe garantia de risco zero."
      ]
    ]
  ],
  [
    "NIST CSF 2.0 e governança",
    "Qual associação entre atividade e função do CSF 2.0 é mais direta?",
    [
      [
        "Investigar evento de segurança já identificado e coordenar resposta — Respond",
        "Respond contempla ações após detecção de incidente, incluindo gestão e análise."
      ],
      [
        "Restaurar operações afetadas — Identify",
        "Restabelecimento corresponde a Recover."
      ],
      [
        "Definir estratégia institucional de risco — Recover",
        "Estratégia e supervisão correspondem a Govern."
      ],
      [
        "Aplicar medidas de proteção de acesso — Detect",
        "Medidas de acesso se relacionam principalmente a Protect."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,45000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==51
    return out
