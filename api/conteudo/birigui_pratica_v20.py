"""Prática V20: reforço de seis tópicos técnicos com uma questão no inventário V34."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v20 (redes e software)"
CASES=[
  [
    "ACCESS 2027: TI · LAN, WLAN e WAN: alcance, acesso e segurança",
    "Uma rede conecta dois prédios em cidades distintas por um serviço de operadora. Pela abrangência geográfica, qual classificação é mais adequada?",
    [
      [
        "WAN",
        "WAN interliga redes em áreas geograficamente amplas."
      ],
      [
        "PAN",
        "PAN atende dispositivos próximos de uma pessoa."
      ],
      [
        "LAN de um único recinto",
        "LAN caracteriza rede local."
      ],
      [
        "Barramento USB",
        "USB não classifica essa rede."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · LAN, WLAN e WAN: alcance, acesso e segurança",
    "Qual característica distingue uma WLAN de uma LAN cabeada convencional?",
    [
      [
        "O enlace de acesso utiliza comunicação sem fio",
        "WLAN utiliza comunicação por rádio no enlace de acesso."
      ],
      [
        "Não utiliza endereços IP",
        "IP pode funcionar sobre WLAN."
      ],
      [
        "Dispensa protocolos de segurança",
        "Redes sem fio precisam de proteção apropriada."
      ],
      [
        "Não pode integrar uma rede Ethernet",
        "Um ponto de acesso pode integrar redes cabeadas e sem fio."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · LAN, WLAN e WAN: alcance, acesso e segurança",
    "Uma rede Wi-Fi de visitantes deve permitir internet sem acesso à rede administrativa. Qual solução é mais apropriada?",
    [
      [
        "Segmentação de rede com regras de acesso entre segmentos",
        "A segmentação e as políticas restringem o acesso aos recursos internos."
      ],
      [
        "Usar o mesmo segmento e confiar nos visitantes",
        "Compartilhar segmento amplia exposição."
      ],
      [
        "Desabilitar a autenticação administrativa",
        "Remover autenticação aumenta risco."
      ],
      [
        "Aumentar somente a potência de transmissão",
        "Potência não implementa controle lógico de acesso."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · LAN, WLAN e WAN: alcance, acesso e segurança",
    "Qual medida permite separar logicamente grupos de estações em uma infraestrutura de switches compartilhada?",
    [
      [
        "VLAN",
        "VLANs delimitam domínios de camada 2 conforme configuração."
      ],
      [
        "Aumentar o tamanho do disco",
        "Armazenamento não segmenta rede."
      ],
      [
        "Alterar exclusivamente o nome DNS",
        "DNS não estabelece segmentação de enlace."
      ],
      [
        "Configurar NTP",
        "NTP sincroniza relógios."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Switch, roteador, ponto de acesso e firewall",
    "Qual equipamento encaminha pacotes entre sub-redes IP com base em uma tabela de rotas?",
    [
      [
        "Roteador",
        "O roteador escolhe próximo salto conforme rotas."
      ],
      [
        "Repetidor simples",
        "Repetidores regeneram sinais."
      ],
      [
        "Hub",
        "Hub replica sinais entre portas."
      ],
      [
        "Conversor de mídia sem função de roteamento",
        "Conversor simples altera o meio físico."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Switch, roteador, ponto de acesso e firewall",
    "Qual função típica de um ponto de acesso em modo bridge?",
    [
      [
        "Integrar estações Wi-Fi à rede local de distribuição",
        "O ponto de acesso fornece conectividade sem fio ao segmento de distribuição."
      ],
      [
        "Substituir obrigatoriamente todo roteamento IP",
        "Roteamento pode ser função de outro equipamento."
      ],
      [
        "Realizar backup automático do banco",
        "Backup é outro serviço."
      ],
      [
        "Distribuir licenças de software",
        "Licenciamento não é função do enlace."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Switch, roteador, ponto de acesso e firewall",
    "Um firewall stateful permite respostas pertencentes a conexões previamente autorizadas. Que informação utiliza?",
    [
      [
        "Estado dos fluxos ou conexões",
        "O rastreamento de estado permite avaliar tráfego associado a conexões."
      ],
      [
        "Somente número de série dos computadores",
        "Número de série não identifica estado de conexão."
      ],
      [
        "Somente nomes de arquivos locais",
        "Arquivos locais não representam fluxos."
      ],
      [
        "Somente capacidade da RAM",
        "RAM disponível não caracteriza autorização."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Switch, roteador, ponto de acesso e firewall",
    "Um switch exclusivamente de camada 2 conecta máquinas de duas VLANs. O que é necessário para comunicação IP entre elas?",
    [
      [
        "Roteamento entre VLANs e política de acesso apropriada",
        "VLANs distintas exigem encaminhamento entre redes IP para essa comunicação."
      ],
      [
        "Somente adicionar cabos ao switch",
        "Conexão física não substitui roteamento."
      ],
      [
        "Desativar as máscaras de sub-rede",
        "Máscaras são necessárias à lógica IP."
      ],
      [
        "Aumentar o TTL de todos os pacotes",
        "TTL não estabelece rotas."
      ]
    ]
  ],
  [
    "Fundamentos Ethernet · MAC: OUI, U/L e I/G no primeiro octeto",
    "Um endereço MAC começa por 01 em hexadecimal. Qual é o valor do bit I/G?",
    [
      [
        "1, indicando endereço de grupo",
        "01 termina em bit 1, que indica grupo."
      ],
      [
        "0, indicando endereço individual",
        "O bit menos significativo é 1."
      ],
      [
        "1, indicando necessariamente broadcast",
        "Nem todo endereço de grupo é broadcast."
      ],
      [
        "0, indicando endereço necessariamente universal",
        "I/G não é o bit U/L."
      ]
    ]
  ],
  [
    "Fundamentos Ethernet · MAC: OUI, U/L e I/G no primeiro octeto",
    "Qual endereço representa o broadcast Ethernet convencional?",
    [
      [
        "FF:FF:FF:FF:FF:FF",
        "Todos os 48 bits iguais a um identificam broadcast Ethernet."
      ],
      [
        "00:00:00:00:00:00",
        "Não é broadcast."
      ],
      [
        "127.0.0.1",
        "É endereço IPv4 de loopback."
      ],
      [
        "255.255.255.0",
        "É uma máscara IPv4."
      ]
    ]
  ],
  [
    "Fundamentos Ethernet · MAC: OUI, U/L e I/G no primeiro octeto",
    "Qual papel do OUI no formato clássico de endereço MAC universalmente administrado?",
    [
      [
        "Identificar a organização à qual o prefixo foi atribuído",
        "O prefixo atribuído identifica uma organização, não a identidade individual."
      ],
      [
        "Identificar necessariamente a pessoa que usa a máquina",
        "MAC não prova identidade de usuário."
      ],
      [
        "Determinar a máscara IPv4",
        "Máscara pertence à configuração IP."
      ],
      [
        "Determinar a porta TCP aberta",
        "Porta TCP pertence à camada de transporte."
      ]
    ]
  ],
  [
    "Fundamentos Ethernet · MAC: OUI, U/L e I/G no primeiro octeto",
    "Qual limitação de usar o MAC como prova isolada da identidade de um dispositivo?",
    [
      [
        "O endereço pode ser alterado ou aleatorizado por software compatível",
        "Alterações e aleatorização impedem confiança irrestrita nesse identificador."
      ],
      [
        "O MAC sempre contém certificado digital inviolável",
        "MAC não incorpora essa garantia criptográfica."
      ],
      [
        "Todo MAC identifica uma pessoa por CPF",
        "Não existe vínculo obrigatório com CPF."
      ],
      [
        "MAC nunca muda em nenhuma interface",
        "Interfaces podem usar endereços locais."
      ]
    ]
  ],
  [
    "Protocolos · UDP, ICMP e escolha de transporte",
    "Qual garantia não é fornecida pelo UDP por si só?",
    [
      [
        "Entrega confiável e ordenada com retransmissão",
        "UDP não fornece retransmissão, confirmação e ordenação próprias do TCP."
      ],
      [
        "Identificação de portas de origem e destino",
        "O cabeçalho possui portas."
      ],
      [
        "Transporte de datagramas",
        "UDP transporta datagramas."
      ],
      [
        "Campo de comprimento",
        "O cabeçalho contém comprimento."
      ]
    ]
  ],
  [
    "Protocolos · UDP, ICMP e escolha de transporte",
    "Uma aplicação prefere receber o próximo quadro de áudio a aguardar indefinidamente a retransmissão de um quadro antigo. Qual transporte pode ser apropriado?",
    [
      [
        "UDP, com mecanismos da aplicação conforme necessário",
        "UDP permite que a aplicação escolha suas estratégias de tempo e confiabilidade."
      ],
      [
        "ARP exclusivamente",
        "ARP resolve endereços de enlace."
      ],
      [
        "ICMP Echo como transporte de mídia obrigatório",
        "ICMP Echo é diagnóstico."
      ],
      [
        "DNS MX exclusivamente",
        "MX é registro de correio."
      ]
    ]
  ],
  [
    "Protocolos · UDP, ICMP e escolha de transporte",
    "Qual mensagem auxilia a informar que um pacote IP excedeu o tempo de vida durante encaminhamento?",
    [
      [
        "ICMP Time Exceeded",
        "ICMP Time Exceeded informa expiração de TTL ou Hop Limit no contexto de encaminhamento."
      ],
      [
        "UDP ACK obrigatório",
        "UDP não define ACK obrigatório."
      ],
      [
        "ARP Reply",
        "ARP responde resolução local IPv4."
      ],
      [
        "DNS NXDOMAIN",
        "NXDOMAIN indica nome inexistente no DNS."
      ]
    ]
  ],
  [
    "Protocolos · UDP, ICMP e escolha de transporte",
    "Um ping falha, mas a aplicação HTTPS permanece acessível. Qual conclusão é adequada?",
    [
      [
        "ICMP pode estar filtrado; a falha isolada não prova indisponibilidade da aplicação",
        "Políticas podem permitir HTTPS e bloquear ICMP Echo."
      ],
      [
        "O servidor necessariamente está desligado",
        "O serviço acessível contradiz a conclusão obrigatória."
      ],
      [
        "HTTPS usa obrigatoriamente ICMP Echo",
        "HTTPS não depende de Echo como transporte."
      ],
      [
        "O DNS necessariamente perdeu todos os registros",
        "Não há evidência de perda dos registros."
      ]
    ]
  ],
  [
    "APIs REST, idempotência e HTTP",
    "Uma requisição GET é repetida sem alteração da representação solicitada. Qual semântica HTTP caracteriza GET?",
    [
      [
        "Seguro e idempotente quanto à intenção do método",
        "GET tem semântica de leitura; efeitos incidentais como logs podem ocorrer."
      ],
      [
        "Obrigatoriamente cria novo recurso",
        "Criação não é sua finalidade semântica."
      ],
      [
        "Obrigatoriamente altera saldo",
        "Alterar saldo viola a semântica segura."
      ],
      [
        "Nunca permite registros de acesso",
        "Logs são efeitos incidentais possíveis."
      ]
    ]
  ],
  [
    "APIs REST, idempotência e HTTP",
    "Qual método HTTP é definido como idempotente ao solicitar a remoção de um recurso?",
    [
      [
        "DELETE",
        "Repetir DELETE tem o mesmo efeito pretendido sobre o recurso, embora respostas possam diferir."
      ],
      [
        "POST em qualquer implementação",
        "POST não é idempotente por definição."
      ],
      [
        "PATCH em toda implementação",
        "PATCH não é necessariamente idempotente."
      ],
      [
        "CONNECT",
        "CONNECT estabelece túnel."
      ]
    ]
  ],
  [
    "APIs REST, idempotência e HTTP",
    "Uma requisição contém JSON com sintaxe inválida. Qual código HTTP é normalmente adequado?",
    [
      [
        "400 Bad Request",
        "400 indica problema na solicitação do cliente."
      ],
      [
        "201 Created",
        "201 indica criação bem-sucedida."
      ],
      [
        "304 Not Modified",
        "304 é usado em validação condicional de cache."
      ],
      [
        "204 No Content",
        "204 indica sucesso sem corpo."
      ]
    ]
  ],
  [
    "APIs REST, idempotência e HTTP",
    "Qual característica é compatível com a restrição stateless de REST?",
    [
      [
        "Cada requisição contém as informações necessárias ao seu processamento",
        "Stateless trata contexto da interação, não ausência de persistência de recursos."
      ],
      [
        "O servidor é proibido de armazenar recursos em banco",
        "Recursos podem ser armazenados."
      ],
      [
        "O cliente não pode enviar autenticação",
        "Credenciais podem acompanhar requisições."
      ],
      [
        "Toda requisição precisa usar a mesma conexão TCP",
        "Não exige conexão TCP única."
      ]
    ]
  ],
  [
    "Qualidade · ISO/IEC 25010, qualidade de produto e métricas",
    "Um sistema precisa operar corretamente em conjunto com outro, trocando informações utilizáveis. Qual característica de qualidade é diretamente relacionada?",
    [
      [
        "Compatibilidade, em especial interoperabilidade",
        "Interoperabilidade é uma dimensão relacionada à troca e uso de informações."
      ],
      [
        "Capacidade de recuperação exclusivamente",
        "Recuperação trata retorno após falhas."
      ],
      [
        "Eficiência energética exclusivamente",
        "Consumo não caracteriza integração."
      ],
      [
        "Quantidade de linhas de código",
        "Linhas de código não medem interoperabilidade."
      ]
    ]
  ],
  [
    "Qualidade · ISO/IEC 25010, qualidade de produto e métricas",
    "Uma equipe consegue alterar uma regra de negócio em um componente sem afetar outros módulos. Qual atributo é diretamente favorecido?",
    [
      [
        "Manutenibilidade, em especial modularidade e modificabilidade",
        "Separação de responsabilidades facilita alterações localizadas."
      ],
      [
        "Confidencialidade exclusivamente",
        "Sigilo trata acesso à informação."
      ],
      [
        "Capacidade de armazenamento",
        "Capacidade de disco não caracteriza mudanças."
      ],
      [
        "Disponibilidade elétrica exclusivamente",
        "Energia não é a propriedade descrita."
      ]
    ]
  ],
  [
    "Qualidade · ISO/IEC 25010, qualidade de produto e métricas",
    "Qual indicador permite avaliar a confiabilidade operacional diante de falhas observadas?",
    [
      [
        "Tempo médio entre falhas, sob condições definidas",
        "O indicador relaciona tempo de operação e falhas sob um contexto de medição."
      ],
      [
        "Número de cores da interface",
        "Cores não medem falhas."
      ],
      [
        "Quantidade de comentários no código isoladamente",
        "Comentários não demonstram confiabilidade operacional."
      ],
      [
        "Tamanho do logotipo",
        "Logotipo não caracteriza falhas."
      ]
    ]
  ],
  [
    "Qualidade · ISO/IEC 25010, qualidade de produto e métricas",
    "Ao estudar a ISO/IEC 25010, por que é necessário identificar a edição adotada pelo edital?",
    [
      [
        "O modelo de qualidade e sua terminologia podem mudar entre edições",
        "Revisões podem reorganizar características e subcaracterísticas."
      ],
      [
        "Toda edição possui obrigatoriamente termos idênticos",
        "Edições não são necessariamente idênticas."
      ],
      [
        "A norma substitui testes de software",
        "Modelos de qualidade orientam, mas não substituem testes."
      ],
      [
        "A edição determina o endereço IP da aplicação",
        "Não determina configuração de rede."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,39000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==24
    return out
