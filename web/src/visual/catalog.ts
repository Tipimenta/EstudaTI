export type VisualKind='laboratorio'|'animacao'|'diagrama'|'timeline'
export type VisualResource={id:string;title:string;kind:VisualKind;topics:string[];steps?:string[][];tip?:string}
export const resources:VisualResource[]=[
  {
    "id": "tcp",
    "title": "TCP: conexão em três passos",
    "kind": "animacao",
    "topics": [
      "TCP: handshake, sequência, ACK e retransmissão"
    ]
  },
  {
    "id": "raid",
    "title": "RAID: capacidade e tolerância",
    "kind": "laboratorio",
    "topics": [
      "RAID, hot spare, rebuild e backup"
    ]
  },
  {
    "id": "subnet",
    "title": "IPv4: descubra a sub-rede",
    "kind": "laboratorio",
    "topics": [
      "IPv4: máscaras binárias, CIDR e VLSM"
    ]
  },
  {
    "id": "join",
    "title": "SQL: INNER e LEFT JOIN",
    "kind": "laboratorio",
    "topics": [
      "JOIN: INNER, LEFT e cardinalidade de relatórios"
    ]
  },
  {
    "id": "fraction",
    "title": "Frações como partes de um todo",
    "kind": "laboratorio",
    "topics": [
      "Racionais: frações e decimais",
      "Conjuntos numéricos"
    ]
  },
  {
    "id": "percent",
    "title": "Porcentagem: antes e depois",
    "kind": "laboratorio",
    "topics": [
      "Porcentagem",
      "Razões, taxas e percentuais sucessivos",
      "Situações-problema",
      "Economia: inflação e custo de vida"
    ]
  },
  {
    "id": "equation",
    "title": "Equação: equilíbrio dos dois lados",
    "kind": "laboratorio",
    "topics": [
      "Equações do 1º grau",
      "Equação do primeiro grau"
    ]
  },
  {
    "id": "geometry",
    "title": "Área e perímetro",
    "kind": "laboratorio",
    "topics": [
      "Geometria plana",
      "Geometria plana e espacial"
    ]
  },
  {
    "id": "pythagoras",
    "title": "Pitágoras: catetos e hipotenusa",
    "kind": "laboratorio",
    "topics": [
      "Geometria espacial e Pitágoras",
      "Trigonometria"
    ]
  },
  {
    "id": "truth",
    "title": "Tabela-verdade interativa",
    "kind": "laboratorio",
    "topics": [
      "Proposição, sentença aberta e valor lógico",
      "Implicação, recíproca, inversa e contrapositiva",
      "Equivalências, tautologia e contradição",
      "Negação de conjunção e disjunção",
      "Raciocínio lógico"
    ]
  },
  {
    "id": "venn",
    "title": "Conjuntos: união e interseção",
    "kind": "laboratorio",
    "topics": [
      "Operações, diagramas e inclusão-exclusão",
      "Conjuntos: pertinência, inclusão e operações"
    ]
  },
  {
    "id": "probability",
    "title": "Probabilidade: urnas coloridas",
    "kind": "laboratorio",
    "topics": [
      "Probabilidade",
      "Eventos independentes e probabilidade condicional"
    ]
  },
  {
    "id": "excel",
    "title": "Excel: referências absolutas e relativas",
    "kind": "laboratorio",
    "topics": [
      "Excel 2016"
    ]
  },
  {
    "id": "syntax",
    "title": "Análise sintática em cores",
    "kind": "laboratorio",
    "topics": [
      "Predicação verbal e complementos",
      "Classes de palavras",
      "Classes de palavras: substantivo, adjetivo e advérbio"
    ]
  },
  {
    "id": "crase",
    "title": "Crase: encontre a fusão",
    "kind": "laboratorio",
    "topics": [
      "Crase",
      "Crase: fusão da preposição com artigo",
      "Regência verbal e nominal"
    ]
  },
  {
    "id": "energy",
    "title": "Energia: do watt ao kWh",
    "kind": "laboratorio",
    "topics": [
      "Energia: eficiência e consumo",
      "Energia: matriz elétrica e matriz energética",
      "Economia e urbanização do Brasil"
    ]
  },
  {
    "id": "graph",
    "title": "Função linear: inclinação e intercepto",
    "kind": "laboratorio",
    "topics": [
      "Função do 1º grau",
      "Tabelas e gráficos",
      "Geometria analítica"
    ]
  },
  {
    "id": "mean",
    "title": "Média: o efeito dos extremos",
    "kind": "laboratorio",
    "topics": [
      "Média aritmética simples",
      "Tabelas e gráficos"
    ]
  },
  {
    "id": "dhcp",
    "title": "DHCP: configuração automática",
    "kind": "animacao",
    "topics": [
      "DNS, DHCP e sequência de diagnóstico"
    ],
    "steps": [
      [
        "Discover",
        "Cliente procura servidores DHCP."
      ],
      [
        "Offer",
        "Servidor oferece endereço e parâmetros."
      ],
      [
        "Request",
        "Cliente solicita a oferta escolhida."
      ],
      [
        "ACK",
        "Servidor confirma a concessão."
      ]
    ],
    "tip": "DORA é a sequência típica da concessão inicial."
  },
  {
    "id": "dns",
    "title": "DNS: de nome a endereço",
    "kind": "animacao",
    "topics": [
      "DNS, DHCP e sequência de diagnóstico",
      "Internet e navegação"
    ],
    "steps": [
      [
        "Navegador",
        "Solicita o IP do nome."
      ],
      [
        "Resolvedor",
        "Consulta cache e servidores DNS quando necessário."
      ],
      [
        "Autoritativo",
        "Fornece registros pertinentes."
      ],
      [
        "Navegador",
        "Recebe o endereço e pode conectar-se."
      ]
    ],
    "tip": "DNS resolve nomes, não fornece a página."
  },
  {
    "id": "arp",
    "title": "ARP e gateway",
    "kind": "animacao",
    "topics": [
      "ARP, gateway padrão e comunicação entre sub-redes"
    ],
    "steps": [
      [
        "Host A",
        "Compara IP de destino e própria rede."
      ],
      [
        "Destino remoto",
        "Escolhe o gateway como próximo salto."
      ],
      [
        "ARP local",
        "Descobre MAC do gateway se ausente no cache."
      ],
      [
        "Quadro",
        "Envia ao MAC do gateway mantendo IP remoto."
      ]
    ],
    "tip": "ARP atua no enlace local, não descobre MAC de destino remoto através de roteadores."
  },
  {
    "id": "ethernet",
    "title": "Anatomia do quadro Ethernet",
    "kind": "diagrama",
    "topics": [
      "Quadro Ethernet: MAC, EtherType, dados e FCS"
    ],
    "steps": [
      [
        "MAC destino",
        "Receptor neste enlace."
      ],
      [
        "MAC origem",
        "Transmissor neste enlace."
      ],
      [
        "EtherType",
        "Protocolo superior no Ethernet II."
      ],
      [
        "Dados",
        "Carga útil, por exemplo um pacote IP."
      ],
      [
        "FCS",
        "Detecta erros."
      ]
    ],
    "tip": "FCS não oferece autenticação criptográfica."
  },
  {
    "id": "devices",
    "title": "Equipamentos de rede",
    "kind": "diagrama",
    "topics": [
      "Switch, roteador, ponto de acesso e firewall",
      "LAN, WLAN e WAN: alcance, acesso e segurança"
    ],
    "steps": [
      [
        "Switch",
        "Encaminha quadros por MAC."
      ],
      [
        "Roteador",
        "Encaminha pacotes entre redes IP."
      ],
      [
        "Ponto de acesso",
        "Conecta clientes sem fio."
      ],
      [
        "Firewall",
        "Aplica regras de controle de tráfego."
      ]
    ],
    "tip": "Um equipamento físico pode combinar funções."
  },
  {
    "id": "vlan",
    "title": "VLAN: segmentação lógica",
    "kind": "diagrama",
    "topics": [
      "VLAN, trunk e roteamento inter-VLAN"
    ],
    "steps": [
      [
        "VLAN 10",
        "Domínio de broadcast lógico."
      ],
      [
        "VLAN 20",
        "Outro domínio de broadcast."
      ],
      [
        "Trunk",
        "Transporta várias VLANs normalmente com tags 802.1Q."
      ],
      [
        "Roteamento",
        "Permite comunicação entre VLANs segundo políticas."
      ]
    ],
    "tip": "VLAN não substitui firewall."
  },
  {
    "id": "memory",
    "title": "Hierarquia de memória",
    "kind": "diagrama",
    "topics": [
      "Arquitetura de computadores: CPU, registradores, cache e RAM",
      "Kernel, espaço de usuário e chamadas de sistema"
    ],
    "steps": [
      [
        "Registradores",
        "Operações imediatas da CPU."
      ],
      [
        "Cache",
        "Dados e instruções usados frequentemente."
      ],
      [
        "RAM",
        "Memória principal volátil."
      ],
      [
        "SSD ou HD",
        "Armazenamento persistente."
      ]
    ],
    "tip": "Níveis próximos à CPU geralmente têm menor latência e capacidade."
  },
  {
    "id": "kernel",
    "title": "Aplicação e kernel",
    "kind": "animacao",
    "topics": [
      "Kernel, espaço de usuário e chamadas de sistema"
    ],
    "steps": [
      [
        "Aplicação",
        "Precisa ler arquivo."
      ],
      [
        "Chamada de sistema",
        "Solicita operação ao kernel."
      ],
      [
        "Kernel",
        "Valida permissões e gerencia dispositivos."
      ],
      [
        "Aplicação",
        "Recebe resultado ou erro."
      ]
    ],
    "tip": "Chamada de sistema não dá acesso irrestrito ao hardware."
  },
  {
    "id": "backup",
    "title": "Backup e restauração",
    "kind": "animacao",
    "topics": [
      "BIA, RTO, RPO e teste de recuperação",
      "Backup lógico, WAL, PITR e replicação"
    ],
    "steps": [
      [
        "Cópia",
        "Registro em ponto anterior à falha."
      ],
      [
        "Falha",
        "Dados ou serviço indisponíveis."
      ],
      [
        "Restauração",
        "Recupera cópia em ambiente adequado."
      ],
      [
        "Validação",
        "Verifica integridade e serviço."
      ]
    ],
    "tip": "RPO é perda tolerável em tempo, RTO é tempo-alvo para recuperar."
  },
  {
    "id": "crypto",
    "title": "Criptografia simétrica",
    "kind": "animacao",
    "topics": [
      "Cifra simétrica, AES e modos autenticados"
    ],
    "steps": [
      [
        "Texto claro",
        "Mensagem original."
      ],
      [
        "Cifra e chave",
        "Transformam dados."
      ],
      [
        "Texto cifrado",
        "Não expõe diretamente a mensagem."
      ],
      [
        "Decifragem",
        "Recupera mensagem com chave e parâmetros corretos."
      ]
    ],
    "tip": "Modos autenticados também verificam integridade."
  },
  {
    "id": "signature",
    "title": "Assinatura digital",
    "kind": "animacao",
    "topics": [
      "Assinatura digital, PKI e certificados"
    ],
    "steps": [
      [
        "Mensagem",
        "Conteúdo a assinar."
      ],
      [
        "Chave privada",
        "Gera assinatura."
      ],
      [
        "Mensagem e assinatura",
        "Entregues ao verificador."
      ],
      [
        "Chave pública",
        "Verifica assinatura e integridade."
      ]
    ],
    "tip": "Assinatura não torna conteúdo secreto. Identidade depende da confiança na chave."
  },
  {
    "id": "transaction",
    "title": "Transação bancária",
    "kind": "animacao",
    "topics": [
      "ACID, isolamento e concorrência MVCC",
      "DDL, DML, DCL e transações"
    ],
    "steps": [
      [
        "BEGIN",
        "Inicia unidade de trabalho."
      ],
      [
        "Débito",
        "Subtrai valor da conta A."
      ],
      [
        "Crédito",
        "Soma valor à conta B."
      ],
      [
        "COMMIT ou ROLLBACK",
        "Confirma ambas ou desfaz em caso de falha."
      ]
    ],
    "tip": "Atomicidade: tudo ou nada."
  },
  {
    "id": "sqlgroup",
    "title": "SQL: agrupar e filtrar",
    "kind": "animacao",
    "topics": [
      "GROUP BY, HAVING e agregações"
    ],
    "steps": [
      [
        "FROM",
        "Origem das linhas."
      ],
      [
        "WHERE",
        "Filtra linhas."
      ],
      [
        "GROUP BY",
        "Agrupa linhas restantes."
      ],
      [
        "HAVING",
        "Filtra grupos."
      ],
      [
        "SELECT",
        "Projeta expressões."
      ]
    ],
    "tip": "Ordem lógica simplificada, diferente da execução física."
  },
  {
    "id": "http",
    "title": "Uma requisição HTTP",
    "kind": "animacao",
    "topics": [
      "HTTP, REST, idempotência e erros",
      "Internet e navegação"
    ],
    "steps": [
      [
        "Cliente",
        "Envia método, URL e cabeçalhos."
      ],
      [
        "Servidor",
        "Processa e verifica permissões."
      ],
      [
        "Resposta",
        "Retorna status, cabeçalhos e eventual corpo."
      ],
      [
        "Cliente",
        "Interpreta o resultado."
      ]
    ],
    "tip": "Idempotência refere-se ao efeito pretendido da repetição."
  },
  {
    "id": "itil",
    "title": "Incidente ou problema?",
    "kind": "diagrama",
    "topics": [
      "ITIL 4: incidente, problema, mudança e requisição"
    ],
    "steps": [
      [
        "Incidente",
        "Restaurar serviço interrompido."
      ],
      [
        "Problema",
        "Investigar causa ou causa potencial."
      ],
      [
        "Requisição",
        "Atender pedido de serviço acordado."
      ],
      [
        "Mudança",
        "Avaliar risco e habilitar alteração."
      ]
    ],
    "tip": "Restaurar serviço não é necessariamente eliminar a causa raiz."
  },
  {
    "id": "testing",
    "title": "Níveis de testes",
    "kind": "diagrama",
    "topics": [
      "Testes de unidade, integração, E2E e aceitação"
    ],
    "steps": [
      [
        "Unidade",
        "Componente isolado."
      ],
      [
        "Integração",
        "Interação entre componentes."
      ],
      [
        "E2E",
        "Fluxo completo."
      ],
      [
        "Aceitação",
        "Critérios acordados com negócio."
      ]
    ],
    "tip": "Os níveis se complementam."
  },
  {
    "id": "mfa",
    "title": "Fatores de autenticação",
    "kind": "diagrama",
    "topics": [
      "MFA, TOTP e FIDO2/WebAuthn"
    ],
    "steps": [
      [
        "Conhecimento",
        "Algo que sabe, como senha."
      ],
      [
        "Posse",
        "Algo que tem, como chave física."
      ],
      [
        "Inerência",
        "Algo que é, como biometria."
      ],
      [
        "MFA",
        "Combina fatores distintos."
      ]
    ],
    "tip": "Duas senhas não são dois fatores distintos."
  },
  {
    "id": "histwars",
    "title": "Guerras mundiais e Guerra Fria",
    "kind": "timeline",
    "topics": [
      "Primeira Guerra Mundial",
      "Nazifascismo e Segunda Guerra Mundial",
      "Guerra Fria",
      "Nova ordem mundial e geopolítica"
    ],
    "steps": [
      [
        "1914–1918",
        "Primeira Guerra Mundial."
      ],
      [
        "1939–1945",
        "Segunda Guerra Mundial."
      ],
      [
        "1945",
        "Criação da ONU."
      ],
      [
        "1947–1991",
        "Período convencionalmente associado à Guerra Fria."
      ],
      [
        "1991",
        "Dissolução da URSS."
      ]
    ],
    "tip": "Datas de referência: estude causas e consequências."
  },
  {
    "id": "histbr",
    "title": "Brasil republicano: marcos do século XX",
    "kind": "timeline",
    "topics": [
      "Revolução de 1930 e Era Vargas",
      "Constituições republicanas brasileiras",
      "Período militar brasileiro",
      "Abertura política e redemocratização"
    ],
    "steps": [
      [
        "1930",
        "Fim da Primeira República e ascensão de Vargas."
      ],
      [
        "1937",
        "Início do Estado Novo."
      ],
      [
        "1964",
        "Início do regime militar."
      ],
      [
        "1985",
        "Transição para governo civil."
      ],
      [
        "1988",
        "Promulgação da Constituição."
      ]
    ],
    "tip": "A cronologia organiza acontecimentos, não substitui seu contexto."
  },
  {
    "id": "climate",
    "title": "Clima: causa, impacto e resposta",
    "kind": "diagrama",
    "topics": [
      "Problemas ambientais globais",
      "Impactos ambientais no Brasil",
      "Meio ambiente: clima e eventos extremos",
      "Meio ambiente: desenvolvimento sustentável"
    ],
    "steps": [
      [
        "Emissões",
        "Gases de efeito estufa adicionais alteram balanço energético."
      ],
      [
        "Aquecimento",
        "Mudanças no clima influenciam riscos."
      ],
      [
        "Mitigação",
        "Reduz emissões ou aumenta remoções."
      ],
      [
        "Adaptação",
        "Reduz vulnerabilidade a impactos."
      ]
    ],
    "tip": "Mitigação e adaptação são complementares."
  },
  {
    "id": "biomes",
    "title": "Biomas brasileiros",
    "kind": "diagrama",
    "topics": [
      "Natureza brasileira"
    ],
    "steps": [
      [
        "Amazônia",
        "Florestas tropicais úmidas."
      ],
      [
        "Cerrado",
        "Formações savânicas e florestais."
      ],
      [
        "Caatinga",
        "Vegetação adaptada ao semiárido."
      ],
      [
        "Pantanal",
        "Inundações sazonais."
      ],
      [
        "Mata Atlântica",
        "Formações florestais diversas."
      ],
      [
        "Pampa",
        "Campos do sul."
      ]
    ],
    "tip": "Características predominantes, não mapas de distribuição."
  },
  {
    "id": "text",
    "title": "Do texto à interpretação",
    "kind": "animacao",
    "topics": [
      "Interpretação de textos",
      "Inferência, pressuposição e subentendido",
      "Tema, tese, argumentos e conclusão"
    ],
    "steps": [
      [
        "Tema",
        "Assunto central."
      ],
      [
        "Tese",
        "Posição defendida no texto argumentativo."
      ],
      [
        "Argumentos",
        "Razões e evidências."
      ],
      [
        "Inferência",
        "Conclusão apoiada nas pistas."
      ]
    ],
    "tip": "Nem todo texto tem tese explícita."
  },
  {
    "id": "punct",
    "title": "Vírgula: observe a estrutura",
    "kind": "diagrama",
    "topics": [
      "Pontuação",
      "Pontuação da oração e do período",
      "Pontuação em intercalações e adjuntos"
    ],
    "steps": [
      [
        "Maria, venha cá.",
        "Vocativo isolado."
      ],
      [
        "O aluno, após a aula, saiu.",
        "Expressão intercalada."
      ],
      [
        "Comprei lápis, papel e tinta.",
        "Enumeração."
      ],
      [
        "O aluno saiu.",
        "Sujeito e verbo não se separam por vírgula."
      ]
    ],
    "tip": "A vírgula marca estrutura sintática, não toda pausa."
  },
  {
    "id": "cohesion",
    "title": "Conectivos e relações",
    "kind": "diagrama",
    "topics": [
      "Coesão e coerência textual",
      "Coesão e organização textual",
      "Período composto: coordenação e subordinação"
    ],
    "steps": [
      [
        "Porque",
        "Causa ou explicação conforme contexto."
      ],
      [
        "Portanto",
        "Conclusão."
      ],
      [
        "Embora",
        "Concessão."
      ],
      [
        "Se",
        "Condição quando usado condicionalmente."
      ]
    ],
    "tip": "O contexto decide o valor."
  },
  {
    "id": "office",
    "title": "Escolha a ferramenta",
    "kind": "diagrama",
    "topics": [
      "Windows 10",
      "Word 2016",
      "PowerPoint 2016",
      "Google Workspace",
      "Microsoft Teams"
    ],
    "steps": [
      [
        "Explorador",
        "Arquivos e pastas."
      ],
      [
        "Word",
        "Documentos."
      ],
      [
        "Excel",
        "Planilhas e cálculos."
      ],
      [
        "PowerPoint",
        "Apresentações."
      ],
      [
        "Teams ou Meet",
        "Reuniões e comunicação."
      ]
    ],
    "tip": "Ferramentas complementares podem integrar-se."
  },
  {
    "id": "email",
    "title": "Correio eletrônico: antes de enviar",
    "kind": "animacao",
    "topics": [
      "Correio eletrônico"
    ],
    "steps": [
      [
        "Para",
        "Destinatário principal."
      ],
      [
        "CC e CCO",
        "Cópia visível ou oculta dos outros destinatários."
      ],
      [
        "Anexo",
        "Confirme o arquivo correto."
      ],
      [
        "Conferência",
        "Revise endereços e dados."
      ]
    ],
    "tip": "CCO não criptografa o conteúdo."
  },
  {
    "id": "proportion",
    "title": "Regra de três: direta e inversa",
    "kind": "diagrama",
    "topics": [
      "Regra de três simples e composta",
      "Regra de três simples",
      "Razão e proporção"
    ],
    "steps": [
      [
        "Direta",
        "Dobrar quantidade a preço fixo dobra custo."
      ],
      [
        "Inversa",
        "Dobrar velocidade em distância fixa reduz tempo à metade."
      ],
      [
        "Unidades",
        "Converta unidades antes de calcular."
      ],
      [
        "Equação",
        "Monte relação e confira solução."
      ]
    ],
    "tip": "Nem toda relação é proporcional."
  }
]
export function matchingVisuals(name:string){const title=name.split(' · ').pop()?.trim();return resources.filter(r=>r.topics.includes(title||''))}
