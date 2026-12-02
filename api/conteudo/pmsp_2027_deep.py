"""Aprofundamento autoral aditivo e idempotente da trilha PM-SP."""
from db import tx,now
from .loader import load_pack
from .pmsp_2027_seed import ORG,ROLE
KEY="content_pmsp_deep_v2"
ROWS = [
  {
    "title": "Interpretação de textos",
    "theory": "Separe afirmação explícita, inferência e extrapolação. Em \"A escola abriu à noite para atender trabalhadores\", a finalidade está explícita. É plausível inferir dificuldade de frequência diurna, mas não que todos os alunos trabalham. Palavras absolutas como todos e somente podem extrapolar o texto.",
    "prompt": "O ônibus passou a circular aos domingos para atender trabalhadores do comércio. Qual conclusão é sustentada?",
    "options": [
      "A mudança buscou atender trabalhadores do comércio.",
      "Todos os passageiros são comerciários.",
      "A linha deixou de circular durante a semana.",
      "O serviço tornou-se gratuito.",
      "A mudança foi feita exclusivamente para turistas."
    ],
    "explanation": "A finalidade é expressa por para atender. As outras alternativas acrescentam informações ausentes.",
    "cards": [
      [
        "O que distingue inferência de extrapolação?",
        "Inferência tem apoio no texto, extrapolação acrescenta conclusão sem apoio."
      ],
      [
        "O ônibus passou a circular aos domingos para atender trabalhadores do comércio. Qual conclusão é sustentada?",
        "A mudança buscou atender trabalhadores do comércio. — A finalidade é expressa por para atender. As outras alternativas acrescentam informações ausentes."
      ]
    ]
  },
  {
    "title": "Sinônimos e antônimos",
    "theory": "Substituir palavras exige preservar sentido e registro. Em \"procedimento simples\", simples pode significar descomplicado. Em \"pessoa simples\", pode indicar modéstia. A oposição também depende do contexto: leve pode se opor a pesado ou intenso. Substitua mentalmente a alternativa na frase.",
    "prompt": "Em O procedimento foi simples, qual substituição preserva melhor o sentido?",
    "options": [
      "Descomplicado.",
      "Modesto.",
      "Frágil.",
      "Solenemente.",
      "Pesado."
    ],
    "explanation": "Descomplicado caracteriza a facilidade do procedimento.",
    "cards": [
      [
        "Antônimo de leve em chuva leve?",
        "Intensa, nesse contexto."
      ],
      [
        "Em O procedimento foi simples, qual substituição preserva melhor o sentido?",
        "Descomplicado. — Descomplicado caracteriza a facilidade do procedimento."
      ]
    ]
  },
  {
    "title": "Sentido próprio e figurado",
    "theory": "Metáfora aproxima conceitos sem conectivo comparativo explícito: a esperança é uma luz. Comparação explicita semelhança. Metonímia substitui por proximidade, como ler um autor em vez de sua obra. Hipérbole exagera deliberadamente. Identifique o mecanismo, não só o efeito emocional.",
    "prompt": "Em Li Machado de Assis durante as férias, ocorre:",
    "options": [
      "Metonímia.",
      "Hipérbole.",
      "Eufemismo.",
      "Antítese.",
      "Comparação explícita."
    ],
    "explanation": "O nome do autor substitui sua obra.",
    "cards": [
      [
        "O que é hipérbole?",
        "Exagero expressivo intencional."
      ],
      [
        "Em Li Machado de Assis durante as férias, ocorre:",
        "Metonímia. — O nome do autor substitui sua obra."
      ]
    ]
  },
  {
    "title": "Pontuação",
    "theory": "Compare \"Os candidatos que estudaram passaram\" com \"Os candidatos, que estudaram, passaram\". Na primeira, a relativa restringe o conjunto. Na segunda, explica uma característica atribuída ao conjunto. Vocativos exigem isolamento. Evite separar sujeito e verbo por vírgula sem intercalação.",
    "prompt": "Em Os servidores que chegaram cedo foram atendidos, a oração que chegaram cedo é:",
    "options": [
      "Adjetiva restritiva.",
      "Adjetiva explicativa.",
      "Substantiva objetiva direta.",
      "Vocativo.",
      "Coordenada conclusiva."
    ],
    "explanation": "A oração delimita quais servidores foram atendidos.",
    "cards": [
      [
        "Quando a vírgula isola um chamamento?",
        "No vocativo: João, venha cá."
      ],
      [
        "Em Os servidores que chegaram cedo foram atendidos, a oração que chegaram cedo é:",
        "Adjetiva restritiva. — A oração delimita quais servidores foram atendidos."
      ]
    ]
  },
  {
    "title": "Classes de palavras",
    "theory": "A classe depende do emprego. O rápido atendimento: rápido é adjetivo. Respondeu rapidamente: advérbio. Em \"o saber transforma\", o artigo substantiva o infinitivo. Diferencie classe morfológica de função sintática: a classe identifica categoria, a função descreve o papel na oração.",
    "prompt": "Em O estudar exige disciplina, estudar funciona como:",
    "options": [
      "Substantivo.",
      "Advérbio.",
      "Preposição.",
      "Conjunção.",
      "Interjeição."
    ],
    "explanation": "O artigo substantiva o infinitivo, que nomeia uma atividade.",
    "cards": [
      [
        "Qual classe caracteriza um substantivo?",
        "Adjetivo."
      ],
      [
        "Em O estudar exige disciplina, estudar funciona como:",
        "Substantivo. — O artigo substantiva o infinitivo, que nomeia uma atividade."
      ]
    ]
  },
  {
    "title": "Concordância verbal e nominal",
    "theory": "Haver existencial é impessoal: havia vagas. O auxiliar acompanha essa impessoalidade em deve haver vagas. Existir tem sujeito: devem existir vagas. Anexo como adjetivo concorda: documentos anexos, fichas anexas. Identifique o núcleo, e não simplesmente a palavra mais próxima.",
    "prompt": "Assinale a construção padrão.",
    "options": [
      "Deve haver novas vagas.",
      "Devem haver novas vagas.",
      "Haviam novas vagas.",
      "Fazem cinco meses.",
      "Existe novas vagas."
    ],
    "explanation": "Haver existencial mantém auxiliar no singular.",
    "cards": [
      [
        "Como concorda anexo como adjetivo?",
        "Com o substantivo: fichas anexas."
      ],
      [
        "Assinale a construção padrão.",
        "Deve haver novas vagas. — Haver existencial mantém auxiliar no singular."
      ]
    ]
  },
  {
    "title": "Regência verbal e nominal",
    "theory": "A mudança de sentido altera o complemento: aspirar o ar (inalar), aspirar ao cargo (desejar). Regência nominal: respeito a, necessidade de, compatível com. Identifique o sentido antes de escolher a preposição. Não confunda a presença de preposição com a de artigo.",
    "prompt": "Na acepção de desejar, qual construção é adequada?",
    "options": [
      "Aspira ao cargo.",
      "Aspira do cargo.",
      "Aspira no cargo.",
      "Aspira pelo cargo.",
      "Aspira com o cargo."
    ],
    "explanation": "Aspirar no sentido de desejar rege a preposição a.",
    "cards": [
      [
        "Qual preposição acompanha compatível?",
        "Com."
      ],
      [
        "Na acepção de desejar, qual construção é adequada?",
        "Aspira ao cargo. — Aspirar no sentido de desejar rege a preposição a."
      ]
    ]
  },
  {
    "title": "Colocação pronominal",
    "theory": "Palavras negativas, pronomes relativos e muitos subordinadores atraem próclise: não se esqueça, o texto que me enviou. Ênclise ocorre depois do verbo. Mesóclise pode ocorrer em formas de futuro sem fator atrativo, mas não em não me dirá.",
    "prompt": "Qual frase respeita a atração exercida pela palavra negativa?",
    "options": [
      "Jamais me disseram isso.",
      "Jamais disseram-me isso.",
      "Jamais dizer-me-ão isso.",
      "Jamais disseram eu isso.",
      "Jamais me disseram-me isso."
    ],
    "explanation": "Jamais atrai o pronome antes do verbo.",
    "cards": [
      [
        "Qual posição após o verbo?",
        "Ênclise."
      ],
      [
        "Qual frase respeita a atração exercida pela palavra negativa?",
        "Jamais me disseram isso. — Jamais atrai o pronome antes do verbo."
      ]
    ]
  },
  {
    "title": "Crase",
    "theory": "O teste do masculino ajuda: vou à escola → vou ao colégio. Antes de substantivo feminino sem artigo, pode haver apenas preposição: refiro-me a pessoas desconhecidas. Em locuções femininas consagradas, como à tarde, o acento é usual. Antes de verbo ou pronome pessoal, não ocorre a fusão.",
    "prompt": "Assinale a frase correta.",
    "options": [
      "A reunião será à tarde.",
      "Começou à correr.",
      "Entregou à mim.",
      "Saiu à pé.",
      "Referiu-se à pessoas desconhecidas."
    ],
    "explanation": "À tarde é locução adverbial feminina.",
    "cards": [
      [
        "Que teste ajuda em vou à escola?",
        "Substituir por masculino: vou ao colégio."
      ],
      [
        "Assinale a frase correta.",
        "A reunião será à tarde. — À tarde é locução adverbial feminina."
      ]
    ]
  },
  {
    "title": "Coesão e organização textual",
    "theory": "Coesão referencial retoma elementos: Maria comprou um livro. Ela o leu. Coesão sequencial organiza relações: embora (concessão), portanto (conclusão), caso (condição). Coerência exige compatibilidade global das ideias. Alterar conectivo pode inverter a relação lógica.",
    "prompt": "Em Embora chovesse, o jogo aconteceu, a relação é de:",
    "options": [
      "Concessão.",
      "Conclusão.",
      "Finalidade.",
      "Condição.",
      "Causa suficiente."
    ],
    "explanation": "A chuva é obstáculo que não impede o fato principal.",
    "cards": [
      [
        "O que o pronome o retoma em comprou um livro e o leu?",
        "Um livro."
      ],
      [
        "Em Embora chovesse, o jogo aconteceu, a relação é de:",
        "Concessão. — A chuva é obstáculo que não impede o fato principal."
      ]
    ]
  },
  {
    "title": "Inteiros: operações e propriedades",
    "theory": "Subtrair −4 equivale a somar 4. Multiplicação e divisão com sinais iguais dão positivo; sinais diferentes dão negativo. Resolva parênteses primeiro e depois multiplicação e divisão, antes de soma e subtração. Exemplo: −3 + 2×5 = 7.",
    "prompt": "Calcule −8 − (−3) + 2×4.",
    "options": [
      "3",
      "−19",
      "−13",
      "11",
      "−3"
    ],
    "explanation": "−8 + 3 + 8 = 3. Multiplicação antes da adição.",
    "cards": [
      [
        "Quanto é −7 − (−2)?",
        "−5."
      ],
      [
        "Calcule −8 − (−3) + 2×4.",
        "3 — −8 + 3 + 8 = 3. Multiplicação antes da adição."
      ]
    ]
  },
  {
    "title": "Racionais: frações e decimais",
    "theory": "Some frações usando denominador comum. 1/3 + 1/4 = 4/12 + 3/12 = 7/12. Multiplique numeradores e denominadores na multiplicação. Para dividir por fração não nula, multiplique pelo inverso. Compare frações por denominador comum ou produto cruzado com denominadores positivos.",
    "prompt": "Qual o resultado de 2/3 ÷ 4/5?",
    "options": [
      "5/6",
      "8/15",
      "6/5",
      "2/15",
      "3/10"
    ],
    "explanation": "2/3 × 5/4 = 10/12 = 5/6.",
    "cards": [
      [
        "Como somar 1/2 e 1/3?",
        "3/6 + 2/6 = 5/6."
      ],
      [
        "Qual o resultado de 2/3 ÷ 4/5?",
        "5/6 — 2/3 × 5/4 = 10/12 = 5/6."
      ]
    ]
  },
  {
    "title": "Mínimo múltiplo comum",
    "theory": "12 = 2²×3 e 18 = 2×3². O MMC usa as maiores potências: 2²×3² = 36. O MDC usa os menores expoentes comuns: 2×3 = 6. Use MMC para ciclos simultâneos e MDC para dividir em grupos iguais máximos.",
    "prompt": "Dois eventos ocorrem a cada 12 e 18 minutos. Após quanto tempo voltam a coincidir?",
    "options": [
      "36 minutos",
      "6 minutos",
      "30 minutos",
      "216 minutos",
      "18 minutos"
    ],
    "explanation": "MMC(12,18) = 36.",
    "cards": [
      [
        "Qual o MDC de 12 e 18?",
        "6."
      ],
      [
        "Dois eventos ocorrem a cada 12 e 18 minutos. Após quanto tempo voltam a coincidir?",
        "36 minutos — MMC(12,18) = 36."
      ]
    ]
  },
  {
    "title": "Razão e proporção",
    "theory": "Razão é quociente entre grandezas. Em escala 1:50.000, 1 cm representa 50.000 cm = 500 m. Uma proporção iguala razões. A multiplicação cruzada é válida com denominadores não nulos. Confirme as unidades e a correspondência dos termos.",
    "prompt": "Em escala 1:25.000, 4 cm no mapa representam:",
    "options": [
      "1 km",
      "100 m",
      "10 km",
      "25 m",
      "4 km"
    ],
    "explanation": "4×25.000 cm = 100.000 cm = 1 km.",
    "cards": [
      [
        "O que significa escala 1:100?",
        "Uma unidade no desenho representa cem na realidade."
      ],
      [
        "Em escala 1:25.000, 4 cm no mapa representam:",
        "1 km — 4×25.000 cm = 100.000 cm = 1 km."
      ]
    ]
  },
  {
    "title": "Porcentagem",
    "theory": "Reduzir 200 em 25% dá 150. Para voltar a 200, o aumento sobre 150 é 50/150 = 33,33%, não 25%. Variações sucessivas multiplicam fatores. De 20% para 25%, a diferença é de 5 pontos percentuais e o aumento relativo é de 25%.",
    "prompt": "Um preço de R$ 250 cai 20%. Quanto deve subir sobre o novo preço para voltar a R$ 250?",
    "options": [
      "25%",
      "20%",
      "30%",
      "40%",
      "15%"
    ],
    "explanation": "Novo preço 200. Aumento necessário 50/200 = 25%.",
    "cards": [
      [
        "De 10% para 15%, quantos pontos percentuais?",
        "5."
      ],
      [
        "Um preço de R$ 250 cai 20%. Quanto deve subir sobre o novo preço para voltar a R$ 250?",
        "25% — Novo preço 200. Aumento necessário 50/200 = 25%."
      ]
    ]
  },
  {
    "title": "Regra de três simples",
    "theory": "Grandezas diretamente proporcionais mantêm razão constante. Inversamente proporcionais mantêm produto constante. Para tarefa fixa, dobrar trabalhadores com produtividade igual reduz tempo à metade, se não houver restrições. Identifique a relação antes de montar a proporção.",
    "prompt": "Quatro máquinas iguais produzem um lote em 12 horas. Oito máquinas nas mesmas condições levam:",
    "options": [
      "6 horas",
      "24 horas",
      "8 horas",
      "16 horas",
      "3 horas"
    ],
    "explanation": "Máquinas × tempo = 48 máquina-horas. 48/8 = 6.",
    "cards": [
      [
        "O que caracteriza proporcionalidade inversa?",
        "Produto constante entre as grandezas."
      ],
      [
        "Quatro máquinas iguais produzem um lote em 12 horas. Oito máquinas nas mesmas condições levam:",
        "6 horas — Máquinas × tempo = 48 máquina-horas. 48/8 = 6."
      ]
    ]
  },
  {
    "title": "Média aritmética simples",
    "theory": "Média simples é soma dividida pela quantidade. Na ponderada, multiplique valores por pesos e divida pela soma dos pesos. Não calcule média de médias de grupos de tamanhos diferentes sem ponderação. A média é sensível a extremos.",
    "prompt": "Uma turma de 10 alunos tem média 8 e outra de 30 tem média 6. Qual a média conjunta?",
    "options": [
      "6,5",
      "7",
      "7,5",
      "6",
      "8"
    ],
    "explanation": "Total 10×8 + 30×6 = 260. Divida por 40.",
    "cards": [
      [
        "Qual a média de 2, 4 e 9?",
        "5."
      ],
      [
        "Uma turma de 10 alunos tem média 8 e outra de 30 tem média 6. Qual a média conjunta?",
        "6,5 — Total 10×8 + 30×6 = 260. Divida por 40."
      ]
    ]
  },
  {
    "title": "Equação do primeiro grau",
    "theory": "Resolva mantendo equivalência: 3(x−2)=12 → 3x−6=12 → 3x=18 → x=6. Distribua o fator por todos os termos. Se houver frações, multiplique todos os termos pelo MMC dos denominadores. Verifique substituindo o valor na equação original.",
    "prompt": "Qual a solução de 2(x+3)=18?",
    "options": [
      "6",
      "9",
      "12",
      "3",
      "15"
    ],
    "explanation": "2x + 6 = 18, logo x = 6.",
    "cards": [
      [
        "Qual regra preserva a igualdade?",
        "Aplicar a mesma operação válida aos dois membros."
      ],
      [
        "Qual a solução de 2(x+3)=18?",
        "6 — 2x + 6 = 18, logo x = 6."
      ]
    ]
  },
  {
    "title": "Sistema de equações do primeiro grau",
    "theory": "Eliminação usa soma ou subtração para cancelar incógnita. Substituição isola uma variável e insere sua expressão na outra. Exemplo x+y=8 e x−y=2: somando, 2x=10, x=5 e y=3. Um sistema pode ter solução única, nenhuma ou infinitas soluções.",
    "prompt": "Se x+y=13 e x−y=5, quanto vale x?",
    "options": [
      "9",
      "4",
      "8",
      "5",
      "18"
    ],
    "explanation": "Somando, 2x = 18. x = 9.",
    "cards": [
      [
        "Quando um par é solução?",
        "Quando satisfaz simultaneamente ambas as equações."
      ],
      [
        "Se x+y=13 e x−y=5, quanto vale x?",
        "9 — Somando, 2x = 18. x = 9."
      ]
    ]
  },
  {
    "title": "Sistema métrico",
    "theory": "Área usa fatores de conversão quadrados e volume, cúbicos. 1 m³ = 1.000 L, enquanto 1 dm³ = 1 L. Para 0,25 m², multiplique por 10.000 e obtenha 2.500 cm². Observe a unidade solicitada.",
    "prompt": "Quantos litros cabem teoricamente em 0,3 m³?",
    "options": [
      "300 L",
      "30 L",
      "3 L",
      "3.000 L",
      "0,3 L"
    ],
    "explanation": "0,3×1.000 = 300.",
    "cards": [
      [
        "1 m² equivale a quantos cm²?",
        "10.000 cm²."
      ],
      [
        "Quantos litros cabem teoricamente em 0,3 m³?",
        "300 L — 0,3×1.000 = 300."
      ]
    ]
  },
  {
    "title": "Tabelas e gráficos",
    "theory": "Leia título, unidade, legenda e escala. Compare valores pela escala, não pela impressão visual. Um eixo truncado pode exagerar diferenças. Tendência não implica causalidade. De 80 para 100, crescimento absoluto é 20 e relativo é 25%.",
    "prompt": "Um indicador sobe de 120 para 150. Qual o aumento relativo?",
    "options": [
      "25%",
      "30%",
      "20%",
      "15%",
      "125%"
    ],
    "explanation": "Diferença 30 dividida pela base 120 = 25%.",
    "cards": [
      [
        "Uma associação em gráfico prova causa?",
        "Não."
      ],
      [
        "Um indicador sobe de 120 para 150. Qual o aumento relativo?",
        "25% — Diferença 30 dividida pela base 120 = 25%."
      ]
    ]
  },
  {
    "title": "Geometria plana",
    "theory": "Perímetro mede contorno e área mede superfície. Retângulo de 8 por 5 tem perímetro 26 e área 40. Triângulo de mesma base e altura tem área 20. Área circular πr² usa raio, não diâmetro. Duplicar dimensões lineares multiplica área por quatro.",
    "prompt": "Um quadrado de lado 6 cm tem seu lado duplicado. Qual a nova área?",
    "options": [
      "144 cm²",
      "72 cm²",
      "36 cm²",
      "24 cm²",
      "12 cm²"
    ],
    "explanation": "Novo lado 12 cm, área 12² = 144 cm².",
    "cards": [
      [
        "Qual a área de triângulo de base 10 e altura 6?",
        "30 unidades quadradas."
      ],
      [
        "Um quadrado de lado 6 cm tem seu lado duplicado. Qual a nova área?",
        "144 cm² — Novo lado 12 cm, área 12² = 144 cm²."
      ]
    ]
  },
  {
    "title": "Geometria espacial e Pitágoras",
    "theory": "Volume do paralelepípedo é comprimento × largura × altura. Cubo de aresta 3 tem volume 27 e área total 54. Em triângulo retângulo, hipotenusa² = soma dos quadrados dos catetos. Exemplo 6 e 8 resultam em 10. Não some catetos diretamente.",
    "prompt": "Um retângulo tem lados de 9 e 12 cm. Quanto mede sua diagonal?",
    "options": [
      "15 cm",
      "21 cm",
      "14 cm",
      "18 cm",
      "3 cm"
    ],
    "explanation": "Diagonal = √(81+144) = 15 cm.",
    "cards": [
      [
        "Qual o volume de cubo de aresta 4 cm?",
        "64 cm³."
      ],
      [
        "Um retângulo tem lados de 9 e 12 cm. Quanto mede sua diagonal?",
        "15 cm — Diagonal = √(81+144) = 15 cm."
      ]
    ]
  },
  {
    "title": "Raciocínio lógico",
    "theory": "A implicação P→Q é falsa apenas quando P é verdadeira e Q falsa. A contrapositiva ¬Q→¬P é equivalente, mas a recíproca Q→P não necessariamente. De Morgan: negar P e Q dá não P ou não Q. Para negar todo, basta um contraexemplo.",
    "prompt": "Qual proposição é equivalente a Se estudo, aprendo?",
    "options": [
      "Se não aprendo, não estudo.",
      "Se aprendo, estudo.",
      "Se não estudo, não aprendo.",
      "Estudo e não aprendo.",
      "Nem estudo nem aprendo."
    ],
    "explanation": "A contrapositiva preserva o valor lógico da implicação.",
    "cards": [
      [
        "Negação de P ou Q?",
        "Não P e não Q."
      ],
      [
        "Qual proposição é equivalente a Se estudo, aprendo?",
        "Se não aprendo, não estudo. — A contrapositiva preserva o valor lógico da implicação."
      ]
    ]
  },
  {
    "title": "Situações-problema",
    "theory": "Transforme dados em incógnitas e condições. Ignore informações sem função no cálculo. Se um produto custa 80 e frete 10 por pedido, para três produtos o total é 3×80+10, não 3×90. Confira se a resposta atende à pergunta e é plausível.",
    "prompt": "Três produtos custam R$ 48 cada e há frete único de R$ 12. Qual o total?",
    "options": [
      "R$ 156",
      "R$ 180",
      "R$ 144",
      "R$ 60",
      "R$ 168"
    ],
    "explanation": "3×48+12 = 156. O frete é único.",
    "cards": [
      [
        "Como começar problema longo?",
        "Identificar incógnita e informações relevantes."
      ],
      [
        "Três produtos custam R$ 48 cada e há frete único de R$ 12. Qual o total?",
        "R$ 156 — 3×48+12 = 156. O frete é único."
      ]
    ]
  },
  {
    "title": "Windows 10",
    "theory": "Ctrl+C copia, Ctrl+X recorta, Ctrl+V cola. Renomear altera o nome sem modificar necessariamente o conteúdo. A extensão indica o formato usual, mas mudar extensão não converte arquivo. A lixeira pode guardar itens excluídos de locais compatíveis.",
    "prompt": "Renomear foto.jpg para foto.pdf realiza qual operação?",
    "options": [
      "Altera o nome/extensão, sem converter o formato.",
      "Converte automaticamente em PDF.",
      "Criptografa a imagem.",
      "Apaga a foto.",
      "Cria uma apresentação."
    ],
    "explanation": "Mudar extensão não altera por si só os dados para outro formato.",
    "cards": [
      [
        "Qual atalho cola?",
        "Ctrl+V."
      ],
      [
        "Renomear foto.jpg para foto.pdf realiza qual operação?",
        "Altera o nome/extensão, sem converter o formato. — Mudar extensão não altera por si só os dados para outro formato."
      ]
    ]
  },
  {
    "title": "Word 2016",
    "theory": "Estilos dão consistência e permitem sumário automático com títulos estruturados. Quebra de página inicia nova página; quebra de seção permite alterar configurações entre partes, como orientação. Cabeçalho e rodapé podem variar por seção.",
    "prompt": "Para mudar orientação apenas de uma parte do documento, qual recurso organiza configurações independentes?",
    "options": [
      "Quebra de seção.",
      "Negrito.",
      "Quebra de linha.",
      "Localizar.",
      "Zoom."
    ],
    "explanation": "Seções possibilitam configurações distintas de página.",
    "cards": [
      [
        "Qual atalho insere quebra de página?",
        "Ctrl+Enter."
      ],
      [
        "Para mudar orientação apenas de uma parte do documento, qual recurso organiza configurações independentes?",
        "Quebra de seção. — Seções possibilitam configurações distintas de página."
      ]
    ]
  },
  {
    "title": "Excel 2016",
    "theory": "Referências relativas mudam na cópia: A1 vira B2 ao copiar uma coluna à direita e uma linha abaixo. $A$1 fixa ambas; $A1 fixa coluna; A$1 fixa linha. SOMA agrega valores, MÉDIA calcula média, SE avalia condição. Dois-pontos definem intervalo contínuo.",
    "prompt": "Ao copiar =A$1 uma coluna à direita e uma linha abaixo, o resultado é:",
    "options": [
      "=B$1",
      "=A$2",
      "=$B$2",
      "=A$1",
      "=B2"
    ],
    "explanation": "Coluna relativa muda de A para B; linha 1 fixa não muda.",
    "cards": [
      [
        "Como fixar linha e coluna de C5?",
        "$C$5."
      ],
      [
        "Ao copiar =A$1 uma coluna à direita e uma linha abaixo, o resultado é:",
        "=B$1 — Coluna relativa muda de A para B; linha 1 fixa não muda."
      ]
    ]
  },
  {
    "title": "PowerPoint 2016",
    "theory": "Slide mestre mantém elementos comuns, como fontes e espaços. Layout organiza conteúdo de um slide. Transição atua entre slides e animação em objetos. Use contraste adequado e texto conciso. Não confunda edição com apresentação.",
    "prompt": "Qual recurso facilita padronizar a aparência de vários slides?",
    "options": [
      "Slide mestre.",
      "Calculadora.",
      "Correção ortográfica.",
      "Lixeira.",
      "Filtro de linhas."
    ],
    "explanation": "O slide mestre centraliza elementos e configurações de layouts.",
    "cards": [
      [
        "Animação atua onde?",
        "Em objetos do slide."
      ],
      [
        "Qual recurso facilita padronizar a aparência de vários slides?",
        "Slide mestre. — O slide mestre centraliza elementos e configurações de layouts."
      ]
    ]
  },
  {
    "title": "Correio eletrônico",
    "theory": "Para indica destinatários principais; CC envia cópia visível e CCO oculta endereços dos destinatários CCO dos demais. Antes de abrir anexos, confira origem e contexto. Phishing explora confiança e urgência, inclusive em mensagens de aparência legítima.",
    "prompt": "Qual campo oculta dos demais os endereços dos destinatários nele inseridos?",
    "options": [
      "CCO.",
      "CC.",
      "Assunto.",
      "Para.",
      "Anexo."
    ],
    "explanation": "CCO envia cópia oculta, não criptografa e-mail.",
    "cards": [
      [
        "CCO garante sigilo do conteúdo?",
        "Não."
      ],
      [
        "Qual campo oculta dos demais os endereços dos destinatários nele inseridos?",
        "CCO. — CCO envia cópia oculta, não criptografa e-mail."
      ]
    ]
  },
  {
    "title": "Internet e navegação",
    "theory": "URL identifica recurso, DNS resolve nomes, HTTP é protocolo de aplicação e HTTPS usa TLS. Cookies podem manter sessões e preferências. Navegação privada limita histórico local, mas não garante anonimato perante provedor ou site. Cadeado não comprova honestidade de uma empresa.",
    "prompt": "Qual serviço resolve nomes de domínio em registros como endereços IP?",
    "options": [
      "DNS.",
      "SMTP.",
      "FTP.",
      "USB.",
      "RAID."
    ],
    "explanation": "DNS é o sistema de nomes de domínio.",
    "cards": [
      [
        "HTTPS garante que uma página não é golpe?",
        "Não, protege comunicação, não a honestidade do site."
      ],
      [
        "Qual serviço resolve nomes de domínio em registros como endereços IP?",
        "DNS. — DNS é o sistema de nomes de domínio."
      ]
    ]
  },
  {
    "title": "Google Workspace",
    "theory": "Drive organiza arquivos e compartilhamento. Docs, Sheets e Slides oferecem edição colaborativa. Forms coleta respostas estruturadas. Meet permite reuniões. Ao compartilhar, escolha acesso específico e revogue quando não necessário.",
    "prompt": "Qual ferramenta cria questionário e coleta respostas?",
    "options": [
      "Google Forms.",
      "Google Meet.",
      "Google Slides.",
      "Google Calendar.",
      "Google Maps."
    ],
    "explanation": "Forms permite formulários e coleta organizada.",
    "cards": [
      [
        "Qual ferramenta edita planilhas?",
        "Google Sheets."
      ],
      [
        "Qual ferramenta cria questionário e coleta respostas?",
        "Google Forms. — Forms permite formulários e coleta organizada."
      ]
    ]
  },
  {
    "title": "Microsoft Teams",
    "theory": "Teams reúne chat, reuniões e colaboração. Canais organizam conversas por assunto, enquanto chats podem ser individuais ou coletivos. Arquivos e permissões dependem do contexto e integração com Microsoft 365. Antes de apresentar a tela, confira quais janelas estão abertas.",
    "prompt": "Qual recurso organiza discussões de um assunto dentro de uma equipe?",
    "options": [
      "Canal.",
      "Lixeira.",
      "Partição.",
      "Campo CCO.",
      "Macro."
    ],
    "explanation": "Canais agrupam conversas e recursos de um tema.",
    "cards": [
      [
        "Qual cuidado ao compartilhar tela?",
        "Evitar exibir dados ou janelas desnecessários."
      ],
      [
        "Qual recurso organiza discussões de um assunto dentro de uma equipe?",
        "Canal. — Canais agrupam conversas e recursos de um tema."
      ]
    ]
  }
]

