"""Prática V15: primeiro exercício dos 17 tópicos sem questões no inventário V30."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v15 (lacunas V30)"
CASES=[
  [
    "Qualidade · ISO/IEC 25010, qualidade de produto e métricas",
    "Um sistema atende às funções solicitadas, mas demora excessivamente sob carga. Qual característica investigar?",
    [
      [
        "Eficiência de desempenho",
        "O tempo de resposta e o consumo de recursos são indicadores de desempenho."
      ],
      [
        "Adequação funcional",
        "A presença das funções não garante tempo de resposta adequado."
      ],
      [
        "Portabilidade",
        "Portabilidade não descreve diretamente a demora sob carga."
      ],
      [
        "Compatibilidade",
        "Compatibilidade trata interação e coexistência, não diretamente latência."
      ]
    ]
  ],
  [
    "Auditoria · Evidências de auditoria, controle e plano de ação",
    "Um relatório afirma que backups são testados mensalmente, mas não apresenta registros. Qual evidência é mais adequada?",
    [
      [
        "Registro datado de restauração, resultado e responsável",
        "A evidência comprova a realização e o resultado do teste."
      ],
      [
        "Declaração informal de que tudo funciona",
        "A declaração isolada não demonstra execução."
      ],
      [
        "Inventário de computadores",
        "Inventário não comprova restauração."
      ],
      [
        "Lista de licenças",
        "Licenças não comprovam testes."
      ]
    ]
  ],
  [
    "Contratações · ETP, termo de referência e fiscalização em TI",
    "O órgão precisa contratar armazenamento, mas ainda não comparou soluções. Qual ação pertence ao planejamento?",
    [
      [
        "Avaliar necessidades, alternativas e viabilidade",
        "O planejamento deve fundamentar a escolha da solução."
      ],
      [
        "Aceitar a primeira proposta comercial",
        "Não há avaliação comparativa."
      ],
      [
        "Atestar entrega antes da contratação",
        "Não existe entrega a atestar."
      ],
      [
        "Definir pagamento sem critérios de aceite",
        "Critérios verificáveis são necessários."
      ]
    ]
  ],
  [
    "Proteção de dados · LGPD: conceitos de dado pessoal e sensível",
    "Qual exemplo representa dado pessoal sensível na classificação da LGPD?",
    [
      [
        "Informação sobre a saúde de pessoa identificada",
        "Dados referentes à saúde são sensíveis."
      ],
      [
        "Número de patrimônio de um equipamento",
        "Número de patrimônio identifica objeto, não necessariamente pessoa."
      ],
      [
        "Quantidade total de computadores sem identificação de pessoas",
        "Contagem agregada sem identificação não é dado pessoal nesse cenário."
      ],
      [
        "Horário de funcionamento do órgão",
        "Horário institucional não identifica pessoa."
      ]
    ]
  ],
  [
    "Compreensão textual · Tema, tese, argumentos e conclusão",
    "Texto: 'A prefeitura deveria testar seus backups: recuperar arquivos é mais importante do que simplesmente armazenar cópias.' Qual a tese?",
    [
      [
        "A prefeitura deveria testar seus backups.",
        "A proposição defendida é o teste de backups; a segunda oração apresenta razão."
      ],
      [
        "Todos os backups falham.",
        "O texto não generaliza falhas."
      ],
      [
        "A prefeitura não possui armazenamento.",
        "A existência de armazenamento não é negada."
      ],
      [
        "A recuperação é impossível.",
        "O texto não afirma impossibilidade."
      ]
    ]
  ],
  [
    "Compreensão textual · Texto verbal, não verbal e multimodal",
    "Um cartaz combina a frase 'Economize água' com desenho de torneira pingando. Qual classificação?",
    [
      [
        "Multimodal: linguagem verbal e visual combinadas",
        "Frase e imagem cooperam na mensagem."
      ],
      [
        "Exclusivamente verbal",
        "O desenho também participa."
      ],
      [
        "Exclusivamente não verbal",
        "A frase é linguagem verbal."
      ],
      [
        "Necessariamente texto narrativo",
        "Não há necessariamente narrativa."
      ]
    ]
  ],
  [
    "Redação oficial · Linguagem clara, impessoal e padrão ofício",
    "Qual formulação é mais adequada a uma comunicação administrativa que solicita relatório até sexta-feira?",
    [
      [
        "Solicita-se o envio do relatório até sexta-feira.",
        "A frase identifica a ação e o prazo com objetividade."
      ],
      [
        "Manda aí o relatório logo.",
        "A linguagem é excessivamente coloquial."
      ],
      [
        "Eu, particularmente, acho que seria legal receber isso.",
        "Expressa preferência pessoal e omite prazo."
      ],
      [
        "Favor enviar o negócio quando der.",
        "Objeto e prazo ficam vagos."
      ]
    ]
  ],
  [
    "Sintaxe · Pontuação em intercalações e adjuntos",
    "Qual frase delimita corretamente a expressão intercalada?",
    [
      [
        "O servidor, segundo o relatório, apresentou falhas.",
        "As duas vírgulas delimitam a expressão intercalada."
      ],
      [
        "O servidor, segundo o relatório apresentou falhas.",
        "Falta a segunda vírgula."
      ],
      [
        "O servidor segundo, o relatório, apresentou falhas.",
        "A primeira vírgula foi inserida dentro da expressão."
      ],
      [
        "O servidor, apresentou falhas.",
        "Separa sujeito e predicado indevidamente."
      ]
    ]
  ],
  [
    "Combinatória · Princípio multiplicativo e permutações",
    "Quantas filas distintas podem ser formadas com quatro pessoas diferentes?",
    [
      [
        "24",
        "4!=4×3×2×1=24."
      ],
      [
        "16",
        "4² não conta todas as posições sem repetição."
      ],
      [
        "4",
        "Conta somente uma escolha."
      ],
      [
        "12",
        "O produto não corresponde a 4!."
      ]
    ]
  ],
  [
    "Conjuntos · Operações, diagramas e inclusão-exclusão",
    "Em 40 candidatos, 22 estudam redes, 18 SQL e 7 ambos. Quantos estudam pelo menos um dos dois?",
    [
      [
        "33",
        "22+18−7=33."
      ],
      [
        "40",
        "A soma simples conta os sete duas vezes."
      ],
      [
        "47",
        "Adiciona a interseção em vez de subtrair."
      ],
      [
        "7",
        "Sete é apenas a interseção."
      ]
    ]
  ],
  [
    "Lógica proposicional · Equivalências, tautologia e contradição",
    "Qual fórmula é tautológica na lógica proposicional clássica?",
    [
      [
        "P ∨ ¬P",
        "P ou sua negação é sempre verdadeira."
      ],
      [
        "P ∧ ¬P",
        "É sempre falsa."
      ],
      [
        "P ∧ Q",
        "Pode ser falsa."
      ],
      [
        "P → Q",
        "É falsa quando P é verdadeira e Q falsa."
      ]
    ]
  ],
  [
    "Lógica proposicional · Negação de conjunção e disjunção",
    "Qual é a negação de 'O servidor está ligado e a rede funciona'?",
    [
      [
        "O servidor não está ligado ou a rede não funciona.",
        "De Morgan: ¬(P∧Q) equivale a ¬P∨¬Q."
      ],
      [
        "O servidor não está ligado e a rede não funciona.",
        "Exige ambas as falhas, mas uma basta."
      ],
      [
        "O servidor está ligado ou a rede funciona.",
        "Não nega os termos."
      ],
      [
        "A rede não funciona e o servidor está ligado.",
        "Cobre apenas um cenário de falha."
      ]
    ]
  ],
  [
    "Lógica proposicional · Proposição, sentença aberta e valor lógico",
    "Qual expressão é sentença aberta, sem atribuição à variável?",
    [
      [
        "x + 2 = 7",
        "O valor lógico depende de x."
      ],
      [
        "Brasília é a capital do Brasil.",
        "É proposição verdadeira."
      ],
      [
        "2 + 3 = 5",
        "É proposição verdadeira."
      ],
      [
        "10 é menor que 3.",
        "É proposição falsa."
      ]
    ]
  ],
  [
    "Probabilidade · Eventos independentes e probabilidade condicional",
    "Em dois lançamentos independentes de dado justo, qual a chance de sair 6 nos dois?",
    [
      [
        "1/36",
        "Multiplica-se 1/6 por 1/6."
      ],
      [
        "1/6",
        "Corresponde a um lançamento."
      ],
      [
        "1/12",
        "Não é produto das probabilidades."
      ],
      [
        "1/3",
        "Somar chances não calcula ocorrência conjunta."
      ]
    ]
  ],
  [
    "Sequências · Progressões aritmética e geométrica",
    "Na PA 5, 9, 13, ..., qual o décimo termo?",
    [
      [
        "41",
        "5+(10−1)×4=41."
      ],
      [
        "45",
        "Acrescenta dez razões em vez de nove."
      ],
      [
        "36",
        "Omite o primeiro termo."
      ],
      [
        "40",
        "Não corresponde à expressão do termo geral."
      ]
    ]
  ],
  [
    "Fundamentos Ethernet · MAC: OUI, U/L e I/G no primeiro octeto",
    "Em endereço MAC cujo primeiro octeto é 02 em hexadecimal, qual classificação pelos bits I/G e U/L?",
    [
      [
        "Individual e administrado localmente",
        "02=00000010: I/G=0 e U/L=1."
      ],
      [
        "Grupo e administrado universalmente",
        "Os dois bits foram interpretados incorretamente."
      ],
      [
        "Grupo e administrado localmente",
        "I/G é zero."
      ],
      [
        "Individual e administrado universalmente",
        "U/L é um."
      ]
    ]
  ],
  [
    "Protocolos · UDP, ICMP e escolha de transporte",
    "Qual protocolo é normalmente usado por ping para mensagens Echo Request e Echo Reply?",
    [
      [
        "ICMP",
        "Ping clássico usa mensagens ICMP Echo."
      ],
      [
        "TCP",
        "TCP não transporta essas mensagens Echo."
      ],
      [
        "UDP",
        "UDP não é o protocolo das mensagens Echo."
      ],
      [
        "ARP",
        "ARP resolve endereços IPv4 na rede local, não executa Echo."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,34000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==17
    return out
