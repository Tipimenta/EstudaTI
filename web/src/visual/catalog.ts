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
  },
  {
    "id": "signs",
    "title": "Reta numérica",
    "kind": "diagrama",
    "topics": [
      "Inteiros: operações e propriedades"
    ],
    "steps": [
      [
        "−5",
        "Cinco unidades à esquerda de zero."
      ],
      [
        "0",
        "Origem."
      ],
      [
        "+3",
        "Três unidades à direita."
      ],
      [
        "−5 + 3",
        "Avance três unidades: −2."
      ]
    ],
    "tip": "Somar positivo desloca à direita."
  },
  {
    "id": "mmc",
    "title": "MMC: sincronização",
    "kind": "animacao",
    "topics": [
      "Mínimo múltiplo comum"
    ],
    "steps": [
      [
        "4",
        "Múltiplos: 4, 8, 12, 16…"
      ],
      [
        "6",
        "Múltiplos: 6, 12, 18…"
      ],
      [
        "12",
        "Primeiro múltiplo positivo comum."
      ],
      [
        "24",
        "Também comum, mas não mínimo."
      ]
    ],
    "tip": "MMC sincroniza eventos periódicos."
  },
  {
    "id": "metric",
    "title": "Escada de unidades",
    "kind": "animacao",
    "topics": [
      "Sistema métrico"
    ],
    "steps": [
      [
        "km → m",
        "Multiplique por 1.000."
      ],
      [
        "m → cm",
        "Multiplique por 100."
      ],
      [
        "cm → mm",
        "Multiplique por 10."
      ],
      [
        "m² → cm²",
        "Multiplique por 10.000."
      ]
    ],
    "tip": "O fator de área é o quadrado do fator linear."
  },
  {
    "id": "systems",
    "title": "Elimine uma incógnita",
    "kind": "animacao",
    "topics": [
      "Sistema de equações do primeiro grau"
    ],
    "steps": [
      [
        "x + y = 10",
        "Primeira condição."
      ],
      [
        "x − y = 2",
        "Segunda condição."
      ],
      [
        "2x = 12",
        "Some as equações."
      ],
      [
        "x = 6, y = 4",
        "Substitua e confira."
      ]
    ],
    "tip": "A solução satisfaz ambas as condições."
  },
  {
    "id": "agreement",
    "title": "Concordância: encontre o núcleo",
    "kind": "diagrama",
    "topics": [
      "Concordância verbal e nominal",
      "Concordância verbal",
      "Concordância nominal"
    ],
    "steps": [
      [
        "As fichas",
        "Núcleo feminino plural."
      ],
      [
        "estão",
        "Verbo plural."
      ],
      [
        "anexas",
        "Adjetivo feminino plural."
      ],
      [
        "Houve dúvidas",
        "Haver existencial é impessoal."
      ]
    ],
    "tip": "Identifique o núcleo do sujeito."
  },
  {
    "id": "regency",
    "title": "Verbos e complementos",
    "kind": "diagrama",
    "topics": [
      "Regência verbal e nominal"
    ],
    "steps": [
      [
        "Gostar",
        "Gosta de música."
      ],
      [
        "Obedecer",
        "Obedece à regra."
      ],
      [
        "Assistir",
        "Presenciar: assiste ao filme."
      ],
      [
        "Preferir",
        "Prefere café a chá."
      ]
    ],
    "tip": "O sentido determina a regência."
  },
  {
    "id": "pronouns",
    "title": "Posição dos pronomes",
    "kind": "diagrama",
    "topics": [
      "Colocação pronominal",
      "Pronomes: referência, tratamento e colocação"
    ],
    "steps": [
      [
        "Não me avisaram",
        "Próclise."
      ],
      [
        "Avisaram-me",
        "Ênclise."
      ],
      [
        "Avisar-me-ão",
        "Mesóclise."
      ],
      [
        "Quem me chamou?",
        "Próclise."
      ]
    ],
    "tip": "Palavras negativas atraem próclise."
  },
  {
    "id": "literal",
    "title": "Literal ou figurado?",
    "kind": "diagrama",
    "topics": [
      "Sentido próprio e figurado",
      "Sinônimos e antônimos"
    ],
    "steps": [
      [
        "Água fria",
        "Temperatura."
      ],
      [
        "Banho de água fria",
        "Decepção, em sentido figurado."
      ],
      [
        "Fala clara",
        "Compreensível."
      ],
      [
        "Sala clara",
        "Iluminada."
      ]
    ],
    "tip": "O contexto define o sentido."
  },
  {
    "id": "population",
    "title": "Indicadores populacionais",
    "kind": "diagrama",
    "topics": [
      "População brasileira",
      "Birigui: população e indicadores municipais"
    ],
    "steps": [
      [
        "100 mil habitantes",
        "População absoluta."
      ],
      [
        "200 km²",
        "Área."
      ],
      [
        "500 hab/km²",
        "Densidade."
      ],
      [
        "70% urbanos",
        "Taxa de urbanização."
      ]
    ],
    "tip": "Densidade é uma média territorial."
  },
  {
    "id": "urban",
    "title": "Urbanização e economia",
    "kind": "diagrama",
    "topics": [
      "Economia e urbanização do Brasil",
      "Globalização e políticas neoliberais"
    ],
    "steps": [
      [
        "Produção",
        "Indústria, agricultura, serviços."
      ],
      [
        "Circulação",
        "Logística e redes."
      ],
      [
        "Cidades",
        "Concentração de serviços e pessoas."
      ],
      [
        "Desigualdade",
        "Acesso desigual a infraestrutura."
      ]
    ],
    "tip": "Crescimento econômico não elimina desigualdade automaticamente."
  },
  {
    "id": "wars",
    "title": "Linha do tempo das guerras",
    "kind": "timeline",
    "topics": [
      "Primeira Guerra Mundial",
      "Nazifascismo e Segunda Guerra Mundial"
    ],
    "steps": [
      [
        "1914",
        "Início da Primeira Guerra."
      ],
      [
        "1919",
        "Tratado de Versalhes."
      ],
      [
        "1939",
        "Início da Segunda Guerra na Europa."
      ],
      [
        "1945",
        "Fim da guerra e criação da ONU."
      ]
    ],
    "tip": "Estude o contexto de cada marco."
  },
  {
    "id": "coldwar",
    "title": "Guerra Fria: transformações",
    "kind": "timeline",
    "topics": [
      "Guerra Fria",
      "Nova ordem mundial e geopolítica"
    ],
    "steps": [
      [
        "EUA e URSS",
        "Superpotências rivais."
      ],
      [
        "Corrida espacial",
        "Competição tecnológica."
      ],
      [
        "1989",
        "Queda do Muro de Berlim."
      ],
      [
        "1991",
        "Dissolução da URSS."
      ]
    ],
    "tip": "A rivalidade incluiu conflitos indiretos."
  },
  {
    "id": "watershed",
    "title": "Bacia hidrográfica",
    "kind": "diagrama",
    "topics": [
      "Natureza brasileira",
      "Impactos ambientais no Brasil"
    ],
    "steps": [
      [
        "Nascente",
        "Origem do curso de água."
      ],
      [
        "Afluente",
        "Deságua em outro rio."
      ],
      [
        "Mata ciliar",
        "Protege margens."
      ],
      [
        "Foz",
        "Local de deságue."
      ]
    ],
    "tip": "Uma bacia reúne áreas drenadas pela mesma rede."
  },
  {
    "id": "windows",
    "title": "Arquivos no Windows",
    "kind": "diagrama",
    "topics": [
      "Windows 10"
    ],
    "steps": [
      [
        "Arquivo",
        "Unidade de conteúdo."
      ],
      [
        "Pasta",
        "Organiza arquivos."
      ],
      [
        "Copiar",
        "Cria cópia no destino."
      ],
      [
        "Recortar e colar",
        "Move o item."
      ]
    ],
    "tip": "Excluir nem sempre é apagar definitivamente."
  },
  {
    "id": "word",
    "title": "Estrutura de documentos",
    "kind": "diagrama",
    "topics": [
      "Word 2016"
    ],
    "steps": [
      [
        "Parágrafo",
        "Unidade de texto."
      ],
      [
        "Estilos",
        "Padronizam títulos e corpo."
      ],
      [
        "Quebra de página",
        "Inicia nova página."
      ],
      [
        "Cabeçalho",
        "Área repetida conforme a seção."
      ]
    ],
    "tip": "Use estilos para organizar documentos."
  },
  {
    "id": "slides",
    "title": "Apresentações",
    "kind": "diagrama",
    "topics": [
      "PowerPoint 2016"
    ],
    "steps": [
      [
        "Layout",
        "Organiza conteúdo."
      ],
      [
        "Tema",
        "Aparência global."
      ],
      [
        "Transição",
        "Efeito entre slides."
      ],
      [
        "Animação",
        "Efeito em objetos."
      ]
    ],
    "tip": "Use efeitos para comunicar."
  },
  {
    "id": "collab",
    "title": "Colaboração e permissões",
    "kind": "diagrama",
    "topics": [
      "Google Workspace",
      "Microsoft Teams"
    ],
    "steps": [
      [
        "Proprietário",
        "Controla arquivo conforme regras."
      ],
      [
        "Editor",
        "Modifica conteúdo."
      ],
      [
        "Leitor",
        "Consulta sem editar."
      ],
      [
        "Reunião",
        "Comunicação síncrona."
      ]
    ],
    "tip": "Compartilhe apenas permissões necessárias."
  },
  {
    "id": "quantifiers",
    "title": "Negação de quantificadores",
    "kind": "animacao",
    "topics": [
      "Negação de universal e existencial"
    ],
    "steps": [
      [
        "Todo A é B",
        "Universal afirmativa."
      ],
      [
        "Existe A que não é B",
        "Negação da universal."
      ],
      [
        "Existe A que é B",
        "Existencial afirmativa."
      ],
      [
        "Nenhum A é B",
        "Negação da existencial."
      ]
    ],
    "tip": "Negar todo não significa negar cada elemento."
  },
  {
    "id": "normalization",
    "title": "Normalização relacional",
    "kind": "diagrama",
    "topics": [
      "Dependências funcionais e normalização 1FN/2FN/3FN"
    ],
    "steps": [
      [
        "1FN",
        "Valores atômicos no modelo."
      ],
      [
        "2FN",
        "Sem dependências parciais de atributos não-chave."
      ],
      [
        "3FN",
        "Restringe dependências transitivas."
      ],
      [
        "Resultado",
        "Reduz anomalias."
      ]
    ],
    "tip": "Normalizar não elimina toda duplicação física."
  },
  {
    "id": "scrum",
    "title": "Eventos Scrum",
    "kind": "diagrama",
    "topics": [
      "Scrum: papéis, eventos, incremento e DoD",
      "Scrum, Kanban, WIP e métricas de fluxo"
    ],
    "steps": [
      [
        "Planning",
        "Define objetivo e plano."
      ],
      [
        "Daily",
        "Inspeciona progresso rumo ao objetivo."
      ],
      [
        "Review",
        "Inspeciona resultado com interessados."
      ],
      [
        "Retrospective",
        "Planeja melhorias."
      ]
    ],
    "tip": "A Daily ocorre durante a Sprint."
  }
  ,
  {
    "id": "linux-mode",
    "title": "Linux: monte as permissões rwx",
    "kind": "laboratorio",
    "topics": [
      "Sistemas de arquivos, permissões e ACL"
    ]
  },
  {
    "id": "sql-group",
    "title": "SQL: filtros, agrupamentos e NULL",
    "kind": "laboratorio",
    "topics": [
      "GROUP BY, HAVING e agregações"
    ]
  },
  {
    "id": "recovery-targets",
    "title": "Continuidade: teste RTO e RPO",
    "kind": "laboratorio",
    "topics": [
      "BIA, RTO, RPO e teste de recuperação"
    ]
  }
