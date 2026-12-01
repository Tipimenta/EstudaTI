"""Cartões curtos de aplicação e cálculo, com resultados conferidos."""
CARDS = {
  "IP · IPv4: máscaras binárias, CIDR e VLSM": [
    [
      "Qual a rede de 192.168.10.77/26?",
      "192.168.10.64/26."
    ],
    [
      "Qual broadcast de 192.168.10.77/26?",
      "192.168.10.127."
    ],
    [
      "Qual o primeiro host usual de 10.0.0.128/25?",
      "10.0.0.129."
    ],
    [
      "Qual o último host usual de 10.0.0.128/25?",
      "10.0.0.254."
    ],
    [
      "Qual máscara decimal corresponde a /28?",
      "255.255.255.240."
    ],
    [
      "Qual menor bloco IPv4 convencional comporta 50 hosts?",
      "/26, com 62 hosts utilizáveis."
    ],
    [
      "Quantos endereços totais há em /30?",
      "4."
    ],
    [
      "Qual máscara decimal corresponde a /23?",
      "255.255.254.0."
    ],
    [
      "Qual rede contém 172.16.5.140/25?",
      "172.16.5.128/25."
    ],
    [
      "Quantas sub-redes /27 cabem em um /24?",
      "8."
    ]
  ],
  "Armazenamento · RAID, hot spare, rebuild e backup": [
    [
      "Quatro discos de 2 TB em RAID 5: capacidade útil nominal?",
      "6 TB."
    ],
    [
      "Quatro discos de 2 TB em RAID 6: capacidade útil nominal?",
      "4 TB."
    ],
    [
      "Dois discos de 4 TB em RAID 1: capacidade útil nominal?",
      "4 TB."
    ],
    [
      "Três discos de 1 TB em RAID 0: capacidade útil nominal?",
      "3 TB."
    ],
    [
      "Qual nível usa paridade dupla distribuída?",
      "RAID 6."
    ],
    [
      "Qual mínimo usual de discos para RAID 10?",
      "Quatro."
    ],
    [
      "O que é hot spare?",
      "Disco de reserva disponível para substituir unidade com falha."
    ],
    [
      "Qual é o estado de um RAID redundante que perdeu um disco sem parar?",
      "Degradado."
    ],
    [
      "Qual processo reconstrói dados em um disco substituto?",
      "Rebuild."
    ],
    [
      "RAID 5 suporta duas falhas simultâneas de discos?",
      "Não; normalmente tolera uma."
    ]
  ],
  "Continuidade · BIA, RTO, RPO e teste de recuperação": [
    [
      "Backup das 8h; falha às 11h; recuperação até as 8h. Qual a perda temporal?",
      "3 horas."
    ],
    [
      "RPO de 1h e perda real de 3h: objetivo atendido?",
      "Não."
    ],
    [
      "RTO de 2h e restauração em 90 min: objetivo atendido?",
      "Sim."
    ],
    [
      "Qual objetivo mede tempo para restabelecer o serviço, e não perda de dados?",
      "RTO."
    ],
    [
      "Qual objetivo orienta a frequência de proteção dos dados?",
      "RPO."
    ],
    [
      "Qual documento ajuda a identificar processos críticos antes de definir RTO?",
      "BIA."
    ],
    [
      "Qual prova prática valida a capacidade de recuperar dados?",
      "Teste de restauração."
    ],
    [
      "Qual prática protege melhor contra ransomware que alcança cópias online?",
      "Cópia isolada ou imutável, com recuperação testada."
    ]
  ],
  "SQL · GROUP BY, HAVING e agregações": [
    [
      "Coluna com 10, NULL, 20: qual COUNT(coluna)?",
      "2."
    ],
    [
      "Coluna com 10, NULL, 20: qual AVG(coluna)?",
      "15."
    ],
    [
      "Coluna com 10, NULL, 20: qual SUM(coluna)?",
      "30."
    ],
    [
      "Coluna com A, A, B, NULL: qual COUNT(DISTINCT coluna)?",
      "2."
    ],
    [
      "Qual cláusula agrupa vendas por cidade?",
      "GROUP BY cidade."
    ],
    [
      "Qual condição filtra grupos que têm mais de 5 registros?",
      "HAVING COUNT(*) > 5."
    ],
    [
      "Qual função retorna o maior valor de uma coluna?",
      "MAX."
    ],
    [
      "Qual função retorna o menor valor de uma coluna?",
      "MIN."
    ]
  ],
  "ACCESS 2027: Matemática · Equações do 1º grau": [
    [
      "Resolva 5x−7=18.",
      "x=5."
    ],
    [
      "Resolva 4x+3=2x+17.",
      "x=7."
    ],
    [
      "Resolva x/3+2=6.",
      "x=12."
    ],
    [
      "Resolva 7−2x=15.",
      "x=−4."
    ],
    [
      "Resolva 2(x+4)=3x−1.",
      "x=9."
    ],
    [
      "Um número mais seu dobro é 36. Qual é o número?",
      "12."
    ],
    [
      "O triplo de uma idade menos 6 é 45. Qual a idade?",
      "17 anos."
    ],
    [
      "A soma de dois inteiros consecutivos é 41. Qual o menor?",
      "20."
    ]
  ],
  "ACCESS 2027: Matemática · Equações do 2º grau": [
    [
      "Resolva x²−9=0 em ℝ.",
      "x=−3 ou 3."
    ],
    [
      "Resolva x²−5x+6=0.",
      "x=2 ou 3."
    ],
    [
      "Resolva 2x²−8x=0.",
      "x=0 ou 4."
    ],
    [
      "Resolva x²+4x+4=0.",
      "x=−2 (raiz dupla)."
    ],
    [
      "Qual discriminante de x²+2x+5=0?",
      "−16."
    ],
    [
      "Resolva x²−x−12=0.",
      "x=−3 ou 4."
    ],
    [
      "Qual produto das raízes de 2x²−7x+3=0?",
      "3/2."
    ],
    [
      "Qual soma das raízes de 3x²+9x−6=0?",
      "−3."
    ]
  ],
  "ACCESS 2027: Matemática · Função do 1º grau": [
    [
      "Em f(x)=4x−5, calcule f(3).",
      "7."
    ],
    [
      "Em f(x)=−2x+10, determine a raiz.",
      "5."
    ],
    [
      "Qual coeficiente angular da reta por (0,2) e (3,8)?",
      "2."
    ],
    [
      "Se f(2)=7 e f(0)=1 em função afim, qual f(x)?",
      "3x+1."
    ],
    [
      "Um táxi cobra R$8 fixos mais R$3 por km. Quanto por 6 km?",
      "R$26."
    ],
    [
      "Em f(x)=−5x+2, a função é crescente ou decrescente?",
      "Decrescente."
    ],
    [
      "Qual ponto intercepta o eixo y em f(x)=2x+9?",
      "(0,9)."
    ],
    [
      "Em f(x)=x−12, para que x se tem f(x)=4?",
      "16."
    ]
  ],
  "ACCESS 2027: Matemática · Função do 2º grau": [
    [
      "Qual vértice de f(x)=x²−6x+5?",
      "(3,−4)."
    ],
    [
      "Qual valor máximo de f(x)=−x²+4x+1?",
      "5."
    ],
    [
      "Qual abscissa do vértice de f(x)=2x²−8x+3?",
      "2."
    ],
    [
      "Qual menor valor de f(x)=x²+2x+4?",
      "3."
    ],
    [
      "Qual f(2) para f(x)=3x²−x−1?",
      "9."
    ],
    [
      "A parábola f(x)=−3x²+2x+1 abre para onde?",
      "Para baixo."
    ],
    [
      "Qual intercepto no eixo y de f(x)=x²+7x−9?",
      "(0,−9)."
    ],
    [
      "Em f(x)=x²−16, onde a curva cruza o eixo x?",
      "x=−4 e x=4."
    ]
  ],
  "Porcentagem · Razões, taxas e percentuais sucessivos": [
    [
      "Quanto é 12% de 250?",
      "30."
    ],
    [
      "De 80 para 100, qual aumento percentual?",
      "25%."
    ],
    [
      "De 200 para 150, qual redução percentual?",
      "25%."
    ],
    [
      "R$400 com desconto de 15%: preço final?",
      "R$340."
    ],
    [
      "R$120 com aumento de 20%: novo preço?",
      "R$144."
    ],
    [
      "Dois aumentos sucessivos de 10% equivalem a quanto?",
      "21%."
    ],
    [
      "R$500 reduzidos em 20% e depois 10%: resultado?",
      "R$360."
    ],
    [
      "Se 45 de 60 questões foram acertadas, qual percentual?",
      "75%."
    ]
  ],
  "ACCESS 2027: Matemática · Progressões aritmética e geométrica": [
    [
      "Qual 10º termo da PA 2,5,8,…?",
      "29."
    ],
    [
      "Qual 6º termo da PG 3,6,12,…?",
      "96."
    ],
    [
      "Qual soma dos 5 primeiros termos da PA 2,4,6,…?",
      "30."
    ],
    [
      "Qual razão da PG 81,27,9,…?",
      "1/3."
    ],
    [
      "Qual razão da PA 12,7,2,…?",
      "−5."
    ],
    [
      "Qual soma dos 4 primeiros termos da PG 1,3,9,…?",
      "40."
    ],
    [
      "Em PA, a₁=8 e a₆=28. Qual a razão?",
      "4."
    ],
    [
      "Em PG, a₁=2 e q=−3. Qual a₄?",
      "−54."
    ]
  ],
  "ACCESS 2027: Matemática · Geometria analítica": [
    [
      "Distância entre (1,2) e (4,6)?",
      "5."
    ],
    [
      "Ponto médio de (−2,4) e (6,0)?",
      "(2,2)."
    ],
    [
      "Inclinação entre (1,3) e (4,9)?",
      "2."
    ],
    [
      "Distância entre (−3,0) e (5,0)?",
      "8."
    ],
    [
      "Qual equação da reta horizontal que passa por (4,7)?",
      "y=7."
    ],
    [
      "Qual equação da reta vertical que passa por (4,7)?",
      "x=4."
    ],
    [
      "Qual raio do círculo x²+y²=25?",
      "5."
    ],
    [
      "Qual centro do círculo (x−2)²+(y+3)²=16?",
      "(2,−3)."
    ]
  ],
  "ACCESS 2027: Matemática · Análise combinatória": [
    [
      "Quantas senhas de 3 dígitos de 0 a 9, permitindo repetição e zero inicial?",
      "1.000."
    ],
    [
      "Quantos anagramas distintos da palavra CASA?",
      "12."
    ],
    [
      "Quantas comissões de 3 pessoas entre 6?",
      "20."
    ],
    [
      "Quantos pódios de 3 posições entre 5 pessoas?",
      "60."
    ],
    [
      "Quantos pares de roupas com 4 camisas e 3 calças?",
      "12."
    ],
    [
      "Quantas permutações de 5 objetos distintos?",
      "120."
    ],
    [
      "Quantos anagramas de ANA?",
      "3."
    ],
    [
      "Quantos subconjuntos possui um conjunto de 4 elementos?",
      "16."
    ]
  ],
  "ACCESS 2027: Matemática · Probabilidade": [
    [
      "Urna com 3 bolas azuis e 2 vermelhas: P(vermelha)?",
      "2/5."
    ],
    [
      "Dado justo: P(número maior que 4)?",
      "1/3."
    ],
    [
      "Duas moedas justas: P(exatamente uma cara)?",
      "1/2."
    ],
    [
      "Dois dados justos: P(soma 2)?",
      "1/36."
    ],
    [
      "Se P(A)=0,35, qual P(não A)?",
      "0,65."
    ],
    [
      "Eventos independentes com P(A)=1/2 e P(B)=1/3: P(A∩B)?",
      "1/6."
    ],
    [
      "Urna com 4 brancas e 2 pretas: chance de duas pretas sem reposição?",
      "1/15."
    ],
    [
      "Se P(A)=0,6, P(B)=0,5 e P(A∩B)=0,2, qual P(A∪B)?",
      "0,9."
    ]
  ],
  "ACCESS 2027: Matemática · Regra de três simples e composta": [
    [
      "5 máquinas produzem 200 peças em 4 h. Quanto 10 produzem em 4 h?",
      "400 peças."
    ],
    [
      "Um carro percorre 240 km em 4 h. Quanto leva a 80 km/h?",
      "3 h."
    ],
    [
      "8 trabalhadores fazem uma obra em 15 dias. Quantos dias com 12?",
      "10 dias."
    ],
    [
      "6 impressoras fazem 900 páginas em 5 min. Quantas fazem 3 em 10 min?",
      "900 páginas."
    ],
    [
      "3 kg custam R$24. Quanto custam 7,5 kg?",
      "R$60."
    ],
    [
      "Um reservatório enche em 8 h com 2 torneiras iguais. E com 4?",
      "4 h."
    ],
    [
      "Uma escala 1:50 representa 3 m reais por quantos centímetros?",
      "6 cm."
    ],
    [
      "4 pessoas produzem 80 peças em 2 h. Quanto 5 produzem em 3 h?",
      "150 peças."
    ]
  ],
  "ACCESS 2027: Matemática · Geometria plana e espacial": [
    [
      "Área de retângulo de 7 m por 4 m?",
      "28 m²."
    ],
    [
      "Perímetro de quadrado de lado 9 cm?",
      "36 cm."
    ],
    [
      "Área de triângulo de base 12 e altura 5?",
      "30 unidades²."
    ],
    [
      "Volume de cubo de aresta 4 cm?",
      "64 cm³."
    ],
    [
      "Área do círculo de raio 3 cm?",
      "9π cm²."
    ],
    [
      "Volume de cilindro com raio 2 e altura 5?",
      "20π unidades³."
    ],
    [
      "Área do trapézio de bases 8 e 12 e altura 4?",
      "40 unidades²."
    ],
    [
      "Hipotenusa de triângulo retângulo com catetos 5 e 12?",
      "13."
    ]
  ],
  "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares": [
    [
      "Qual det [[2,3],[1,4]]?",
      "5."
    ],
    [
      "Qual det [[1,2],[2,4]]?",
      "0."
    ],
    [
      "Qual ordem do produto de uma matriz 2×3 por outra 3×4?",
      "2×4."
    ],
    [
      "Resolva x+y=7 e x−y=1.",
      "x=4 e y=3."
    ],
    [
      "Resolva 2x+y=8 e x+y=5.",
      "x=3 e y=2."
    ],
    [
      "Qual soma dos elementos da diagonal principal de [[3,2],[1,5]]?",
      "8."
    ],
    [
      "Qual det de matriz diagonal com diagonal 2,3,4?",
      "24."
    ],
    [
      "Uma matriz 3×2 pode ser somada a uma matriz 2×3?",
      "Não."
    ]
  ],
  "ACCESS 2027: Matemática · Trigonometria": [
    [
      "Qual cosseno de 60°?",
      "1/2."
    ],
    [
      "Qual tangente de 45°?",
      "1."
    ],
    [
      "Qual seno de 90°?",
      "1."
    ],
    [
      "Qual cosseno de 0°?",
      "1."
    ],
    [
      "Em triângulo retângulo, cateto oposto 3 e hipotenusa 5: qual seno?",
      "3/5."
    ],
    [
      "Cateto adjacente 4 e hipotenusa 5: qual cosseno?",
      "4/5."
    ],
    [
      "Cateto oposto 6 e adjacente 8: qual tangente?",
      "3/4."
    ],
    [
      "Qual identidade fundamental relaciona seno e cosseno?",
      "sen²θ + cos²θ = 1."
    ]
  ]
}
