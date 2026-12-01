"""Flashcards autorais de aprofundamento, conceitos e aplicações."""
CARDS = {
  "Fundamentos Ethernet · Quadro Ethernet: MAC, EtherType, dados e FCS": [
    [
      "Qual é o tamanho típico do campo EtherType no Ethernet II?",
      "2 bytes."
    ],
    [
      "Qual é o tamanho do FCS Ethernet?",
      "4 bytes."
    ],
    [
      "Qual é o MAC de broadcast Ethernet?",
      "FF:FF:FF:FF:FF:FF."
    ],
    [
      "Um switch recebe quadro unicast para MAC desconhecido. O que costuma fazer?",
      "Inunda as portas elegíveis da VLAN, exceto a porta de origem."
    ],
    [
      "O FCS Ethernet costuma usar qual técnica de detecção de erros?",
      "CRC."
    ],
    [
      "Qual dispositivo muda o cabeçalho de enlace ao encaminhar um pacote entre redes?",
      "Roteador."
    ]
  ],
  "IP · ARP, gateway padrão e comunicação entre sub-redes": [
    [
      "Que mensagem ARP normalmente é enviada em broadcast?",
      "ARP Request."
    ],
    [
      "Qual mensagem ARP geralmente retorna diretamente ao solicitante?",
      "ARP Reply."
    ],
    [
      "Por que existe um cache ARP?",
      "Evitar consultas repetidas para associações IPv4–MAC recentes."
    ],
    [
      "Um host /24 quer enviar a outro host da mesma /24. Precisa do gateway?",
      "Não, se ambos estiverem no mesmo domínio de enlace e forem alcançáveis diretamente."
    ],
    [
      "Qual mecanismo substitui ARP na descoberta de vizinhos IPv6?",
      "Neighbor Discovery (NDP), baseado em ICMPv6."
    ],
    [
      "Uma entrada ARP registra a associação entre IP e endereço físico de um destino distante?",
      "Não; registra vizinhos locais, como o próximo salto."
    ]
  ],
  "Roteamento · Rota mais específica, rotas estáticas e OSPF": [
    [
      "Qual informação de uma tabela de rotas determina o próximo salto?",
      "A rota selecionada para o prefixo de destino."
    ],
    [
      "Qual protocolo usa algoritmo de menor caminho baseado no estado de enlace?",
      "OSPF."
    ],
    [
      "Qual protocolo de roteamento interno usa tipicamente custo de enlace como métrica?",
      "OSPF."
    ],
    [
      "O que acontece com pacote IPv4 cujo TTL chega a zero no roteador?",
      "É descartado; normalmente é enviado ICMP Time Exceeded."
    ],
    [
      "Qual finalidade da sumarização de rotas?",
      "Representar vários prefixos por um agregado, reduzindo entradas."
    ],
    [
      "Uma rota padrão é usada mesmo quando existe rota mais específica válida?",
      "Não; a correspondência mais longa tem preferência."
    ]
  ],
  "Protocolos · TCP: handshake, sequência, ACK e retransmissão": [
    [
      "O que o número de sequência identifica em um segmento TCP?",
      "A posição dos dados no fluxo de bytes, considerando as regras do protocolo."
    ],
    [
      "Qual flag TCP encerra ordenadamente um sentido da conexão?",
      "FIN."
    ],
    [
      "Qual flag TCP pode abortar uma conexão?",
      "RST."
    ],
    [
      "Para que serve a janela de recepção TCP?",
      "Controle de fluxo, limitando dados que o receptor pode aceitar."
    ],
    [
      "O controle de congestionamento protege principalmente o quê?",
      "A rede contra excesso de tráfego."
    ],
    [
      "TCP, por si só, fornece confidencialidade?",
      "Não; criptografia exige proteção adicional, como TLS."
    ]
  ],
  "Serviços · DNS, DHCP e sequência de diagnóstico": [
    [
      "Qual registro DNS associa nome a endereço IPv4?",
      "A."
    ],
    [
      "Qual registro DNS associa nome a endereço IPv6?",
      "AAAA."
    ],
    [
      "Qual registro DNS indica servidores de e-mail de um domínio?",
      "MX."
    ],
    [
      "Qual registro DNS cria um nome alternativo para outro nome canônico?",
      "CNAME."
    ],
    [
      "Quais portas UDP são usadas normalmente por servidor e cliente DHCPv4?",
      "67 no servidor e 68 no cliente."
    ],
    [
      "Para que serve o TTL de uma resposta DNS?",
      "Limitar o tempo de armazenamento da resposta em cache."
    ]
  ],
  "Segurança de redes · VLAN, trunk e roteamento inter-VLAN": [
    [
      "Uma porta access normalmente pertence a quantas VLANs de dados?",
      "Uma VLAN de dados."
    ],
    [
      "O identificador de VLAN no cabeçalho 802.1Q possui quantos bits?",
      "12 bits."
    ],
    [
      "Qual padrão permite bloquear caminhos redundantes de camada 2 para evitar loops?",
      "Spanning Tree (STP)."
    ],
    [
      "Duas estações em VLANs distintas recebem automaticamente o broadcast uma da outra?",
      "Não."
    ],
    [
      "VLAN é criptografia de dados?",
      "Não; oferece segmentação lógica."
    ],
    [
      "O que um switch de camada 3 pode realizar além de comutação?",
      "Roteamento IP, inclusive entre VLANs."
    ]
  ],
  "Fundamentos SO · Kernel, espaço de usuário e chamadas de sistema": [
    [
      "Qual componente oferece abstrações de arquivos, processos e memória ao software?",
      "Sistema operacional, por meio do kernel e de serviços."
    ],
    [
      "Para que serve uma interrupção de hardware?",
      "Notificar a CPU de um evento de dispositivo ou controlador."
    ],
    [
      "Qual a diferença entre interrupção externa e exceção síncrona?",
      "A primeira vem de evento externo; a segunda decorre da instrução em execução."
    ],
    [
      "Por que aplicações comuns não devem acessar diretamente toda a memória física?",
      "Para manter isolamento e proteção entre processos e sistema."
    ],
    [
      "Um driver de dispositivo serve para quê?",
      "Permitir ao sistema controlar ou comunicar-se com o hardware."
    ],
    [
      "O que é modo privilegiado?",
      "Modo de execução que permite instruções e operações restritas."
    ]
  ],
  "Windows · AD DS, DNS SRV e Kerberos": [
    [
      "Qual unidade lógica reúne domínios do AD que compartilham esquema e catálogo global?",
      "Floresta."
    ],
    [
      "Qual servidor mantém cópia do diretório e atende autenticação de domínio?",
      "Controlador de domínio."
    ],
    [
      "Qual protocolo é usado para consultar e modificar informações de diretório?",
      "LDAP."
    ],
    [
      "Qual serviço do AD mantém a informação estrutural de classes e atributos?",
      "Esquema do Active Directory."
    ],
    [
      "O que distingue uma conta de computador de uma conta local de usuário?",
      "A primeira identifica um computador no domínio."
    ],
    [
      "Por que manter mais de um controlador de domínio pode ser útil?",
      "Disponibilidade e redundância do serviço de diretório."
    ]
  ],
  "Windows · GPO, unidades organizacionais e aplicação de políticas": [
    [
      "Qual sequência usual de processamento de GPO (LSDOU)?",
      "Local, site, domínio e OU, observadas exceções."
    ],
    [
      "Uma GPO pode ser vinculada a qual objeto lógico comum do AD?",
      "Site, domínio ou unidade organizacional."
    ],
    [
      "Uma GPO vinculada a uma OU se aplica automaticamente a qualquer máquina fora dela?",
      "Não; depende de escopo, herança e filtros."
    ],
    [
      "O que significa bloquear herança em uma OU?",
      "Impedir a aplicação de certas GPOs herdadas, ressalvadas políticas impostas."
    ],
    [
      "Qual parte de uma GPO define configurações por dispositivo?",
      "Configuração do computador."
    ],
    [
      "Qual parte de uma GPO define preferências e políticas de sessão de usuário?",
      "Configuração do usuário."
    ]
  ],
  "Armazenamento · RAID, hot spare, rebuild e backup": [
    [
      "Qual diferença entre backup completo e incremental?",
      "Completo copia o conjunto; incremental copia alterações desde o último backup relevante."
    ],
    [
      "Qual diferença entre backup diferencial e incremental?",
      "Diferencial copia alterações desde o completo; incremental desde o último backup aplicável."
    ],
    [
      "Um backup diferencial exige normalmente quais cópias para restauração?",
      "O completo e o diferencial desejado."
    ],
    [
      "Como a regra 3-2-1 organiza cópias de proteção?",
      "3 cópias, 2 tipos de mídia, 1 cópia fora do local."
    ],
    [
      "Qual benefício de separar backup do ambiente principal?",
      "Reduzir risco de perda simultânea por falha, ataque ou desastre."
    ],
    [
      "A capacidade nominal de RAID é igual ao espaço disponível para arquivos?",
      "Não; formatação, metadados e outras reservas podem reduzi-la."
    ]
  ],
  "Criptografia · Cifra simétrica, AES e modos autenticados": [
    [
      "Qual algoritmo simétrico padronizado possui bloco de 128 bits e chaves de 128, 192 ou 256 bits?",
      "AES."
    ],
    [
      "Por que o modo ECB é inadequado para muitos dados estruturados?",
      "Blocos iguais podem produzir blocos cifrados iguais, revelando padrões."
    ],
    [
      "Um IV ou nonce precisa sempre ser secreto?",
      "Não; sua exigência de aleatoriedade ou unicidade depende do modo."
    ],
    [
      "O que criptografia autenticada verifica além de confidencialidade?",
      "Integridade e autenticidade dos dados protegidos."
    ],
    [
      "Qual função de segurança gera resumo de tamanho fixo a partir de dados de tamanho variável?",
      "Função hash criptográfica."
    ],
    [
      "Qual técnica é adequada para verificar senha sem guardar a senha em claro?",
      "Função de derivação/hash de senha com salt e custo apropriado."
    ]
  ],
  "Criptografia · Assinatura digital, PKI e certificados": [
    [
      "Assinatura digital criptografa necessariamente todo conteúdo para ocultá-lo?",
      "Não; sua finalidade principal é autoria e integridade."
    ],
    [
      "Qual informação permite verificar se o certificado serve ao domínio solicitado?",
      "Identidade do servidor, normalmente nos Subject Alternative Names."
    ],
    [
      "O que significa cadeia de certificação?",
      "Sequência de certificados que liga o certificado final a uma âncora de confiança."
    ],
    [
      "Qual informação temporal é verificada em um certificado?",
      "Período de validade."
    ],
    [
      "Qual mecanismo pode informar o estado de revogação de um certificado em tempo próximo da consulta?",
      "OCSP, quando disponível e aplicável."
    ],
    [
      "Um certificado confiável comprova que todo conteúdo do site é verdadeiro?",
      "Não; certifica identidade/chave segundo a política, não a veracidade de conteúdo."
    ]
  ],
  "SQL · DDL, DML, DCL e transações": [
    [
      "Qual comando remove a definição de uma tabela?",
      "DROP TABLE."
    ],
    [
      "Qual comando altera a estrutura de uma tabela?",
      "ALTER TABLE."
    ],
    [
      "Qual comando exclui linhas conforme uma condição?",
      "DELETE."
    ],
    [
      "Qual comando modifica valores de registros existentes?",
      "UPDATE."
    ],
    [
      "Qual comando confirma uma transação?",
      "COMMIT."
    ],
    [
      "Qual comando estabelece um ponto intermediário de recuperação dentro da transação?",
      "SAVEPOINT."
    ]
  ],
  "Transações · ACID, isolamento e concorrência MVCC": [
    [
      "O que é leitura suja?",
      "Ler alterações de outra transação ainda não confirmadas."
    ],
    [
      "O que é leitura não repetível?",
      "A mesma linha pode apresentar valores diferentes em leituras sucessivas na transação."
    ],
    [
      "O que é leitura fantasma?",
      "Uma nova execução de consulta por condição pode encontrar conjunto diferente de linhas."
    ],
    [
      "Qual nível de isolamento busca equivalência a alguma execução serial?",
      "SERIALIZABLE."
    ],
    [
      "O que caracteriza deadlock em transações?",
      "Espera circular entre recursos bloqueados."
    ],
    [
      "O que o C de ACID representa?",
      "Consistência: transação preserva as regras de integridade aplicáveis."
    ]
  ],
  "Modelagem · Dependências funcionais e normalização 1FN/2FN/3FN": [
    [
      "O que é dependência funcional X → Y?",
      "Cada valor de X determina um valor de Y na relação."
    ],
    [
      "Qual anomalia ocorre ao alterar um dado repetido em uma linha e esquecer outras?",
      "Anomalia de atualização."
    ],
    [
      "Qual anomalia pode fazer a remoção de um registro apagar informação independente?",
      "Anomalia de exclusão."
    ],
    [
      "O que é chave primária?",
      "Chave candidata escolhida para identificar unicamente os registros."
    ],
    [
      "Uma chave estrangeira pode aceitar NULL?",
      "Sim, quando o esquema permite e conforme as regras do SGBD."
    ],
    [
      "Normalizar implica eliminar todos os índices?",
      "Não; normalização e indexação tratam de problemas diferentes."
    ]
  ],
  "APIs · HTTP, REST, idempotência e erros": [
    [
      "Qual código HTTP indica criação bem-sucedida de recurso?",
      "201."
    ],
    [
      "Qual código HTTP indica sucesso sem corpo de resposta?",
      "204."
    ],
    [
      "Qual código HTTP indica erro interno do servidor?",
      "500."
    ],
    [
      "Qual código HTTP indica requisição inválida de forma geral?",
      "400."
    ],
    [
      "Qual método HTTP costuma substituir a representação de um recurso em um URI conhecido?",
      "PUT."
    ],
    [
      "Qual método HTTP é apropriado para aplicar modificações parciais?",
      "PATCH."
    ]
  ],
  "Arquitetura · Coesão, acoplamento e SOLID": [
    [
      "Qual princípio SOLID diz que software deve estar aberto à extensão e fechado à modificação?",
      "Open/Closed (OCP)."
    ],
    [
      "Qual princípio SOLID exige substituição de subtipos preservando contratos?",
      "Liskov Substitution (LSP)."
    ],
    [
      "Qual princípio SOLID evita obrigar clientes a depender de métodos que não usam?",
      "Interface Segregation (ISP)."
    ],
    [
      "Uma classe de faturamento que também envia e-mails, sem relação necessária, tende a ter qual problema?",
      "Baixa coesão ou responsabilidades misturadas."
    ],
    [
      "Qual prática facilita trocar uma implementação sem alterar o consumidor?",
      "Depender de interfaces ou abstrações."
    ],
    [
      "Herança sempre é preferível à composição?",
      "Não; depende da relação e dos contratos do modelo."
    ]
  ],
  "COBIT · COBIT 2019: EDM, APO, BAI, DSS e MEA": [
    [
      "Qual domínio COBIT 2019 trata de monitorar, avaliar e analisar?",
      "MEA."
    ],
    [
      "Qual domínio COBIT 2019 reúne objetivos de governança?",
      "EDM."
    ],
    [
      "APO inclui planejamento e organização de TI ou execução cotidiana de suporte?",
      "Planejamento e organização."
    ],
    [
      "BAI enfatiza construir e implementar soluções ou avaliar auditorias externas?",
      "Construir, adquirir e implementar soluções."
    ],
    [
      "DSS inclui gestão de operações e incidentes?",
      "Sim, no contexto dos objetivos de gestão."
    ],
    [
      "COBIT 2019 é apenas uma metodologia de programação?",
      "Não; é uma estrutura de governança e gestão de informação e tecnologia."
    ]
  ],
  "Serviços · ITIL 4: incidente, problema, mudança e requisição": [
    [
      "Uma falha de servidor interrompe serviço: qual classificação inicial?",
      "Incidente."
    ],
    [
      "Uma causa recorrente de indisponibilidade ainda não eliminada é tratada por qual prática?",
      "Gestão de problemas."
    ],
    [
      "Pedido de instalação padronizada de software autorizado é o quê?",
      "Requisição de serviço."
    ],
    [
      "A mudança de configuração com risco de interromper um serviço deve passar por qual prática?",
      "Habilitação de mudança (change enablement)."
    ],
    [
      "O que é solução de contorno (workaround)?",
      "Solução que reduz ou elimina o impacto sem necessariamente remover a causa."
    ],
    [
      "Qual é uma finalidade do registro de incidentes?",
      "Acompanhar diagnóstico, resolução e aprendizado operacional."
    ]
  ],
  "Proteção de dados · LGPD: conceitos de dado pessoal e sensível": [
    [
      "Uma foto identificável de pessoa natural pode ser dado pessoal?",
      "Sim."
    ],
    [
      "Dado biométrico vinculado a pessoa natural é dado sensível?",
      "Sim."
    ],
    [
      "Opinião política vinculada a pessoa natural é dado sensível?",
      "Sim."
    ],
    [
      "O CPF isolado pode ser dado pessoal?",
      "Sim; é identificador de pessoa natural."
    ],
    [
      "O que é dado anonimizado, em termos gerais?",
      "Dado cuja associação ao titular não é possível pelos meios razoáveis disponíveis."
    ],
    [
      "A LGPD protege só informações mantidas em sistemas digitais?",
      "Não; pode abranger tratamento em meios físicos."
    ]
  ],
  "ACCESS 2027: Português · Regência verbal e nominal": [
    [
      "Complete: Prefiro estudar ___ ficar sem aprender.",
      "A ficar sem aprender."
    ],
    [
      "Complete: O candidato aspirava ___ cargo (desejava).",
      "Ao cargo."
    ],
    [
      "Complete: A decisão foi favorável ___ servidores.",
      "Aos servidores."
    ],
    [
      "Complete: Este é o assunto ___ que me referi.",
      "A que."
    ],
    [
      "Complete: A medida implica ___ novos custos, na regência tradicional de acarretar.",
      "Novos custos, sem preposição."
    ],
    [
      "Complete: O funcionário visava ___ documento (colocava visto).",
      "O documento, sem preposição."
    ]
  ],
  "ACCESS 2027: Português · Figuras de linguagem e denotação/conotação": [
    [
      "Que figura aparece em Estou morrendo de fome?",
      "Hipérbole."
    ],
    [
      "Que figura aparece em Ele é forte como um leão?",
      "Comparação."
    ],
    [
      "Que figura aparece em O silêncio gritava?",
      "Paradoxo, com efeito de personificação."
    ],
    [
      "Que figura aparece em Ele partiu desta para melhor, como atenuação da morte?",
      "Eufemismo."
    ],
    [
      "Que figura aparece em Voz doce, associando audição e paladar?",
      "Sinestesia."
    ],
    [
      "Qual diferença entre denotação e conotação?",
      "Sentido literal de referência versus sentido figurado ou associado."
    ]
  ],
  "ACCESS 2027: Matemática · Inequações do 1º grau": [
    [
      "Resolva 3x−5<10.",
      "x<5."
    ],
    [
      "Resolva −4x+2≥14.",
      "x≤−3."
    ],
    [
      "Resolva 2x+1≤x+8.",
      "x≤7."
    ],
    [
      "Resolva x/2−3>1.",
      "x>8."
    ],
    [
      "Resolva 5−x<0.",
      "x>5."
    ],
    [
      "Em x≥−2, o extremo −2 pertence ao conjunto-solução?",
      "Sim."
    ]
  ],
  "ACCESS 2027: Matemática · Inequações do 2º grau": [
    [
      "Resolva x²−5x+6<0.",
      "2<x<3."
    ],
    [
      "Resolva x²−5x+6≥0.",
      "x≤2 ou x≥3."
    ],
    [
      "Resolva −x²+4>0.",
      "−2<x<2."
    ],
    [
      "Resolva x²+1<0 em ℝ.",
      "Conjunto vazio."
    ],
    [
      "Resolva x²+1>0 em ℝ.",
      "Todos os reais."
    ],
    [
      "Resolva (x−3)²≤0.",
      "Somente x=3."
    ]
  ]
}
