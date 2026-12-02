"Material autoral de matemática alinhado aos 18 itens do Anexo II (Birigui 220/2026)."
LESSONS = [
  [
    "Equações do 1º grau",
    "Uma equação linear reúne termos com incógnita de grau 1. Para resolver, use operações equivalentes nos dois membros, preservando a igualdade e verificando o resultado no enunciado.",
    "Em 3(x−2)+4=2x+7, distribua: 3x−6+4=2x+7; subtraia 2x e some 2: x=9. Substitua x=9: 3×(9−2)+4=25 e 2×9+7=25.",
    "Dividir por zero é indefinido. Multiplicar os dois membros por zero produz 0=0 e perde a equivalência com a equação inicial. Ao resolver problemas de idade ou quantidade, confira o domínio da solução.",
    "Qual é a solução de 4x−7=2x+9?",
    [
      "x=6",
      "x=8",
      "x=9",
      "x=16"
    ],
    "B",
    "4x−2x=9+7; 2x=16; x=8."
  ],
  [
    "Equações do 2º grau",
    "A equação ax²+bx+c=0, a≠0, tem discriminante Δ=b²−4ac; as raízes reais são (−b±√Δ)/(2a) quando Δ≥0. Também é possível fatorar ou completar quadrados.",
    "Para x²−5x+6=0, a=1,b=−5,c=6 e Δ=25−24=1. As raízes são (5±1)/2: x=2 e x=3. O produto das raízes é c/a=6.",
    "Discriminante negativo implica ausência de raízes reais, não ausência de raízes complexas. Confirme que a não é zero e não descarte raiz válida sem restrição de domínio.",
    "As raízes reais de x²−7x+12=0 são:",
    [
      "1 e 12",
      "3 e 4",
      "−3 e −4",
      "2 e 6"
    ],
    "B",
    "Fatorando (x−3)(x−4)=0, obtêm-se x=3 e x=4."
  ],
  [
    "Inequações do 1º grau",
    "Inequação procura intervalo de valores que tornam relação verdadeira. Ao multiplicar ou dividir ambos os lados por número negativo, inverta o sinal da desigualdade.",
    "Resolva −2x+6>10: subtraia 6, −2x>4; divida por −2 invertendo o sinal, x<−2. Na reta, extremo −2 não pertence porque a desigualdade é estrita.",
    "Não trate desigualdade como equação: o resultado costuma ser conjunto/intervalo, e multiplicar por expressão com sinal desconhecido exige análise de casos.",
    "Em −3x≤12, a solução é:",
    [
      "x≤−4",
      "x≥−4",
      "x≥4",
      "x≤4"
    ],
    "B",
    "Divida os dois lados por −3 e inverta ≤ para ≥: x≥−4."
  ],
  [
    "Inequações do 2º grau",
    "Para ax²+bx+c>0 ou <0, descubra raízes reais, concavidade e sinais por intervalos. O gráfico da parábola ajuda a determinar onde a expressão fica acima ou abaixo de zero.",
    "Em (x−2)(x−5)<0, raízes 2 e 5. Entre as raízes, um fator é positivo e outro negativo, então expressão é negativa: 2<x<5. Fora delas, é positiva.",
    "Nunca aplique automaticamente 'entre as raízes' sem olhar a concavidade ou o sinal da inequação; extremos só entram com ≤ ou ≥.",
    "A solução de (x−1)(x−4)≥0 é:",
    [
      "1<x<4",
      "x≤1 ou x≥4",
      "x≥1 e x≤4",
      "x<1 e x>4"
    ],
    "B",
    "O produto é não negativo fora do intervalo entre as raízes, incluindo os zeros."
  ],
  [
    "Função do 1º grau",
    "A função afim f(x)=ax+b tem gráfico de reta, coeficiente angular a e intercepto b. Quando a≠0, é de primeiro grau e tem zero em x=−b/a. Se a=0, é constante: tem todos os reais como zeros se b=0, e nenhum se b≠0.",
    "Em f(x)=3x−6, f(0)=−6 e f(2)=0. Para x crescer uma unidade, f cresce 3. Se a<0, a função decresce.",
    "Coeficiente angular não é ordenada na origem; uma questão contextual pode limitar domínio a inteiros não negativos.",
    "Para f(x)=−2x+10, o zero é:",
    [
      "−5",
      "2",
      "5",
      "10"
    ],
    "C",
    "Resolva −2x+10=0: x=5."
  ],
  [
    "Função do 2º grau",
    "Função quadrática f(x)=ax²+bx+c possui gráfico parabólico e vértice em xv=−b/(2a). Se a>0, vértice é mínimo; se a<0, máximo.",
    "Em f(x)=−x²+6x−5, xv=−6/(−2)=3 e f(3)=−9+18−5=4, valor máximo. Zeros podem ser encontrados resolvendo f(x)=0.",
    "O vértice não é necessariamente intercepto com eixo x; interpretar máximo e mínimo exige conferir sinal de a e domínio do problema.",
    "O vértice de f(x)=x²−4x+1 ocorre em x=",
    [
      "−2",
      "0",
      "2",
      "4"
    ],
    "C",
    "xv=−(−4)/(2×1)=2."
  ],
  [
    "Geometria analítica",
    "No plano cartesiano, distância entre A(x1,y1) e B(x2,y2) é √[(x2−x1)²+(y2−y1)²]; ponto médio é ((x1+x2)/2,(y1+y2)/2).",
    "Para A(1,2) e B(4,6), diferença (3,4) produz distância 5 pelo triângulo 3-4-5. Ponto médio é (2,5;4). Reta pode ser descrita pela inclinação entre dois pontos.",
    "Nunca some diferenças sem elevar ao quadrado e tirar raiz; verifique se enunciado pede comprimento, inclinação ou coordenadas do centro.",
    "A distância entre (0,0) e (6,8) é:",
    [
      "8",
      "10",
      "12",
      "14"
    ],
    "B",
    "√(6²+8²)=√100=10."
  ],
  [
    "Análise combinatória",
    "Princípio multiplicativo conta escolhas em etapas. Permutações n! ordenam todos os elementos distintos; arranjos ordenam parte; combinações escolhem sem importar ordem.",
    "Escolher presidente e vice de 5 candidatos gera 5×4=20 duplas ordenadas; comissão de dois sem cargos gera C(5,2)=5×4/2=10. O fator 2! elimina ordem duplicada.",
    "Repetição permitida altera a contagem e nomes iguais podem reduzir permutações quando itens são indistinguíveis.",
    "Uma comissão de 3 pessoas entre 5, sem cargos, pode ser formada de:",
    [
      "10 maneiras",
      "15 maneiras",
      "20 maneiras",
      "60 maneiras"
    ],
    "A",
    "C(5,3)=5!/(3!2!)=10."
  ],
  [
    "Probabilidade",
    "Em espaço amostral finito com resultados equiprováveis, P(A)=favoráveis/possíveis. Para quaisquer eventos, P(A∪B)=P(A)+P(B)−P(A∩B). Se forem mutuamente exclusivos, a interseção tem probabilidade zero. Se forem independentes, P(A∩B)=P(A)P(B).",
    "Dois dados justos lançados independentemente têm 36 resultados ordenados equiprováveis; a soma 7 ocorre em seis pares, logo P=6/36=1/6. Para duas moedas justas lançadas independentemente, P(pelo menos uma cara)=1−P(duas coroas)=1−(1/2)²=3/4.",
    "Não use regra favoráveis/possíveis se resultados não forem equiprováveis. Independência e incompatibilidade são propriedades diferentes.",
    "A probabilidade de duas moedas justas mostrarem pelo menos uma cara é:",
    [
      "1/4",
      "1/2",
      "3/4",
      "1"
    ],
    "C",
    "Os quatro resultados são CC, CK, KC e KK; três possuem pelo menos uma cara."
  ],
  [
    "Princípio da Regressão ou Reversão",
    "Em problemas reversivos, recupere estado inicial desfazendo operações na ordem inversa e com operações inversas: soma↔subtração, produto↔divisão (quando permitido).",
    "Pense num número, multiplique por 3, some 9 e obtenha 30. Regrida: 30−9=21; 21÷3=7. Verifique à frente: 7×3+9=30.",
    "Se houver porcentagem, desfazer aumento de 20% exige dividir por 1,2, não reduzir o resultado em 20%.",
    "Um número é dobrado, acrescido de 5 e resulta em 29. O número original é:",
    [
      "7",
      "10",
      "12",
      "17"
    ],
    "C",
    "(29−5)/2=12."
  ],
  [
    "Lógica dedutiva, argumentativa e quantitativa",
    "Argumento é válido se não houver caso em que premissas verdadeiras e conclusão falsa. Validade difere de verdade factual: premissas podem ser falsas e forma ainda válida.",
    "Todos os servidores são computadores. Este equipamento é servidor. Logo, é computador: instância de inclusão. Já 'se P então Q; Q; logo P' afirma consequente, forma inválida.",
    "Não transfira o significado de palavras do cotidiano para lógica sem verificar quantificadores, condicionais e domínio.",
    "Se 'Todo A é B' e 'x é A', o que necessariamente segue?",
    [
      "x não é B",
      "x é B",
      "Todo B é A",
      "Nenhum A é B"
    ],
    "B",
    "A inclusão A⊆B implica que um elemento de A também pertence a B."
  ],
  [
    "Lógica matemática qualitativa",
    "Analise conectivos e quantificadores pelo valor lógico: ¬, ∧, ∨, → e ↔. Condicional P→Q é falsa somente quando P verdadeira e Q falsa.",
    "Negue 'Todos os técnicos concluíram o treinamento': 'Existe ao menos um técnico que não concluiu'. Não substitua por 'Nenhum técnico concluiu', que é mais forte.",
    "'Ou' pode ser inclusivo na lógica formal. A contrapositiva ¬Q→¬P equivale a P→Q, mas a recíproca Q→P não necessariamente.",
    "A negação de 'Todos os computadores estão ligados' é:",
    [
      "Nenhum está ligado",
      "Pelo menos um não está ligado",
      "Todos estão desligados",
      "Exatamente um desligado"
    ],
    "B",
    "Negação do quantificador universal é existência de contraexemplo."
  ],
  [
    "Regra de três simples e composta",
    "Grandezas diretamente proporcionais variam no mesmo sentido e razão constante; inversamente proporcionais variam em sentidos opostos e produto constante. Na composta, analise cada grandeza.",
    "Se 4 técnicos instalam 20 PCs em 5h sob produtividade constante, 8 técnicos instalariam 20 PCs em 2,5h. O dobro de mão de obra reduz pela metade o tempo, mantidas condições.",
    "Nem todo problema tem proporcionalidade: custos fixos, gargalos e mudanças de produtividade invalidam a hipótese simples.",
    "Se 6 máquinas produzem 120 peças num intervalo, 9 máquinas equivalentes produziriam:",
    [
      "135",
      "150",
      "180",
      "240"
    ],
    "C",
    "120×(9/6)=180, assumindo mesma produtividade e tempo."
  ],
  [
    "Sequências lógicas de números, letras e figuras",
    "Para sequências, procure operações regulares, alternância, posição no alfabeto, recorrência ou padrão geométrico, verificando todos os termos. Não escolha regra só porque ajusta os dois primeiros.",
    "Em 2,6,12,20,30, diferenças são 4,6,8,10; próxima diferença 12, próximo termo 42. Uma regra equivalente é n(n+1) para n iniciado em 1.",
    "Uma sequência finita pode admitir infinitas leis; em provas, escolha regra simples consistente com todos os termos e opções.",
    "Próximo termo de 1,4,9,16,25 é:",
    [
      "30",
      "35",
      "36",
      "49"
    ],
    "C",
    "São quadrados consecutivos 1²,2²,...,6²=36."
  ],
  [
    "Conjuntos numéricos",
    "Naturais, inteiros, racionais, irracionais e reais formam inclusões N⊆Z⊆Q⊆R sob convenção usual. Decimal finito ou periódico é racional; √2 é irracional.",
    "−3 está em Z e Q, mas não em N. Fração 7/8=0,875 é racional. Número real pode não ser racional, como π. Diferencie pertencimento (elemento) de inclusão (conjunto).",
    "A convenção sobre N incluir 0 depende do edital/material; em questões de conjuntos, confira explicitamente a definição.",
    "Qual número é irracional?",
    [
      "0,125",
      "−4",
      "√2",
      "7/3"
    ],
    "C",
    "√2 não pode ser expresso como razão de inteiros."
  ],
  [
    "Matrizes, determinantes e sistemas lineares",
    "Determinante de matriz 2×2 [[a,b],[c,d]] é ad−bc. Um sistema linear pode ser resolvido por substituição, eliminação ou matriz inversa quando aplicável.",
    "Para x+y=7 e x−y=1, some equações: 2x=8, x=4; substitua y=3. A matriz de coeficientes [[1,1],[1,−1]] tem determinante −2, não nulo, garantindo solução única nesse sistema.",
    "Determinante zero não significa automaticamente nenhuma solução; pode haver infinitas ou nenhuma conforme termos independentes.",
    "Determinante de [[2,3],[1,4]] vale:",
    [
      "5",
      "8",
      "11",
      "−5"
    ],
    "A",
    "2×4−3×1=5."
  ],
  [
    "Polinômios",
    "Polinômio é soma finita de termos aₙxⁿ de expoentes inteiros não negativos. Operações incluem soma, produto, divisão e fatoração; o teorema do resto liga divisão por x−a a P(a).",
    "Se P(x)=x²−4x+3, fatorando P=(x−1)(x−3). O resto da divisão por (x−2) é P(2)=4−8+3=−1. Zeros são 1 e 3.",
    "Não confunda grau do polinômio com número de raízes reais distintas; fator comum, raízes múltiplas e complexas importam.",
    "O resto de P(x)=x²+2x+1 dividido por (x−1) é:",
    [
      "1",
      "2",
      "3",
      "4"
    ],
    "D",
    "P(1)=1+2+1=4."
  ],
  [
    "Razões especiais",
    "Razão é quociente entre grandezas; razões especiais incluem velocidade média (distância/tempo), densidade (massa/volume), escala e produtividade, dependendo do contexto.",
    "Um veículo percorre 180 km em 3h: velocidade média escalar 60 km/h. Se mapa usa escala 1:100000, 1 cm no mapa representa 100000 cm reais = 1 km.",
    "Velocidade média escalar é distância total dividida pelo tempo total e não é necessariamente a média aritmética das velocidades dos trechos. A velocidade vetorial média usa deslocamento. Em grandezas inversamente proporcionais, conserve produto, não quociente.",
    "Na escala 1:50000, 2 cm no mapa correspondem a:",
    [
      "100 m",
      "500 m",
      "1 km",
      "10 km"
    ],
    "C",
    "2×50000=100000 cm=1 km."
  ],
  [
    "Progressões aritmética e geométrica",
    "PA tem diferença constante d: aₙ=a₁+(n−1)d, e Sₙ=n(a₁+aₙ)/2. PG tem multiplicador constante q: aₙ=a₁q^(n−1) para n≥2, com a₁ dado; Sₙ=a₁(1−qⁿ)/(1−q) para q≠1 e Sₙ=n·a₁ para q=1. A soma infinita convergente da PG, quando |q|<1, é a₁/(1−q).",
    "PA 3,7,11 tem d=4 e décimo termo 3+9×4=39. PG 2,6,18 tem q=3, quinto termo 2×3⁴=162.",
    "Acréscimo de R$50 por período é linear (PA); crescimento de 5% sobre saldo atual é geométrico (PG), em condições estáveis.",
    "O 5º termo da PG 3,6,12,... é:",
    [
      "24",
      "36",
      "48",
      "96"
    ],
    "C",
    "Razão 2: a5=3×2⁴=48."
  ],
  [
    "Conjuntos: pertinência, inclusão e operações",
    "Pertinência x∈A relaciona elemento e conjunto; inclusão A⊆B relaciona dois conjuntos. União A∪B reúne elementos de ambos, interseção A∩B exige presença em ambos, diferença A\\B conserva elementos exclusivos de A.",
    "Se A={1,2,3}, B={3,4}, A∩B={3}, A∪B={1,2,3,4}, A\\B={1,2}. Para quantidades, |A∪B|=|A|+|B|−|A∩B|.",
    "A∈B e A⊆B não são intercambiáveis. Não some quantidades ignorando a interseção; cuidado com universo da operação complementar.",
    "Se 20 estudam A, 15 estudam B e 5 ambos, quantos estudam A ou B?",
    [
      "25",
      "30",
      "35",
      "40"
    ],
    "B",
    "20+15−5=30."
  ],
  [
    "Geometria plana e espacial",
    "Na geometria plana, perímetro mede contorno; área mede superfície. Retângulo A=base×altura; triângulo A=base×altura/2; círculo A=πr². Na espacial, prismas e cilindros têm volume área da base×altura perpendicular, inclusive quando oblíquos. Pirâmides e cones têm um terço desse volume para a mesma área da base e altura perpendicular.",
    "Uma sala retangular 6m×4m tem área 24m² e perímetro 20m. Um cilindro reto de raio 2m e altura 5m tem volume π×4×5=20π m³.",
    "Área em m², volume em m³. Não confunda raio e diâmetro; use altura perpendicular, não a aresta inclinada. Em sólidos recortados, decomponha e subtraia as partes conforme o problema.",
    "Volume de caixa 2m×3m×4m é:",
    [
      "9 m³",
      "18 m³",
      "24 m³",
      "48 m³"
    ],
    "C",
    "V=2×3×4=24 m³."
  ],
  [
    "Trigonometria",
    "Num triângulo retângulo, sen θ=cateto oposto/hipotenusa, cos θ=cateto adjacente/hipotenusa, tg θ=oposto/adjacente. A identidade sen²θ+cos²θ=1 é fundamental.",
    "Se triângulo 3-4-5 tem ângulo θ oposto ao cateto 3, senθ=3/5, cosθ=4/5 e tgθ=3/4. Em ângulos notáveis, sen30°=1/2 e cos60°=1/2.",
    "Tangente é indefinida para cosθ=0. Ângulos e unidades (graus/radianos) devem ser coerentes; não troque lados por mudar o ângulo de referência.",
    "Num triângulo retângulo 3-4-5, seno do ângulo oposto ao lado 3 é:",
    [
      "3/5",
      "4/5",
      "3/4",
      "5/3"
    ],
    "A",
    "Seno é cateto oposto dividido pela hipotenusa: 3/5."
  ]
]
