export type Challenge={id:string;prompt:string;options:string[];correct:number;explanation:string;kind:string;values:string[]}
export const challenges:Challenge[]=[
  {
    "id": "fraction",
    "prompt": "Qual porcentagem da figura está preenchida?",
    "options": [
      "25%",
      "37,5%",
      "40%",
      "62,5%"
    ],
    "correct": 1,
    "explanation": "3 das 8 partes iguais: 3/8 × 100 = 37,5%.",
    "kind": "fraction",
    "values": [
      "3",
      "8"
    ]
  },
  {
    "id": "raid",
    "prompt": "Qual a capacidade útil teórica de 4 discos de 2 TB em RAID 5?",
    "options": [
      "8 TB",
      "4 TB",
      "6 TB",
      "2 TB"
    ],
    "correct": 2,
    "explanation": "(4 − 1) × 2 = 6 TB. A paridade é distribuída.",
    "kind": "disks",
    "values": [
      "2 TB",
      "2 TB",
      "2 TB",
      "2 TB"
    ]
  },
  {
    "id": "subnet",
    "prompt": "Qual o endereço de rede de 192.168.1.70/26?",
    "options": [
      "192.168.1.0",
      "192.168.1.64",
      "192.168.1.70",
      "192.168.1.128"
    ],
    "correct": 1,
    "explanation": "Os blocos têm 64 endereços. 70 pertence ao bloco 64–127.",
    "kind": "segments",
    "values": [
      "0–63",
      "64–127",
      "128–191",
      "192–255"
    ]
  },
  {
    "id": "tcp",
    "prompt": "Qual mensagem falta para estabelecer a conexão TCP?",
    "options": [
      "FIN",
      "RST",
      "ACK",
      "SYN"
    ],
    "correct": 2,
    "explanation": "O cliente confirma o SYN do servidor com ACK.",
    "kind": "flow",
    "values": [
      "Cliente → SYN → Servidor",
      "Servidor → SYN + ACK → Cliente",
      "Cliente → ? → Servidor"
    ]
  },
  {
    "id": "join",
    "prompt": "Qual tipo de JOIN conserva Bruno mesmo sem pedido?",
    "options": [
      "INNER JOIN",
      "LEFT JOIN (clientes à esquerda)",
      "CROSS JOIN",
      "GROUP BY"
    ],
    "correct": 1,
    "explanation": "LEFT JOIN conserva todas as linhas da tabela esquerda, preenchendo com NULL quando não há correspondência.",
    "kind": "flow",
    "values": [
      "Ana → A10 e A11",
      "Bruno → sem pedido",
      "Caio → A12"
    ]
  },
  {
    "id": "percent",
    "prompt": "Um preço sobe 20% e depois cai 20%. Qual o preço final?",
    "options": [
      "R$ 100",
      "R$ 80",
      "R$ 96",
      "R$ 120"
    ],
    "correct": 2,
    "explanation": "100 × 1,20 × 0,80 = 96.",
    "kind": "flow",
    "values": [
      "R$ 100",
      "+20%",
      "−20%",
      "?"
    ]
  },
  {
    "id": "equation",
    "prompt": "Qual operação preserva o equilíbrio e isola x em 4x = 28?",
    "options": [
      "Somar 4",
      "Subtrair 4",
      "Dividir os dois lados por 4",
      "Multiplicar somente o lado direito por 4"
    ],
    "correct": 2,
    "explanation": "Dividir ambos os membros por 4 resulta em x = 7.",
    "kind": "flow",
    "values": [
      "4x",
      "=",
      "28"
    ]
  },
  {
    "id": "geometry",
    "prompt": "Qual a área do triângulo retângulo ilustrado?",
    "options": [
      "48 cm²",
      "24 cm²",
      "14 cm²",
      "28 cm²"
    ],
    "correct": 1,
    "explanation": "Área = base × altura / 2 = 8 × 6 / 2 = 24 cm².",
    "kind": "triangle",
    "values": [
      "8",
      "6"
    ]
  },
  {
    "id": "pythagoras",
    "prompt": "Qual a hipotenusa do triângulo?",
    "options": [
      "9",
      "12",
      "15",
      "21"
    ],
    "correct": 2,
    "explanation": "√(9² + 12²) = √225 = 15.",
    "kind": "triangle",
    "values": [
      "9",
      "12"
    ]
  },
  {
    "id": "truth",
    "prompt": "Com P verdadeiro e Q falso, qual expressão é verdadeira?",
    "options": [
      "P ∧ Q",
      "P → Q",
      "P ↔ Q",
      "P ∨ Q"
    ],
    "correct": 3,
    "explanation": "A disjunção inclusiva é verdadeira quando pelo menos uma proposição é verdadeira.",
    "kind": "flow",
    "values": [
      "P = V",
      "Q = F"
    ]
  },
  {
    "id": "venn",
    "prompt": "Qual conjunto representa somente a interseção?",
    "options": [
      "{1,2}",
      "{3}",
      "{4,5}",
      "{1,2,3,4,5}"
    ],
    "correct": 1,
    "explanation": "O elemento 3 pertence simultaneamente a A e B.",
    "kind": "venn",
    "values": []
  },
  {
    "id": "probability",
    "prompt": "Qual a chance de retirar uma bola azul, supondo sorteio uniforme?",
    "options": [
      "1/4",
      "1/2",
      "3/8",
      "5/8"
    ],
    "correct": 2,
    "explanation": "Há 3 bolas azuis entre 8: 3/8.",
    "kind": "balls",
    "values": [
      "3",
      "8"
    ]
  },
  {
    "id": "excel",
    "prompt": "Ao copiar a fórmula =$B2 uma coluna à direita e uma linha abaixo, qual referência resulta?",
    "options": [
      "=C3",
      "=$C$3",
      "=$B3",
      "=$B2"
    ],
    "correct": 2,
    "explanation": "A coluna B está fixa; a linha relativa aumenta para 3.",
    "kind": "flow",
    "values": [
      "Origem: =$B2",
      "→ 1 coluna",
      "↓ 1 linha"
    ]
  },
  {
    "id": "syntax",
    "prompt": "Qual a função sintática do trecho destacado?",
    "options": [
      "Sujeito",
      "Objeto direto",
      "Adjunto adverbial",
      "Predicativo"
    ],
    "correct": 1,
    "explanation": "Um livro completa o verbo transitivo direto comprou, sem preposição.",
    "kind": "sentence",
    "values": [
      "O aluno",
      "comprou",
      "um livro",
      "ontem."
    ]
  },
  {
    "id": "crase",
    "prompt": "Em qual caso há fusão de preposição com artigo feminino?",
    "options": [
      "Começamos a estudar",
      "Entreguei a ele",
      "Chegamos à escola",
      "Fomos a pé"
    ],
    "correct": 2,
    "explanation": "Chegar a + a escola = chegar à escola.",
    "kind": "flow",
    "values": [
      "Preposição a",
      "+",
      "Artigo a",
      "= ?"
    ]
  },
  {
    "id": "energy",
    "prompt": "Qual o consumo de um aparelho de 200 W em 5 horas?",
    "options": [
      "1 kWh",
      "10 kWh",
      "100 kWh",
      "1.000 kWh"
    ],
    "correct": 0,
    "explanation": "200 W = 0,2 kW. 0,2 × 5 = 1 kWh.",
    "kind": "flow",
    "values": [
      "200 W",
      "× 5 h",
      "? kWh"
    ]
  },
  {
    "id": "graph",
    "prompt": "Qual o valor de f(2) na reta y = 2x + 1?",
    "options": [
      "3",
      "4",
      "5",
      "6"
    ],
    "correct": 2,
    "explanation": "Substituindo x = 2, obtemos y = 2×2+1 = 5.",
    "kind": "flow",
    "values": [
      "y = 2x + 1",
      "x = 2",
      "y = ?"
    ]
  },
  {
    "id": "mean",
    "prompt": "Qual a média dos quatro valores?",
    "options": [
      "6",
      "7",
      "8",
      "9"
    ],
    "correct": 1,
    "explanation": "(4 + 6 + 8 + 10)/4 = 7.",
    "kind": "bars",
    "values": [
      "4",
      "6",
      "8",
      "10"
    ]
  },
  {
    "id": "dhcp",
    "prompt": "Qual etapa falta na negociação inicial DORA?",
    "options": [
      "REQUEST",
      "FIN",
      "DNS",
      "ARP"
    ],
    "correct": 0,
    "explanation": "Depois de Offer, o cliente envia Request e o servidor responde ACK.",
    "kind": "flow",
    "values": [
      "Discover",
      "Offer",
      "?",
      "ACK"
    ]
  },
  {
    "id": "memory",
    "prompt": "Qual nível armazena dados persistentemente mesmo após desligar o computador?",
    "options": [
      "Registradores",
      "Cache",
      "RAM",
      "SSD / HD"
    ],
    "correct": 3,
    "explanation": "SSD e HD são armazenamento não volátil; RAM comum perde dados sem energia.",
    "kind": "flow",
    "values": [
      "Registradores",
      "Cache",
      "RAM",
      "SSD / HD"
    ]
  },
  {
    "id": "backup",
    "prompt": "Qual objetivo indica a perda de dados tolerável medida em tempo?",
    "options": [
      "RTO",
      "RPO",
      "BIA",
      "SLA"
    ],
    "correct": 1,
    "explanation": "RPO é o ponto-alvo de recuperação; RTO é o tempo-alvo para recuperar o serviço.",
    "kind": "flow",
    "values": [
      "Última cópia",
      "→ perda de dados em tempo →",
      "Falha",
      "→ recuperação"
    ]
  },
  {
    "id": "histbr",
    "prompt": "Qual marco ocorreu entre o início do regime militar e a Constituição de 1988?",
    "options": [
      "Estado Novo",
      "Revolução de 1930",
      "Transição para governo civil (1985)",
      "Constituição de 1891"
    ],
    "correct": 2,
    "explanation": "A transição para governo civil ocorreu em 1985; a Constituição foi promulgada em 1988.",
    "kind": "flow",
    "values": [
      "1964",
      "?",
      "1988"
    ]
  },
  {
    "id": "ethernet",
    "prompt": "Qual campo detecta erros no quadro Ethernet?",
    "options": [
      "MAC origem",
      "EtherType",
      "FCS",
      "MAC destino"
    ],
    "correct": 2,
    "explanation": "FCS verifica erros de transmissão; não é mecanismo de autenticação.",
    "kind": "flow",
    "values": [
      "Destino",
      "Origem",
      "Tipo",
      "Dados",
      "?"
    ]
  },
  {
    "id": "transaction",
    "prompt": "Se a transferência falha antes do COMMIT, qual ação preserva atomicidade?",
    "options": [
      "Confirmar só o débito",
      "ROLLBACK",
      "Apagar a conta B",
      "Ignorar o crédito"
    ],
    "correct": 1,
    "explanation": "ROLLBACK desfaz as mudanças não confirmadas da transação.",
    "kind": "flow",
    "values": [
      "BEGIN",
      "Débito",
      "Falha antes do crédito",
      "?"
    ]
  }
]
