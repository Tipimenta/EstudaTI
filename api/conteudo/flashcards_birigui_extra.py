"""Cartões autorais de recuperação ativa: expansão inicial de Birigui/ACCESS."""
CARDS = {
  "Quadro Ethernet: MAC, EtherType, dados e FCS": [
    [
      "Quantos bits tem um endereço MAC Ethernet?",
      "48 bits (6 bytes)."
    ],
    [
      "Qual campo indica o protocolo encapsulado no Ethernet II?",
      "EtherType."
    ],
    [
      "Qual é a função do FCS?",
      "Detectar corrupção do quadro; não é criptografia."
    ],
    [
      "O switch aprende MAC de origem ou de destino?",
      "De origem, associado à porta e à VLAN."
    ]
  ],
  "MAC: OUI, U/L e I/G no primeiro octeto": [
    [
      "O que I/G = 1 indica em um MAC?",
      "Endereço de grupo (multicast)."
    ],
    [
      "O que U/L = 1 indica?",
      "Endereço administrado localmente."
    ],
    [
      "O MAC 02:00:00:12:34:56 é individual ou multicast?",
      "Individual: o bit I/G é zero."
    ],
    [
      "O OUI tradicional MA-L tem quantos bits?",
      "24 bits."
    ]
  ],
  "ARP, gateway padrão e comunicação entre sub-redes": [
    [
      "O ARP resolve qual relação?",
      "IPv4 para endereço de enlace na rede local."
    ],
    [
      "Qual MAC recebe o quadro para um IP fora da sub-rede?",
      "O MAC do próximo salto, normalmente o gateway."
    ],
    [
      "ARP atravessa roteadores para localizar hosts remotos?",
      "Não; opera no domínio de enlace local."
    ],
    [
      "Qual endereço orienta o roteamento entre redes?",
      "O endereço IP de destino."
    ]
  ],
  "IPv4: máscaras binárias, CIDR e VLSM": [
    [
      "Quantos endereços totais há em um prefixo IPv4 /26?",
      "64 (2 elevado a 6)."
    ],
    [
      "Quantos hosts usuais cabem em /27?",
      "30, descontando rede e broadcast."
    ],
    [
      "Qual máscara decimal corresponde a /24?",
      "255.255.255.0."
    ],
    [
      "O que o VLSM permite?",
      "Usar prefixos de tamanhos diferentes conforme a necessidade."
    ]
  ],
  "Rota mais específica, rotas estáticas e OSPF": [
    [
      "Qual rota vence: /24 ou /16, se ambas casam com o destino?",
      "A /24, por ser mais específica."
    ],
    [
      "O que representa 0.0.0.0/0?",
      "A rota padrão IPv4."
    ],
    [
      "OSPF é protocolo de estado de enlace ou vetor de distância?",
      "Estado de enlace."
    ],
    [
      "Quem configura uma rota estática?",
      "O administrador ou uma automação de configuração."
    ]
  ],
  "TCP: handshake, sequência, ACK e retransmissão": [
    [
      "Quais são as três etapas do handshake TCP?",
      "SYN, SYN-ACK, ACK."
    ],
    [
      "O que significa ACK no TCP?",
      "Confirmação de recebimento; indica a próxima sequência esperada."
    ],
    [
      "Como o TCP reage a segmentos perdidos?",
      "Pode retransmiti-los."
    ],
    [
      "O TCP preserva fronteiras de mensagens da aplicação?",
      "Não; oferece um fluxo de bytes."
    ]
  ],
  "UDP, ICMP e escolha de transporte": [
    [
      "UDP garante entrega ordenada?",
      "Não; isso precisa ser tratado quando necessário."
    ],
    [
      "O ping convencional usa qual protocolo?",
      "ICMP (Echo Request e Echo Reply)."
    ],
    [
      "Por que usar UDP em aplicações sensíveis à latência?",
      "Menor sobrecarga e controle de perdas pela aplicação."
    ],
    [
      "ICMP usa portas TCP ou UDP?",
      "Não; é um protocolo próprio da camada de rede."
    ]
  ],
  "DNS, DHCP e sequência de diagnóstico": [
    [
      "Qual serviço traduz nomes de domínio em endereços IP?",
      "DNS."
    ],
    [
      "Qual serviço atribui automaticamente parâmetros IPv4?",
      "DHCP."
    ],
    [
      "Qual é a sequência DORA do DHCPv4?",
      "Discover, Offer, Request, Acknowledge."
    ],
    [
      "Se IP funciona, mas o nome não resolve, o que investigar?",
      "Resolução DNS e configuração do resolvedor."
    ]
  ],
  "VLAN, trunk e roteamento inter-VLAN": [
    [
      "Qual é a finalidade de uma VLAN?",
      "Separar domínios de broadcast na infraestrutura de enlace."
    ],
    [
      "Qual padrão identifica VLANs em enlaces Ethernet?",
      "IEEE 802.1Q."
    ],
    [
      "O que é uma porta trunk?",
      "Uma porta que transporta tráfego de múltiplas VLANs."
    ],
    [
      "O que permite comunicação entre VLANs diferentes?",
      "Roteamento de camada 3 e políticas adequadas."
    ]
  ],
  "Processos, threads e escalonamento": [
    [
      "Qual a diferença entre processo e thread?",
      "Processo possui espaço de recursos; threads compartilham recursos do processo."
    ],
    [
      "O que faz o escalonador?",
      "Seleciona tarefas para usar a CPU."
    ],
    [
      "Threads do mesmo processo têm pilhas próprias?",
      "Sim, embora compartilhem o espaço de endereçamento."
    ],
    [
      "O que é uma troca de contexto?",
      "Salvar o estado de execução e restaurar o de outra tarefa."
    ]
  ],
  "Memória virtual, páginas e page fault": [
    [
      "O que é uma página de memória virtual?",
      "Bloco de tamanho fixo do espaço de endereçamento virtual."
    ],
    [
      "O que é page fault?",
      "Exceção ao acessar página cuja tradução ou acesso exige tratamento."
    ],
    [
      "Todo page fault exige leitura de disco?",
      "Não; pode ser resolvido sem I/O de armazenamento."
    ],
    [
      "O que é paginação excessiva (thrashing)?",
      "Tempo excessivo gasto gerenciando páginas em vez de executar trabalho."
    ]
  ],
  "AD DS, DNS SRV e Kerberos": [
    [
      "Qual serviço do AD centraliza identidades de domínio?",
      "Active Directory Domain Services (AD DS)."
    ],
    [
      "Para que servem registros DNS SRV no AD?",
      "Localizar serviços, como controladores de domínio."
    ],
    [
      "Kerberos usa senhas em cada solicitação de serviço?",
      "Não; usa tíquetes para autenticação."
    ],
    [
      "Por que a sincronização de relógio é importante no Kerberos?",
      "O protocolo utiliza limites de tempo para validar tíquetes."
    ]
  ],
  "GPO, unidades organizacionais e aplicação de políticas": [
    [
      "O que significa GPO?",
      "Group Policy Object: objeto de política de grupo."
    ],
    [
      "Para que servem as OUs no Active Directory?",
      "Organização administrativa, delegação e aplicação de políticas."
    ],
    [
      "Qual comando solicita atualização das políticas no Windows?",
      "gpupdate."
    ],
    [
      "Qual comando ajuda a verificar políticas aplicadas?",
      "gpresult."
    ]
  ],
  "RAID, hot spare, rebuild e backup": [
    [
      "RAID 0 possui redundância?",
      "Não; distribui dados entre discos sem redundância."
    ],
    [
      "Qual nível RAID usa espelhamento?",
      "RAID 1."
    ],
    [
      "Quantos discos no mínimo são necessários para RAID 5?",
      "Três."
    ],
    [
      "RAID substitui backup?",
      "Não; não protege de todos os cenários de perda."
    ]
  ],
  "Confidencialidade, integridade, disponibilidade e autenticidade": [
    [
      "Qual princípio impede acesso indevido à informação?",
      "Confidencialidade."
    ],
    [
      "Qual princípio protege contra alteração indevida?",
      "Integridade."
    ],
    [
      "Qual princípio exige acesso à informação quando necessário?",
      "Disponibilidade."
    ],
    [
      "Qual propriedade permite verificar identidade ou origem?",
      "Autenticidade."
    ]
  ],
  "Cifra simétrica, AES e modos autenticados": [
    [
      "O AES é simétrico ou assimétrico?",
      "Simétrico."
    ],
    [
      "O que diferencia criptografia de hash?",
      "Criptografia é reversível com chave; hash não é feito para reversão."
    ],
    [
      "Qual modo AES fornece criptografia autenticada?",
      "GCM."
    ],
    [
      "O que significa reutilizar nonce em modo que exige unicidade?",
      "Violar uma condição de segurança do modo criptográfico."
    ]
  ],
  "Assinatura digital, PKI e certificados": [
    [
      "Qual chave é usada para produzir assinatura digital assimétrica?",
      "A chave privada do signatário."
    ],
    [
      "Qual chave verifica a assinatura?",
      "A chave pública correspondente."
    ],
    [
      "Certificado digital contém a chave privada do titular?",
      "Não."
    ],
    [
      "Qual o papel da autoridade certificadora?",
      "Vincular identidade e chave pública por certificado assinado."
    ]
  ],
  "BIA, RTO, RPO e teste de recuperação": [
    [
      "O que significa RTO?",
      "Tempo-alvo de recuperação do serviço."
    ],
    [
      "O que significa RPO?",
      "Limite-alvo de perda de dados medido em tempo."
    ],
    [
      "O que a BIA avalia?",
      "Impactos da interrupção dos processos de negócio."
    ],
    [
      "Backup realizado comprova recuperação possível?",
      "Não; é preciso testar a restauração."
    ]
  ],
  "Modelo entidade-relacionamento e cardinalidade": [
    [
      "O que é uma chave candidata?",
      "Conjunto mínimo de atributos que identifica unicamente uma tupla."
    ],
    [
      "Qual restrição mantém referências entre tabelas?",
      "FOREIGN KEY."
    ],
    [
      "Um relacionamento 1:N significa o quê?",
      "Uma ocorrência de um lado relaciona-se a várias do outro."
    ],
    [
      "Um JOIN 1:N pode gerar várias linhas para a mesma entidade?",
      "Sim; conforme a cardinalidade."
    ]
  ],
  "Dependências funcionais e normalização 1FN/2FN/3FN": [
    [
      "O que a 1FN exige em termos de atributos?",
      "Valores atômicos no domínio adotado, sem grupos repetitivos."
    ],
    [
      "Qual dependência a 2FN elimina?",
      "Dependência parcial de atributo não primo de chave candidata."
    ],
    [
      "Qual dependência a 3FN busca evitar?",
      "Dependência transitiva indevida de atributos não chave."
    ],
    [
      "Por que normalizar dados?",
      "Reduzir redundância e anomalias de inserção, atualização e exclusão."
    ]
  ],
  "DDL, DML, DCL e transações": [
    [
      "CREATE TABLE pertence a qual grupo SQL?",
      "DDL."
    ],
    [
      "INSERT, UPDATE e DELETE pertencem a qual grupo?",
      "DML."
    ],
    [
      "GRANT e REVOKE pertencem a qual grupo?",
      "DCL."
    ],
    [
      "O que ROLLBACK faz em uma transação?",
      "Desfaz alterações ainda não confirmadas, conforme o SGBD."
    ]
  ],
  "JOIN: INNER, LEFT e cardinalidade de relatórios": [
    [
      "O INNER JOIN retorna quais linhas?",
      "Apenas combinações que satisfazem a condição de junção."
    ],
    [
      "O LEFT JOIN preserva linhas de qual tabela?",
      "Da tabela esquerda, mesmo sem correspondência."
    ],
    [
      "O que aparece nas colunas direitas de um LEFT JOIN sem par?",
      "NULL."
    ],
    [
      "Qual expressão conta identificadores distintos?",
      "COUNT(DISTINCT identificador)."
    ]
  ],
  "ACID, isolamento e concorrência MVCC": [
    [
      "O que significa atomicidade em ACID?",
      "A transação ocorre integralmente ou não ocorre."
    ],
    [
      "Qual propriedade ACID trata da interferência entre transações?",
      "Isolamento."
    ],
    [
      "Qual propriedade preserva alterações confirmadas após falha?",
      "Durabilidade."
    ],
    [
      "O que significa MVCC?",
      "Controle de concorrência por múltiplas versões."
    ]
  ],
  "UML: classes, sequência, casos de uso e atividades": [
    [
      "Qual diagrama mostra classes, atributos e relações?",
      "Diagrama de classes."
    ],
    [
      "Qual diagrama mostra mensagens em ordem temporal?",
      "Diagrama de sequência."
    ],
    [
      "Qual diagrama mostra objetivos dos atores?",
      "Diagrama de casos de uso."
    ],
    [
      "Qual diagrama representa fluxo de ações e decisões?",
      "Diagrama de atividades."
    ]
  ],
  "Coesão, acoplamento e SOLID": [
    [
      "O que é alta coesão?",
      "Responsabilidades internas fortemente relacionadas."
    ],
    [
      "O que é baixo acoplamento?",
      "Poucas dependências entre componentes."
    ],
    [
      "O que significa o S do SOLID?",
      "Responsabilidade Única (Single Responsibility)."
    ],
    [
      "Qual princípio SOLID orienta depender de abstrações?",
      "Inversão de dependência (DIP)."
    ]
  ],
  "COBIT 2019: EDM, APO, BAI, DSS e MEA": [
    [
      "Qual domínio COBIT 2019 corresponde à governança?",
      "EDM: Evaluate, Direct and Monitor."
    ],
    [
      "Qual domínio trata de alinhar, planejar e organizar?",
      "APO."
    ],
    [
      "Qual domínio trata de construir, adquirir e implementar?",
      "BAI."
    ],
    [
      "Qual domínio trata de entregar, atender e suportar?",
      "DSS."
    ]
  ],
  "ITIL 4: incidente, problema, mudança e requisição": [
    [
      "O que é incidente em gestão de serviços?",
      "Interrupção não planejada ou redução da qualidade de serviço."
    ],
    [
      "O que é problema no ITIL?",
      "Causa ou causa potencial de um ou mais incidentes."
    ],
    [
      "Pedido de acesso padronizado é incidente ou requisição?",
      "Requisição de serviço."
    ],
    [
      "Restaurar o serviço elimina necessariamente a causa raiz?",
      "Não; pode haver apenas solução de contorno."
    ]
  ],
  "Tema, tese, argumentos e conclusão": [
    [
      "Qual a diferença entre tema e tese?",
      "Tema é o assunto; tese é a posição defendida."
    ],
    [
      "Qual a função do argumento?",
      "Sustentar uma posição com razões ou evidências."
    ],
    [
      "Toda notícia possui tese defendida pelo jornalista?",
      "Não; pode apenas relatar fatos."
    ],
    [
      "Um exemplo isolado prova necessariamente causalidade?",
      "Não."
    ]
  ],
  "Pontuação em intercalações e adjuntos": [
    [
      "Pode-se separar sujeito e verbo por vírgula sem intercalação?",
      "Não, como regra geral."
    ],
    [
      "Como delimitar uma expressão explicativa intercalada?",
      "Por duas vírgulas, travessões ou parênteses, conforme o caso."
    ],
    [
      "Adjunto adverbial longo deslocado pede qual sinal usual?",
      "Vírgula."
    ],
    [
      "Qual pontuação distingue vocativo do restante da oração?",
      "Vírgula."
    ]
  ],
  "Negação de conjunção e disjunção": [
    [
      "Qual a negação de P e Q?",
      "Não P ou não Q."
    ],
    [
      "Qual a negação de P ou Q?",
      "Não P e não Q."
    ],
    [
      "Negue: todos os servidores estão ativos.",
      "Pelo menos um servidor não está ativo."
    ],
    [
      "A negação de uma conjunção mantém o conectivo e?",
      "Não; troca por ou e nega as parcelas."
    ]
  ],
  "Razões, taxas e percentuais sucessivos": [
    [
      "Quanto é 20% de 250?",
      "50."
    ],
    [
      "Aumento de 10% seguido de redução de 10% volta ao valor inicial?",
      "Não; resulta em 99% do valor inicial."
    ],
    [
      "Qual fator multiplica um valor em aumento de 25%?",
      "1,25."
    ],
    [
      "Qual fator multiplica um valor em desconto de 15%?",
      "0,85."
    ]
  ],
  "Progressões aritmética e geométrica": [
    [
      "O que é constante em uma PA?",
      "A diferença entre termos consecutivos (razão)."
    ],
    [
      "O que é constante em uma PG de termos não nulos?",
      "O quociente entre termos consecutivos."
    ],
    [
      "Qual fórmula dá o termo geral de uma PA?",
      "aₙ = a₁ + (n−1)r."
    ],
    [
      "Qual fórmula dá o termo geral de uma PG?",
      "aₙ = a₁ · qⁿ⁻¹."
    ]
  ],
  "Hipervisor, vCPU, memória e migração P2V": [
    [
      "O que um hipervisor fornece?",
      "Recursos virtuais e isolamento para sistemas convidados."
    ],
    [
      "Uma vCPU equivale necessariamente a um núcleo físico exclusivo?",
      "Não; é uma unidade lógica de execução agendada."
    ],
    [
      "O que significa migração P2V?",
      "Conversão de um sistema físico para uma máquina virtual."
    ],
    [
      "Snapshot de VM substitui backup isolado?",
      "Não; são mecanismos diferentes."
    ]
  ],
  "Birigui: economia regional e trabalho": [
    [
      "Como se calcula o PIB per capita municipal?",
      "PIB do município dividido pela população."
    ],
    [
      "PIB per capita é salário médio dos moradores?",
      "Não; é uma razão entre produção econômica e população."
    ],
    [
      "Quais setores econômicos devem ser comparados em uma análise municipal?",
      "Indústria, comércio, serviços, agropecuária e administração pública."
    ],
    [
      "Produção municipal equivale necessariamente à renda de seus moradores?",
      "Não; há fluxos de trabalho, renda e transferências entre municípios."
    ]
  ],
  "Política: organização federativa brasileira": [
    [
      "Quais são os entes da Federação brasileira?",
      "União, estados, Distrito Federal e municípios."
    ],
    [
      "Municípios brasileiros são soberanos?",
      "Não; têm autonomia nos limites constitucionais."
    ],
    [
      "Qual órgão exerce a função legislativa municipal?",
      "Câmara Municipal, composta por vereadores."
    ],
    [
      "Qual órgão representa o Executivo municipal?",
      "Prefeitura, chefiada pelo prefeito."
    ]
  ]
}
