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
  },
  {
    "id": "signs",
    "prompt": "Quanto vale −5 + 3?",
    "options": [
      "−2",
      "−8",
      "2",
      "8"
    ],
    "correct": 0,
    "explanation": "Partindo de −5 e avançando três unidades, chega-se a −2.",
    "kind": "flow",
    "values": [
      "−5",
      "0",
      "+3",
      "−5 + 3"
    ]
  },
  {
    "id": "mmc",
    "prompt": "Alarmes tocam a cada 4 e 6 minutos. Quando coincidem novamente?",
    "options": [
      "6 min",
      "10 min",
      "12 min",
      "24 min"
    ],
    "correct": 2,
    "explanation": "O MMC de 4 e 6 é 12.",
    "kind": "flow",
    "values": [
      "4",
      "6",
      "12",
      "24"
    ]
  },
  {
    "id": "metric",
    "prompt": "Quanto é 2,5 m² em cm²?",
    "options": [
      "250",
      "2.500",
      "25.000",
      "250.000"
    ],
    "correct": 2,
    "explanation": "1 m² = 10.000 cm².",
    "kind": "flow",
    "values": [
      "km → m",
      "m → cm",
      "cm → mm",
      "m² → cm²"
    ]
  },
  {
    "id": "systems",
    "prompt": "Se x + y = 10 e x − y = 2, qual é y?",
    "options": [
      "2",
      "4",
      "6",
      "8"
    ],
    "correct": 1,
    "explanation": "Somando, x = 6. Logo y = 4.",
    "kind": "flow",
    "values": [
      "x + y = 10",
      "x − y = 2",
      "2x = 12",
      "x = 6, y = 4"
    ]
  },
  {
    "id": "agreement",
    "prompt": "Qual frase está adequada à norma-padrão?",
    "options": [
      "Houveram dúvidas.",
      "Fazem três meses.",
      "Existem dúvidas.",
      "Existe problemas."
    ],
    "correct": 2,
    "explanation": "Existir concorda com sujeito plural.",
    "kind": "flow",
    "values": [
      "As fichas",
      "estão",
      "anexas",
      "Houve dúvidas"
    ]
  },
  {
    "id": "regency",
    "prompt": "Qual frase usa a regência padrão de preferir?",
    "options": [
      "Prefiro café do que chá.",
      "Prefiro mais café que chá.",
      "Prefiro café a chá.",
      "Prefiro café para chá."
    ],
    "correct": 2,
    "explanation": "Preferir uma coisa a outra.",
    "kind": "flow",
    "values": [
      "Gostar",
      "Obedecer",
      "Assistir",
      "Preferir"
    ]
  },
  {
    "id": "pronouns",
    "prompt": "Em Não me disseram, qual é a colocação?",
    "options": [
      "Ênclise",
      "Mesóclise",
      "Próclise",
      "Voz passiva"
    ],
    "correct": 2,
    "explanation": "O pronome antecede o verbo.",
    "kind": "flow",
    "values": [
      "Não me avisaram",
      "Avisaram-me",
      "Avisar-me-ão",
      "Quem me chamou?"
    ]
  },
  {
    "id": "literal",
    "prompt": "Em A resposta foi clara, o melhor sinônimo é:",
    "options": [
      "Brilhante fisicamente",
      "Compreensível",
      "Gelada",
      "Vazia"
    ],
    "correct": 1,
    "explanation": "A resposta é compreensível.",
    "kind": "flow",
    "values": [
      "Água fria",
      "Banho de água fria",
      "Fala clara",
      "Sala clara"
    ]
  },
  {
    "id": "population",
    "prompt": "Uma cidade tem 100 mil habitantes e 200 km². Qual a densidade?",
    "options": [
      "200",
      "500",
      "2.000",
      "50.000"
    ],
    "correct": 1,
    "explanation": "100.000 / 200 = 500 hab/km².",
    "kind": "flow",
    "values": [
      "100 mil habitantes",
      "200 km²",
      "500 hab/km²",
      "70% urbanos"
    ]
  },
  {
    "id": "urban",
    "prompt": "Qual indicador mede a parcela de residentes urbanos?",
    "options": [
      "PIB",
      "Taxa de urbanização",
      "Densidade",
      "Natalidade"
    ],
    "correct": 1,
    "explanation": "Taxa de urbanização é a proporção de residentes urbanos.",
    "kind": "flow",
    "values": [
      "Produção",
      "Circulação",
      "Cidades",
      "Desigualdade"
    ]
  },
  {
    "id": "wars",
    "prompt": "Qual evento pertence a 1919?",
    "options": [
      "Criação da ONU",
      "Tratado de Versalhes",
      "Dissolução da URSS",
      "Início da Guerra Fria"
    ],
    "correct": 1,
    "explanation": "Versalhes foi assinado em 1919.",
    "kind": "flow",
    "values": [
      "1914",
      "1919",
      "1939",
      "1945"
    ]
  },
  {
    "id": "coldwar",
    "prompt": "Qual marco ocorreu em 1989?",
    "options": [
      "Criação da ONU",
      "Tratado de Versalhes",
      "Queda do Muro de Berlim",
      "Início da Segunda Guerra"
    ],
    "correct": 2,
    "explanation": "O muro caiu em novembro de 1989.",
    "kind": "flow",
    "values": [
      "EUA e URSS",
      "Corrida espacial",
      "1989",
      "1991"
    ]
  },
  {
    "id": "watershed",
    "prompt": "Qual medida ajuda a reduzir erosão das margens?",
    "options": [
      "Remover vegetação",
      "Recuperar mata ciliar",
      "Impermeabilizar toda a bacia",
      "Lançar resíduos"
    ],
    "correct": 1,
    "explanation": "A vegetação protege e estabiliza as margens.",
    "kind": "flow",
    "values": [
      "Nascente",
      "Afluente",
      "Mata ciliar",
      "Foz"
    ]
  },
  {
    "id": "windows",
    "prompt": "Qual atalho copia um arquivo?",
    "options": [
      "Ctrl+X",
      "Ctrl+C",
      "Ctrl+V",
      "Ctrl+Z"
    ],
    "correct": 1,
    "explanation": "Ctrl+C copia.",
    "kind": "flow",
    "values": [
      "Arquivo",
      "Pasta",
      "Copiar",
      "Recortar e colar"
    ]
  },
  {
    "id": "word",
    "prompt": "Qual recurso inicia página sem vários Enters?",
    "options": [
      "Tabulação",
      "Quebra de página",
      "Negrito",
      "Localizar"
    ],
    "correct": 1,
    "explanation": "A quebra insere divisão explícita.",
    "kind": "flow",
    "values": [
      "Parágrafo",
      "Estilos",
      "Quebra de página",
      "Cabeçalho"
    ]
  },
  {
    "id": "slides",
    "prompt": "Qual recurso atua entre dois slides?",
    "options": [
      "Animação de objeto",
      "Transição",
      "Sublinhado",
      "Filtro"
    ],
    "correct": 1,
    "explanation": "Transição é a passagem entre slides.",
    "kind": "flow",
    "values": [
      "Layout",
      "Tema",
      "Transição",
      "Animação"
    ]
  },
  {
    "id": "collab",
    "prompt": "Para consultar sem editar, qual acesso é suficiente?",
    "options": [
      "Editor",
      "Proprietário",
      "Leitor",
      "Administrador global"
    ],
    "correct": 2,
    "explanation": "Leitura é a permissão mínima adequada.",
    "kind": "flow",
    "values": [
      "Proprietário",
      "Editor",
      "Leitor",
      "Reunião"
    ]
  },
  {
    "id": "quantifiers",
    "prompt": "Qual é a negação de Todos os alunos estudaram?",
    "options": [
      "Nenhum estudou.",
      "Algum aluno não estudou.",
      "Todos faltaram.",
      "Algum aluno estudou."
    ],
    "correct": 1,
    "explanation": "Basta um contraexemplo.",
    "kind": "flow",
    "values": [
      "Todo A é B",
      "Existe A que não é B",
      "Existe A que é B",
      "Nenhum A é B"
    ]
  },
  {
    "id": "normalization",
    "prompt": "Que problema a normalização busca reduzir?",
    "options": [
      "Criptografia",
      "Anomalias de atualização",
      "Latência de rede",
      "Autenticação"
    ],
    "correct": 1,
    "explanation": "Dependências mal modeladas causam anomalias.",
    "kind": "flow",
    "values": [
      "1FN",
      "2FN",
      "3FN",
      "Resultado"
    ]
  },
  {
    "id": "scrum",
    "prompt": "Qual evento inspeciona o resultado com interessados?",
    "options": [
      "Daily Scrum",
      "Sprint Review",
      "Retrospective",
      "Refinamento"
    ],
    "correct": 1,
    "explanation": "Sprint Review inspeciona resultado e adapta trabalho futuro.",
    "kind": "flow",
    "values": [
      "Planning",
      "Daily",
      "Review",
      "Retrospective"
    ]
  }
]
