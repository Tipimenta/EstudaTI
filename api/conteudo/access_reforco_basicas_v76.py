"""Aprofundamentos e exercícios inéditos: comparação com cadernos ACCESS.
Cada linha: (matéria, título existente, referência, explicação, pergunta, opções comentadas).
A primeira opção é a correta; o instalador redistribui posições.
"""
P = "Língua Portuguesa"
M = "Raciocínio Lógico"
G = "Conhecimentos Gerais"
PM = "ACCESS 2027: Português · "
MM = "ACCESS 2027: Matemática · "
GG = "ACCESS 2027: Atualidades · "
PROM = "Promissão 2026 — Técnico em Redes"
PSI = "Promissão 2026 — nível superior (Psicólogo)"
UFJ = "UFJ 2023 — Analista de TI/Sistemas"
CRM = "CRM-PA 2026 — Analista de TI"
BIR = "Edital Birigui 220/2026 — Anexo II"
ROWS = [
(P, PM+"Ortografia oficial e emprego de letras", PROM+" Q7",
"""### Hífen, composição e grafia
Palavras compostas com elemento de ligação normalmente não têm hífen (fim de semana), mas há exceções consagradas, inclusive denominações de espécies como bem-te-vi. Em prefixação, observe a letra final do prefixo e a primeira da base: anti-inflamatório (vogais iguais), autoescola (vogais diferentes), antirracista (r duplicado), ultrassom (s duplicado). Prefixos como ex- (estado anterior) e vice- normalmente exigem hífen.

**Exemplo resolvido:** compare micro-ondas, microempresa e minissaia. Primeiro identifique o prefixo; em seguida compare os sons/letras na fronteira. Micro-ondas tem dois o; microempresa tem o e e; minissaia tem i antes de s, que se duplica. Consulte o VOLP para grafias excepcionais. Não aplique a regra do hífen a toda sequência de duas palavras.""",
"Em uma notícia institucional, qual conjunto respeita as grafias oficiais?",
[("Micro-ondas, antissocial e autoescola.","Vogais iguais exigem hífen nesse caso; s se duplica; vogais diferentes se unem."),
("Microondas, anti-social e auto-escola.","As três grafias desrespeitam as regras aplicáveis a essas formações."),
("Micro-ondas, anti-social e auto-escola.","A primeira está correta; as outras duas não devem ter hífen."),
("Microempresa, mini-saia e antiinflamatório.","Microempresa está correta; minissaia tem ss e anti-inflamatório tem hífen.")]),
(P, PM+"Acentuação: oxítonas, paroxítonas e proparoxítonas", PROM+" Q2",
"""### Acentos que perderam ou conservaram o sinal
Oxítonas com ditongos abertos éi, éu, ói seguidos ou não de s recebem acento (papéis, chapéu, herói). Paroxítonas com ditongos abertos ei/oi perderam o acento com o Acordo Ortográfico (ideia, heroico). Hiatos ee e oo de formas como leem e enjoo perderam o circunflexo. Pôr mantém acento diferencial para distinguir a preposição por; pôde (pretérito) distingue-se de pode (presente).

**Como resolver:** localize a tônica; veja se é hiato ou ditongo; só depois aplique a regra. Em herói a força está na última sílaba; em heroico, na penúltima. A mesma sequência de letras pode ter resultados diferentes.""",
"Qual grupo ilustra corretamente as regras em vigor?",
[("Papéis, heroico, leem e pôde.","Papéis é oxítona com ditongo aberto; heroico e leem não recebem acento; pôde conserva o diferencial."),
("Papéis, heróico, lêem e pode.","Heroico e leem perderam seus acentos; pode só vale no presente."),
("Papeis, heroico, lêem e pôde.","Papéis exige acento e leem não exige."),
("Papeis, heróico, leem e pôde.","Papéis e heroico foram grafados de modo incorreto.")]),
(P, "Morfologia · Classes de palavras: substantivo, adjetivo e advérbio", CRM+" Q1; "+UFJ+" Q6",
"""### Estrutura das palavras: radical, afixos e sons
Radical reúne a base de significado; prefixo vem antes e sufixo depois. Releitura acrescenta re- a leitura; cuidadoso acrescenta -oso a cuidado. Na derivação parassintética, prefixo e sufixo entram juntos para produzir a palavra, como em envelhecer (velho); não basta encontrar os dois afixos. Composição une bases, como couve-flor.

Fonema é unidade sonora distintiva; letra é sua representação escrita. Dígrafo usa duas letras para representar um som: ch, lh, nh, rr, ss em exemplos usuais. Compare chave (cinco letras, quatro fonemas) e prato (cinco letras, cinco fonemas). A pronúncia e a classificação do encontro vocálico precisam ser consideradas; não reduza a contagem ao número de caracteres.

**Exemplo:** em desleal, des- modifica o sentido de leal. Em deslealdade, desleal já existe e lealdade também, logo não se pode afirmar parassíntese só pela presença simultânea de afixos.""",
"Qual análise de formação e estrutura é adequada?",
[("Desleal exemplifica prefixação; chuva tem um dígrafo.","Des- modifica leal e ch representa um único fonema."),
("Desleal é composição de duas palavras independentes; chuva tem cinco fonemas.","Des- é prefixo; ch conta como um som."),
("Chuva tem duas sílabas, portanto apenas dois fonemas.","Sílabas e fonemas são unidades diferentes."),
("Em desleal ocorre sufixação, pois des- está depois do radical.","Des- antecede a base, caracterizando prefixação.")]),
(P, "Sintaxe · Período composto: coordenação e subordinação", PROM+" Q5; "+CRM+" Q3",
"""### Oração substantiva, relativa e adverbial: método de identificação
Substitua a oração por ISSO. Se ela completa o verbo, pode ser objetiva direta ou indireta; se completa um nome, pode ser completiva nominal. Compare: “A equipe espera que o sistema volte” (espera isso); “A equipe tem esperança de que o sistema volte” (esperança disso). Na segunda, a oração completa esperança, não tem. Oração adjetiva caracteriza antecedente: “Os arquivos que foram revisados já saíram”. Adverbial expressa circunstância: “Quando o sistema voltar, avisaremos”.

**Teste de prova:** em “Os servidores, que receberam treinamento, foram alocados”, as vírgulas apresentam informação explicativa sobre o grupo; sem elas, a oração restringiria o grupo. Para orações reduzidas, observe infinitivo, gerúndio ou particípio e reconstrua o conector possível. “Ao chegar, avisou” pode equivaler a “Quando chegou, avisou”.""",
"No período 'O gestor tinha certeza de que os backups seriam concluídos', a oração final exerce qual função?",
[("Completiva nominal.","Completa o substantivo certeza; a certeza de quê?"),
("Objetiva indireta.","Não se trata de complemento preposicionado do verbo tinha."),
("Adjetiva restritiva.","Não caracteriza um antecedente por pronome relativo."),
("Adverbial temporal.","Não indica o momento da oração principal.")]),
(P, "Sintaxe · Predicação verbal e complementos", PROM+" Q1/Q9",
"""### Transitividade depende do sentido e da construção
Verbo transitivo direto pede objeto sem preposição exigida; indireto pede complemento preposicionado; direto e indireto admitem ambos. Verbo intransitivo pode ter adjunto (local, tempo, modo) sem possuir objeto. Em “O técnico informou o prazo ao setor”, prazo é objeto direto e ao setor é indireto. Em “O técnico chegou ao setor”, ao setor indica destino, não objeto indireto de chegada na análise escolar usual.

**Associação:** pergunte quem fez, fez o quê, fez a quem. Para distinguir complemento nominal e adjunto adnominal, confira se o termo preposicionado completa sentido de nome abstrato/adjetivo ou caracteriza o nome. “Necessidade de backup” completa necessidade; “manual da equipe” indica relação com a equipe. Nem toda expressão com de é complemento nominal.""",
"Em 'A secretaria enviou a notificação aos fornecedores ontem', identifique os termos ligados ao verbo.",
[("A notificação é objeto direto; aos fornecedores, indireto; ontem, adjunto adverbial.","Enviar admite coisa enviada e destinatário; ontem é circunstância de tempo."),
("A notificação é sujeito; aos fornecedores é objeto direto; ontem é predicativo.","A secretaria é quem envia; aos fornecedores é destinatário preposicionado."),
("A notificação é complemento nominal; aos fornecedores é adjunto de tempo.","Os dois completam o verbo enviar, e ontem indica tempo."),
("Aos fornecedores é sujeito e ontem é objeto.","A concordância e o sentido vinculam sujeito a secretaria; ontem não é objeto.")]),
(P, "Morfologia · Pronomes: referência, tratamento e colocação", UFJ+" Q7/Q9",
"""### O que e o se têm funções diferentes conforme o contexto
Em “O arquivo que chegou”, que retoma arquivo e funciona como relativo; admite teste aproximado com o qual. Em “Espero que chegue”, que introduz oração substantiva, não retoma antecedente: conjunção integrante. Compare “Vendem-se equipamentos” (se apassivador; equipamentos são vendidos) com “Precisa-se de equipamentos” (índice de indeterminação; o verbo não tem objeto direto). O verbo concorda no primeiro, fica na terceira pessoa do singular no segundo.

**Exemplo:** em “O chamado foi encerrado. Isso surpreendeu a equipe”, isso retoma a informação anterior (anáfora). Em “Só peço isto: atenção”, isto antecipa o que vem (catáfora). Identifique o referente antes de classificar o pronome.""",
"Classifique as duas ocorrências de que: 'O relatório que recebemos confirmou que o prazo mudou.'",
[("Relativo e conjunção integrante.","O primeiro retoma relatório; o segundo introduz a informação que se confirmou."),
("Duas conjunções integrantes.","O primeiro possui antecedente e exerce função dentro da oração."),
("Dois relativos.","O segundo não retoma substantivo anterior."),
("Conjunção integrante e relativo.","A ordem das funções foi invertida.")]),
(P, "Sintaxe · Pontuação em intercalações e adjuntos", PROM+" Q3; "+UFJ+" Q8",
"""### Aposto, vocativo, predicativo e oração explicativa
Aposto explica ou renomeia: “Lúcia, coordenadora do setor, chegou”. Vocativo chama: “Lúcia, venha”. Predicativo atribui estado: “Lúcia chegou cansada”; pode aparecer destacado em certas construções. Não classifique trecho só porque está entre vírgulas. Localize o papel semântico e sintático. Oração adjetiva explicativa acrescenta dado sobre antecedente; restritiva delimita.

**Exemplo:** “Os pedidos que chegaram cedo foram deferidos” refere-se a um subconjunto; “Os pedidos, que chegaram cedo, foram deferidos” apresenta a chegada cedo como informação sobre todos os pedidos do universo enunciado. Em prova, julgue tanto a correção gramatical quanto a mudança de sentido.""",
"Em 'Carlos, chefe da divisão, apresentou o balanço', qual a função do trecho intercalado?",
[("Aposto explicativo.","O trecho identifica Carlos por outro nome/grupo nominal e acrescenta informação."),
("Vocativo.","Não é chamamento; Carlos é o sujeito de apresentou."),
("Adjunto adverbial de lugar.","Não informa local da apresentação."),
("Objeto direto do verbo apresentou.","O objeto direto é o balanço.")]),
(P, PM+"Concordância verbal", PROM+" Q10",
"""### Sujeito distante, impessoalidade e concordância
Não escolha o verbo pelo substantivo mais próximo: “O conjunto de documentos foi examinado” tem núcleo conjunto. “As cópias do contrato foram arquivadas” tem núcleo cópias. Haver existencial e fazer indicando tempo são impessoais: houve falhas, faz cinco dias. Com locução, a impessoalidade propaga-se: deve haver falhas. Existir, ao contrário, concorda: devem existir falhas.

**Exemplo:** “Os dados que a comissão enviou estavam corretos”. Separe as orações: enviou concorda com comissão; estavam concorda com dados. Em lacunas, resolva uma por vez e elimine a alternativa somente depois de conferir todas.""",
"Assinale a construção adequada à norma-padrão.",
[("Devem existir pendências, mas deve haver solução.","Existir concorda com pendências; haver existencial permanece singular na locução."),
("Deve existir pendências, mas devem haver solução.","Existir pede plural e haver impessoal pede singular."),
("Fazem duas semanas que houveram falhas.","Fazer temporal e haver existencial são impessoais."),
("Os registros que a equipe enviaram foram validados.","Enviou concorda com equipe, não registros.")]),
(M, MM+"Geometria plana e espacial", PROM+" Q14; "+PSI+" Q13",
"""### Trapézios, áreas compostas e volume com alterações
Trapézio tem bases paralelas; sua área é (B+b)×h/2. A altura é perpendicular às bases. Divida figuras compostas em formas simples e some ou subtraia áreas sem contar duas vezes a mesma região. Área usa unidades quadradas; volume, cúbicas.

**Exemplo resolvido:** uma área trapezoidal de bases 12 m e 8 m, altura 5 m, tem A=(12+8)×5/2=50 m². Se 6 m² forem ocupados por um canteiro, sobram 44 m²; a R$ 35/m², o custo é R$ 1.540.

**Volume:** um tanque 5×4×2 m tem 40 m³. Ao aumentar comprimento em 10%, reduzir largura em 25% e dobrar altura, use 40×1,10×0,75×2=66 m³. Não some os percentuais: as três dimensões são multiplicadas. 1 m³ corresponde a 1.000 litros.""",
"Um depósito trapezoidal tem bases 16 m e 10 m, altura 6 m. Retirando 8 m² para instalações, qual o custo do piso restante a R$ 40/m²?",
[("R$ 2.800.","Área 26×6/2=78; 78−8=70; 70×40=2.800."),
("R$ 3.120.","Calculou a área total, mas não retirou os 8 m²."),
("R$ 5.920.","Esqueceu a divisão por 2 no trapézio: (156−8)×40."),
("R$ 400.","Usou a diferença das bases: (16−10)×6/2=18; (18−8)×40=400.")]),
(M, MM+"Geometria analítica", PROM+" Q18/Q20",
"""### Distância, centro, raio e equação
Desenhe mentalmente o deslocamento: horizontal Δx, vertical Δy. Distância = √(Δx²+Δy²). Uma circunferência reúne pontos à distância constante r de um centro (h,k), por isso (x−h)²+(y−k)²=r². Se a equação já aparece reduzida, inverta o sinal que acompanha x e y dentro dos parênteses para recuperar o centro e extraia a raiz do lado direito.

**Exemplo:** (x+3)²+(y−4)²=25 tem centro (−3,4) e raio 5. Um ponto (0,8) pertence à circunferência porque 3²+4²=25. O centro não é (3,−4) e o raio não é 25.""",
"Um radar está centrado em (−2,5) e cobre até 6 unidades de distância. Qual equação descreve a fronteira circular?",
[("(x+2)²+(y−5)²=36.","Subtrai-se a coordenada do centro e eleva-se o raio ao quadrado."),
("(x−2)²+(y+5)²=36.","Os sinais internos foram invertidos em relação ao centro."),
("(x+2)²+(y−5)²=6.","O lado direito exige r², que vale 36."),
("(x+2)²+(y−5)²=12.","Dobrar o raio dá o diâmetro, não r².")]),
(M, MM+"Função do 2º grau", PROM+" Q19; "+UFJ+" Q17",
"""### Vértice, raízes e decisão econômica
Em f(x)=ax²+bx+c, a determina concavidade. Encontre o x do vértice por −b/(2a); substitua para obter y. Raízes resolvem f(x)=0, enquanto o vértice é o ponto de máximo/mínimo, e o intercepto vertical é c. Se x é quantidade física, respeite valores possíveis e inteiros quando necessário.

**Exemplo:** L(x)=−2x²+40x−150. Completando quadrados, L=−2(x−10)²+50. O máximo é 50 em x=10; raízes 5 e 15, concavidade para baixo. A função é positiva entre essas raízes. Julgue cada afirmativa separadamente antes de procurar a combinação nas alternativas.""",
"Para L(x)=−x²+24x−80, avalie: I. O máximo ocorre em x=12. II. O lucro máximo é 64. III. As raízes são 4 e 20. IV. A parábola abre para cima. Quais estão corretas?",
[("I, II e III.","Vértice (12,64); raízes 4 e 20; coeficiente líder negativo."),
("I e IV.","IV é falsa; II e III também são verdadeiras."),
("II e III apenas.","I também é verdadeira: −24/(−2)=12."),
("I, II, III e IV.","IV é falsa porque a=−1.")]),
(M, MM+"Progressões aritmética e geométrica", PROM+" Q15",
"""### Dois termos conhecidos, soma e razão
Em PA, a_n=a_1+(n−1)r e S_n=n(a_1+a_n)/2. Com dois termos conhecidos, divida a diferença dos termos pela diferença dos índices. Em PG, a_n=a_1 q^(n−1); de a_2 e a_5, a_5/a_2=q³ quando a_2≠0. Cuidado com razão negativa e sinais alternados.

**Exemplo:** a_4=17 e a_9=37. A razão é (37−17)/(9−4)=4; a_1=17−3×4=5. a_12=49 e S_12=12×(5+49)/2=324. Não use 9−1 como divisor se o primeiro termo informado é a_4.""",
"Uma PA de chamados tem a_3=11 e a_8=31. Julgue I. r=4; II. a_1=3; III. S_8=136; IV. a_10=39. Qual conjunto é verdadeiro?",
[("I, II, III e IV.","r=20/5=4; a_1=3; soma 8×34/2=136; a_10=3+36=39."),
("I e II apenas.","A soma e o décimo termo também estão corretos."),
("I, III e IV apenas.","a_1=11−8=3, logo II é verdadeira."),
("II e III apenas.","As afirmações sobre razão e décimo termo são verdadeiras.")]),
(M, MM+"Regra de três simples e composta", PROM+" Q12; "+PSI+" Q12",
"""### Produtividade com quatro grandezas
Em trabalho de ritmo constante, produção = quantidade de trabalhadores × horas por dia × dias × taxa por trabalhador-hora. Calcule a taxa primeiro para evitar inversões. Se procurar tempo, divida a produção desejada pela capacidade diária.

**Exemplo:** 4 equipes trabalham 5 h/dia por 6 dias e fabricam 360 peças. Total 120 equipe-horas, taxa 3 peças/h. Com 6 equipes, 4 h/dia e 5 dias, a produção é 6×4×5×3=360. Se o objetivo fosse dobrar o resultado mantendo demais condições, seria necessário dobrar capacidade ou tempo. A regra exige produtividade constante e recursos suficientes.""",
"Se 5 máquinas funcionam 6 h/dia por 8 dias e fazem 960 unidades, quantas serão feitas por 8 máquinas, 5 h/dia por 6 dias?",
[("960 unidades.","Taxa=960/(5×6×8)=4; novo total=8×5×6×4=960."),
("1.536 unidades.","Considerou apenas a mudança no número de máquinas."),
("720 unidades.","Considerou apenas a mudança na quantidade de dias."),
("1.152 unidades.","Considerou máquinas e dias, mas manteve 6 horas diárias.")]),
(M, MM+"Probabilidade", PROM+" Q17",
"""### Sorteio simultâneo, paridade e evento complementar
Sem reposição, as escolhas não são independentes. Para sortear simultaneamente dois de n itens distintos, conte C(n,2) pares sem ordem. O produto de dois inteiros é ímpar somente se ambos são ímpares; use o complemento para obter produto par. Para uma soma par, os dois números devem ter a mesma paridade, não necessariamente ambos pares.

**Exemplo:** sorteio de dois cartões de 1 a 8. Há 28 pares. Quatro cartões ímpares geram C(4,2)=6 pares de produto ímpar; chance de produto par = 1−6/28=11/14. Para soma par, some C(4,2)+C(4,2)=12 e divida por 28: 3/7. Diferencie produto de soma.""",
"Dois cartões distintos numerados de 1 a 9 são sorteados simultaneamente. Qual a chance de o produto ser par?",
[("13/18.","Há 36 pares totais, 10 pares de ímpares; 26/36=13/18."),
("5/18.","É a probabilidade complementar, produto ímpar."),
("4/9.","Probabilidade de um único cartão ser par, não de um par."),
("1/2.","A paridade do produto não tem resultados equiprováveis nessas condições.")]),
(M, MM+"Conjuntos: pertinência, inclusão e operações", PROM+" Q11; "+PSI+" Q16",
"""### Diagramas com quem não pertence a nenhum conjunto
Em universo de N pessoas, a quantidade em pelo menos um dos conjuntos é N menos os que estão fora dos dois. Use |A∩B|=|A|+|B|−|A∪B|. Só A = |A|−interseção, só B = |B|−interseção. Em três conjuntos, some os tamanhos, subtraia as interseções aos pares e adicione a tripla novamente.

**Exemplo:** 80 funcionários, 40 sabem SQL, 35 sabem Linux, 20 não sabem nenhum. União=60, interseção=15, só SQL=25, só Linux=20. Confira 25+15+20+20=80. Não confunda “pelo menos um” com “exatamente um”.""",
"Em 90 servidores, 52 fizeram curso A, 39 fizeram B e 17 não fizeram nenhum. Quantos fizeram exatamente um dos cursos?",
[("55.","União=73, interseção=18; exatamente um=73−18=55."),
("73.","Inclui quem fez os dois cursos."),
("18.","É a interseção, não a quantidade exclusiva."),
("91.","Soma dos tamanhos dos conjuntos, contando a interseção duas vezes.")]),
(M, "Porcentagem · Razões, taxas e percentuais sucessivos", CRM+" Q10; "+PROM+" Q14",
"""### Mudança de base e fatores sucessivos
Aumento de p% multiplica por 1+p/100; desconto multiplica por 1−p/100. Em etapas sucessivas, multiplique os fatores. Aumentar e depois reduzir a mesma porcentagem não restaura o valor inicial: após +25% e −25%, fator 1,25×0,75=0,9375, queda de 6,25%. Para retornar de 125 a 100, o desconto precisa ser 20% sobre 125.

**Exemplo:** um orçamento de R$ 800 aumenta 15% e depois recebe desconto de 10%: 800×1,15×0,90=828. Variação líquida +3,5%; não some +15−10=+5 porque as bases são diferentes.""",
"Uma capacidade de 500 GB aumenta 20% e depois cai 10%. Qual variação líquida?",
[("+8%.","500×1,20×0,90=540, aumento de 40/500=8%."),
("+10%.","Somar percentuais ignora a mudança de base."),
("−8%.","O valor final é maior que o inicial."),
("+30%.","Somou módulos de variações em sentidos diferentes.")]),
(M, MM+"Lógica dedutiva, argumentativa e quantitativa", CRM+" Q6/Q9; "+PSI+" Q14",
"""### Corrente de implicações e ordenação parcial
Se P→Q e Q→R, conclui-se P→R. A contrapositiva de P→R é ¬R→¬P. A recíproca não decorre automaticamente. Para ordenação, desenhe setas: A antes de B; B antes de C implica A antes de C. Se D não está relacionado a esses três, sua posição não pode ser deduzida.

**Exemplo:** Ana atende antes de Beto, e Beto antes de Carla. Davi atende antes de Carla. Ana e Davi podem aparecer em qualquer ordem entre si; ambos precisam anteceder Carla. Para refutar uma relação supostamente necessária, construa uma ordem possível que a contradiga.""",
"Se a aprovação implica publicação e a publicação implica arquivamento, qual afirmação resulta necessariamente?",
[("Se não houve arquivamento, não houve aprovação.","Contrapositiva da cadeia aprovação→publicação→arquivamento."),
("Se houve arquivamento, houve aprovação.","É a recíproca; pode haver outras causas de arquivamento."),
("Se não houve aprovação, não houve publicação.","Nega antecedente e tenta negar consequente sem justificativa."),
("A publicação requer necessariamente aprovação.","A primeira premissa não afirma que aprovação é a única causa de publicação.")]),
(M, MM+"Sequências lógicas de números, letras e figuras", PROM+" Q16",
"""### Regularidades intercaladas
Quando uma sequência não tem diferença constante, escreva primeira e segunda diferenças. Se os saltos alternam, separe posições pares e ímpares. Nas letras, atribua A=1 até Z=26, examine o padrão numérico e converta novamente. Não presuma retorno ao início do alfabeto sem enunciado ou padrão que sustente isso.

**Exemplo:** C, F, H, K, M corresponde a 3,6,8,11,13. Saltos +3,+2,+3,+2; próximo +3, posição 16=P. Em números 2,10,4,20,6,30, a série ímpar cresce de 2 e a par cresce de 10; depois vem 8. O padrão descrito deve explicar todos os termos.""",
"Uma sequência usa posições alfabéticas 2,6,9,13,16,20. Mantido o padrão de saltos alternados, qual a próxima posição?",
[("23.","Os incrementos são +4,+3,+4,+3,+4; próximo +3."),
("24.","Repetiu o último incremento em lugar de alternar."),
("21.","Não corresponde a nenhum dos dois saltos."),
("26.","Somou dois incrementos de uma vez.")]),
]
ROWS += [
(G, GG+"Sociedade: educação e indicadores sociais", PROM+" Q24",
"""### Reforma do ensino médio e interpretação de indicadores
A reforma da Lei 14.945/2024 ampliou a formação geral básica no ensino médio regular de 1.800 para 2.400 horas e reduziu o mínimo dos itinerários de 1.200 para 600 horas, dentro do total de 3.000. Há regras próprias para formação técnica e profissional; não generalize a distribuição do regular a todas as modalidades. Formação geral básica organiza conhecimentos comuns; itinerários permitem aprofundamento. O Ideb combina desempenho e fluxo escolar; o Censo Escolar reúne informações educacionais e não é uma prova única de aprendizagem.

**Exemplo:** uma taxa de conclusão de 85% não significa que 85% dos estudantes atingiram proficiência adequada. Separe acesso, permanência, aprendizagem e conclusão. Confira o [panorama do MEC de julho/2024](https://www.gov.br/mec/pt-br/centrais-de-conteudo/infograficos/politica-nacional-do-ensino-medio/politica-nacional-ensino-medio-bra-jul-24.pdf) e a legislação vigente antes da prova.""",
"Considerando a reorganização do ensino médio regular pela Lei 14.945/2024, qual comparação está correta?",
[("A formação geral básica foi ampliada para 2.400 horas, mantendo-se espaço para itinerários.","Corresponde à composição regular divulgada pelo MEC; itinerários não foram extintos."),
("Toda formação geral básica foi substituída por cursos técnicos.","A formação comum permanece e há modalidades próprias."),
("O total regular caiu para 1.800 horas.","Esse valor corresponde à antiga parcela comum, não ao total regular."),
("Itinerários têm 2.400 horas e formação geral 600.","A relação foi invertida.")]),
(G, GG+"Arte, literatura e patrimônio cultural", PROM+" Q29",
"""### Cultura brasileira: Modernismo e Tropicalismo
O Modernismo questionou padrões acadêmicos e discutiu identidade e linguagem brasileiras; a Semana de Arte Moderna de 1922, em São Paulo, é um marco. O Tropicalismo (especialmente 1967–1968) renovou a linguagem cultural ao aproximar música popular, experimentação, referências internacionais e cultura de massa. Caetano Veloso, Gilberto Gil, Gal Costa e Os Mutantes são nomes ligados à música tropicalista. O movimento não foi apenas musical: conversou com outras artes e debates do período. Não confunda as duas épocas.

**Como estudar:** construa fichas com período, contexto, características e exemplos de artistas. Em uma questão, uma alternativa pode mencionar tradição brasileira corretamente, mas falhar ao excluir a experimentação e influências estrangeiras. Fonte educacional: [Prefeitura de Goiânia — contracultura e Tropicalismo](https://sme.goiania.go.gov.br/conexaoescola/eaja/historia-contracultura/).""",
"Qual associação entre movimento cultural e característica é adequada?",
[("Tropicalismo: diálogo entre repertórios brasileiros, influências internacionais e experimentação.","O movimento combinou linguagens e questionou fronteiras culturais."),
("Tropicalismo: rejeição integral da guitarra elétrica e da cultura de massa.","Esses elementos fizeram parte do debate e da experimentação do movimento."),
("Semana de 1922: festival tropicalista da década de 1960.","Confunde o marco modernista com movimento posterior."),
("Modernismo: retorno obrigatório aos modelos acadêmicos tradicionais.","O Modernismo procurou romper com convenções, não impor sua restauração.")]),
(G, GG+"Meio ambiente: desenvolvimento sustentável", PROM+" Q26",
"""### Amazônia, bioeconomia e desenvolvimento
Bioeconomia utiliza recursos biológicos, conhecimento e inovação para produzir bens e serviços de forma sustentável. Uma cadeia de frutos nativos pode preservar a floresta e gerar renda local, mas precisa de rastreabilidade, manejo, inclusão e viabilidade econômica. Bioeconomia não significa explorar recursos sem limites nem proibir toda atividade produtiva.

**Marco histórico:** Decreto 12.044/2024 criou a Estratégia Nacional de Bioeconomia. Ela relaciona conservação, inovação, trabalho e renda. Mitigação reduz fontes de emissões ou amplia remoções; adaptação reduz vulnerabilidade a impactos. Restauração florestal pode contribuir para mitigação e resiliência. Não confunda expansão do desmatamento com proteção do clima. Referência: [MMA, Estratégia Nacional de Bioeconomia](https://www.gov.br/mma/pt-br/composicao/sbc/dpeb/estrategia-nacional-de-bioeconomia/estrategia-nacional-de-bioeconomia).""",
"Uma cooperativa desenvolve produtos da biodiversidade, mantém cobertura vegetal e remunera produtores locais. Qual conceito melhor descreve o objetivo?",
[("Bioeconomia sustentável, com geração de renda e conservação.","Articula atividade econômica a uso responsável de recursos biológicos."),
("Expansão predatória da fronteira agrícola.","O caso descreve preservação da cobertura vegetal."),
("Descarbonização exclusivamente industrial e sem vínculo social.","O projeto envolve biodiversidade e produtores locais."),
("Impossibilidade de conciliar produção e conservação.","O exemplo demonstra que essas dimensões podem ser articuladas.")]),
(G, GG+"Energia: matriz elétrica e matriz energética", PROM+" Q27",
"""### Transição energética, armazenamento e segurança do fornecimento
Transição energética é transformação no modo de produzir, distribuir e consumir energia. Tecnologias de menor emissão, eficiência, redes modernas, armazenamento e integração de fontes fazem parte do processo. A geração solar e eólica varia com condições naturais; armazenamento, gestão de demanda e fontes complementares auxiliam o equilíbrio do sistema. Uma matriz elétrica com ampla renovabilidade não torna automaticamente todo transporte renovável.

**Exemplo:** município introduz lâmpadas eficientes e geração solar na prefeitura. Eficiência reduz consumo; solar diversifica a geração. Baterias ajudam a deslocar energia entre horários, mas não são fontes primárias. Compare custos, emissões, confiabilidade e impactos. Consulte o [Balanço Energético Nacional da EPE](https://www.epe.gov.br/pt/publicacoes-dados-abertos/publicacoes/Balanco-Energetico-Nacional-BEN).""",
"Qual ação exemplifica um desafio típico da transição energética?",
[("Integrar fontes variáveis com armazenamento, gestão de demanda e rede adequada.","A variabilidade exige equilíbrio e planejamento da oferta e do consumo."),
("Supor que toda geração renovável entrega potência constante.","Eólica e solar variam; a garantia de atendimento depende do sistema."),
("Tratar eficiência como irrelevante diante da expansão de geração.","Reduzir desperdícios e demanda é parte da transição."),
("Confundir uma bateria com a fonte primária de energia.","Bateria armazena energia produzida anteriormente.")]),
(G, GG+"Tecnologia: transformação digital de serviços", PROM+" Q28",
"""### Agricultura de precisão, IA e inovação
Agricultura de precisão reconhece que diferentes partes de uma lavoura podem requerer manejo diferente. Sensores, imagens de satélite, GPS e drones ajudam a mapear variações e tomar decisões localizadas. O dado coletado não garante sozinho produtividade; depende de calibração, conectividade, análise e uso adequado. Drones podem acessar áreas difíceis e monitorar a saúde da vegetação, sem substituir toda operação terrestre. IA pode classificar padrões, mas precisa de qualidade de dados, validação e supervisão.

**Exemplo:** imagens apontam manchas de baixa vegetação. O produtor verifica em campo a causa antes de decidir intervenção; não assume que toda mancha é praga. A aplicação localizada pode reduzir desperdício. Fonte: [Embrapa — automação e agricultura de precisão](https://www.embrapa.br/pt/tema-automacao-e-agricultura-de-precisao/perguntas-e-respostas).""",
"Qual benefício é plausível do monitoramento agrícola por drones?",
[("Mapear variações na lavoura para orientar intervenções localizadas.","Imagens ajudam a identificar diferenças espaciais, sujeitas a validação."),
("Garantir produtividade uniforme sem inspeção.","O mapa não elimina diferenças naturais nem a necessidade de diagnóstico."),
("Eliminar a necessidade de qualquer trator.","Drones e máquinas terrestres têm finalidades complementares."),
("Provar automaticamente que toda planta com estresse tem a mesma doença.","A imagem é um indício; diversas causas podem produzir sinais semelhantes.")]),
(G, GG+"Birigui: economia regional e trabalho", BIR+" G1 (município/região); "+PROM+" Q30",
"""### História econômica local e relações de trabalho
Birigui fica no noroeste paulista; a história municipal registra criação do município em 8 de dezembro de 1921, expansão agrícola/cafeeira e desenvolvimento posterior da indústria de calçados infantis. Esse polo envolve fabricantes, fornecedores, logística, serviços e formação profissional. Não reduza a economia local a um único indicador; emprego formal, produção, renda e exportações medem aspectos diferentes.

**Atualidade com contexto:** a discussão nacional de jornada semanal e descanso apareceu em Promissão. Estude diferença entre proposta legislativa, aprovação em etapas e norma vigente; a PEC 221/2019 foi aprovada na Câmara dos Deputados em dois turnos em 2026 (fonte da Câmara), mas o status final deve ser consultado antes da prova, sem presumir promulgação. Fontes: [História municipal](https://www.birigui.sp.gov.br/pagina/view/1/acessibilidade), [tramitação PEC 221/2019](https://www.camara.leg.br/proposicoesWeb/fichadetramitacao/?idProposicao=2233802).""",
"Qual leitura relaciona adequadamente a economia de Birigui e o mercado de trabalho?",
[("O polo de calçados infantis estimula também atividades de fornecedores e serviços, sem definir sozinho toda a economia municipal.","Cadeias produtivas geram atividades relacionadas e coexistem com outros setores."),
("A cidade foi criada em 2021 e não possuía atividade agrícola anterior.","O histórico da prefeitura registra criação em 1921 e desenvolvimento agrícola."),
("PIB per capita representa exatamente o salário de cada trabalhador do polo.","PIB por habitante mede produção média, não remuneração individual."),
("A aprovação de uma PEC em uma única Casa do Congresso garante sua vigência imediata.","A etapa de aprovação deve ser distinguida do encerramento do processo constitucional.")]),
(G, GG+"Birigui: população e indicadores municipais", BIR+" G1; "+PROM+" Q21",
"""### Urbanização, território e desigualdade
A proximidade geográfica entre bairros não garante iguais condições urbanas. Segregação socioespacial é separação ou concentração desigual de grupos e recursos no espaço, relacionada à moradia, renda, infraestrutura e mobilidade. Em Birigui ou qualquer município, avalie acesso a transporte, saneamento, educação e saúde, sem inferir condições individuais apenas pela média municipal.

**Exemplo fictício:** dois bairros têm 10 mil moradores; um possui rede de esgoto para 95% dos domicílios e outro para 50%. A população igual não implica infraestrutura equivalente, e os percentuais só podem ser comparados se denominador e definição coincidirem. Consulte [IBGE Cidades — Birigui](https://www.ibge.gov.br/cidades-e-estados/sp/birigui.html) para dados reais e datas de referência.""",
"Dois bairros próximos possuem grande diferença de renda, transporte e saneamento. Qual interpretação é adequada?",
[("A proximidade física não exclui desigualdade socioespacial.","Distribuição de infraestrutura e oportunidades pode ser desigual em áreas próximas."),
("A distância curta garante igualdade de acesso a serviços.","Proximidade não garante infraestrutura ou capacidade de acesso."),
("A média municipal elimina diferenças entre bairros.","A média pode ocultar desigualdades."),
("A desigualdade só existe quando bairros pertencem a municípios diferentes.","O fenômeno também pode ocorrer dentro do mesmo município.")]),
(G, GG+"Economia: inflação e custo de vida", PROM+" Q23",
"""### Inflação, câmbio, tarifas e comércio exterior
Câmbio relaciona preços entre moedas. Mantidos preço externo e demais custos, a depreciação do real frente ao dólar encarece o valor em reais de uma importação; pode favorecer receitas exportadoras convertidas em reais, mas insumos importados e outros fatores também importam. Tarifa de importação é tributo sobre entrada de determinados bens, não taxa de câmbio. Balança comercial compara exportações e importações de bens.

**Exemplo hipotético:** um equipamento custa US$ 100. Com dólar de R$ 5,00 custa R$ 500 antes dos demais encargos; a R$ 5,50 custa R$ 550. O aumento cambial não implica obrigatoriamente aumento idêntico no preço ao consumidor: estoques, custos e contratos influenciam o repasse. Em notícias, observe o período e a unidade, evitando confundir desvalorização de moeda com inflação geral.""",
"Se o preço internacional de um componente permanece fixo em dólares, e o real perde valor frente ao dólar, o que tende a ocorrer, mantidos os demais fatores?",
[("O custo do componente importado em reais aumenta.","São necessários mais reais para a mesma quantidade de dólares."),
("O custo em reais necessariamente diminui.","A direção do efeito cambial foi invertida."),
("A inflação nacional necessariamente aumenta na mesma proporção.","O impacto agregado depende de peso, repasse e outros preços."),
("A alíquota de importação se altera automaticamente.","Tarifas são definidas por regras próprias, não pelo câmbio automaticamente.")]),
(G, GG+"Segurança pública e cidadania", PROM+" Q25",
"""### Avaliação de políticas: fontes de dados e métodos
Pesquisa bibliográfica analisa trabalhos publicados (livros, artigos, relatórios), enquanto pesquisa de campo coleta informações diretamente com observação, entrevistas ou questionários. Dados administrativos registram ocorrências de serviços; podem sofrer mudanças de registro, cobertura e subnotificação. Diferencie números absolutos e taxas por população; correlação não prova causalidade.

**Exemplo:** a equipe compara relatórios publicados sobre iluminação pública e segurança; essa fase é bibliográfica. Depois entrevista moradores, gerando dados primários de campo. Se os registros aumentarem após melhoria da notificação, não conclua automaticamente que os eventos reais aumentaram na mesma proporção.""",
"Uma pesquisa compara artigos e relatórios públicos já existentes, sem entrevistar moradores. Qual metodologia predomina?",
[("Pesquisa bibliográfica/documental sobre fontes secundárias.","A equipe analisa material preexistente; não coleta diretamente relatos de participantes."),
("Experimento controlado.","Não houve intervenção com controle de variáveis."),
("Entrevista de campo.","Nenhuma entrevista foi realizada."),
("Observação participativa.","Não houve participação direta no ambiente estudado.")]),
(G, GG+"Relações internacionais: ONU e organismos multilaterais", PROM+" Q26; "+BIR+" G1",
"""### Acordos multilaterais e ação nacional
ONU é organização internacional; OMC trata de regras e disputas comerciais multilaterais; OMS atua na cooperação em saúde; o Mercosul é bloco de integração regional. O Acordo de Paris (2015) organiza cooperação climática, com contribuições nacionais e acompanhamento coletivo. A implementação depende de políticas e capacidades internas: uma conferência não substitui legislação, orçamento e execução.

**Exemplo:** um país anuncia meta climática e desenvolve programas de energia e uso do solo. A meta internacional orienta políticas; seu anúncio não comprova cumprimento. Em questão, separe organização, competência, instrumento, compromisso e execução. Não confunda ONU com governo supranacional que administra todos os municípios.""",
"Qual associação entre compromisso multilateral e execução doméstica é correta?",
[("Metas climáticas internacionais podem orientar políticas nacionais, cuja implementação deve ser acompanhada.","A cooperação internacional não substitui medidas internas e verificação de resultados."),
("A assinatura de um acordo comprova que todas as metas já foram cumpridas.","Compromisso anunciado não é evidência de execução."),
("A OMS estabelece todas as tarifas aduaneiras mundiais.","Comércio multilateral é área da OMC, não da OMS."),
("O Mercosul é órgão municipal de fiscalização ambiental.","É um processo de integração regional entre países.")]),
(G, GG+"Política: Executivo, Legislativo e Judiciário", BIR+" G1; "+PSI+" Conhecimentos Gerais",
"""### Funções típicas, controle e níveis de governo
Executivo administra e executa políticas; Legislativo legisla e fiscaliza; Judiciário soluciona conflitos e controla juridicamente atos nos limites de suas competências. Existem funções atípicas: por exemplo, Legislativo administra sua própria estrutura. No município, prefeitura e câmara integram os poderes locais; não existe Poder Judiciário municipal próprio. Tribunal de Justiça estadual pode julgar questões que envolvem município.

**Exemplo:** câmara solicita informações sobre execução de contrato; exerce fiscalização. Prefeitura organiza prestação do serviço; exerce administração. Um juiz aprecia disputa sobre legalidade de ato; exerce jurisdição. Separe fiscalização política, controle administrativo e controle judicial.""",
"Uma câmara municipal solicita informações sobre execução de despesas da prefeitura. Qual função exerce tipicamente?",
[("Fiscalização legislativa.","A função de controle é típica do Legislativo."),
("Jurisdição judicial.","Câmara não é órgão judiciário."),
("Execução direta do contrato da prefeitura.","A prestação administrativa cabe ao Executivo nos termos aplicáveis."),
("Política monetária.","É atribuição nacional distinta do controle legislativo local.")]),
(G, GG+"Notícias e checagem de fontes", BIR+" G1; "+PROM+" Q24/Q30",
"""### Atualidades: separar evento, data e status
Ao estudar uma notícia, registre data de publicação, data do evento, instituição responsável, alcance e situação. Leia a fonte primária quando houver: texto legal publicado, indicador oficial, documento de organismo internacional ou página de tramitação. Uma proposta discutida não equivale a uma lei vigente; um dado de 2025 publicado em 2026 continua referente a 2025.

**Rotina semanal:** selecione fatos de política, economia, sociedade, tecnologia, ambiente, energia, cultura e da região de Birigui; responda o que mudou, por que importa e o que NÃO significa. Reconsulte fontes próximas da prova. Não cole manchetes desacompanhadas de contexto nem trate lista de notícias como previsão do exame.""",
"Um portal publica em 2026 dados escolares coletados em 2025. Qual informação deve constar na ficha de estudo?",
[("Ano de referência 2025 e publicação 2026, com fonte e definição do indicador.","Distinguir os dois períodos permite comparações corretas."),
("Ano-base 2026, pois é o ano em que o portal foi lido.","O ano de leitura não muda o período dos dados."),
("Somente o número, sem unidade ou fonte.","A falta de contexto impede verificar a informação."),
("A afirmação de que o número permanecerá igual em 2027.","Não há garantia de que o indicador não se alterará.")]),
]