,
{
  "id": "quadratic",
  "title": "Parábola: raízes, vértice e concavidade",
  "kind": "laboratorio",
  "topics": [
    "Função do 2º grau",
    "Equações do 2º grau",
    "Inequações do 2º grau"
  ]
},
{
  "id": "progressions",
  "title": "PA e PG: compare o crescimento",
  "kind": "laboratorio",
  "topics": [
    "Progressões aritmética e geométrica",
    "Progressões e sequências",
    "Sequências lógicas de números, letras e figuras"
  ]
},
{
  "id": "route-match",
  "title": "Roteamento: escolha o prefixo mais específico",
  "kind": "laboratorio",
  "topics": [
    "Rota mais específica, rotas estáticas e OSPF",
    "Roteamento estático e dinâmico",
    "Oficina: Sub-redes, sumarização e escolha da rota"
  ]
},
{
  "id": "service-budget",
  "title": "SLA: orçamento de indisponibilidade",
  "kind": "laboratorio",
  "topics": [
    "ITIL 4: SLA, SLO, SLI e melhoria contínua",
    "Indicadores: SLA, SLO e SLI",
    "SLA, SLO e indicadores",
    "Oficina: SLA, SLI e SLO em gestão de serviços"
  ]
},
{
  "id": "counting",
  "title": "Contagem: equipes versus cargos",
  "kind": "laboratorio",
  "topics": [
    "Análise combinatória",
    "Análise combinatória: arranjos e combinações",
    "Princípio multiplicativo e permutações",
    "Combinação e permutação"
  ]
},
{
  "id": "ipv6-address",
  "title": "IPv6: compreenda a abreviação e a descoberta",
  "kind": "diagrama",
  "topics": [
    "IPv6 e SLAAC"
  ],
  "steps": [
    [
      "128 bits",
      "Oito grupos de 16 bits, em hexadecimal."
    ],
    [
      "Zeros iniciais",
      "2001:0db8:0000:0000:0000:0000:0000:0001 pode omitir os zeros iniciais de cada grupo."
    ],
    [
      "Compressão",
      "2001:db8::1 usa :: uma vez para representar grupos consecutivos de zeros."
    ],
    [
      "Configuração",
      "Router Advertisement pode anunciar prefixos e informações de roteador padrão; Neighbor Discovery usa ICMPv6."
    ]
  ],
  "tip": "IPv6 não usa ARP. Endereço configurado não garante rota padrão."
},
{
  "id": "gpo-scope",
  "title": "GPO: confira a política efetiva",
  "kind": "diagrama",
  "topics": [
    "GPO, unidades organizacionais e aplicação de políticas",
    "Active Directory: OU, grupos e GPO",
    "Oficina: Troubleshooting de domínio Windows, DNS e GPO"
  ],
  "steps": [
    [
      "Objeto",
      "Localize usuário ou computador alvo."
    ],
    [
      "Escopo",
      "Confira domínio, site, OU e vínculos relevantes."
    ],
    [
      "Filtros",
      "Avalie permissões, filtros, herança e precedência."
    ],
    [
      "Resultado",
      "Use gpresult para verificar políticas resultantes."
    ]
  ],
  "tip": "OU e grupo de segurança têm finalidades diferentes."
},
{
  "id": "pit-recovery",
  "title": "PITR: volte ao instante anterior à exclusão",
  "kind": "diagrama",
  "topics": [
    "Backup lógico, WAL, PITR e replicação",
    "Backup e recuperação em bancos"
  ],
  "steps": [
    [
      "08:00 · base",
      "Backup base consistente e recuperável."
    ],
    [
      "08:00–10:14 · logs",
      "Registros necessários para refazer alterações."
    ],
    [
      "10:15 · exclusão",
      "O incidente altera os dados; uma réplica pode acompanhar a alteração."
    ],
    [
      "Recuperação",
      "Restaure base e reaplique registros até ponto anterior à exclusão; valide o resultado."
    ]
  ],
  "tip": "Linha do tempo fictícia. A recuperação depende da cadeia de backups e logs."
},
{
  "id": "data-access",
  "title": "LGPD: escolha a base antes de coletar",
  "kind": "diagrama",
  "topics": [
    "LGPD: bases legais e dados sensíveis",
    "LGPD: bases legais e setor público",
    "LGPD: princípios, bases legais e agentes (aprofundamento)"
  ],
  "steps": [
    [
      "Finalidade",
      "Qual serviço e objetivo justificam o tratamento?"
    ],
    [
      "Classificação",
      "Identifique dado pessoal comum ou sensível."
    ],
    [
      "Hipótese legal",
      "Examine a hipótese aplicável, incluindo o regime do Poder Público."
    ],
    [
      "Necessidade",
      "Limite a coleta e defina proteção, transparência e retenção."
    ]
  ],
  "tip": "Consentimento não é a única hipótese e não elimina os princípios legais."
},
{
  "id": "procurement-flow",
  "title": "Contratação de TI: necessidade até aceite",
  "kind": "diagrama",
  "topics": [
    "Lei 14.133: fases e planejamento",
    "Lei 14.133: ETP, TR e fiscalização",
    "ETP, termo de referência e fiscalização"
  ],
  "steps": [
    [
      "Necessidade",
      "Identifique o problema público, não a marca pretendida."
    ],
    [
      "ETP",
      "Avalie alternativas e viabilidade quando aplicável."
    ],
    [
      "TR",
      "Descreva objeto, requisitos e condições de aceite."
    ],
    [
      "Seleção",
      "Siga as fases e critérios legais da hipótese."
    ],
    [
      "Execução",
      "Fiscalize entregas e registre evidências."
    ]
  ],
  "tip": "Fluxo didático, não lista exaustiva de fases legais."
},
{
  "id": "queue-ack",
  "title": "Mensageria: reentrega e idempotência",
  "kind": "diagrama",
  "topics": [
    "Monólitos, microsserviços e comunicação assíncrona"
  ],
  "steps": [
    [
      "Evento E1",
      "Produtor envia mensagem com identificador."
    ],
    [
      "Processamento",
      "Consumidor aplica efeito e registra identificador de modo consistente."
    ],
    [
      "Falha no ACK",
      "A confirmação se perde; o broker pode reenviar E1."
    ],
    [
      "Reentrega",
      "Consumidor reconhece E1 e evita repetir o efeito."
    ]
  ],
  "tip": "A garantia depende do sistema; idempotência reduz duplicação de efeitos."
},
{
  "id": "uml-select",
  "title": "UML: escolha a visão certa",
  "kind": "diagrama",
  "topics": [
    "UML: classes, sequência, casos de uso e atividades",
    "UML e modelagem"
  ],
  "steps": [
    [
      "Casos de uso",
      "Atores e objetivos de interação."
    ],
    [
      "Classes",
      "Estrutura, atributos, operações e relações."
    ],
    [
      "Sequência",
      "Mensagens ordenadas entre participantes."
    ],
    [
      "Atividades",
      "Fluxos de ações, decisões e sincronização."
    ]
  ],
  "tip": "Os diagramas respondem a perguntas distintas."
},
{
  "id": "binary-search-steps",
  "title": "Busca binária: descarte metade",
  "kind": "diagrama",
  "topics": [
    "Complexidade Big-O: constante, linear e quadrática",
    "Complexidade e estruturas de dados"
  ],
  "steps": [
    [
      "Lista ordenada",
      "2, 4, 6, 8, 10, 12, 14. Procure 12."
    ],
    [
      "Meio = 8",
      "12 é maior: descarte a metade esquerda e o 8."
    ],
    [
      "Meio = 12",
      "Encontrou o alvo na metade restante."
    ],
    [
      "Custo",
      "Com acesso aleatório adequado, o número de comparações cresce como O(log n)."
    ]
  ],
  "tip": "Busca binária precisa de ordem compatível com a comparação."
}
]
export function matchingVisuals(name:string){const title=name.split(' · ').pop()?.trim();return resources.filter(r=>r.topics.includes(title||''))}
