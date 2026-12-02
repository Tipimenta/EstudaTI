"""Questões autorais contextualizadas, matemática do edital de Birigui."""
from .birigui_pratica_v1 import item, M

SOURCE = "Birigui — prática individual v5 (matemática aplicada)"
CASES = [
  [
    "Equações do 1º grau",
    "Um contrato de manutenção custa R$ 180 fixos mais R$ 35 por visita. O total foi R$ 495. Quantas visitas ocorreram?",
    [
      "9",
      "(495−180)/35=9."
    ],
    [
      "14",
      "Desconsidera a parcela fixa."
    ],
    [
      "19",
      "Soma a parcela fixa em vez de subtrair."
    ],
    [
      "11",
      "180+35×11=565."
    ]
  ],
  [
    "Equações do 1º grau",
    "Três unidades têm a mesma quantidade de computadores. Após receberem 8 computadores cada, as três somam 96. Quantos computadores havia inicialmente por unidade?",
    [
      "24",
      "3(x+8)=96; x=32−8=24."
    ],
    [
      "32",
      "É a quantidade após o acréscimo."
    ],
    [
      "88",
      "Subtrai 8 do total sem considerar as três unidades."
    ],
    [
      "28",
      "3(28+8)=108."
    ]
  ],
  [
    "Equações do 2º grau",
    "Um retângulo tem área 84 m²; o comprimento excede a largura em 5 m. Qual é a largura?",
    [
      "7 m",
      "x(x+5)=84; (x−7)(x+12)=0; aceita-se a raiz positiva."
    ],
    [
      "12 m",
      "É o comprimento."
    ],
    [
      "−12 m",
      "Raiz algébrica inadmissível como medida."
    ],
    [
      "8 m",
      "8×13=104, não 84."
    ]
  ],
  [
    "Equações do 2º grau",
    "Uma equação x²−8x+k=0 tem exatamente uma raiz real distinta. Qual é k?",
    [
      "16",
      "Δ=64−4k=0; k=16."
    ],
    [
      "8",
      "Nesse caso Δ=32, duas raízes."
    ],
    [
      "64",
      "O discriminante seria negativo."
    ],
    [
      "4",
      "É a raiz dupla quando k=16, não o coeficiente k."
    ]
  ],
  [
    "Inequações do 1º grau",
    "Um orçamento de até R$ 920 inclui R$ 200 de instalação e R$ 90 por equipamento. Qual é a quantidade inteira máxima de equipamentos?",
    [
      "8",
      "200+90n≤920; n≤8."
    ],
    [
      "9",
      "O custo é R$ 1.010."
    ],
    [
      "10",
      "Ignora a instalação e ainda excede o limite total."
    ],
    [
      "7",
      "Cabe no orçamento, mas não é o máximo."
    ]
  ],
  [
    "Inequações do 1º grau",
    "Um reservatório contém 120 L e perde 8 L por minuto. Por quanto tempo seu volume permanece estritamente superior a 40 L, considerando t≥0?",
    [
      "0≤t<10",
      "120−8t>40; −8t>−80; t<10."
    ],
    [
      "0≤t≤10",
      "Em t=10 o volume é igual a 40."
    ],
    [
      "t>10",
      "Nesse intervalo o volume é inferior a 40."
    ],
    [
      "t<−10",
      "Não pertence ao domínio físico."
    ]
  ],
  [
    "Inequações do 2º grau",
    "Em um modelo, o resultado f(x)=−x²+9x−20 precisa ser não negativo. Qual intervalo atende?",
    [
      "4≤x≤5",
      "f(x)=−(x−4)(x−5); é não negativa entre as raízes, inclusive."
    ],
    [
      "x≤4 ou x≥5",
      "Fora do intervalo a função é negativa, salvo as raízes."
    ],
    [
      "4<x<5",
      "Exclui os zeros que são admitidos."
    ],
    [
      "−5≤x≤−4",
      "As raízes são positivas."
    ]
  ],
  [
    "Inequações do 2º grau",
    "Para todo x real, qual é o conjunto solução de x²+2x+5<0?",
    [
      "Conjunto vazio",
      "(x+1)²+4≥4; nunca é negativo."
    ],
    [
      "Todos os reais",
      "A expressão é positiva, não negativa."
    ],
    [
      "x<−1",
      "Mesmo à esquerda do vértice ela é positiva."
    ],
    [
      "x=−1",
      "Nesse ponto vale 4."
    ]
  ],
  [
    "Função do 1º grau",
    "Dois fornecedores cobram A(x)=120+4x e B(x)=60+7x, em reais, por x unidades. Em que quantidade os preços coincidem?",
    [
      "20",
      "120+4x=60+7x; 60=3x."
    ],
    [
      "60",
      "É a diferença inicial de custos, não a quantidade de equilíbrio."
    ],
    [
      "3",
      "É a diferença entre coeficientes angulares."
    ],
    [
      "15",
      "A(15)=180 e B(15)=165."
    ]
  ],
  [
    "Função do 1º grau",
    "Uma função afim satisfaz f(2)=11 e f(5)=23. Qual é f(0)?",
    [
      "3",
      "a=(23−11)/(5−2)=4; 11=8+b; b=3."
    ],
    [
      "4",
      "É o coeficiente angular, não o intercepto."
    ],
    [
      "11",
      "É f(2)."
    ],
    [
      "−3",
      "Com a=4, f(2) seria 5."
    ]
  ],
  [
    "Função do 2º grau",
    "O lucro modelado por L(x)=−2x²+40x−150 atinge seu máximo em qual x?",
    [
      "10",
      "xv=−40/(2×−2)=10; concavidade para baixo."
    ],
    [
      "20",
      "É a metade de 40, mas ignora a=−2."
    ],
    [
      "−10",
      "Sinal incorreto na fórmula do vértice."
    ],
    [
      "40",
      "Confunde o coeficiente linear com a abscissa do vértice."
    ]
  ],
  [
    "Função do 2º grau",
    "Uma parábola y=x²−6x+11 tem qual valor mínimo?",
    [
      "2",
      "y=(x−3)²+2; mínimo quando x=3."
    ],
    [
      "3",
      "É a abscissa do vértice."
    ],
    [
      "11",
      "É o valor em x=0."
    ],
    [
      "−2",
      "Erro no complemento do quadrado."
    ]
  ],
  [
    "Geometria analítica",
    "Uma rede de sensores liga A(−2,1) a B(4,9). Qual é a distância cartesiana entre os pontos?",
    [
      "10",
      "√(6²+8²)=√100."
    ],
    [
      "14",
      "Soma deslocamentos horizontais e verticais, não distância euclidiana."
    ],
    [
      "100",
      "É o quadrado da distância."
    ],
    [
      "8",
      "Considera apenas o deslocamento vertical."
    ]
  ],
  [
    "Geometria analítica",
    "Uma reta passa por (2,3) e (6,11). Qual é sua equação?",
    [
      "y=2x−1",
      "m=(11−3)/(6−2)=2; 3=4+b; b=−1."
    ],
    [
      "y=2x+1",
      "Não passa por (2,3)."
    ],
    [
      "y=4x−5",
      "Inclinação incorreta."
    ],
    [
      "y=x+1",
      "Passa pelo primeiro ponto, mas não pelo segundo."
    ]
  ],
  [
    "Análise combinatória",
    "Há 6 técnicos distintos. Devem ser escolhidos 2 para uma equipe, sem diferença de função. Quantas equipes são possíveis?",
    [
      "15",
      "C(6,2)=6×5/2=15."
    ],
    [
      "30",
      "Conta cada dupla em duas ordens."
    ],
    [
      "36",
      "Permite repetição e considera a ordem."
    ],
    [
      "12",
      "Multiplica 6 por 2 em vez de contar pares."
    ]
  ],
  [
    "Análise combinatória",
    "Uma escala terá um responsável e um substituto, distintos, escolhidos entre 7 servidores. Quantas designações diferentes existem?",
    [
      "42",
      "7 possibilidades para responsável e 6 para substituto."
    ],
    [
      "21",
      "Trata funções distintas como uma dupla sem ordem."
    ],
    [
      "49",
      "Permite a mesma pessoa nos dois cargos."
    ],
    [
      "14",
      "Soma ou multiplica opções sem aplicar o princípio multiplicativo corretamente."
    ]
  ],
  [
    "Probabilidade",
    "Uma caixa tem 5 cabos bons e 3 defeituosos. Dois são retirados sem reposição. Qual é a probabilidade de ambos serem defeituosos?",
    [
      "3/28",
      "(3/8)×(2/7)=6/56=3/28."
    ],
    [
      "9/64",
      "Seria a probabilidade com reposição."
    ],
    [
      "3/8",
      "Considera somente a primeira retirada."
    ],
    [
      "2/7",
      "É a probabilidade condicional da segunda retirada após a primeira defeituosa."
    ]
  ],
  [
    "Probabilidade",
    "Em dois lançamentos independentes de um dado justo de seis faces, qual a probabilidade de sair pelo menos um 6?",
    [
      "11/36",
      "Complemento: 1−(5/6)²=11/36."
    ],
    [
      "1/36",
      "É a probabilidade de dois seis."
    ],
    [
      "1/3",
      "Soma as probabilidades sem descontar a interseção."
    ],
    [
      "5/36",
      "É a probabilidade de seis em uma posição específica e não seis na outra."
    ]
  ],
  [
    "Princípio da Regressão ou Reversão",
    "Uma quantidade foi dobrada, recebeu mais 14 unidades e foi dividida por 3. O resultado foi 18. Qual era o valor inicial?",
    [
      "20",
      "Inverte a ordem: 18×3=54; 54−14=40; 40/2=20."
    ],
    [
      "34",
      "Divide 54 por 2 antes de desfazer a adição e soma 7."
    ],
    [
      "40",
      "É o valor após dobrar."
    ],
    [
      "54",
      "É o valor imediatamente anterior à divisão."
    ]
  ],
  [
    "Princípio da Regressão ou Reversão",
    "Um estoque perdeu 25% das unidades; depois recebeu 18 e ficou com 78. Qual era o estoque inicial?",
    [
      "80",
      "Antes da reposição: 78−18=60; 60/0,75=80."
    ],
    [
      "60",
      "É o estoque após a perda."
    ],
    [
      "75",
      "Aumentar 60 em 25% não desfaz a redução de 25%."
    ],
    [
      "104",
      "Divide o estoque final por 0,75 sem retirar a reposição."
    ]
  ],
  [
    "Regra de três simples e composta",
    "Quatro técnicos igualmente produtivos processam 120 chamados em 6 horas. Com seis técnicos e mesma produtividade, quantos chamados serão processados em 5 horas?",
    [
      "150",
      "120×(6/4)×(5/6)=150."
    ],
    [
      "180",
      "Ajusta apenas a quantidade de técnicos."
    ],
    [
      "100",
      "Ajusta apenas o tempo."
    ],
    [
      "144",
      "Usa fatores que não correspondem às duas grandezas."
    ]
  ],
  [
    "Regra de três simples e composta",
    "Oito máquinas idênticas produzem um lote em 15 horas. Cinco máquinas idênticas levarão quanto tempo para o mesmo lote?",
    [
      "24 horas",
      "8×15=5×t; t=24; relação inversa."
    ],
    [
      "9,375 horas",
      "Trata a quantidade de máquinas como diretamente proporcional ao tempo."
    ],
    [
      "15 horas",
      "Ignora a redução da capacidade."
    ],
    [
      "40 horas",
      "Não mantém constante o produto máquinas×tempo."
    ]
  ],
  [
    "Sequências lógicas de números, letras e figuras",
    "Considere a sequência 2, 5, 11, 23, 47, em que cada termo é o dobro do anterior mais 1. Qual é o próximo?",
    [
      "95",
      "2×47+1=95."
    ],
    [
      "94",
      "Esquece o acréscimo de 1."
    ],
    [
      "71",
      "Repete somente a última diferença, 24."
    ],
    [
      "96",
      "Adiciona 2 em vez de 1."
    ]
  ],
  [
    "Sequências lógicas de números, letras e figuras",
    "Em uma sequência de letras sem acentos do alfabeto de 26 letras, A, C, F, J, O, os saltos crescem de uma unidade. Qual letra vem a seguir?",
    [
      "U",
      "Posições 1,3,6,10,15,21; último salto +6."
    ],
    [
      "T",
      "Salto +5, repetindo o anterior."
    ],
    [
      "V",
      "Salto +7, pulando o incremento de 6."
    ],
    [
      "P",
      "Salto +1, não crescente."
    ]
  ],
  [
    "Matrizes, determinantes e sistemas lineares",
    "Considere A=[[3,2],[5,4]]. Qual é det(A)?",
    [
      "2",
      "3×4−2×5=12−10."
    ],
    [
      "22",
      "Soma os produtos das diagonais."
    ],
    [
      "−2",
      "Inverte a ordem da subtração."
    ],
    [
      "12",
      "Considera apenas a diagonal principal."
    ]
  ],
  [
    "Matrizes, determinantes e sistemas lineares",
    "Um sistema contém 2x+y=13 e x−y=2. Qual é o par (x,y)?",
    [
      "(5,3)",
      "Somando as equações: 3x=15; x=5; y=3."
    ],
    [
      "(3,5)",
      "Troca as coordenadas e viola as duas equações."
    ],
    [
      "(5,8)",
      "Confunde a substituição na primeira equação."
    ],
    [
      "(7,5)",
      "Satisfaz a segunda, mas não a primeira."
    ]
  ],
  [
    "Polinômios",
    "Qual é o resto da divisão de P(x)=x³−4x+7 por x−2?",
    [
      "7",
      "Teorema do resto: P(2)=8−8+7."
    ],
    [
      "0",
      "x=2 não é raiz de P."
    ],
    [
      "15",
      "Soma 8 e 7 sem subtrair 4×2."
    ],
    [
      "−7",
      "Sinal incorreto no resultado."
    ]
  ],
  [
    "Polinômios",
    "O polinômio P(x)=2x³−3x²+x−5 é multiplicado por Q(x)=x²+4. Qual é o grau do produto?",
    [
      "5",
      "O produto dos termos líderes é 2x⁵, não nulo."
    ],
    [
      "6",
      "Multiplica graus; na multiplicação somam-se os graus."
    ],
    [
      "3",
      "Considera apenas P."
    ],
    [
      "2",
      "Considera apenas Q."
    ]
  ],
  [
    "Progressões aritmética e geométrica",
    "Um setor resolve 12 chamados no primeiro dia e aumenta em 3 a quantidade diária. Quantos chamados resolve nos primeiros 10 dias?",
    [
      "255",
      "a10=12+9×3=39; S10=10(12+39)/2=255."
    ],
    [
      "39",
      "É somente o décimo termo."
    ],
    [
      "270",
      "Usa o décimo primeiro termo no cálculo da soma."
    ],
    [
      "120",
      "Ignora o crescimento diário."
    ]
  ],
  [
    "Progressões aritmética e geométrica",
    "Um arquivo de log possui 4 MB no instante inicial e triplica de tamanho ao fim de cada intervalo. Qual é seu tamanho após 4 intervalos?",
    [
      "324 MB",
      "4×3⁴=324."
    ],
    [
      "108 MB",
      "Corresponde a 3 intervalos."
    ],
    [
      "16 MB",
      "Multiplica 4 por 4, sem considerar a PG."
    ],
    [
      "48 MB",
      "Trata crescimento multiplicativo como linear."
    ]
  ],
  [
    "Conjuntos: pertinência, inclusão e operações",
    "Em um setor de 50 pessoas, 30 usam Linux, 24 usam Windows e 12 usam ambos. Quantas não usam nenhum dos dois?",
    [
      "8",
      "|L∪W|=30+24−12=42; complemento 50−42."
    ],
    [
      "42",
      "É a união, não o complemento."
    ],
    [
      "12",
      "É a interseção."
    ],
    [
      "4",
      "Ignora a interseção ao somar 30 e 24."
    ]
  ],
  [
    "Conjuntos: pertinência, inclusão e operações",
    "Se A={1,2,3,4} e B={3,4,5}, qual é A−B?",
    [
      "{1,2}",
      "Retêm-se os elementos de A que não estão em B."
    ],
    [
      "{3,4}",
      "É A∩B."
    ],
    [
      "{5}",
      "É B−A."
    ],
    [
      "{1,2,3,4,5}",
      "É A∪B."
    ]
  ],
  [
    "Geometria plana e espacial",
    "Uma caixa retangular mede 40 cm por 25 cm por 20 cm. Qual é seu volume em litros?",
    [
      "20 L",
      "40×25×20=20.000 cm³; 1 L=1.000 cm³."
    ],
    [
      "200 L",
      "Conversão incorreta por fator 10."
    ],
    [
      "2 L",
      "Conversão incorreta por fator 10 no sentido oposto."
    ],
    [
      "20.000 L",
      "Confunde cm³ com litros."
    ]
  ],
  [
    "Geometria plana e espacial",
    "Um terreno circular de raio 6 m terá uma cerca contornando toda a borda. Qual é o comprimento exato da cerca?",
    [
      "12π m",
      "C=2πr=12π."
    ],
    [
      "36π m",
      "É o valor numérico da área, que teria unidade m²."
    ],
    [
      "6π m",
      "Esquece o fator 2."
    ],
    [
      "24π m",
      "Usa o diâmetro como se fosse raio."
    ]
  ],
  [
    "Trigonometria",
    "Uma escada de 10 m apoiada forma 30° com o chão horizontal. Qual é a altura vertical atingida, desconsiderando espessuras?",
    [
      "5 m",
      "h=10 sen 30°=10×1/2."
    ],
    [
      "5√3 m",
      "É a projeção horizontal, 10 cos 30°."
    ],
    [
      "10 m",
      "É a hipotenusa."
    ],
    [
      "10√3 m",
      "Excede o comprimento da escada."
    ]
  ],
  [
    "Trigonometria",
    "Um poste vertical projeta uma sombra de 12 m em terreno horizontal. O ângulo de elevação do Sol é de 45°. Qual é a altura do poste?",
    [
      "12 m",
      "tan 45°=h/12=1."
    ],
    [
      "6 m",
      "Não corresponde à tangente de 45°."
    ],
    [
      "12√2 m",
      "É a hipotenusa do triângulo quando os catetos medem 12."
    ],
    [
      "24 m",
      "Exigiria tangente igual a 2."
    ]
  ]
]
_NOTES = [
  [
    "Matrizes, determinantes e sistemas lineares",
    "",
    "Oficina aplicada: antes de usar um determinante, confira se a matriz é quadrada. Para 2×2, det=ad−bc. Em sistemas, combine equações para eliminar uma incógnita e substitua o resultado nas duas equações originais. Se o determinante da matriz de coeficientes for zero, investigue se há incompatibilidade ou infinitas soluções; não conclua automaticamente que não existe solução."
  ],
  [
    "Trigonometria",
    "",
    "Oficina aplicada: desenhe o triângulo e marque o ângulo de referência. Seno relaciona cateto oposto e hipotenusa; cosseno, adjacente e hipotenusa; tangente, oposto e adjacente. Para 30°, 45° e 60°, use os valores exatos. Se a pergunta for altura, determine qual cateto representa a vertical antes de escolher a razão."
  ],
  [
    "Polinômios",
    "",
    "Oficina aplicada: se o divisor é x−a, o resto é P(a), não P(−a). Um resto zero caracteriza a divisibilidade por x−a. O grau de um produto de polinômios não nulos é a soma dos graus. Na soma, termos líderes podem se cancelar."
  ],
  [
    "Probabilidade",
    "",
    "Oficina aplicada: identifique se a seleção é com ou sem reposição. Em eventos independentes, multiplique probabilidades; em dependentes, use a probabilidade condicional. Para pelo menos um sucesso, calcule 1−P(nenhum). Para união de eventos, desconte a interseção."
  ],
  [
    "Inequações do 2º grau",
    "",
    "Oficina aplicada: encontre as raízes reais, identifique a concavidade e analise o sinal nos intervalos. Inclua as raízes somente quando a desigualdade admite igualdade. Se não houver raízes, o sinal é o do coeficiente quadrático em toda a reta real."
  ],
  [
    "Progressões aritmética e geométrica",
    "",
    "Oficina aplicada: PA tem diferença constante, PG tem razão multiplicativa constante. Escreva o índice do termo inicial antes de calcular. Em a_n=a_1+(n−1)r ou a_n=a_1q^(n−1), n−1 conta as transições; se o problema começa em t=0, após k intervalos são k transições."
  ]
]
NOTES = [(M + topic, url, note) for topic, url, note in _NOTES]

def build():
    out = []
    for topic, statement, *pairs in CASES:
        title, question = item(M + topic, statement, pairs, 18000 + len(out))
        question["source"] = SOURCE
        out.append((title, question))
    assert len({q["statement"] for _, q in out}) == len(out)
    return out
