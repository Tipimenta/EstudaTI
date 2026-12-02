"""Revisão editorial V58: comentários individuais das questões originais de redes e segurança.
Preserva enunciado, alternativas, gabarito, identidade e respostas existentes.
"""
from db import tx, now, dumps, loads, fingerprint

KEY="content_birigui_editorial_v58"
ROWS=[
  {
    "subject": "Redes de Computadores",
    "topic": "Modelo OSI e TCP/IP",
    "statement": "No modelo OSI, qual camada está associada ao roteamento entre redes?",
    "options": [
      "Enlace",
      "Rede",
      "Sessão",
      "Aplicação"
    ],
    "answer": "B",
    "explanation": "A camada de rede (3) cuida de endereçamento lógico e roteamento.",
    "rationales": [
      "Enlace organiza entrega local por quadros; não realiza roteamento IP entre redes.",
      "A camada de rede (3) cuida de endereçamento lógico e roteamento.",
      "Sessão trata organização de diálogos e sessões.",
      "Aplicação fornece serviços aos processos de aplicação."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "Modelo OSI e TCP/IP",
    "statement": "Qual protocolo é orientado à conexão e oferece entrega ordenada?",
    "options": [
      "UDP",
      "IP",
      "TCP",
      "ICMP"
    ],
    "answer": "C",
    "explanation": "O TCP controla a conexão e a entrega ordenada dos segmentos.",
    "rationales": [
      "UDP envia datagramas sem garantir ordem ou entrega.",
      "IP oferece encaminhamento de pacotes sem garantia de entrega ordenada.",
      "O TCP controla a conexão e a entrega ordenada dos segmentos.",
      "ICMP transmite mensagens de controle e diagnóstico."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "OSI, TCP/IP e encapsulamento (aprofundamento)",
    "statement": "Em uma rede Ethernet/IP, qual informação um roteador usa principalmente para escolher o próximo salto?",
    "options": [
      "Número da porta HTTP exclusivamente",
      "Nome do usuário autenticado",
      "Endereço IP de destino e tabela de rotas",
      "Endereço MAC de origem do computador final"
    ],
    "answer": "C",
    "explanation": "Roteadores encaminham segundo prefixos de destino e rotas; MAC serve para entrega no enlace, porta TCP não substitui roteamento.",
    "rationales": [
      "A porta de transporte identifica serviço, não substitui a seleção de rota por destino IP.",
      "Identidade de usuário não determina normalmente o próximo salto IP.",
      "Roteadores encaminham segundo prefixos de destino e rotas; MAC serve para entrega no enlace, porta TCP não substitui roteamento.",
      "O MAC de origem do host não identifica o prefixo remoto a encaminhar."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "OSI, TCP/IP e encapsulamento (aprofundamento)",
    "statement": "Qual associação entre unidade de dados e camada está correta?",
    "options": [
      "Quadro — enlace; datagrama IP — rede",
      "Segmento TCP — física; quadro — sessão",
      "Datagrama IP — apresentação; quadro — rede",
      "Quadro — transporte; datagrama IP — aplicação"
    ],
    "answer": "A",
    "explanation": "Na terminologia habitual, enlaces transmitem quadros, IP fornece datagramas e TCP utiliza segmentos.",
    "rationales": [
      "Na terminologia habitual, enlaces transmitem quadros, IP fornece datagramas e TCP utiliza segmentos.",
      "Segmentos TCP pertencem ao transporte; quadros ao enlace.",
      "Datagramas IP pertencem à rede, não à apresentação; quadros ao enlace.",
      "Quadros pertencem ao enlace, datagramas IP à rede."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "IPv4, sub-redes e DNS",
    "statement": "Qual a máscara de uma rede IPv4 /24?",
    "options": [
      "255.255.0.0",
      "255.255.255.0",
      "255.255.255.128",
      "255.255.255.252"
    ],
    "answer": "B",
    "explanation": "Uma máscara /24 usa 24 bits 1, representados por 255.255.255.0.",
    "rationales": [
      "255.255.0.0 representa /16.",
      "Uma máscara /24 usa 24 bits 1, representados por 255.255.255.0.",
      "255.255.255.128 representa /25.",
      "255.255.255.252 representa /30."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "IPv4, sub-redes e DNS",
    "statement": "Qual serviço normalmente atribui automaticamente endereço IP ao dispositivo?",
    "options": [
      "DNS",
      "SNMP",
      "DHCP",
      "NTP"
    ],
    "answer": "C",
    "explanation": "DHCP distribui endereços IP e opções de configuração.",
    "rationales": [
      "DNS resolve nomes e outros registros.",
      "SNMP monitora e administra dispositivos.",
      "DHCP distribui endereços IP e opções de configuração.",
      "NTP sincroniza relógios."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "CIDR e cálculo de hosts",
    "statement": "Quantos endereços IPv4 há em uma rede /26?",
    "options": [
      "64",
      "32",
      "126",
      "256"
    ],
    "answer": "A",
    "explanation": "São 32−26=6 bits para endereços, portanto 2⁶=64.",
    "rationales": [
      "São 32−26=6 bits para endereços, portanto 2⁶=64.",
      "32 endereços correspondem a /27.",
      "126 é a capacidade convencional de hosts de /25.",
      "256 endereços correspondem a /24."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "CIDR e cálculo de hosts",
    "statement": "Qual é a rede do IP 192.168.10.70/26?",
    "options": [
      "192.168.10.70",
      "192.168.10.128",
      "192.168.10.64",
      "192.168.10.0"
    ],
    "answer": "C",
    "explanation": "Com /26 o bloco no último octeto é 64; 70 pertence ao intervalo 64–127.",
    "rationales": [
      "70 é o host informado, não o início do bloco.",
      "128 é o início do bloco seguinte.",
      "Com /26 o bloco no último octeto é 64; 70 pertence ao intervalo 64–127.",
      "0 é o início do primeiro bloco, que termina em 63."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "Subnetting IPv4, CIDR e VLSM (aprofundamento)",
    "statement": "Qual é a rede de 192.168.30.150/27?",
    "options": [
      "192.168.30.150",
      "192.168.30.128",
      "192.168.30.144",
      "192.168.30.160"
    ],
    "answer": "B",
    "explanation": "/27 tem blocos de 32; 150 está entre 128 e 159, logo a rede começa em 128.",
    "rationales": [
      "150 é o endereço da interface dentro do bloco.",
      "/27 tem blocos de 32; 150 está entre 128 e 159, logo a rede começa em 128.",
      "144 não é múltiplo de 32 e não inicia um bloco /27.",
      "160 inicia o bloco seguinte."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "Subnetting IPv4, CIDR e VLSM (aprofundamento)",
    "statement": "Quantos hosts convencionais utilizáveis existem em uma sub-rede IPv4 /28?",
    "options": [
      "12",
      "16",
      "14",
      "30"
    ],
    "answer": "C",
    "explanation": "/28 contém 2^4 = 16 endereços; descontados rede e broadcast, restam 14 em LAN convencional.",
    "rationales": [
      "12 não resulta da subtração de rede e broadcast de 16.",
      "16 é o total, incluindo rede e broadcast.",
      "/28 contém 2^4 = 16 endereços; descontados rede e broadcast, restam 14 em LAN convencional.",
      "30 corresponde ao número convencional de hosts de /27."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "IPv6 e SLAAC",
    "statement": "Qual é o tamanho de um endereço IPv6?",
    "options": [
      "64 bits",
      "128 bits",
      "32 bits",
      "48 bits"
    ],
    "answer": "B",
    "explanation": "IPv6 tem 128 bits.",
    "rationales": [
      "64 é um comprimento comum de prefixo, não o comprimento integral de IPv6.",
      "IPv6 tem 128 bits.",
      "32 é o comprimento de um endereço IPv4.",
      "48 bits é um comprimento comum de endereço MAC Ethernet."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "IPv6 e SLAAC",
    "statement": "Qual mecanismo fornece anúncios de roteador usados no SLAAC?",
    "options": [
      "ARP do IPv4",
      "SMTP",
      "SNMP trap",
      "ICMPv6 Neighbor Discovery"
    ],
    "answer": "D",
    "explanation": "RAs fazem parte do Neighbor Discovery em ICMPv6.",
    "rationales": [
      "ARP resolve endereços IPv4 em enlaces locais; IPv6 usa Neighbor Discovery.",
      "SMTP transfere correio eletrônico.",
      "Traps SNMP notificam eventos de gerenciamento, não anunciam prefixos SLAAC.",
      "RAs fazem parte do Neighbor Discovery em ICMPv6."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "NAT e redes privadas",
    "statement": "Qual faixa é privada segundo RFC 1918?",
    "options": [
      "172.32.0.0/12",
      "11.0.0.0/8",
      "169.0.0.0/8",
      "172.16.0.0/12"
    ],
    "answer": "D",
    "explanation": "O bloco privado inclui 172.16.0.0 até 172.31.255.255.",
    "rationales": [
      "172.32.0.0/12 está fora do bloco privado 172.16/12.",
      "11/8 não pertence às faixas privadas RFC 1918.",
      "169/8 inteiro não é privado RFC 1918; 169.254/16 tem finalidade link-local.",
      "O bloco privado inclui 172.16.0.0 até 172.31.255.255."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "NAT e redes privadas",
    "statement": "Qual tecnologia diferencia conexões internas usando números de porta em um IP público?",
    "options": [
      "DNSSEC",
      "RADIUS",
      "VLAN access",
      "PAT/NAPT"
    ],
    "answer": "D",
    "explanation": "PAT ou NAPT traduz também portas, multiplexando fluxos.",
    "rationales": [
      "DNSSEC autentica dados DNS, sem traduzir fluxos.",
      "RADIUS auxilia autenticação, autorização e contabilização.",
      "Portas access associam tráfego de enlace a uma VLAN, sem traduzir portas TCP/UDP.",
      "PAT ou NAPT traduz também portas, multiplexando fluxos."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "Oficina: Sub-redes, sumarização e escolha da rota",
    "statement": "Qual é o endereço de rede de 172.16.9.130/27?",
    "options": [
      "172.16.9.128",
      "172.16.9.160",
      "172.16.9.130",
      "172.16.9.96"
    ],
    "answer": "A",
    "explanation": "/27 usa blocos de 32 no último octeto: 128–159 contém o endereço 130.",
    "rationales": [
      "/27 usa blocos de 32 no último octeto: 128–159 contém o endereço 130.",
      "160 inicia o bloco seguinte, que não contém 130.",
      "130 identifica o host dentro do bloco.",
      "96 inicia o bloco anterior, que termina em 127."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "Oficina: Sub-redes, sumarização e escolha da rota",
    "statement": "Para 10.40.8.70, o roteador tem rotas 10.40.0.0/16, 10.40.8.64/26 e 0.0.0.0/0. Qual será preferida pela regra do prefixo mais longo?",
    "options": [
      "Todas simultaneamente por terem o mesmo destino",
      "0.0.0.0/0",
      "10.40.8.64/26",
      "10.40.0.0/16"
    ],
    "answer": "C",
    "explanation": "A rota /26 tem mais bits coincidentes com o destino, portanto é a mais específica entre as três.",
    "rationales": [
      "O encaminhamento escolhe o prefixo mais específico, não todas as rotas de comprimentos distintos.",
      "A rota padrão é menos específica.",
      "A rota /26 tem mais bits coincidentes com o destino, portanto é a mais específica entre as três.",
      "/16 corresponde ao destino, mas perde para /26."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "Redes locais, VPN e firewall",
    "statement": "Qual tecnologia segmenta logicamente domínios de broadcast em switches compatíveis?",
    "options": [
      "NAT",
      "VLAN",
      "DNS",
      "RAID"
    ],
    "answer": "B",
    "explanation": "VLAN permite segmentação lógica em rede local.",
    "rationales": [
      "NAT traduz endereços de rede; não separa domínios de broadcast de enlace por si só.",
      "VLAN permite segmentação lógica em rede local.",
      "DNS resolve nomes.",
      "RAID organiza armazenamento."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "Redes locais, VPN e firewall",
    "statement": "Qual é uma função principal de um firewall?",
    "options": [
      "Gerar endereços MAC",
      "Aplicar regras de tráfego",
      "Substituir backups",
      "Executar consultas SQL"
    ],
    "answer": "B",
    "explanation": "O firewall filtra ou controla tráfego conforme regras.",
    "rationales": [
      "Endereços MAC identificam interfaces no enlace; gerar MAC não é a função central do firewall.",
      "O firewall filtra ou controla tráfego conforme regras.",
      "Backups preservam cópias recuperáveis.",
      "Consultas SQL são processadas por sistemas de banco de dados."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "VLAN, trunk e 802.1Q",
    "statement": "Qual é o propósito principal de uma VLAN?",
    "options": [
      "Criptografar todos os quadros",
      "Separar logicamente domínios de broadcast",
      "Substituir roteadores da internet",
      "Eliminar a necessidade de endereçamento IP"
    ],
    "answer": "B",
    "explanation": "VLANs separam logicamente segmentos L2.",
    "rationales": [
      "VLAN não cifra quadros automaticamente.",
      "VLANs separam logicamente segmentos L2.",
      "Comunicação entre redes distintas ainda exige encaminhamento de camada 3.",
      "VLAN não elimina a necessidade de endereços IP quando se usa IP."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "VLAN, trunk e 802.1Q",
    "statement": "Qual padrão é usado para marcar VLANs em quadros Ethernet de uma porta trunk?",
    "options": [
      "IEEE 802.3af",
      "IEEE 802.1X",
      "IEEE 802.1Q",
      "IEEE 802.11ax"
    ],
    "answer": "C",
    "explanation": "IEEE 802.1Q define tagging de VLAN em Ethernet.",
    "rationales": [
      "802.3af trata alimentação elétrica por Ethernet.",
      "802.1X trata controle de acesso baseado em porta.",
      "IEEE 802.1Q define tagging de VLAN em Ethernet.",
      "802.11ax trata redes sem fio Wi-Fi."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "ARP, tabela MAC e encaminhamento",
    "statement": "Ao acessar IP em outra sub-rede, para quem o host resolve o MAC?",
    "options": [
      "Gateway padrão",
      "IP de destino remoto",
      "Servidor DHCP",
      "Servidor DNS"
    ],
    "answer": "A",
    "explanation": "O frame Ethernet da primeira etapa precisa atingir o roteador de saída.",
    "rationales": [
      "O frame Ethernet da primeira etapa precisa atingir o roteador de saída.",
      "O MAC remoto não é normalmente resolvido diretamente em outro enlace; usa-se o próximo salto.",
      "DHCP fornece configuração IP e pode anunciar o gateway, mas não é necessariamente o próximo salto.",
      "DNS resolve nomes, não determina o destino Ethernet de um pacote encaminhado."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "Roteamento estático e dinâmico",
    "statement": "Diante de rotas 10.0.0.0/8 e 10.2.3.0/24, qual corresponde ao destino 10.2.3.9 com maior especificidade?",
    "options": [
      "0.0.0.0/0",
      "10.2.3.0/24",
      "10.0.0.0/8",
      "Ambas são selecionadas ao mesmo tempo"
    ],
    "answer": "B",
    "explanation": "O encaminhamento usa a correspondência de prefixo mais longo.",
    "rationales": [
      "/0 é menos específica que as duas rotas indicadas.",
      "O encaminhamento usa a correspondência de prefixo mais longo.",
      "/8 cobre o destino, mas tem menos bits de prefixo coincidentes.",
      "Rotas de prefixos distintos não são combinadas automaticamente para esse encaminhamento."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "TCP: conexão e controle de fluxo",
    "statement": "Qual sequência representa o handshake TCP clássico?",
    "options": [
      "SYN, SYN-ACK, ACK",
      "ACK, FIN, RST",
      "SYN, FIN, FIN",
      "RST, ACK, FIN"
    ],
    "answer": "A",
    "explanation": "O estabelecimento clássico usa três mensagens.",
    "rationales": [
      "O estabelecimento clássico usa três mensagens.",
      "FIN e RST estão relacionados a encerramento ou reinicialização, não à sequência clássica de abertura.",
      "FIN solicita encerramento, não completa a negociação inicial.",
      "RST reinicializa ou rejeita conexão e não caracteriza abertura normal."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "TCP: conexão e controle de fluxo",
    "statement": "Qual característica TCP não oferece sozinho?",
    "options": [
      "Criptografia de ponta a ponta",
      "Ordenação de bytes",
      "Retransmissão de perdas",
      "Controle de fluxo"
    ],
    "answer": "A",
    "explanation": "A confidencialidade normalmente exige TLS ou outra proteção.",
    "rationales": [
      "A confidencialidade normalmente exige TLS ou outra proteção.",
      "TCP fornece fluxo de bytes ordenado.",
      "TCP possui mecanismos de retransmissão.",
      "A janela de recepção permite controle de fluxo."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "TCP: congestionamento vs fluxo",
    "statement": "Qual mecanismo expressa a capacidade de recepção do host remoto no TCP?",
    "options": [
      "Máscara IPv4",
      "Número da VLAN",
      "Janela de recepção anunciada",
      "TTL do DNS"
    ],
    "answer": "C",
    "explanation": "A janela anunciada é usada no controle de fluxo.",
    "rationales": [
      "Máscara identifica a parte de rede do endereço IPv4.",
      "VLAN identifica segmento lógico de enlace.",
      "A janela anunciada é usada no controle de fluxo.",
      "TTL de DNS determina validade de cache, não capacidade de recepção TCP."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "HTTP, HTTPS e códigos de resposta",
    "statement": "Qual código HTTP indica normalmente ausência de autenticação válida?",
    "options": [
      "301",
      "404",
      "401",
      "200"
    ],
    "answer": "C",
    "explanation": "401 Unauthorized se refere a autenticação; 403 trata de recusa de acesso.",
    "rationales": [
      "301 indica redirecionamento permanente.",
      "404 indica recurso não encontrado ou ocultação de sua existência, conforme contexto.",
      "401 Unauthorized se refere a autenticação; 403 trata de recusa de acesso.",
      "200 indica sucesso da requisição."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "HTTP, HTTPS e códigos de resposta",
    "statement": "O HTTPS emprega qual mecanismo para proteger a comunicação?",
    "options": [
      "DHCP",
      "ARP",
      "ICMP",
      "TLS"
    ],
    "answer": "D",
    "explanation": "TLS fornece proteção criptográfica ao transporte utilizado pelo HTTP.",
    "rationales": [
      "DHCP fornece configuração de rede.",
      "ARP resolve endereços de enlace para IPv4.",
      "ICMP transporta mensagens de controle; não cifra HTTP.",
      "TLS fornece proteção criptográfica ao transporte utilizado pelo HTTP."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "DNS: registros e resolução",
    "statement": "Qual registro DNS associa um nome a endereço IPv6?",
    "options": [
      "AAAA",
      "A",
      "MX",
      "PTR"
    ],
    "answer": "A",
    "explanation": "AAAA representa endereço IPv6.",
    "rationales": [
      "AAAA representa endereço IPv6.",
      "A associa nome a IPv4.",
      "MX informa servidores de correio.",
      "PTR é usado para apontar para um nome, frequentemente em resolução reversa."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "DNS: registros e resolução",
    "statement": "O TTL de um registro DNS controla principalmente:",
    "options": [
      "Largura de banda da interface",
      "Número de saltos IP",
      "Porta TCP do serviço",
      "Prazo de retenção em cache"
    ],
    "answer": "D",
    "explanation": "TTL DNS indica por quanto tempo a resposta pode ser armazenada em cache.",
    "rationales": [
      "TTL DNS não limita taxa de transmissão.",
      "O contador de saltos é TTL do pacote IPv4, outro uso da sigla.",
      "A porta do serviço não é determinada pelo TTL.",
      "TTL DNS indica por quanto tempo a resposta pode ser armazenada em cache."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "DHCP e DORA",
    "statement": "Qual é a ordem típica de mensagens do DHCPv4?",
    "options": [
      "Discover, Offer, Request, ACK",
      "Discover, ACK, Offer, Request",
      "Request, Offer, Discover, ACK",
      "Offer, Discover, ACK, Request"
    ],
    "answer": "A",
    "explanation": "DORA resume a negociação clássica.",
    "rationales": [
      "DORA resume a negociação clássica.",
      "ACK normalmente confirma a solicitação após oferta e request.",
      "Discover é a primeira etapa típica da descoberta inicial.",
      "A oferta responde ao Discover; ACK sucede Request."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "DHCP e DORA",
    "statement": "Qual informação é normalmente distribuída pelo DHCP?",
    "options": [
      "Conteúdo de páginas web",
      "Chave privada TLS do servidor",
      "Gateway padrão do cliente",
      "Senha de domínio do administrador"
    ],
    "answer": "C",
    "explanation": "DHCP fornece parâmetros de configuração de rede, como gateway.",
    "rationales": [
      "Páginas web são obtidas por protocolos de aplicação, como HTTP.",
      "Chaves privadas TLS devem ser protegidas e não distribuídas por DHCP.",
      "DHCP fornece parâmetros de configuração de rede, como gateway.",
      "DHCP não distribui senhas administrativas de domínio."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "DNS, DHCP, TCP/UDP e diagnóstico (aprofundamento)",
    "statement": "Qual registro DNS está associado diretamente a um endereço IPv6?",
    "options": [
      "A",
      "AAAA",
      "PTR como nome canônico necessariamente",
      "MX"
    ],
    "answer": "B",
    "explanation": "AAAA mapeia nome para IPv6; A é IPv4, MX aponta servidores de e-mail, PTR é usado em resolução reversa.",
    "rationales": [
      "A mapeia nome para IPv4.",
      "AAAA mapeia nome para IPv6; A é IPv4, MX aponta servidores de e-mail, PTR é usado em resolução reversa.",
      "PTR aponta para nome e não é o registro direto de endereço IPv6.",
      "MX identifica servidores de correio."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "DNS, DHCP, TCP/UDP e diagnóstico (aprofundamento)",
    "statement": "Qual teste avalia especificamente a abertura da porta TCP 443 em Windows PowerShell?",
    "options": [
      "Get-Date exclusivamente",
      "ping servidor -t como garantia",
      "ipconfig /flushdns",
      "Test-NetConnection servidor -Port 443"
    ],
    "answer": "D",
    "explanation": "Test-NetConnection com -Port testa conectividade TCP ao destino; ping ICMP não testa a porta.",
    "rationales": [
      "Get-Date consulta data e horário.",
      "Ping usa ICMP Echo e não confirma uma conexão TCP na porta 443.",
      "Flushdns limpa cache DNS local e não testa abertura de porta TCP.",
      "Test-NetConnection com -Port testa conectividade TCP ao destino; ping ICMP não testa a porta."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "DNS recursivo, autoritativo e cache",
    "statement": "Qual componente mantém os dados oficiais da zona DNS?",
    "options": [
      "Servidor autoritativo",
      "Proxy HTTP",
      "Gateway NAT",
      "Cliente DHCP"
    ],
    "answer": "A",
    "explanation": "O servidor autoritativo responde pelas informações publicadas em sua zona.",
    "rationales": [
      "O servidor autoritativo responde pelas informações publicadas em sua zona.",
      "Proxy HTTP intermedeia tráfego de aplicação.",
      "Gateway NAT traduz endereços.",
      "Cliente DHCP solicita configuração de rede."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "Oficina: Diagnóstico de rede sem confundir DNS, rota e firewall",
    "statement": "Uma estação acessa HTTPS pelo endereço IPv4, mas não pelo nome. Qual teste discrimina inicialmente uma falha de resolução?",
    "options": [
      "Desativar o firewall do servidor por tempo indeterminado",
      "Trocar a máscara de todos os clientes sem inspeção",
      "Concluir que a porta 443 está fechada apenas pelo erro de nome",
      "Consultar a resposta DNS do nome na estação e comparar com a esperada"
    ],
    "answer": "D",
    "explanation": "A comparação das respostas DNS com o destino esperado testa diretamente a hipótese de resolução; as demais medidas não são diagnósticos proporcionais.",
    "rationales": [
      "Desabilitar o firewall indefinidamente não verifica diretamente resolução e reduz segurança.",
      "Alterar máscaras indiscriminadamente pode causar novas falhas e não testa a resposta DNS.",
      "Falha pelo nome não comprova fechamento da porta; acesso por IP sugere investigar resolução.",
      "A comparação das respostas DNS com o destino esperado testa diretamente a hipótese de resolução; as demais medidas não são diagnósticos proporcionais."
    ]
  },
  {
    "subject": "Redes de Computadores",
    "topic": "Oficina: Diagnóstico de rede sem confundir DNS, rota e firewall",
    "statement": "Um servidor não responde a ICMP Echo, mas a conexão TCP/443 funciona. A conclusão tecnicamente adequada é:",
    "options": [
      "O serviço HTTPS pode estar disponível apesar do ICMP indisponível",
      "O DNS obrigatoriamente está com falha",
      "Todos os protocolos de transporte estão bloqueados",
      "O roteador da rede está necessariamente defeituoso"
    ],
    "answer": "A",
    "explanation": "Políticas podem bloquear ICMP enquanto permitem TCP/443; protocolos não são intercambiáveis.",
    "rationales": [
      "Políticas podem bloquear ICMP enquanto permitem TCP/443; protocolos não são intercambiáveis.",
      "ICMP bloqueado não comprova falha DNS.",
      "O sucesso de TCP/443 demonstra que pelo menos essa comunicação funciona.",
      "O comportamento é compatível com filtragem intencional de ICMP, sem defeito do roteador."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "CIA, controle de acesso e autenticação",
    "statement": "Qual propriedade protege contra alterações não autorizadas dos dados?",
    "options": [
      "Confidencialidade",
      "Disponibilidade",
      "Integridade",
      "Não repúdio"
    ],
    "answer": "C",
    "explanation": "Integridade garante que dados não sejam alterados indevidamente.",
    "rationales": [
      "Confidencialidade limita divulgação e acesso não autorizado.",
      "Disponibilidade permite acesso quando necessário.",
      "Integridade garante que dados não sejam alterados indevidamente.",
      "Não repúdio ajuda a comprovar autoria ou participação em uma ação."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "CIA, controle de acesso e autenticação",
    "statement": "Qual controle reduz danos de credenciais com permissões excessivas?",
    "options": [
      "Menor privilégio",
      "Conta compartilhada",
      "Senha padrão",
      "Desabilitar logs"
    ],
    "answer": "A",
    "explanation": "Menor privilégio limita permissões ao necessário.",
    "rationales": [
      "Menor privilégio limita permissões ao necessário.",
      "Conta compartilhada prejudica rastreabilidade e pode ampliar privilégios.",
      "Senha padrão aumenta exposição a acessos indevidos.",
      "Logs ajudam a detectar e investigar abusos; desativá-los não limita permissões."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Gestão de riscos e tratamento",
    "statement": "Como se denomina o risco remanescente após controles?",
    "options": [
      "Risco residual",
      "Risco inerente",
      "Risco nulo",
      "Risco de controle"
    ],
    "answer": "A",
    "explanation": "Risco residual persiste após medidas de tratamento.",
    "rationales": [
      "Risco residual persiste após medidas de tratamento.",
      "Risco inerente é avaliado antes do tratamento considerado.",
      "Controles não garantem risco zero.",
      "A expressão risco de controle não designa genericamente o risco remanescente."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Gestão de riscos e tratamento",
    "statement": "Comprar seguro para compartilhar parte das consequências financeiras é exemplo de:",
    "options": [
      "Controle de versão",
      "Compartilhamento ou transferência de risco",
      "Eliminação absoluta de todas as ameaças",
      "Criptografia de arquivos"
    ],
    "answer": "B",
    "explanation": "Seguro transfere ou compartilha consequências, sem eliminar o evento.",
    "rationales": [
      "Controle de versão rastreia alterações em artefatos.",
      "Seguro transfere ou compartilha consequências, sem eliminar o evento.",
      "Seguro não elimina todas as ameaças nem suas consequências.",
      "Cifragem protege confidencialidade, não é a transferência financeira descrita."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Risco, controles e NIST CSF 2.0 (aprofundamento)",
    "statement": "Qual das funções foi adicionada com destaque no NIST CSF 2.0 para coordenar estratégia, política e supervisão?",
    "options": [
      "Recuperar (Recover)",
      "Proteger (Protect)",
      "Detectar (Detect)",
      "Governar (Govern)"
    ],
    "answer": "D",
    "explanation": "A função Govern estabelece e monitora a estratégia de gestão de risco cibernético.",
    "rationales": [
      "Recover trata restabelecimento após incidentes.",
      "Protect trata salvaguardas para reduzir riscos.",
      "Detect trata descoberta e análise de eventos potencialmente adversos.",
      "A função Govern estabelece e monitora a estratégia de gestão de risco cibernético."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Risco, controles e NIST CSF 2.0 (aprofundamento)",
    "statement": "Um backup que existe, mas nunca teve restauração testada, prova qual afirmação?",
    "options": [
      "Elimina o risco de ransomware",
      "Existe cópia, mas a recuperabilidade ainda não foi demonstrada",
      "Substitui o plano de continuidade",
      "É suficiente para RTO zero"
    ],
    "answer": "B",
    "explanation": "Sem teste de restauração não há evidência suficiente de que dados e serviços podem ser recuperados no tempo necessário.",
    "rationales": [
      "Uma cópia não impede ransomware e pode ser comprometida.",
      "Sem teste de restauração não há evidência suficiente de que dados e serviços podem ser recuperados no tempo necessário.",
      "Continuidade inclui processos, recursos, dependências e recuperação.",
      "RTO zero não decorre da simples existência de backup."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "NIST CSF 2.0 e governança",
    "statement": "Qual função foi explicitamente incorporada ao núcleo do NIST CSF 2.0?",
    "options": [
      "Govern",
      "Encrypt",
      "Purchase",
      "Audit only"
    ],
    "answer": "A",
    "explanation": "Govern explicita governança no núcleo do CSF 2.0.",
    "rationales": [
      "Govern explicita governança no núcleo do CSF 2.0.",
      "Encrypt não é uma das seis funções do núcleo CSF 2.0.",
      "Purchase não é função do núcleo.",
      "Audit only não é função do núcleo."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "NIST CSF 2.0 e governança",
    "statement": "Em qual função do NIST CSF 2.0 se encaixa a gestão de inventário e identificação de ativos?",
    "options": [
      "Recover",
      "Respond",
      "Govern exclusivamente",
      "Identify"
    ],
    "answer": "D",
    "explanation": "Identify aborda entendimento de ativos e contexto de riscos.",
    "rationales": [
      "Recover concentra recuperação após incidente.",
      "Respond trata ações em resposta a incidentes.",
      "Govern define estratégia e supervisão; inventário de ativos é categoria de Identify.",
      "Identify aborda entendimento de ativos e contexto de riscos."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "NIST CSF 2.0 e função Govern",
    "statement": "Em qual função se enquadram papéis, políticas e supervisão do risco de cibersegurança?",
    "options": [
      "Detect",
      "Recover",
      "Respond",
      "Govern"
    ],
    "answer": "D",
    "explanation": "Govern trata do contexto e direcionamento da governança de riscos.",
    "rationales": [
      "Detect busca identificar eventos adversos.",
      "Recover trata restabelecimento de operações.",
      "Respond trata ações relativas a incidentes identificados.",
      "Govern trata do contexto e direcionamento da governança de riscos."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Autenticação multifator e acesso",
    "statement": "Qual combinação tipicamente constitui autenticação multifator?",
    "options": [
      "Duas senhas diferentes",
      "Senha e token físico",
      "Senha e PIN",
      "Duas perguntas secretas"
    ],
    "answer": "B",
    "explanation": "Senha é conhecimento; token é posse.",
    "rationales": [
      "Duas senhas são fatores de conhecimento.",
      "Senha é conhecimento; token é posse.",
      "Senha e PIN memorizados são ambos conhecimento.",
      "Perguntas secretas usam conhecimento."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Autenticação multifator e acesso",
    "statement": "Qual princípio recomenda conceder apenas permissões indispensáveis?",
    "options": [
      "Privilégio mínimo",
      "Alta disponibilidade",
      "Replicação síncrona",
      "Não repúdio"
    ],
    "answer": "A",
    "explanation": "Least privilege limita acessos ao estritamente necessário.",
    "rationales": [
      "Least privilege limita acessos ao estritamente necessário.",
      "Alta disponibilidade trata continuidade de acesso a serviços.",
      "Replicação síncrona mantém cópias atualizadas conforme mecanismo adotado.",
      "Não repúdio trata evidência de autoria ou participação."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Zero Trust e controle de acesso",
    "statement": "Qual prática é coerente com Zero Trust?",
    "options": [
      "Autorizar cada acesso conforme identidade e contexto",
      "Desligar todo monitoramento de eventos",
      "Desabilitar autenticação após conexão VPN",
      "Confiar automaticamente em qualquer IP interno"
    ],
    "answer": "A",
    "explanation": "A filosofia exige verificação explícita e menor privilégio.",
    "rationales": [
      "A filosofia exige verificação explícita e menor privilégio.",
      "Monitoramento ajuda a avaliar continuamente contexto e risco.",
      "VPN não torna todos os acessos posteriores automaticamente confiáveis.",
      "Localização interna não é suficiente para estabelecer confiança."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Oficina: Matriz de acesso, MFA e risco residual",
    "statement": "Uma conta possui MFA, mas pode editar qualquer base sem justificativa. Qual controle falta principalmente?",
    "options": [
      "Autorização compatível com o menor privilégio",
      "Uma segunda senha estática como único fator adicional",
      "Aumentar a capacidade de armazenamento de logs",
      "Trocar o endereço IP público do firewall"
    ],
    "answer": "A",
    "explanation": "MFA trata autenticação; restringir ações e recursos é decisão de autorização.",
    "rationales": [
      "MFA trata autenticação; restringir ações e recursos é decisão de autorização.",
      "Outra senha estática continua sendo conhecimento e não restringe autorizações.",
      "Capacidade de logs ajuda observabilidade, mas não limita edição de bases.",
      "Trocar IP não corrige permissões excessivas de uma identidade."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Oficina: Matriz de acesso, MFA e risco residual",
    "statement": "O funcionário migrou do financeiro para suporte. Qual medida responde ao risco de privilégios acumulados?",
    "options": [
      "Revisar e revogar acessos incompatíveis com a nova função",
      "Preservar todas as permissões antigas por conveniência",
      "Conceder administrador global por tempo indeterminado",
      "Remover todas as trilhas de auditoria anteriores"
    ],
    "answer": "A",
    "explanation": "A revisão do ciclo de vida da identidade reduz acúmulo indevido de permissões.",
    "rationales": [
      "A revisão do ciclo de vida da identidade reduz acúmulo indevido de permissões.",
      "Permissões antigas podem gerar acúmulo indevido de privilégios.",
      "Administração global amplia o impacto do comprometimento.",
      "Trilhas anteriores apoiam auditoria e responsabilização."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Criptografia, backup e incidentes",
    "statement": "Qual prática ajuda a confirmar se uma cópia de segurança é recuperável?",
    "options": [
      "Apagar os logs",
      "Testar a restauração",
      "Manter uma só mídia",
      "Desativar versionamento"
    ],
    "answer": "B",
    "explanation": "Um teste de restauração valida a possibilidade de recuperar os dados.",
    "rationales": [
      "Apagar logs prejudica evidências de execução e investigação.",
      "Um teste de restauração valida a possibilidade de recuperar os dados.",
      "Uma única mídia pode representar ponto de falha.",
      "Versionamento permite recuperar estados anteriores e pode ser útil."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Criptografia, backup e incidentes",
    "statement": "Qual tipo de criptografia usa par de chaves pública e privada?",
    "options": [
      "Simétrica",
      "Assimétrica",
      "Hash",
      "Compressão"
    ],
    "answer": "B",
    "explanation": "Criptografia assimétrica usa duas chaves matematicamente relacionadas.",
    "rationales": [
      "Criptografia simétrica usa segredo compartilhado.",
      "Criptografia assimétrica usa duas chaves matematicamente relacionadas.",
      "Hash calcula resumo e não oferece par de chaves de cifragem.",
      "Compressão reduz representação de dados e não protege sigilo por si só."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Criptografia simétrica, assimétrica e hash",
    "statement": "Qual técnica utiliza uma mesma chave secreta para cifrar e decifrar?",
    "options": [
      "DNSSEC em si",
      "Criptografia simétrica",
      "Assinatura digital",
      "Hash sem chave"
    ],
    "answer": "B",
    "explanation": "Algoritmos simétricos operam com segredo compartilhado.",
    "rationales": [
      "DNSSEC emprega assinaturas para autenticar dados DNS, não é a cifra simétrica descrita.",
      "Algoritmos simétricos operam com segredo compartilhado.",
      "Assinatura digital usualmente usa par assimétrico e não tem como finalidade decifrar mensagem.",
      "Hash sem chave calcula resumo e não permite decifração."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Criptografia simétrica, assimétrica e hash",
    "statement": "Qual característica é esperada de um hash criptográfico seguro?",
    "options": [
      "Reversão direta sem chave",
      "Mesmo resumo para quaisquer entradas",
      "Preservação do texto original",
      "Resistência à colisão"
    ],
    "answer": "D",
    "explanation": "Hashes robustos dificultam encontrar entradas distintas com mesma saída.",
    "rationales": [
      "Resistência à pré-imagem significa que encontrar entrada correspondente deve ser computacionalmente difícil.",
      "Um hash seguro não deve produzir a mesma saída para quaisquer entradas.",
      "O resumo não contém necessariamente informação suficiente para recuperar o texto original.",
      "Hashes robustos dificultam encontrar entradas distintas com mesma saída."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "PKI, certificados e TLS",
    "statement": "Qual informação central é vinculada à identidade em um certificado digital?",
    "options": [
      "Uma chave pública",
      "A senha do usuário",
      "Um backup completo",
      "Um token de sessão eterno"
    ],
    "answer": "A",
    "explanation": "O certificado associa identidade e chave pública.",
    "rationales": [
      "O certificado associa identidade e chave pública.",
      "Senha não é informação que se deva publicar no certificado.",
      "Certificado não contém backup completo dos dados.",
      "Tokens de sessão têm finalidade e ciclo de vida distintos."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "PKI, certificados e TLS",
    "statement": "Na verificação de TLS, incompatibilidade entre domínio acessado e certificado aponta para:",
    "options": [
      "Falha obrigatória no DHCP",
      "Erro de integridade do disco",
      "Ausência de IPv6",
      "Falha na validação de identidade"
    ],
    "answer": "D",
    "explanation": "A validação confere se o nome do certificado corresponde ao host.",
    "rationales": [
      "DHCP não determina a identidade declarada no certificado.",
      "Falha de correspondência de nome não indica defeito de disco.",
      "TLS pode operar sobre IPv4 ou IPv6.",
      "A validação confere se o nome do certificado corresponde ao host."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Criptografia, TLS, hashes e IAM (aprofundamento)",
    "statement": "Para armazenar senhas de usuários em um serviço web, qual é a opção adequada?",
    "options": [
      "Função de derivação de senha com salt e parâmetros de custo",
      "Criptografia reversível com chave fixa no código",
      "SHA-256 simples sem salt como escolha ideal",
      "Codificação Base64"
    ],
    "answer": "A",
    "explanation": "Funções específicas como Argon2id, scrypt ou PBKDF2 conforme requisitos são desenhadas para dificultar ataques offline; Base64 não é proteção.",
    "rationales": [
      "Funções específicas como Argon2id, scrypt ou PBKDF2 conforme requisitos são desenhadas para dificultar ataques offline; Base64 não é proteção.",
      "Criptografia reversível com chave embutida expõe todas as senhas se a chave for descoberta.",
      "SHA-256 simples é rápido e facilita tentativas offline; sem salt, iguais senhas geram iguais resumos.",
      "Base64 é codificação reversível sem segredo."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Criptografia, TLS, hashes e IAM (aprofundamento)",
    "statement": "Qual cenário representa autenticação multifator com categorias diferentes?",
    "options": [
      "Duas senhas distintas",
      "Senha e pergunta secreta",
      "Senha e chave de segurança física",
      "PIN e outra informação memorizada"
    ],
    "answer": "C",
    "explanation": "MFA combina fatores de categorias diferentes; apenas vários conhecimentos não constituem múltiplos fatores.",
    "rationales": [
      "Duas senhas pertencem à categoria conhecimento.",
      "Pergunta secreta e senha são fatores de conhecimento.",
      "MFA combina fatores de categorias diferentes; apenas vários conhecimentos não constituem múltiplos fatores.",
      "PIN e informação memorizada também pertencem à mesma categoria."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "OWASP Top 10 e aplicações",
    "statement": "Qual técnica é prioritária para reduzir risco de SQL Injection?",
    "options": [
      "Consultas parametrizadas",
      "Concatenar entrada diretamente no SQL",
      "Ocultar o campo HTML",
      "Aumentar tamanho da senha do banco apenas"
    ],
    "answer": "A",
    "explanation": "Parâmetros evitam interpretar valores externos como parte da sintaxe SQL.",
    "rationales": [
      "Parâmetros evitam interpretar valores externos como parte da sintaxe SQL.",
      "Concatenar entrada externa permite que ela altere a estrutura sintática do SQL.",
      "Ocultar campo no navegador não impede requisições manipuladas.",
      "Senha forte do banco não corrige interpretação insegura de entradas."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "OWASP Top 10 e aplicações",
    "statement": "Qual falha permite que usuário comum acesse recurso restrito a administradores?",
    "options": [
      "Controle de acesso quebrado",
      "Erro de resolução de nomes",
      "Fragmentação IPv4",
      "Alta latência DNS"
    ],
    "answer": "A",
    "explanation": "A autorização incorreta é uma falha de controle de acesso.",
    "rationales": [
      "A autorização incorreta é uma falha de controle de acesso.",
      "Resolução de nomes não determina autorização de recursos da aplicação.",
      "Fragmentação IPv4 trata tamanho de pacotes, não permissões.",
      "Latência DNS afeta tempo de resolução, não controle de privilégios."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Resposta a incidentes e evidências",
    "statement": "Qual é um dos objetivos da etapa de contenção de incidentes?",
    "options": [
      "Apagar todos os logs",
      "Publicar credenciais",
      "Ignorar alerta até o próximo mês",
      "Limitar propagação e danos"
    ],
    "answer": "D",
    "explanation": "Contenção busca reduzir impacto enquanto a investigação continua.",
    "rationales": [
      "Apagar logs destrói informações úteis à investigação.",
      "Divulgar credenciais pode ampliar o comprometimento.",
      "Adiar tratamento sem avaliação permite propagação e aumento de danos.",
      "Contenção busca reduzir impacto enquanto a investigação continua."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Resposta a incidentes e evidências",
    "statement": "Por que registrar cadeia de custódia de evidências?",
    "options": [
      "Substituir todas as medidas preventivas",
      "Evitar a necessidade de backups",
      "Garantir que não haverá incidente",
      "Preservar rastreabilidade de coleta e manuseio"
    ],
    "answer": "D",
    "explanation": "Rastreabilidade ajuda a demonstrar integridade e origem da evidência.",
    "rationales": [
      "Cadeia de custódia documenta evidência; não substitui prevenção.",
      "Backups têm finalidade de recuperação independente da documentação da evidência.",
      "Documentar custódia não impede todos os incidentes.",
      "Rastreabilidade ajuda a demonstrar integridade e origem da evidência."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Cópias de segurança e ransomware",
    "statement": "Qual indicador mede perda de dados aceitável em janela de tempo?",
    "options": [
      "MTBF",
      "CPU",
      "RPO",
      "RTO"
    ],
    "answer": "C",
    "explanation": "Recovery Point Objective relaciona-se ao ponto até o qual recuperar dados.",
    "rationales": [
      "MTBF representa tempo médio entre falhas.",
      "CPU é recurso de processamento, não objetivo de recuperação.",
      "Recovery Point Objective relaciona-se ao ponto até o qual recuperar dados.",
      "RTO indica duração-alvo para recuperação, não perda temporal de dados."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Cópias de segurança e ransomware",
    "statement": "Qual prática aumenta confiança na estratégia de backup?",
    "options": [
      "Excluir logs depois de cada cópia",
      "Teste periódico de restauração",
      "Guardar todas as cópias no mesmo volume",
      "Desabilitar alertas"
    ],
    "answer": "B",
    "explanation": "Testes de restauração validam recuperabilidade, não apenas existência de cópias.",
    "rationales": [
      "Logs auxiliam confirmação de execução e diagnóstico.",
      "Testes de restauração validam recuperabilidade, não apenas existência de cópias.",
      "Mesmo volume mantém dependência do ambiente e pode sofrer falha correlacionada.",
      "Alertas ajudam a identificar falhas que precisam de tratamento."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Incidentes, continuidade, RTO/RPO e recuperação (aprofundamento)",
    "statement": "Em continuidade de negócio, RPO de 30 minutos indica principalmente:",
    "options": [
      "Tempo máximo de bloqueio de usuário",
      "Tempo máximo para recolocar servidores em produção",
      "Limite-alvo de perda temporal de dados",
      "Intervalo fixo entre auditorias"
    ],
    "answer": "C",
    "explanation": "RPO quantifica a janela de dados que a organização tolera perder no retorno a um ponto anterior.",
    "rationales": [
      "Bloqueio de usuário é outro controle de identidade.",
      "Duração tolerada para restabelecimento está associada ao RTO.",
      "RPO quantifica a janela de dados que a organização tolera perder no retorno a um ponto anterior.",
      "Frequência de auditoria é definida por planejamento próprio."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Incidentes, continuidade, RTO/RPO e recuperação (aprofundamento)",
    "statement": "Uma replicação que propaga todas as alterações substitui necessariamente backup com histórico?",
    "options": [
      "Não, pois pode reproduzir corrupção e exclusões",
      "Sim, porque cópias replicadas nunca são alteradas",
      "Sim, porque replicação dispensa testes",
      "Sim, porque RTO e RPO são idênticos"
    ],
    "answer": "A",
    "explanation": "Replicação não substitui retenção de versões, segregação e testes de restauração.",
    "rationales": [
      "Replicação não substitui retenção de versões, segregação e testes de restauração.",
      "Replicação pode propagar modificações indesejadas.",
      "Recuperação ainda exige validação e testes.",
      "RTO trata tempo de recuperação; RPO trata ponto temporal dos dados."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "RTO, RPO e continuidade",
    "statement": "Qual indicador descreve a janela máxima de dados que pode ser perdida?",
    "options": [
      "RPO",
      "MTBF",
      "TTL",
      "RTO"
    ],
    "answer": "A",
    "explanation": "O Recovery Point Objective expressa perda de dados em tempo.",
    "rationales": [
      "O Recovery Point Objective expressa perda de dados em tempo.",
      "MTBF mede tempo médio entre falhas.",
      "TTL descreve tempo de vida ou validade em outros contextos.",
      "RTO mede duração-alvo de recuperação do serviço."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Oficina: Resposta a incidente com evidências e continuidade",
    "statement": "Um serviço volta em duas horas, mas perde quatro dias de dados. Qual interpretação é correta se o RTO é 4 h e o RPO é 1 h?",
    "options": [
      "Violou RTO e cumpriu RPO",
      "RTO e RPO não se aplicam à recuperação de dados",
      "Cumpriu RTO e RPO por voltar antes de quatro horas",
      "Cumpriu RTO, mas violou RPO"
    ],
    "answer": "D",
    "explanation": "Duas horas estão dentro do RTO de 4 h; quatro dias de dados perdidos excedem o RPO de 1 h.",
    "rationales": [
      "Duas horas não violam RTO de quatro horas; quatro dias violam RPO de uma hora.",
      "Ambos são pertinentes a continuidade e recuperação.",
      "Recuperar rapidamente não compensa perda de dados superior ao RPO.",
      "Duas horas estão dentro do RTO de 4 h; quatro dias de dados perdidos excedem o RPO de 1 h."
    ]
  },
  {
    "subject": "Segurança da Informação",
    "topic": "Oficina: Resposta a incidente com evidências e continuidade",
    "statement": "Durante suspeita de comprometimento, qual abordagem preserva melhor a capacidade investigativa?",
    "options": [
      "Apagar todos os logs imediatamente",
      "Reformatar qualquer ativo sem análise ou autorização",
      "Atribuir a causa a malware conhecido com base em um único alerta",
      "Registrar escopo e evidências antes de ações destrutivas, conforme plano"
    ],
    "answer": "D",
    "explanation": "Evidências e delimitação de escopo sustentam resposta proporcional; destruição prematura dificulta análise.",
    "rationales": [
      "Apagar logs elimina evidências potencialmente importantes.",
      "Reformatar sem análise pode destruir evidências e causar indisponibilidade.",
      "Um alerta isolado pode não sustentar atribuição definitiva de causa.",
      "Evidências e delimitação de escopo sustentam resposta proporcional; destruição prematura dificulta análise."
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
            or row["subject"]!=q["subject"] or row["statement"]!=q["statement"] or loads(row["options"],[])!=q["options"]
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

def seed_editorial_v58_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