def seed_pmsp_deep_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        role=db.one("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE e.org=? AND r.name=?",(ORG,ROLE))
        subjects={}
        updated=0
        for idx,row in enumerate(ROWS):
            name="PM-SP 2027 · "+row["title"]
            topic=db.one("""SELECT t.id,s.name AS subject,l.body,l.minutes FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
                JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id AND l.status='publicado'
                WHERE rt.role_id=? AND t.name=?""",(role["id"],name))
            if not topic:
                raise ValueError("Tópico PM-SP ausente: "+name)
            marker="## Aprofundamento — aplicação e pegadinhas"
            if marker not in topic["body"]:
                db.x("UPDATE lessons SET body=?,minutes=?,updated_at=? WHERE topic_id=?",
                    (topic["body"]+"\n\n"+marker+"\n\n"+row["theory"]+"\n",max(int(topic["minutes"] or 12),18),now(),topic["id"]))
                updated+=1
            options=list(row["options"])
            correct=options.pop(0)
            pos=idx%5
            options.insert(pos,correct)
            existing={r["front"].casefold() for r in db.q("SELECT front FROM flashcards WHERE topic_id=?",(topic["id"],))}
            subjects.setdefault(topic["subject"],[]).append({"name":name,"questions":[{"kind":"multipla","statement":"Aprofundamento PM-SP — "+row["prompt"],"options":options,"answer":"ABCDE"[pos],"explanation":row["explanation"],"origin":"autoral","source":"PM-SP 2027 — aprofundamento autoral, NÃO oficial"}],"flashcards":[{"front":f,"back":b,"origin":"autoral"} for f,b in row["cards"] if f.casefold() not in existing]})
        stats=load_pack(db,{"subjects":[{"name":name,"topics":ts} for name,ts in subjects.items()]})
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,"lessons_expanded":updated,**stats}
