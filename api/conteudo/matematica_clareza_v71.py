"""V71: revisão didática dos 50 tópicos de Matemática e Lógica, com cálculos e comparações explícitos. Preserva exercícios e histórico."""
from db import tx,now
KEY="content_birigui_matematica_clareza_v71"
PATCHES=[
  {
    "title": "Proposições e implicação",
    "old": "No dia a dia, fazemos perguntas, damos ordens e afirmamos fatos. A lógica de concursos começa identificando quais frases podem ser classificadas como **verdadeiras ou falsas**. Chamamos essas frases declarativas de **proposições**.",
    "new": "Uma proposição é uma frase declarativa à qual se pode atribuir V (verdadeiro) ou F (falso). O fato de não sabermos a resposta ainda não impede que seja proposição.\n\n| Enunciado | Classificação |\n|---|---|\n| 2 + 3 = 5 | Proposição verdadeira |\n| 8 é ímpar | Proposição falsa |\n| x + 2 = 5 | Sentença aberta, depende de x |\n| Feche a porta! | Ordem, não proposição |\n\nChame as proposições simples de P e Q. Use ¬ para negar, ∧ para exigir ambas, ∨ para aceitar pelo menos uma e → para a condição. A primeira tarefa é traduzir o enunciado, antes de calcular valores."
  },
  {
    "title": "Tabelas-verdade e conectivos",
    "old": "Imagine duas afirmações: `P` = 'A rede funciona' e `Q` = 'O sistema responde'. Uma **proposição** é frase declarativa que pode ser verdadeira ou falsa. A lógica estuda como combinar proposições e determinar o valor resultante. **Conectivo lógico** é operador que forma nova proposição a partir de outras: `¬` significa não; `∧`, e; `∨`, ou; `→`, se... então; `↔`, se e somente se. A **tabela-verdade** enumera todas as combinações possíveis dos valores das proposições simples.",
    "new": "P representa “a rede funciona” e Q representa “o sistema responde”. Cada uma tem dois valores possíveis. Com duas proposições, há 2² = 4 linhas; com três, 2³ = 8.\n\n| Símbolo | Pergunta para decidir o valor |\n|---|---|\n| ¬P | P é falsa? |\n| P ∧ Q | Ambas são verdadeiras? |\n| P ∨ Q | Pelo menos uma é verdadeira? |\n| P → Q | É falso apenas se P é V e Q é F |\n| P ↔ Q | Os valores são iguais? |\n\nA tabela completa a seguir permite conferir essas regras linha por linha. Primeiro escreva as combinações, depois calcule as colunas intermediárias."
  },
  {
    "title": "Implicação e contrapositiva",
    "old": "A regra diz: '**Se** o cadastro está aprovado, **então** ele pode ser emitido'. A frase é uma **condicional**, que relaciona antecedente P e consequente Q. Ela promete que, sempre que P ocorrer, Q também ocorrerá. Não afirma que P é a única maneira de Q ocorrer. A **recíproca** troca a ordem: Q→P; a **inversa** nega ambos: ¬P→¬Q; a **contrapositiva** inverte e nega: ¬Q→¬P. As quatro expressões parecem semelhantes, mas não possuem necessariamente o mesmo valor lógico.",
    "new": "Imagine a regra “Se é quadrado, então é retângulo”. Ela não diz que todo retângulo é quadrado. Um retângulo de lados 2 e 3 refuta a recíproca.\n\n| Forma | Expressão | Relação |\n|---|---|---|\n| Original | P → Q | Condicional |\n| Recíproca | Q → P | Não equivalente em geral |\n| Inversa | ¬P → ¬Q | Não equivalente em geral |\n| Contrapositiva | ¬Q → ¬P | Equivalente |\n| Negação | P ∧ ¬Q | Caso de falha |\n\nP é condição suficiente para Q; Q é necessária para P. Não inverta o sentido sem uma premissa adicional."
  },
  {
    "title": "Quantificadores e negação",
    "old": "Considere duas frases: **'Todos os servidores têm backup'** e **'Algum servidor tem backup'**. A primeira afirma uma condição sobre cada elemento do conjunto considerado; a segunda afirma que existe pelo menos um elemento que atende à condição. Em lógica, usamos símbolos como **∀** (para todo) e **∃** (existe).",
    "new": "Quantificar é dizer a quantos elementos uma afirmação se aplica. Considere cinco servidores, dos quais quatro têm backup e um não tem.\n\n| Frase | Valor |\n|---|---|\n| Todos têm backup | F |\n| Algum tem backup | V |\n| Algum não tem backup | V |\n| Nenhum tem backup | F |\n\nNegar “todos” exige apenas um contraexemplo. Negar “algum” exige que nenhum satisfaça a propriedade. O quantificador ∀ significa para todo e ∃ significa existe pelo menos um. Preserve o universo ao negar."
  },
  {
    "title": "Proposições, implicação e equivalências (aprofundamento)",
    "old": "Duas frases podem usar palavras diferentes e ser verdadeiras exatamente nas mesmas situações. Chamamos isso de **equivalência lógica**: duas fórmulas têm o mesmo valor para toda atribuição de verdadeiro/falso. Exemplo: 'Se tem autorização, então acessa' e 'Se não acessa, então não tem autorização' representam P→Q e ¬Q→¬P, a **contrapositiva**. Elas têm os mesmos valores numa tabela, mas a **recíproca** Q→P não possui essa garantia.",
    "new": "Equivalência lógica exige igualdade em TODAS as linhas, não apenas em um exemplo favorável.\n\n| P | Q | P → Q | ¬P ∨ Q | Q → P |\n|---|---|---|---|---|\n| V | V | V | V | V |\n| V | F | F | F | V |\n| F | V | V | V | F |\n| F | F | V | V | V |\n\nAs duas primeiras fórmulas têm colunas iguais; a recíproca difere. Uma única linha diferente basta para refutar equivalência. Use a tabela como verificação quando houver dúvida sobre uma transformação algébrica."
  },
  {
    "title": "Condicional, contrapartida e contrapositiva",
    "old": "Uma regra afirma: 'Se a senha é válida, então o acesso é concedido'. É tentador concluir 'Se o acesso foi concedido, a senha é válida', mas isso inverte a frase e pode ser falso quando há outras formas de acesso. Em lógica, `P→Q` é a **condicional**; `Q→P` é a **recíproca** e não é equivalente em geral. A **contrapositiva** `¬Q→¬P` é equivalente à original. Identificar essas formas impede responder questões apenas por semelhança verbal.",
    "new": "P significa “senha válida” e Q significa “acesso concedido”. Uma condição P → Q é violada apenas quando a senha é válida e o acesso não é concedido. Ela não informa, sozinha, se existem outros meios de acesso.\n\nPara resolver alternativas, separe dois pedidos: **equivalência** mantém a regra; **negação** descreve seu descumprimento. A contrapositiva ¬Q → ¬P mantém os valores da regra. A negação P ∧ ¬Q troca o valor de cada linha. A tabela comparativa a seguir demonstra as diferenças."
  },
  {
    "title": "Leis de De Morgan e negação",
    "old": "Uma política exige 'O funcionário possui senha **e** MFA'. Para negar a condição, basta que **uma das duas exigências falhe**. A negação não exige as duas falhas juntas. Chamamos **Leis de De Morgan** às equivalências `¬(P∧Q) ≡ ¬P∨¬Q` e `¬(P∨Q) ≡ ¬P∧¬Q`. O primeiro caso diz 'não são ambas verdadeiras'; o segundo, 'nenhuma das duas é verdadeira'. Elas são regras sobre valores de verdade, não apenas troca mecânica de palavras.",
    "new": "Imagine a exigência de apresentar documento E certificado. Se falta qualquer um deles, a exigência completa não foi satisfeita.\n\nNegar “P e Q” não significa negar ambos obrigatoriamente. Já negar “P ou Q”, em sentido inclusivo, exige que ambos falhem.\n\nMétodo: escreva a expressão entre parênteses, coloque a negação diante dela, distribua a negação aos termos e troque ∧ por ∨ ou vice-versa. Aplique aos quantificadores conforme a estrutura. Use o exemplo seguinte para verificar a regra."
  },
  {
    "title": "Conjuntos e inclusão-exclusão",
    "old": "Imagine 40 candidatos a concursos: 24 estudam Redes, 19 estudam Banco de Dados e alguns estudam ambas as matérias. Se somarmos 24 + 19, podemos contar uma mesma pessoa duas vezes. Para entender essa sobreposição, usamos **conjuntos**.",
    "new": "Dos 40 candidatos, 24 estudam Redes, 19 Banco e 7 estudam ambas. A interseção faz parte dos dois totais; por isso começar pela soma 24 + 19 conta sete pessoas duas vezes.\n\nDesenhe mentalmente dois círculos sobrepostos: coloque 7 no centro, retire 7 de cada total para preencher as regiões exclusivas e use 40 para completar a região externa. União aceita qualquer um dos círculos, interseção aceita apenas o centro, diferença remove o centro. A tabela adiante fecha a contagem."
  },
  {
    "title": "Combinação e permutação",
    "old": "Uma comissão vai escolher três integrantes dentre cinco candidatos. É diferente de escolher presidente, secretário e tesoureiro entre os mesmos cinco. Na primeira situação, **quem foi escolhido** importa; a ordem não altera a equipe. Na segunda, **quem ocupa cada cargo** importa; trocar duas pessoas de função produz resultado diferente. Essa é a decisão principal em **análise combinatória**, estudo de contagem de possibilidades: identificar se ordem altera resultado antes de escolher fórmula.",
    "new": "Antes de usar fatorial, tente um exemplo pequeno: três pessoas (A, B, C) e duas vagas. Sem cargos, as duplas são AB, AC e BC. Com presidente e vice, também existem BA, CA e CB: seis resultados.\n\nTrocar a ordem alterou o resultado no segundo caso, mas não no primeiro. Por isso arranjo e combinação não têm a mesma fórmula. Permutação ordena todos os elementos. A tabela seguinte mostra como calcular quando há cinco candidatos."
  },
  {
    "title": "Análise combinatória: arranjos e combinações",
    "old": "Uma organização precisa montar uma equipe de três pessoas entre seis candidatos. Se as funções são equivalentes, trocar a ordem dos nomes não cria nova equipe; temos **combinação**. Se precisa escolher presidente, secretário e tesoureiro, trocar papéis produz resultado diferente; temos **arranjo**. Se devemos ordenar todos os seis numa fila, temos **permutação**. A primeira pergunta nunca deve ser 'qual fórmula decoro?', mas '**o que torna dois resultados diferentes?**'",
    "new": "Seis candidatos precisam ocupar três vagas. Decida primeiro se são vagas iguais ou cargos diferentes.\n\n| Caso | Cálculo |\n|---|---|\n| Três cargos distintos | 6 × 5 × 4 = 120 |\n| Equipe de três, sem cargos | 120 ÷ 3! = 20 |\n| Ordenar os seis | 6! = 720 |\n| Senha de três dígitos, repetição permitida | 10³ = 1.000 |\n\nPara a senha, admitem-se zeros iniciais. Em equipes, não se pode escolher a mesma pessoa duas vezes, salvo enunciado diferente. Dividir por 3! elimina as seis ordens de cada grupo, não seis pessoas."
  },
  {
    "title": "Oficina: Condicionais, conjuntos e seleção de candidatos",
    "old": "Um edital hipotético diz: 'Se um candidato apresenta certificado válido, então recebe pontuação adicional'. Uma pessoa que recebeu pontuação poderia tê-la obtido por outra regra; portanto a **recíproca** 'se recebeu pontuação, possui certificado' não está garantida. Essa é a diferença entre condicional P→Q e recíproca Q→P. Ao mesmo tempo, o edital pode exigir **documentos A e B** para inscrição, uma conjunção cuja falha ocorre quando pelo menos um documento falta.",
    "new": "Separe regras de habilitação e conjuntos de candidatos. Se certificado válido implica bônus, receber bônus não prova que a pessoa possui certificado; outra regra pode conceder pontos.\n\nAgora suponha que 20 pessoas apresentaram documento A, 15 apresentaram B e 10 apresentaram ambos. A exigência A E B seleciona 10. A OU B inclusivo seleciona 20 + 15 − 10 = 25. A negação de A E B inclui quem deixou de apresentar pelo menos um dos documentos.\n\nNão confunda contagem de candidatos com a verdade de uma implicação individual. Traduza as condições antes de contar."
  },
  {
    "title": "Probabilidade simples e complementar",
    "old": "Imagine uma caixa com quatro cartões do mesmo tamanho: um azul e três vermelhos. Você retira um cartão sem olhar. Se todos os cartões tiverem a mesma chance de serem escolhidos, a probabilidade de retirar o azul é **1 em 4**, ou **25%**.",
    "new": "Uma probabilidade de 25% corresponde a 1/4 ou 0,25. Em uma caixa com quatro cartões equiprováveis, um azul e três vermelhos, apenas um resultado é favorável a retirar azul.\n\n| Evento | Favoráveis | Probabilidade |\n|---|---|---|\n| Azul | 1 | 1/4 = 25% |\n| Não azul | 3 | 3/4 = 75% |\n| Azul ou vermelho | 4 | 4/4 = 100% |\n\nO complemento reúne todos os resultados fora do evento: P(não A) = 1 − P(A). A fórmula favoráveis/possíveis depende de equiprobabilidade. Não divida indiscriminadamente quando os resultados têm chances distintas."
  },
  {
    "title": "Conjuntos, probabilidade e combinatória (aprofundamento)",
    "old": "Uma turma tem 30 pessoas: 18 estudam Redes, 15 estudam Segurança, 8 estudam ambas. Quantas estudam pelo menos uma? Se somarmos 18+15, as oito pessoas que estudam ambas serão contadas duas vezes. Um **conjunto** é coleção de elementos; a **união A∪B** reúne quem está em A ou B; a **interseção A∩B** contém quem está em ambos. **Inclusão-exclusão** é a ideia de corrigir a dupla contagem.",
    "new": "Em uma turma de 30, 18 estudam Redes, 15 Segurança e 8 ambas. Comece pelo centro: só Redes = 10, só Segurança = 7, ambas = 8, nenhuma = 5.\n\n| Pergunta | Resultado |\n|---|---|\n| Pelo menos uma | 25 |\n| Exatamente uma | 17 |\n| Ambas | 8 |\n| Nenhuma | 5 |\n\nSe sortearmos um aluno uniformemente, a probabilidade de estudar exatamente uma é 17/30. Se a escolha for de dois alunos sem reposição, a contagem precisa considerar a mudança do universo. A contagem e a probabilidade usam as mesmas regiões, mas produzem grandezas diferentes."
  },
  {
    "title": "Probabilidade condicional e independência",
    "old": "Uma caixa contém duas bolas azuis e três vermelhas. Ao sortear uma bola azul e não devolvê-la, a chance de sair azul no segundo sorteio muda. **Probabilidade condicional** mede chance de evento A quando sabemos que evento B ocorreu. Escrevemos `P(A|B)` e, quando P(B)>0, calculamos `P(A∩B)/P(B)`. O símbolo `∩` representa os resultados em que A e B ocorrem, e o divisor passa a considerar apenas o universo compatível com B.",
    "new": "Probabilidade condicional muda o conjunto de referência. Em uma caixa com duas bolas azuis e três vermelhas, retirar uma azul sem devolvê-la deixa uma azul e três vermelhas.\n\nP(azul na segunda retirada, dado que saiu azul na primeira) = 1/4. Antes da primeira retirada, a chance de azul era 2/5. O conhecimento do primeiro resultado mudou a segunda chance.\n\nDefina A e B antes de escrever P(A dado B). O denominador deve corresponder ao evento informado. A demonstração adiante diferencia a chance condicional da chance de ocorrerem as duas retiradas."
  },
  {
    "title": "Oficina: Probabilidade, contagem e interpretação de risco",
    "old": "Um monitor mostra que 2% dos alertas se confirmaram como incidentes no período analisado. Isso não significa que um alerta individual seja 'sem importância' ou que a chance de um incidente futuro seja sempre exatamente 2%. **Probabilidade** depende de modelo, dados, condições e universo analisado. **Frequência observada** é proporção em amostra; pode ajudar estimar probabilidade, mas a generalização exige atenção a representatividade e mudanças no ambiente.",
    "new": "Um monitor gerou 500 alertas, dos quais 10 foram confirmados como incidentes. A frequência observada é 10 ÷ 500 = 0,02 = 2%.\n\nIsso descreve o conjunto observado; não garante a mesma chance para todo alerta futuro. Um alerta crítico pode ter consequência alta mesmo que seja pouco frequente.\n\nEm um grupo hipotético de 100 alertas de determinado tipo, 15 foram confirmados. A frequência nesse grupo é 15%, não 2%. Ao comparar resultados, examine período, tipo de alerta, método de seleção e denominador. Não confunda risco com frequência isolada."
  },
  {
    "title": "Progressões e sequências",
    "old": "Você observa números de chamados fechados por semana: 5, 8, 11, 14. O aumento é sempre de 3. Uma **sequência** é lista ordenada de termos; uma **progressão aritmética (PA)** é sequência na qual a diferença entre termos consecutivos é constante, chamada **razão r**. Em 5,8,11,14, `r=3`. A **progressão geométrica (PG)** mantém quociente constante entre termos consecutivos quando bem definido; por exemplo 2,6,18,54 tem razão 3. Não basta reconhecer números crescendo: é preciso verificar qual regra funciona.",
    "new": "Uma sequência é uma lista ordenada. Compare 5, 8, 11, 14 com 2, 6, 18, 54. Na primeira, subtraia termos vizinhos: sempre 3. Na segunda, divida termos consecutivos não nulos: sempre 3.\n\nPA adiciona uma diferença constante; PG multiplica por uma razão constante. Nem toda lista crescente pertence a uma dessas classes. A tabela seguinte mostra os valores posição a posição; repare que o termo de posição 1 não recebeu nenhum incremento."
  },
  {
    "title": "Regra de três e taxas",
    "old": "Uma máquina imprime 120 etiquetas em 3 minutos. Quantas em 5 minutos, mantendo a mesma velocidade? O problema não começa com multiplicação cruzada: começa com a pergunta **o que permanece constante?** Se a taxa é estável, mais tempo significa mais etiquetas — são grandezas **diretamente proporcionais**. Se um número maior de máquinas idênticas divide a mesma tarefa, mais máquinas podem significar menos tempo — grandezas **inversamente proporcionais** sob condições adequadas.",
    "new": "Antes de multiplicar cruzado, identifique o que permanece fixo. Se uma impressora produz 120 etiquetas em três minutos com taxa constante, cada minuto acrescenta 40 etiquetas. Mais tempo aumenta a produção proporcionalmente.\n\nSe quatro pessoas fazem um trabalho fixo em seis horas, dobrar a equipe pode reduzir o tempo pela metade, desde que produtividade e divisibilidade da tarefa sejam mantidas. A primeira situação é direta; a segunda, inversa. As tabelas seguintes mostram o que fica constante em cada caso."
  },
  {
    "title": "Equações, progressões e análise de problemas (aprofundamento)",
    "old": "Um enunciado diz 'O dobro de um número, somado a cinco, vale 29'. Muitas pessoas tentam adivinhar o número. Uma **equação** representa igualdade entre expressões envolvendo quantidade desconhecida, chamada **incógnita**. Se x é o número procurado, 'dobro' significa 2x, 'somado a cinco' produz `2x+5` e 'vale 29' significa igualdade: `2x+5=29`. Traduzir cada trecho evita manipular fórmulas sem saber o que representam.",
    "new": "Traduza palavras em símbolos antes de calcular. “O dobro de um número, somado a cinco, vale 29” vira 2x + 5 = 29.\n\n1. Subtraia 5 dos dois membros: 2x = 24.\n2. Divida os dois membros por 2: x = 12.\n3. Confira: 2 × 12 + 5 = 29.\n\nSe houver duas quantidades desconhecidas, use duas relações independentes quando possível. Se o problema descreve mudança constante ao longo de etapas, avalie PA ou PG. Não escolha a fórmula antes de identificar a estrutura do enunciado."
  },
  {
    "title": "ACCESS 2027: Matemática · Equações do 1º grau",
    "old": "Uma equação linear reúne termos com incógnita de grau 1. Para resolver, use operações equivalentes nos dois membros, preservando a igualdade e verificando o resultado no enunciado.",
    "new": "Uma equação é uma igualdade que contém uma incógnita. Pense em uma balança: a mesma operação em ambos os lados preserva a igualdade, desde que seja reversível quando exigimos equivalência.\n\nExemplo: 3(x−2)+4=2x+7.\n\n1. Distribua: 3x−6+4=2x+7.\n2. Simplifique: 3x−2=2x+7.\n3. Subtraia 2x dos dois lados: x−2=7.\n4. Some 2: x=9.\n5. Confira: ambos os lados valem 25.\n\nDividir por zero é indefinido; multiplicar por zero perde informação. Se os termos com x se cancelarem, verifique se resta uma identidade ou uma contradição."
  },
  {
    "title": "ACCESS 2027: Matemática · Equações do 2º grau",
    "old": "A equação ax²+bx+c=0, a≠0, tem discriminante Δ=b²−4ac; as raízes reais são (−b±√Δ)/(2a) quando Δ≥0. Também é possível fatorar ou completar quadrados.",
    "new": "Uma equação quadrática tem forma ax²+bx+c=0, com a≠0. O discriminante Δ=b²−4ac informa quantas raízes reais distintas existem.\n\n| Δ | Raízes reais |\n|---|---|\n| Positivo | Duas distintas |\n| Zero | Uma raiz dupla |\n| Negativo | Nenhuma |\n\nEm x²−5x+6=0: a=1, b=−5, c=6; Δ=25−24=1. Substitua em x=(−b±√Δ)/(2a): x=(5±1)/2. Assim, x=3 ou x=2. Confirme por fatoração: (x−2)(x−3)=0. Atenção aos sinais de b e ao denominador 2a inteiro."
  },
  {
    "title": "ACCESS 2027: Matemática · Inequações do 1º grau",
    "old": "Inequação procura intervalo de valores que tornam relação verdadeira. Ao multiplicar ou dividir ambos os lados por número negativo, inverta o sinal da desigualdade.",
    "new": "Inequação procura um conjunto de valores, não necessariamente um número único. Resolva como equação, mas lembre que multiplicar ou dividir por número negativo inverte a desigualdade.\n\nExemplo: −2x+6>10.\n\n1. Subtraia 6: −2x>4.\n2. Divida por −2 e inverta: x<−2.\n3. Confira x=−3: 12>10, verdadeiro.\n4. Confira x=−2: 10>10, falso.\n\nA fronteira é excluída em < ou > e incluída em ≤ ou ≥ quando definida. Somar ou subtrair o mesmo valor não inverte o sinal."
  },
  {
    "title": "ACCESS 2027: Matemática · Inequações do 2º grau",
    "old": "Para ax²+bx+c>0 ou <0, descubra raízes reais, concavidade e sinais por intervalos. O gráfico da parábola ajuda a determinar onde a expressão fica acima ou abaixo de zero.",
    "new": "Resolva uma inequação quadrática analisando o sinal da expressão. Em (x−2)(x−5)<0, as raízes dividem a reta em três intervalos.\n\n| Intervalo | Sinal do primeiro fator | Sinal do segundo | Produto |\n|---|---|---|---|\n| x menor que 2 | − | − | + |\n| Entre 2 e 5 | + | − | − |\n| x maior que 5 | + | + | + |\n\nLogo, a solução é 2<x<5. Os extremos ficam fora por ser desigualdade estrita. Para uma expressão geral, calcule raízes reais e observe a concavidade; se Δ<0, não há cruzamento com zero, e o sinal é o de a. Raiz dupla não troca sinal."
  },
  {
    "title": "ACCESS 2027: Matemática · Função do 1º grau",
    "old": "A função afim f(x)=ax+b tem gráfico de reta, coeficiente angular a e intercepto b. Quando a≠0, é de primeiro grau e tem zero em x=−b/a. Se a=0, é constante: tem todos os reais como zeros se b=0, e nenhum se b≠0.",
    "new": "Função afim relaciona entrada x e saída f(x)=ax+b. O coeficiente a informa a variação da saída a cada unidade de x; b é a saída para x=0.\n\n| x | f(x)=3x−6 |\n|---|---|\n| 0 | −6 |\n| 1 | −3 |\n| 2 | 0 |\n| 3 | 3 |\n\nO gráfico é uma reta, e o zero ocorre quando f(x)=0: x=−b/a se a≠0. Neste exemplo, 3x−6=0, x=2. Se a>0, cresce; se a<0, decresce. Quando a=0, é constante (não de primeiro grau): todos os reais são zeros se b=0; nenhum se b≠0."
  },
  {
    "title": "ACCESS 2027: Matemática · Função do 2º grau",
    "old": "Função quadrática f(x)=ax²+bx+c possui gráfico parabólico e vértice em xv=−b/(2a). Se a>0, vértice é mínimo; se a<0, máximo.",
    "new": "A função quadrática f(x)=ax²+bx+c, com a≠0, tem gráfico de parábola. Se a>0, abre para cima e o vértice é mínimo; se a<0, abre para baixo e é máximo.\n\nPara f(x)=−x²+6x−5, calcule x_v=−b/(2a)=3 e y_v=f(3)=4.\n\n| x | f(x) |\n|---|---|\n| 1 | 0 |\n| 2 | 3 |\n| 3 | 4 |\n| 4 | 3 |\n| 5 | 0 |\n\nAs raízes são 1 e 5; o eixo de simetria é x=3. Não confunda raiz (interseção com o eixo x) com vértice (extremo)."
  },
  {
    "title": "ACCESS 2027: Matemática · Geometria analítica",
    "old": "No plano cartesiano, distância entre A(x1,y1) e B(x2,y2) é √[(x2−x1)²+(y2−y1)²]; ponto médio é ((x1+x2)/2,(y1+y2)/2).",
    "new": "No plano cartesiano, cada ponto possui coordenadas (x,y). Para A(1,2) e B(4,6), o deslocamento horizontal é 3 e o vertical é 4.\n\n- Distância: √(3²+4²)=5.\n- Ponto médio: ((1+4)/2,(2+6)/2)=(2,5;4).\n- Inclinação da reta: (6−2)/(4−1)=4/3.\n- Equação da reta: y−2=(4/3)(x−1).\n\nA distância vem do teorema de Pitágoras; o ponto médio usa a média de cada coordenada. Reta vertical tem x constante, sem coeficiente angular finito. Uma circunferência de centro (a,b) e raio r satisfaz (x−a)²+(y−b)²=r²."
  },
  {
    "title": "ACCESS 2027: Matemática · Análise combinatória",
    "old": "Princípio multiplicativo conta escolhas em etapas. Permutações n! ordenam todos os elementos distintos; arranjos ordenam parte; combinações escolhem sem importar ordem.",
    "new": "Use o princípio multiplicativo quando a tarefa se divide em escolhas sucessivas. Para 5 candidatos e dois cargos diferentes: 5 escolhas para o primeiro e 4 para o segundo, total 20.\n\n| Tipo sem repetição | Fórmula |\n|---|---|\n| Permutar n distintos | n! |\n| Arranjar p entre n | n!/(n−p)! |\n| Combinar p entre n | n!/[p!(n−p)!] |\n\nPara uma comissão sem cargos, os mesmos dois nomes formam uma única equipe: 20/2!=10. Em senhas de 3 dígitos, com repetição e zeros iniciais permitidos, são 10×10×10. Não aplique fatorial antes de verificar ordem, repetição e restrições."
  },
  {
    "title": "ACCESS 2027: Matemática · Probabilidade",
    "old": "Em espaço amostral finito com resultados equiprováveis, P(A)=favoráveis/possíveis. Para quaisquer eventos, P(A∪B)=P(A)+P(B)−P(A∩B). Se forem mutuamente exclusivos, a interseção tem probabilidade zero. Se forem independentes, P(A∩B)=P(A)P(B).",
    "new": "Probabilidade mede chance entre 0 e 1. Em resultados equiprováveis, conte favoráveis e possíveis. Para dois dados justos independentes, há 36 pares ordenados; a soma 7 ocorre em (1,6), (2,5), (3,4), (4,3), (5,2), (6,1), logo 6/36=1/6.\n\n| Operação | Regra |\n|---|---|\n| Complemento | P(não A)=1−P(A) |\n| União | P(A∪B)=P(A)+P(B)−P(A∩B) |\n| Interseção independente | P(A∩B)=P(A)P(B) |\n| Interseção condicional | P(A∩B)=P(B)P(A dado B), com P(B)>0 |\n\nPara duas moedas justas independentes, pelo menos uma cara = 1−1/4=3/4. Exclusão mútua significa P(A∩B)=0; independência exige P(A∩B)=P(A)P(B). São propriedades diferentes."
  },
  {
    "title": "ACCESS 2027: Matemática · Princípio da Regressão ou Reversão",
    "old": "Em problemas reversivos, recupere estado inicial desfazendo operações na ordem inversa e com operações inversas: soma↔subtração, produto↔divisão (quando permitido).",
    "new": "Regressão significa reconstruir o valor inicial desfazendo operações na ordem inversa.\n\nUm número foi multiplicado por 3, depois recebeu 9, chegando a 30.\n\n| Caminho original | Caminho inverso |\n|---|---|\n| x → 3x | 21 ÷ 3 = 7 |\n| 3x → 3x+9 | 30 − 9 = 21 |\n\nComece do final: 30−9=21; 21÷3=7. Confira para frente: 7×3+9=30. Uma operação irreversível pode não determinar solução única (por exemplo, elevar ao quadrado sem conhecer o sinal). Não inverta apenas as operações: inverta também a ordem."
  },
  {
    "title": "ACCESS 2027: Matemática · Lógica dedutiva, argumentativa e quantitativa",
    "old": "Argumento é válido se não houver caso em que premissas verdadeiras e conclusão falsa. Validade difere de verdade factual: premissas podem ser falsas e forma ainda válida.",
    "new": "Um argumento válido não permite premissas verdadeiras e conclusão falsa ao mesmo tempo. Não é o mesmo que ter premissas factualmente verdadeiras.\n\n| Premissas | Conclusão | Forma |\n|---|---|---|\n| P→Q; P | Q | Modus ponens, válida |\n| P→Q; ¬Q | ¬P | Modus tollens, válida |\n| P→Q; Q | P | Afirmação do consequente, inválida |\n| P→Q; ¬P | ¬Q | Negação do antecedente, inválida |\n\nExemplo: todo quadrado é retângulo; esta figura é retângulo; concluir que é quadrado é inválido. Um retângulo 2×3 é contraexemplo. Busque contraexemplos antes de aceitar uma conclusão necessária."
  },
  {
    "title": "ACCESS 2027: Matemática · Lógica matemática qualitativa",
    "old": "Analise conectivos e quantificadores pelo valor lógico: ¬, ∧, ∨, → e ↔. Condicional P→Q é falsa somente quando P verdadeira e Q falsa.",
    "new": "Lógica qualitativa analisa relações, valores e restrições sem depender de cálculo numérico. Para P e Q, ∧ exige ambos; ∨ exige pelo menos um; → falha somente em V,F.\n\nEm um problema de organização: Ana chegou antes de Bruno; Bruno chegou antes de Carla. A ordem dedutível é Ana, Bruno, Carla. Se não houver comparação entre Ana e outra pessoa, não invente posição.\n\nPara negar “todos concluíram”, basta “pelo menos um não concluiu”. Para negar “existe alguém que concluiu”, use “ninguém concluiu”. Separe o que é necessário do que é apenas possível."
  },
  {
    "title": "ACCESS 2027: Matemática · Regra de três simples e composta",
    "old": "Grandezas diretamente proporcionais variam no mesmo sentido e razão constante; inversamente proporcionais variam em sentidos opostos e produto constante. Na composta, analise cada grandeza.",
    "new": "Regra de três composta exige analisar uma grandeza de cada vez. Quatro técnicos instalam 20 PCs em 5h, com produtividade constante. Quanto tempo para oito técnicos instalarem 60 PCs?\n\n1. Dobrar técnicos: tempo × 4/8.\n2. Triplicar PCs: tempo × 60/20.\n3. Resultado: 5 × 4/8 × 60/20 = 7,5h.\n\nConfira por taxa: 20 ÷ (4×5)=1 PC por técnico-hora; 60 ÷ 8 = 7,5h. Relações diretas preservam razão; inversas, produto. Isso depende de produtividade igual, trabalho divisível e demais condições fixas."
  },
  {
    "title": "ACCESS 2027: Matemática · Sequências lógicas de números, letras e figuras",
    "old": "Para sequências, procure operações regulares, alternância, posição no alfabeto, recorrência ou padrão geométrico, verificando todos os termos. Não escolha regra só porque ajusta os dois primeiros.",
    "new": "Procure padrões que funcionem em todos os termos, não apenas nos primeiros.\n\n| Sequência | Regra compatível | Próximo |\n|---|---|---|\n| 2, 6, 12, 20, 30 | Diferenças 4,6,8,10 | 42 |\n| 3, 6, 12, 24 | Multiplica por 2 | 48 |\n| 1, 10, 2, 20, 3, 30 | Duas subsequências intercaladas | 4 |\n| A, C, E, G | Avança duas letras | I |\n\nPara figuras, conte lados, observe rotação e alternância separadamente. Uma sequência finita admite múltiplas continuações matemáticas; em prova, escolha o padrão mais coerente com as restrições e alternativas."
  },
  {
    "title": "ACCESS 2027: Matemática · Conjuntos numéricos",
    "old": "Naturais, inteiros, racionais, irracionais e reais formam inclusões N⊆Z⊆Q⊆R sob convenção usual. Decimal finito ou periódico é racional; √2 é irracional.",
    "new": "Os conjuntos numéricos classificam os números de acordo com suas propriedades. Adote N={0,1,2,...}, salvo convenção diferente no enunciado.\n\n| Número | Menor conjunto usual |\n|---|---|\n| 5 | Naturais N |\n| −3 | Inteiros Z |\n| 7/8=0,875 | Racionais Q |\n| 0,333... periódico | Racionais Q |\n| √2, π | Irracionais |\n| Todos os anteriores | Reais R |\n\nN está contido em Z, Z em Q e Q em R. Irracionais são os reais que não são racionais. Um natural também é inteiro, racional e real. Não confunda pertinência (elemento pertence) com inclusão (conjunto contido)."
  },
  {
    "title": "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares",
    "old": "Determinante de matriz 2×2 [[a,b],[c,d]] é ad−bc. Um sistema linear pode ser resolvido por substituição, eliminação ou matriz inversa quando aplicável.",
    "new": "Uma matriz é uma tabela de elementos organizada em linhas e colunas. Em uma matriz 2×2 de linhas (a,b) e (c,d), o determinante é ad−bc.\n\nSistema: x+y=7 e x−y=1.\n\n1. Some as equações: 2x=8.\n2. Logo x=4.\n3. Substitua: y=3.\n4. Confira: 4+3=7 e 4−3=1.\n\nA matriz de coeficientes tem linhas (1,1) e (1,−1); det=−1−1=−2. Determinante não nulo garante solução única em sistema quadrado. Se for zero, investigue se há nenhuma ou infinitas soluções; não conclua automaticamente. Na multiplicação de matrizes, o número de colunas da primeira deve igualar o de linhas da segunda."
  },
  {
    "title": "ACCESS 2027: Matemática · Polinômios",
    "old": "Polinômio é soma finita de termos aₙxⁿ de expoentes inteiros não negativos. Operações incluem soma, produto, divisão e fatoração; o teorema do resto liga divisão por x−a a P(a).",
    "new": "Polinômio é soma finita de termos com expoentes inteiros não negativos. P(x)=x²−4x+3 tem grau 2.\n\n- Soma: agrupe termos de mesmo expoente.\n- Produto: aplique a distributiva a cada termo.\n- Fatoração: P(x)=(x−1)(x−3), pois o produto é x²−4x+3.\n- Resto da divisão por x−a: calcule P(a).\n\nPara divisor x−2, P(2)=4−8+3=−1. Como não é zero, x−2 não é fator. As raízes 1 e 3 anulam o polinômio. Cuidado: x⁻¹ e √x não são termos polinomiais em x."
  },
  {
    "title": "ACCESS 2027: Matemática · Razões especiais",
    "old": "Razão é quociente entre grandezas; razões especiais incluem velocidade média (distância/tempo), densidade (massa/volume), escala e produtividade, dependendo do contexto.",
    "new": "Razões especiais relacionam grandezas. A unidade indica o significado.\n\n| Razão | Cálculo | Unidade ilustrativa |\n|---|---|---|\n| Velocidade média escalar | Distância total/tempo total | km/h |\n| Densidade de massa | Massa/volume | kg/m³ |\n| Densidade demográfica | População/área | hab/km² |\n| Produtividade | Produção/tempo | itens/h |\n| Escala | Comprimento no desenho/real | mesma unidade |\n\nSe um carro percorre 60 km em 1h e mais 60 km em 2h, a média é 120/3=40 km/h, não a média simples de 60 e 30. Na escala 1:100000, 1 cm representa 100000 cm=1 km. Converta antes de calcular."
  },
  {
    "title": "ACCESS 2027: Matemática · Progressões aritmética e geométrica",
    "old": "PA tem diferença constante d: aₙ=a₁+(n−1)d, e Sₙ=n(a₁+aₙ)/2. PG tem multiplicador constante q: aₙ=a₁q^(n−1) para n≥2, com a₁ dado; Sₙ=a₁(1−qⁿ)/(1−q) para q≠1 e Sₙ=n·a₁ para q=1. A soma infinita convergente da PG, quando |q|<1, é a₁/(1−q).",
    "new": "PA soma diferença constante d; PG multiplica por q. Compare 2,5,8,11 e 2,6,18,54.\n\n- PA: aₙ=a₁+(n−1)d; Sₙ=n(a₁+aₙ)/2.\n- PG: aₙ=a₁q^(n−1) para n≥2, com a₁ dado.\n- Soma finita PG: Sₙ=a₁(1−qⁿ)/(1−q) para q≠1; para q=1, Sₙ=n a₁.\n- Soma infinita PG convergente com |q|<1: a₁/(1−q).\n\nExemplo PA 3,7,11: a₁₀=3+9×4=39; soma dos dez=10×(3+39)/2=210. PG 2,6,18: a₅=2×3⁴=162. O primeiro termo tem zero avanços."
  },
  {
    "title": "ACCESS 2027: Matemática · Conjuntos: pertinência, inclusão e operações",
    "old": "Pertinência x∈A relaciona elemento e conjunto; inclusão A⊆B relaciona dois conjuntos. União A∪B reúne elementos de ambos, interseção A∩B exige presença em ambos, diferença A\\B conserva elementos exclusivos de A.",
    "new": "Pertinência relaciona elemento e conjunto; inclusão relaciona conjuntos. Com A={1,2,3} e B={3,4}:\n\n| Operação | Resultado |\n|---|---|\n| A∪B | {1,2,3,4} |\n| A∩B | {3} |\n| A menos B | {1,2} |\n| B menos A | {4} |\n\n3 pertence a A; {3} é subconjunto de A. Dois conjuntos são iguais quando têm exatamente os mesmos elementos, independentemente da ordem. O vazio é subconjunto de todo conjunto. Para conjuntos finitos, conte união por total A + total B − interseção. O complemento depende do universo definido."
  },
  {
    "title": "ACCESS 2027: Matemática · Geometria plana e espacial",
    "old": "Na geometria plana, perímetro mede contorno; área mede superfície. Retângulo A=base×altura; triângulo A=base×altura/2; círculo A=πr². Na espacial, prismas e cilindros têm volume área da base×altura perpendicular, inclusive quando oblíquos. Pirâmides e cones têm um terço desse volume para a mesma área da base e altura perpendicular.",
    "new": "Identifique a grandeza pedida antes da fórmula: perímetro mede contorno, área mede superfície e volume mede espaço.\n\n| Figura | Fórmula |\n|---|---|\n| Retângulo | A=b×h; P=2(b+h) |\n| Triângulo | A=b×h/2 |\n| Círculo | A=πr²; comprimento=2πr |\n| Prisma/cilindro | V=área da base×altura perpendicular |\n| Pirâmide/cone | V=área da base×altura perpendicular/3 |\n| Esfera | V=4πr³/3 |\n\nUma sala 6×4 m tem área 24 m² e perímetro 20 m. Cilindro de raio 2 m e altura 5 m tem volume 20π m³. Diâmetro é duas vezes o raio. Use altura perpendicular, não a aresta inclinada; mantenha unidades consistentes."
  },
  {
    "title": "ACCESS 2027: Matemática · Trigonometria",
    "old": "Num triângulo retângulo, sen θ=cateto oposto/hipotenusa, cos θ=cateto adjacente/hipotenusa, tg θ=oposto/adjacente. A identidade sen²θ+cos²θ=1 é fundamental.",
    "new": "No triângulo retângulo, a hipotenusa é o lado oposto ao ângulo de 90°. Cateto oposto e adjacente dependem do ângulo θ escolhido.\n\n| Razão | Fórmula | Triângulo 3-4-5, θ oposto ao 3 |\n|---|---|---|\n| Seno | Oposto/hipotenusa | 3/5 |\n| Cosseno | Adjacente/hipotenusa | 4/5 |\n| Tangente | Oposto/adjacente | 3/4 |\n\nPara ângulos notáveis: sen30°=1/2, sen45°=√2/2, sen60°=√3/2; cossenos em ordem inversa. tg45°=1. Confira sen²θ+cos²θ=1. Se uma escada de 5 m faz ângulo de 30° com o chão, altura vertical=5×sen30°=2,5 m (desprezando outros desníveis)."
  },
  {
    "title": "Lógica proposicional · Proposição, sentença aberta e valor lógico",
    "old": "Uma proposição é enunciado declarativo ao qual se pode atribuir verdade ou falsidade no sistema lógico considerado. '5 é par' é proposição falsa; 'x é maior que 5' é sentença aberta enquanto variável não estiver quantificada ou fixada.",
    "new": "Uma proposição deve ter valor lógico definido no sistema considerado. “5 é par” é falsa, mas ainda é proposição; “x é maior que 5” é sentença aberta enquanto x não for fixado ou quantificado.\n\n| Exemplo | Tipo |\n|---|---|\n| 7 é primo | Proposição V |\n| 4 é ímpar | Proposição F |\n| x + 1 = 6 | Sentença aberta |\n| Resolva a questão | Ordem |\n\nO valor pode ser desconhecido pelo aluno sem deixar de existir. Uma pergunta não afirma um fato. Distinga frase declarativa de expressão algébrica sem valor lógico."
  },
  {
    "title": "Lógica proposicional · Negação de conjunção e disjunção",
    "old": "Leis de De Morgan permitem negar conectivos compostos: ¬(P∧Q) equivale a ¬P∨¬Q; ¬(P∨Q) equivale a ¬P∧¬Q. A negação de conjunção exige que pelo menos uma parte falhe, não necessariamente ambas.",
    "new": "As leis de De Morgan explicam o que acontece quando negamos uma expressão completa.\n\n| Original | Negação |\n|---|---|\n| P ∧ Q | ¬P ∨ ¬Q |\n| P ∨ Q | ¬P ∧ ¬Q |\n\nSe uma inscrição exige RG e CPF, a negação da exigência cumprida é “falta RG ou falta CPF”. Não é necessário que faltem os dois. Já negar “tem RG ou CPF” significa não possuir nenhum dos dois. O OU lógico comum é inclusivo. Teste P=V e Q=F para conferir a primeira equivalência."
  },
  {
    "title": "Lógica proposicional · Implicação, recíproca, inversa e contrapositiva",
    "old": "P→Q tem valor falso apenas quando P é verdadeiro e Q é falso. Sua contrapositiva ¬Q→¬P é equivalente; sua recíproca Q→P e inversa ¬P→¬Q não são necessariamente equivalentes à proposição original.",
    "new": "P→Q significa que P é suficiente para Q, e Q necessária para P. Use P=quadrado e Q=retângulo.\n\n- Q→P: recíproca, refutada por um retângulo não quadrado.\n- ¬P→¬Q: inversa, também refutada por esse retângulo.\n- ¬Q→¬P: contrapositiva equivalente.\n- P∧¬Q: negação da original.\n\nA expressão ¬P∨Q tem os mesmos valores da condicional. Não transforme uma implicação material em afirmação de causalidade sem premissa que sustente essa interpretação."
  },
  {
    "title": "Lógica proposicional · Equivalências, tautologia e contradição",
    "old": "Tautologia é fórmula verdadeira em todas as linhas da tabela de verdade; contradição é falsa em todas; contingência alterna valores. Equivalência lógica ocorre quando duas fórmulas apresentam mesmas colunas de resultados para todas as combinações.",
    "new": "Uma tautologia é verdadeira em todas as linhas; uma contradição, falsa em todas; uma contingência tem ambos os valores possíveis.\n\n| P | P ∨ ¬P | P ∧ ¬P | P |\n|---|---|---|---|\n| V | V | F | V |\n| F | V | F | F |\n\nEquivalência compara duas colunas completas. Para n proposições simples independentes, a tabela tem 2ⁿ linhas. Basta um contraexemplo para refutar tautologia ou equivalência. Não confunda uma proposição verdadeira no cenário atual com uma fórmula necessariamente verdadeira."
  },
  {
    "title": "Quantificadores · Negação de universal e existencial",
    "old": "A negação de ∀x P(x) é ∃x ¬P(x); a negação de ∃x P(x) é ∀x ¬P(x). 'Todos' se nega com 'existe pelo menos um que não'; 'algum' se nega com 'nenhum'.",
    "new": "Negar quantificadores é trocar universal e existencial e negar a propriedade.\n\n| Original | Negação |\n|---|---|\n| Todo servidor funciona | Algum servidor não funciona |\n| Algum servidor funciona | Nenhum servidor funciona |\n| Nenhum servidor funciona | Algum servidor funciona |\n\nCom quatro servidores ligados e um desligado, “nem todos estão ligados” é verdadeiro, mas “nenhum está ligado” é falso. Em quantificadores aninhados, percorra cada um mantendo a ordem e o universo: negar “todo setor tem algum responsável” resulta em “algum setor não tem responsável algum”."
  },
  {
    "title": "Conjuntos · Operações, diagramas e inclusão-exclusão",
    "old": "União reúne elementos de A ou B; interseção inclui elementos comuns; diferença A\\B contém elementos de A fora de B. Para dois conjuntos finitos, |A∪B|=|A|+|B|−|A∩B|.",
    "new": "Em um grupo de 60 pessoas, 32 têm certificação A, 26 têm B e 12 têm ambas.\n\n| Região | Pessoas |\n|---|---|\n| Só A | 20 |\n| Ambas | 12 |\n| Só B | 14 |\n| Nenhuma | 14 |\n\nUnião = 46, exatamente uma = 34, interseção = 12. A fórmula 32+26−12 corrige a dupla contagem. Some as quatro regiões para conferir 60. Sem universo total não é possível determinar o complemento."
  },
  {
    "title": "Combinatória · Princípio multiplicativo e permutações",
    "old": "Princípio fundamental da contagem multiplica opções sucessivas independentes em escolhas condicionadas conforme enunciado. Permutação ordena todos os n elementos distintos: n!. Arranjo ordena parte e combinação escolhe sem ordem.",
    "new": "Princípio multiplicativo: conte caminhos de escolhas sucessivas. Se existem 4 camisas e 3 calças, há 4×3=12 pares possíveis, supondo qualquer combinação permitida.\n\nSe cinco pessoas concorrem a dois cargos, há 5×4=20 possibilidades; se a dupla não tem cargos, 20/2=10. Permutar todos os cinco dá 5!=120. O número de opções em uma etapa pode depender das anteriores; quando varia por caminho, separe casos e some os resultados. Não confunda princípio de contagem com independência probabilística."
  },
  {
    "title": "Probabilidade · Eventos independentes e probabilidade condicional",
    "old": "P(A|B)=P(A∩B)/P(B) para P(B)>0. Independência exige P(A∩B)=P(A)P(B). Eventos mutuamente exclusivos com probabilidades positivas não podem ser independentes.",
    "new": "Probabilidade condicional usa a informação recebida para redefinir o denominador. Em baralho padrão de 52 cartas, sabendo que a carta é vermelha, existem 26 possibilidades, com dois reis vermelhos: P(rei dado vermelha)=2/26=1/13.\n\nIndependência exige P(A∩B)=P(A)P(B). Nesse exemplo, P(rei)=4/52=1/13, igual à condicional; os eventos são independentes. Já “rei” e “dama” numa única retirada são mutuamente exclusivos, com probabilidades positivas, logo não independentes. Use o universo condicionado, não automaticamente 52."
  },
  {
    "title": "Porcentagem · Razões, taxas e percentuais sucessivos",
    "old": "Razão compara grandezas compatíveis; taxa relaciona medidas por unidade de tempo ou outra base. Aumento de 20% e queda de 20% não se anulam: multiplicam-se fatores 1,2 e 0,8, resultando em 0,96.",
    "new": "Porcentagem é razão por 100. Para calcular 20% de 250, use 0,20×250=50.\n\n| Operação | Fator | Resultado a partir de 100 |\n|---|---|---|\n| Aumento de 20% | 1,20 | 120 |\n| Queda de 20% sobre 120 | 0,80 | 96 |\n\nOs percentuais não se anulam porque as bases mudaram. De 40% a 50% há aumento de 10 pontos percentuais e aumento relativo de 25%, pois 10/40=0,25. Taxa relaciona medidas por unidade; confira unidades e base antes de aplicar a fórmula."
  },
  {
    "title": "Sequências · Progressões aritmética e geométrica",
    "old": "PA adiciona diferença constante d: an=a1+(n−1)d. PG multiplica razão q: an=a1q^(n−1). Não confunda aumento percentual recorrente com incremento absoluto recorrente.",
    "new": "Na PA, diferenças sucessivas são iguais; na PG, o multiplicador é constante.\n\n| Posição | 1 | 2 | 3 | 4 |\n|---|---|---|---|---|\n| PA +3 | 4 | 7 | 10 | 13 |\n| PG ×3 | 2 | 6 | 18 | 54 |\n\nPara PA, aₙ=a₁+(n−1)d. Para PG, aₙ=a₁q^(n−1) para n≥2, com a₁ conhecido. Quinto termo da primeira: 4+4×3=16. Quarto da segunda: 2×3³=54. Acréscimo percentual fixo sugere PG; acréscimo de quantidade fixa sugere PA."
  }
]

def repair(db):
    stats={"updated":0,"already_reviewed":0,"missing_or_changed":0}
    for p in PATCHES:
        row=db.one("""SELECT l.id,l.body FROM lessons l JOIN topics t ON t.id=l.topic_id
                       JOIN subjects s ON s.id=t.subject_id
                       WHERE t.name=? AND s.name='Raciocínio Lógico' AND l.status='publicado'""",(p["title"],))
        if not row:
            stats["missing_or_changed"]+=1
            continue
        body=row["body"] or ""
        if p["new"] in body:
            stats["already_reviewed"]+=1
            continue
        if body.count(p["old"])!=1:
            stats["missing_or_changed"]+=1
            continue
        db.x("UPDATE lessons SET body=?,updated_at=? WHERE id=? AND body=?",
             (body.replace(p["old"],p["new"],1),now(),row["id"],body))
        stats["updated"]+=1
    return stats

def seed_matematica_clareza_v71_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
