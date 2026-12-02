"""Prática V22: questões autorais para oito tópicos de baixa cobertura."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v22 (lógica, matemática e pontuação)"
CASES=[
  [
    "Combinatória · Princípio multiplicativo e permutações",
    "Uma senha é formada por duas letras distintas de um conjunto de cinco e um algarismo entre 0 e 9. Quantas senhas são possíveis?",
    [
      [
        "200",
        "Há cinco escolhas para a primeira letra, quatro para a segunda e dez para o algarismo: 5×4×10=200."
      ],
      [
        "250",
        "250 permite repetir letras."
      ],
      [
        "100",
        "100 ignora a ordem das duas letras."
      ],
      [
        "50",
        "50 contabiliza apenas uma letra e um algarismo."
      ]
    ]
  ],
  [
    "Combinatória · Princípio multiplicativo e permutações",
    "Cinco documentos diferentes serão dispostos em uma fila. Quantas ordenações existem?",
    [
      [
        "120",
        "As escolhas sucessivas são 5×4×3×2×1=120."
      ],
      [
        "25",
        "25 corresponde ao produto 5×5, não à permutação."
      ],
      [
        "60",
        "60 é metade das ordenações possíveis sem restrição."
      ],
      [
        "20",
        "20 conta apenas duas posições distintas."
      ]
    ]
  ],
  [
    "Combinatória · Princípio multiplicativo e permutações",
    "Quantos anagramas distintos podem ser formados com todas as letras de CASA?",
    [
      [
        "12",
        "Há quatro letras e duas ocorrências indistinguíveis de A: 4!/2!=12."
      ],
      [
        "24",
        "24 trata as duas letras A como distintas."
      ],
      [
        "6",
        "6 corresponde a 3!, que não contabiliza as quatro posições."
      ],
      [
        "16",
        "16 não aplica a divisão por permutações repetidas."
      ]
    ]
  ],
  [
    "Combinatória · Princípio multiplicativo e permutações",
    "Uma pessoa dispõe de três camisas, quatro calças e dois pares de sapatos. Quantas combinações de vestuário com um item de cada tipo pode montar?",
    [
      [
        "24",
        "As escolhas são independentes: 3×4×2=24."
      ],
      [
        "9",
        "9 soma quantidades em vez de multiplicá-las."
      ],
      [
        "12",
        "12 ignora a escolha dos sapatos."
      ],
      [
        "18",
        "18 não resulta do produto das três quantidades."
      ]
    ]
  ],
  [
    "Conjuntos · Operações, diagramas e inclusão-exclusão",
    "Em uma turma, 18 alunos estudam redes, 15 estudam segurança e 7 estudam ambos. Quantos estudam pelo menos um desses assuntos?",
    [
      [
        "26",
        "A união possui 18+15−7=26 alunos."
      ],
      [
        "33",
        "33 conta duas vezes os sete que estudam ambos."
      ],
      [
        "40",
        "40 adiciona a interseção em vez de descontá-la."
      ],
      [
        "11",
        "11 representa somente os que estudam redes, mas não segurança."
      ]
    ]
  ],
  [
    "Conjuntos · Operações, diagramas e inclusão-exclusão",
    "Em um universo de 40 pessoas, 22 pertencem a A. Quantas pertencem ao complemento de A?",
    [
      [
        "18",
        "O complemento contém elementos do universo fora de A: 40−22=18."
      ],
      [
        "22",
        "22 é a cardinalidade de A."
      ],
      [
        "40",
        "40 é a cardinalidade do universo."
      ],
      [
        "62",
        "62 soma grandezas indevidamente."
      ]
    ]
  ],
  [
    "Conjuntos · Operações, diagramas e inclusão-exclusão",
    "Se A={2,4,6,8,10} e B={4,8,12}, quais elementos pertencem exclusivamente a A?",
    [
      [
        "{2,6,10}",
        "A diferença A−B retira 4 e 8 de A, deixando 2, 6 e 10."
      ],
      [
        "{4,8}",
        "Esses elementos pertencem aos dois conjuntos: são a interseção."
      ],
      [
        "{12}",
        "O elemento 12 pertence exclusivamente a B."
      ],
      [
        "{2,6,10,12}",
        "Esse conjunto inclui também o elemento exclusivo de B: é a diferença simétrica."
      ]
    ]
  ],
  [
    "Conjuntos · Operações, diagramas e inclusão-exclusão",
    "Em um grupo de 50 pessoas, 30 usam o sistema A, 25 usam o B e 12 usam ambos. Quantas não usam nenhum?",
    [
      [
        "7",
        "A união é 30+25−12=43; o complemento possui 50−43=7."
      ],
      [
        "13",
        "13 usam somente B."
      ],
      [
        "5",
        "5 é a diferença entre os totais de usuários de A e B."
      ],
      [
        "12",
        "12 usam ambos, não nenhum."
      ]
    ]
  ],
  [
    "Lógica proposicional · Equivalências, tautologia e contradição",
    "Qual expressão é uma tautologia na lógica proposicional clássica?",
    [
      [
        "P ∨ ¬P",
        "A disjunção de uma proposição com sua negação é sempre verdadeira."
      ],
      [
        "P ∧ ¬P",
        "A conjunção de uma proposição com sua negação é sempre falsa."
      ],
      [
        "P ∧ Q",
        "Pode ser falsa conforme os valores de P e Q."
      ],
      [
        "¬P",
        "O valor depende de P."
      ]
    ]
  ],
  [
    "Lógica proposicional · Equivalências, tautologia e contradição",
    "Qual proposição equivale logicamente a P → Q?",
    [
      [
        "¬P ∨ Q",
        "A implicação material só é falsa quando P é verdadeira e Q é falsa, assim como ¬P∨Q."
      ],
      [
        "P ∨ ¬Q",
        "Corresponde à implicação inversa Q→P."
      ],
      [
        "P ∧ Q",
        "A conjunção exige que ambas sejam verdadeiras."
      ],
      [
        "¬P ∧ Q",
        "A expressão exige P falsa e Q verdadeira."
      ]
    ]
  ],
  [
    "Lógica proposicional · Equivalências, tautologia e contradição",
    "Qual expressão é uma contradição?",
    [
      [
        "P ∧ ¬P",
        "P e sua negação nunca são simultaneamente verdadeiras."
      ],
      [
        "P ∨ ¬P",
        "É uma tautologia."
      ],
      [
        "P → P",
        "Uma proposição implica a si mesma em qualquer valoração."
      ],
      [
        "P ∨ Q",
        "Pode ser verdadeira ou falsa."
      ]
    ]
  ],
  [
    "Lógica proposicional · Equivalências, tautologia e contradição",
    "Qual equivalência representa a dupla negação na lógica clássica?",
    [
      [
        "¬¬P ≡ P",
        "Negar duas vezes restaura o valor lógico original."
      ],
      [
        "¬¬P ≡ ¬P",
        "Uma negação simples inverte o valor."
      ],
      [
        "¬¬P ≡ P ∧ ¬P",
        "A expressão à direita é sempre falsa."
      ],
      [
        "¬¬P ≡ P ∨ ¬P",
        "A expressão à direita é sempre verdadeira."
      ]
    ]
  ],
  [
    "Lógica proposicional · Negação de conjunção e disjunção",
    "Qual é a negação de 'O sistema está disponível e o backup foi verificado'?",
    [
      [
        "O sistema não está disponível ou o backup não foi verificado.",
        "Por De Morgan, negar P∧Q produz ¬P∨¬Q."
      ],
      [
        "O sistema não está disponível e o backup não foi verificado.",
        "Nega uma disjunção, não uma conjunção."
      ],
      [
        "O sistema está disponível ou o backup foi verificado.",
        "Não nega nenhuma das proposições simples."
      ],
      [
        "O sistema está disponível e o backup não foi verificado.",
        "Considera somente um dos modos de falsidade."
      ]
    ]
  ],
  [
    "Lógica proposicional · Negação de conjunção e disjunção",
    "Qual é a negação de 'Ana estuda SQL ou Bruno estuda redes', interpretando ou inclusivamente?",
    [
      [
        "Ana não estuda SQL e Bruno não estuda redes.",
        "A disjunção inclusiva é falsa somente quando ambos os termos são falsos."
      ],
      [
        "Ana não estuda SQL ou Bruno não estuda redes.",
        "Pode ser verdadeira mesmo quando a proposição original é verdadeira."
      ],
      [
        "Ana estuda SQL e Bruno estuda redes.",
        "As duas afirmações verdadeiras tornam a disjunção original verdadeira."
      ],
      [
        "Ana estuda SQL e Bruno não estuda redes.",
        "Uma das afirmações verdadeiras já torna a disjunção verdadeira."
      ]
    ]
  ],
  [
    "Lógica proposicional · Negação de conjunção e disjunção",
    "Se P é verdadeira e Q é falsa, qual valor de ¬(P∧Q)?",
    [
      [
        "Verdadeiro",
        "P∧Q é falsa; sua negação é verdadeira."
      ],
      [
        "Falso",
        "O valor da conjunção não é o valor de sua negação."
      ],
      [
        "Indeterminado",
        "Os dois valores necessários foram informados."
      ],
      [
        "Depende de R",
        "A expressão não contém R."
      ]
    ]
  ],
  [
    "Lógica proposicional · Negação de conjunção e disjunção",
    "A expressão ¬(P∨¬Q) é equivalente a:",
    [
      [
        "¬P ∧ Q",
        "De Morgan troca a disjunção por conjunção e nega os termos: ¬P∧¬¬Q."
      ],
      [
        "¬P ∨ Q",
        "O conectivo resultante deve ser conjunção."
      ],
      [
        "P ∧ ¬Q",
        "Os sinais das duas proposições estão invertidos."
      ],
      [
        "P ∨ Q",
        "A expressão não realiza as negações requeridas."
      ]
    ]
  ],
  [
    "Lógica proposicional · Proposição, sentença aberta e valor lógico",
    "Qual das frases é uma proposição lógica?",
    [
      [
        "O número 12 é divisível por 3.",
        "É uma afirmação declarativa com valor verdadeiro definido."
      ],
      [
        "Qual é o seu nome?",
        "Perguntas não afirmam um conteúdo verdadeiro ou falso."
      ],
      [
        "Feche a janela!",
        "Ordens não possuem valor lógico proposicional."
      ],
      [
        "x + 4 = 9, sem valor atribuído a x.",
        "A variável livre torna a sentença aberta."
      ]
    ]
  ],
  [
    "Lógica proposicional · Proposição, sentença aberta e valor lógico",
    "A sentença 'x é maior que 5', com x real livre, classifica-se como:",
    [
      [
        "Sentença aberta",
        "Seu valor depende da atribuição de x."
      ],
      [
        "Tautologia",
        "Nem toda atribuição a torna verdadeira."
      ],
      [
        "Contradição",
        "Existem atribuições que a tornam verdadeira."
      ],
      [
        "Proposição verdadeira em qualquer caso",
        "Por exemplo, x=2 torna a sentença falsa."
      ]
    ]
  ],
  [
    "Lógica proposicional · Proposição, sentença aberta e valor lógico",
    "Qual afirmação sobre proposições é correta?",
    [
      [
        "Uma afirmação falsa também pode ser uma proposição.",
        "Uma proposição admite um valor lógico, verdadeiro ou falso."
      ],
      [
        "Somente frases verdadeiras são proposições.",
        "A falsidade não impede a classificação."
      ],
      [
        "Toda pergunta é uma proposição.",
        "Perguntas não afirmam um valor lógico."
      ],
      [
        "Toda ordem é uma proposição.",
        "Ordens não são afirmações declarativas."
      ]
    ]
  ],
  [
    "Lógica proposicional · Proposição, sentença aberta e valor lógico",
    "Qual procedimento transforma a sentença aberta 'x+1=3', com x real, em uma afirmação de valor lógico determinado?",
    [
      [
        "Atribuir x=2",
        "Com x=2, a igualdade torna-se 2+1=3, verdadeira."
      ],
      [
        "Trocar x por outra variável livre y",
        "A variável permanece livre."
      ],
      [
        "Acrescentar um ponto de interrogação",
        "Transforma a frase em pergunta, sem valor proposicional definido."
      ],
      [
        "Retirar o sinal de igualdade",
        "Não resulta na afirmação matemática pretendida."
      ]
    ]
  ],
  [
    "Quantificadores · Negação de universal e existencial",
    "Qual é a negação de 'Todos os servidores foram atualizados'?",
    [
      [
        "Existe pelo menos um servidor que não foi atualizado.",
        "A negação de uma universal afirmativa requer ao menos um contraexemplo."
      ],
      [
        "Nenhum servidor foi atualizado.",
        "É mais forte do que a negação necessária."
      ],
      [
        "Todos os servidores foram atualizados.",
        "Repete a afirmação original."
      ],
      [
        "Existe pelo menos um servidor atualizado.",
        "Pode ser verdadeira juntamente com a universal."
      ]
    ]
  ],
  [
    "Quantificadores · Negação de universal e existencial",
    "Qual é a negação de 'Existe um usuário com acesso indevido'?",
    [
      [
        "Nenhum usuário tem acesso indevido.",
        "Negar existência de um caso equivale a afirmar a ausência de qualquer caso."
      ],
      [
        "Existe um usuário sem acesso indevido.",
        "Um usuário sem acesso indevido não exclui outros com acesso indevido."
      ],
      [
        "Todos os usuários têm acesso indevido.",
        "Afirma o oposto do que se deseja, em universo não vazio."
      ],
      [
        "Existe exatamente um usuário com acesso indevido.",
        "Restringe a quantidade, sem negar a existência."
      ]
    ]
  ],
  [
    "Quantificadores · Negação de universal e existencial",
    "Em um conjunto não vazio, qual afirmação basta para refutar 'Todo elemento de A é par'?",
    [
      [
        "Exibir um elemento ímpar pertencente a A.",
        "Um único elemento ímpar dentro de A refuta a universal."
      ],
      [
        "Exibir um elemento par pertencente a A.",
        "Um exemplo favorável não refuta a afirmação."
      ],
      [
        "Demonstrar que A possui dois elementos.",
        "A cardinalidade não determina paridade dos elementos."
      ],
      [
        "Encontrar um ímpar que não pertence a A.",
        "O contraexemplo precisa pertencer ao domínio quantificado."
      ]
    ]
  ],
  [
    "Quantificadores · Negação de universal e existencial",
    "Qual afirmação equivale a ¬∃x P(x)?",
    [
      [
        "∀x ¬P(x)",
        "Negar existência equivale à negação do predicado para todos os elementos."
      ],
      [
        "∃x ¬P(x)",
        "Exige apenas um elemento que não satisfaça P, o que é insuficiente."
      ],
      [
        "∀x P(x)",
        "Afirma universalmente o predicado sem negá-lo."
      ],
      [
        "∃x P(x)",
        "É exatamente a expressão cuja negação foi solicitada."
      ]
    ]
  ],
  [
    "Sequências · Progressões aritmética e geométrica",
    "Uma PA tem primeiro termo 7 e razão 3. Qual é o oitavo termo?",
    [
      [
        "28",
        "a8=7+(8−1)×3=28."
      ],
      [
        "31",
        "31 usa oito incrementos em vez de sete."
      ],
      [
        "24",
        "24 multiplica índices e razão sem considerar o termo inicial."
      ],
      [
        "21",
        "21 contabiliza só sete incrementos."
      ]
    ]
  ],
  [
    "Sequências · Progressões aritmética e geométrica",
    "Uma PG tem primeiro termo 2 e razão 3. Qual é o quinto termo?",
    [
      [
        "162",
        "a5=2×3^(5−1)=162."
      ],
      [
        "486",
        "486 utiliza expoente 5 em vez de 4."
      ],
      [
        "30",
        "30 não respeita o crescimento multiplicativo."
      ],
      [
        "14",
        "14 resulta de crescimento aritmético de razão 3."
      ]
    ]
  ],
  [
    "Sequências · Progressões aritmética e geométrica",
    "Qual é a soma dos dez primeiros termos da PA 2,4,6,8,...?",
    [
      [
        "110",
        "O décimo termo é 20; S10=10×(2+20)/2=110."
      ],
      [
        "100",
        "100 não utiliza corretamente a média dos extremos."
      ],
      [
        "20",
        "20 é apenas o décimo termo."
      ],
      [
        "55",
        "55 é metade da soma correta."
      ]
    ]
  ],
  [
    "Sequências · Progressões aritmética e geométrica",
    "Uma quantidade começa em 800 e é reduzida à metade a cada etapa. Qual o valor após três reduções?",
    [
      [
        "100",
        "800×(1/2)^3=100."
      ],
      [
        "200",
        "200 corresponde a duas reduções."
      ],
      [
        "50",
        "50 corresponde a quatro reduções."
      ],
      [
        "400",
        "400 corresponde a uma redução."
      ]
    ]
  ],
  [
    "Sintaxe · Pontuação em intercalações e adjuntos",
    "Qual frase emprega corretamente as vírgulas para isolar o vocativo?",
    [
      [
        "Colegas, revisem os relatórios.",
        "Colegas é o termo de chamamento e fica separado por vírgula."
      ],
      [
        "Colegas revisem, os relatórios.",
        "A vírgula separa verbo de complemento."
      ],
      [
        "Colegas, revisem, os relatórios.",
        "A segunda vírgula separa verbo de complemento."
      ],
      [
        "Colegas revisem os, relatórios.",
        "A vírgula separa artigo de substantivo."
      ]
    ]
  ],
  [
    "Sintaxe · Pontuação em intercalações e adjuntos",
    "Qual período isola corretamente uma oração explicativa intercalada?",
    [
      [
        "O servidor, que estava em manutenção, voltou a operar.",
        "A oração explicativa intercalada é delimitada por duas vírgulas."
      ],
      [
        "O servidor, que estava em manutenção voltou a operar.",
        "Falta fechar a intercalação."
      ],
      [
        "O servidor que estava em manutenção, voltou a operar.",
        "Se restritiva, não deve separar o sujeito do verbo com vírgula."
      ],
      [
        "O servidor, voltou a operar.",
        "A vírgula separa indevidamente sujeito e predicado."
      ]
    ]
  ],
  [
    "Sintaxe · Pontuação em intercalações e adjuntos",
    "Qual frase separa adequadamente um adjunto adverbial longo deslocado?",
    [
      [
        "Durante a análise dos registros de segurança, a equipe identificou a falha.",
        "A vírgula delimita o adjunto inicial longo, antes da oração principal."
      ],
      [
        "A equipe, identificou a falha durante a análise dos registros.",
        "Separa sujeito e verbo."
      ],
      [
        "A equipe identificou, a falha durante a análise dos registros.",
        "Separa verbo e objeto direto."
      ],
      [
        "Durante a análise, dos registros de segurança a equipe identificou a falha.",
        "Separa o nome análise de seu complemento."
      ]
    ]
  ],
  [
    "Sintaxe · Pontuação em intercalações e adjuntos",
    "Qual frase emprega corretamente as vírgulas no aposto explicativo?",
    [
      [
        "O DNS, serviço de resolução de nomes, apresentou falha.",
        "O aposto explicativo está delimitado por duas vírgulas."
      ],
      [
        "O DNS, serviço de resolução de nomes apresentou falha.",
        "Falta a vírgula final do aposto."
      ],
      [
        "O DNS serviço de resolução de nomes, apresentou falha.",
        "Falta a vírgula inicial do aposto."
      ],
      [
        "O DNS, apresentou falha.",
        "Separa sujeito e predicado sem justificativa."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,41000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==32
    return out
