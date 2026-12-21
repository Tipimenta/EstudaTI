"""Segunda rodada: complementa os 27 tópicos-base ainda não reforçados na V76.
Questões e exemplos inéditos. Referência identifica prova ou apenas programa.
"""
from .access_reforco_basicas_v76 import P, M, G, PM, MM, GG, CRM, UFJ, BIR
from .access_reforco_ti_v76 import UNI
PROM_SUP = "Promissão 2026 — Terapeuta Ocupacional (caderno de nível superior)"

ROWS = [
(P, PM+"Regência verbal e nominal", PROM_SUP+" Q8",
"""### Regência em contexto e oração relativa
O complemento de um verbo depende do significado: aspirar o ar (respirar), aspirar ao cargo (desejar); visar o documento (rubricar), visar ao objetivo (almejar, na regência tradicional). Preferir X a Y, na norma-padrão tradicional, não exige “mais” nem “do que”. Também existe regência de nomes: alusão a, compatível com, necessidade de.

**Como analisar:** em “O cargo a que aspira”, reconstrua a frase sem o relativo: aspira ao cargo. A preposição pertence ao verbo, portanto continua antes do relativo. Em “O documento de que preciso”, preciso do documento. Não confunda complemento com circunstância; em “trabalha no setor”, no setor indica lugar.""",
"Qual alternativa preserva a regência de todos os termos na norma-padrão tradicional?",
[("O projeto a que aspiramos é compatível com o regulamento.","Aspirar, no sentido de desejar, rege a; compatível rege com."),
("O projeto que aspiramos é compatível ao regulamento.","Faltou a preposição de aspirar e foi alterada a de compatível."),
("A vaga de que aspiramos exige experiência.","Aspirar, no sentido de desejar, pede a, e não de."),
("Preferimos mais o projeto do que o relatório.","Na regência tradicional, preferir X a Y dispensa o reforço mais.")]),
(P, PM+"Crase: fusão da preposição com artigo", BIR,
"""### Crase com demonstrativo, relativo e nomes de lugar
Quando o verbo exige a e a palavra seguinte começa por aquele, aquela ou aquilo, pode ocorrer fusão: referiu-se àquela norma, aludiu àquilo. Com relativo a qual: “A norma à qual obedecemos”. Reconstrua obedecemos à norma. Não há crase em “a partir de”, “de segunda a sexta” ou antes de infinitivo.

**Roteiro:** (1) identifique a regência; (2) verifique a presença de artigo ou demonstrativo; (3) faça o teste masculino quando possível. Em “Voltei de Birigui; fui a Birigui”, a ausência normal de artigo impede crase; em “Voltei da Bahia; fui à Bahia”, há artigo. Branco de prova: antes de palavra feminina não basta.""",
"Considere: I. Referiu-se àquela reunião. II. Começou à estudar. III. A regra à qual obedeci era clara. Quais estão corretas?",
[("I e III, apenas.","Em I e III existe preposição a e elemento que permite fusão; infinitivo em II não."),
("I e II, apenas.","Começar a estudar não tem artigo feminino; III está correta."),
("II e III, apenas.","II é inadequada e I admite a fusão com aquela."),
("I, II e III.","A crase diante do infinitivo estudar é inadequada.")]),
(P, PM+"Concordância nominal", PROM_SUP+" Q9",
"""### Palavras variáveis e invariáveis
Em “Elas mesmas conferiram”, mesmas reforça o pronome e concorda. “Seguem anexas as fichas” e “Seguem em anexo as fichas”: anexo flexiona como adjetivo, mas a locução em anexo é invariável. “As equipes estavam meio cansadas” usa meio como advérbio, invariável; “meia hora” emprega numeral que concorda. “Havia bastantes razões” indica quantidade, mas “estavam bastante atentas” indica intensidade.

**Estratégia:** substitua meio por um pouco quando indicar intensidade e por metade quando indicar quantidade; se for o primeiro sentido, não flexione. Não aplique uma regra de plural mecanicamente a toda palavra próxima ao substantivo.""",
"Qual frase está inteiramente adequada à concordância nominal?",
[("As servidoras estavam meio preocupadas, mas enviaram anexas as planilhas.","Meio modifica adjetivo; anexas concorda com planilhas."),
("As servidoras estavam meias preocupadas e enviaram anexo as planilhas.","Meio é advérbio no contexto; anexo deveria concordar ou formar em anexo."),
("As servidoras estavam bastantes preocupadas.","Bastante indica intensidade, portanto permanece invariável."),
("As fichas seguem em anexas ao processo.","A locução em anexo não varia.")]),
(P, PM+"Coesão e coerência textual", PROM_SUP+" Q5",
"""### Relação lógica sem depender de palavra decorada
Concessão apresenta obstáculo que não impede o fato principal; causa apresenta motivo; consequência apresenta resultado; condição estabelece hipótese. “Mesmo com chuva, a feira ocorreu”: concessão. “A feira foi suspensa porque choveu”: causa. “Se chover, será suspensa”: condição, não afirma que choverá.

**Exemplo de reescrita:** “O servidor estava ativo, contudo o aplicativo falhou” permite “Embora o servidor estivesse ativo, o aplicativo falhou”. A ordem muda, mas o contraste permanece. Já “O aplicativo falhou, portanto o servidor estava ativo” introduz conclusão indevida. Em questões com assertivas, julgue cada relação separadamente, observando também a direção da causa.""",
"Leia: 'Apesar da fila, todos receberam orientação; por isso, a equipe manteve a estratégia'. Qual leitura preserva o sentido?",
[("A fila é um obstáculo superado; a orientação dada fundamenta a manutenção da estratégia.","Apesar de introduz concessão; por isso retoma um fato como razão para a decisão."),
("A fila resulta necessariamente da manutenção da estratégia.","O texto não afirma essa relação causal inversa."),
("Todos receberam orientação somente se a estratégia fosse abandonada.","O trecho afirma atendimento e manutenção, não condição de abandono."),
("Apesar de introduz finalidade e por isso introduz oposição.","Os conectores expressam concessão e consequência/conclusão, respectivamente.")]),
(P, PM+"Pontuação da oração e do período", BIR,
"""### Vírgula, aposto e vocativo
Vocativo chama o interlocutor e fica isolado: “Luís, revise o relatório”. Aposto explicativo identifica ou explica: “A gerente, responsável pela unidade, assinou”. Em “A gerente responsável pela unidade assinou”, a caracterização ajuda a selecionar qual gerente; não se isola necessariamente. Dois-pontos podem introduzir enumeração, explicação ou fala; ponto e vírgula pode separar itens complexos.

**Compare:** “Não, espere o técnico” e “Não espere o técnico” têm sentidos opostos: a primeira pede espera após uma negativa, a segunda proíbe esperar. A pontuação faz parte da sintaxe e do sentido. Verifique se retirar uma intercalação deixa uma oração completa.""",
"Em 'Senhores, a equipe, após a reunião, divulgará o parecer', qual análise da pontuação é correta?",
[("Senhores é vocativo; após a reunião é expressão temporal intercalada.","As duas funções justificam o isolamento por vírgulas."),
("Senhores é sujeito de divulgará.","O sujeito da oração é a equipe, e senhores chama o interlocutor."),
("Todas as vírgulas são proibidas por separar o sujeito do verbo.","A intercalação legítima tem duas vírgulas; a primeira isola vocativo."),
("Após a reunião é aposto que nomeia a equipe.","Trata-se de circunstância de tempo, não explicação da identidade.")]),
(P, PM+"Figuras de linguagem e denotação/conotação", UNI+" Q1",
"""### Efeito expressivo: compare a relação, não o termo isolado
Na metáfora, uma imagem de outro domínio produz semelhança: “A burocracia é um labirinto”. Na metonímia, a associação é próxima: “O gabinete respondeu” (as pessoas responsáveis). A personificação atribui ação ou traço humano a ente não humano: “O vento cochichou”. Hipérbole intensifica intencionalmente: “Esperei uma eternidade”. Ironia depende do contexto: “Que pontualidade!”, diante de atraso.

**Método:** primeiro explique o que o trecho quer comunicar em linguagem literal; depois identifique o mecanismo. A figura não é definida pelo assunto, mas pela relação de sentido. A mesma palavra pode ser literal em outro enunciado.""",
"Em uma crônica, lê-se 'O calendário me encarava, impaciente, sobre a mesa'. Qual recurso é central?",
[("Personificação, pois se atribuem ao calendário atitude e sentimento humanos.","Encarar e estar impaciente são características humanas nesse contexto."),
("Metonímia, porque se troca o objeto pelo seu fabricante.","Não há associação entre calendário e fabricante."),
("Eufemismo, porque se suaviza uma notícia desagradável.","A imagem não funciona como atenuação de mensagem dolorosa."),
("Comparação explícita, com o uso do conector como.","Não existe conector comparativo no trecho.")]),
(P, PM+"Tipologia e gênero textual", PROM_SUP+" Q2",
"""### Identifique finalidade e marcas do gênero
Um relato jornalístico apresenta fatos, fontes e circunstâncias; pode incluir narração, descrição e exposição. Editorial ou artigo de opinião sustentam posição com argumentos. Um manual dá instruções (injunção); um verbete explica conceitos (exposição). Gênero é uma prática social, enquanto tipo é uma forma de organização; um gênero pode reunir vários tipos.

**Exemplo autoral:** “A escola inaugurou ontem um laboratório, segundo a direção. A instalação ficará aberta durante as aulas.” O núcleo comunica acontecimento verificável. Já “É indispensável ampliar laboratórios, pois eles favorecem a aprendizagem” sustenta uma tese. Leia o texto inteiro antes de decidir pelo tipo predominante.""",
"Um texto orienta 'Acesse o portal, selecione o serviço e confirme o protocolo'. Considerando o objetivo e as marcas verbais, qual classificação é melhor?",
[("Trecho injuntivo de um guia de procedimentos, voltado à orientação do leitor.","Os verbos indicam ações sequenciais que o leitor deve executar."),
("Texto essencialmente argumentativo, destinado a persuadir sobre uma tese.","Não apresenta defesa de ponto de vista com argumentos."),
("Descrição de um ambiente físico, com predomínio de qualidades.","A finalidade é orientar ações, não caracterizar ambiente."),
("Notícia de um fato passado, baseada em fontes citadas.","Não relata acontecimento ocorrido nem cita fontes.")]),
(M, MM+"Equações do 1º grau", UFJ+" Q11; "+BIR,
"""### Traduza o problema para uma igualdade
Defina a incógnita com unidade. Uma taxa fixa não depende da quantidade; uma taxa unitária multiplica a quantidade. Se o orçamento é 75 mais 18 por atendimento e totalizou 291, faça 75+18x=291. Subtraia 75: 18x=216; x=12 atendimentos. Confira 75+216=291.

**Atenção à diferença:** se o enunciado pede quando dois valores são iguais, escreva uma equação; se pede quando um vale menos, use inequação. Em problemas de idade, dinheiro ou quantidade, descarte resultados incompatíveis com o domínio, mesmo que satisfaçam a conta algébrica.""",
"Um centro recebeu 25 caixas iguais e mais 16 itens avulsos, totalizando 366 itens. Quantos itens havia em cada caixa?",
[("14.","25x+16=366; 25x=350; x=14."),
("15.","25×15+16=391, não 366."),
("13.","25×13+16=341, não 366."),
("16.","16 é o número de itens avulsos; 25×16+16=416.")]),
(M, MM+"Equações do 2º grau", UFJ+" Q17; "+BIR,
"""### Modelagem e verificação das raízes
Quando a incógnita multiplica outra quantidade dependente dela, pode aparecer x². Se o retângulo tem lados x e x+3 e área 40, temos x(x+3)=40; x²+3x−40=0; fatorando (x+8)(x−5)=0. Raízes: −8 e 5. Como comprimento é positivo, x=5 e outro lado=8.

**Método:** escolha a incógnita; escreva a relação; leve tudo para um lado; resolva por fatoração ou discriminante; examine as raízes no contexto. Não confunda o valor de x com a pergunta final: se pedirem perímetro, calcule 2(5+8)=26.""",
"Um depósito retangular de área 54 m² tem largura x e comprimento x+3. Qual o perímetro?",
[("30 m.","x²+3x−54=(x+9)(x−6). Largura 6, comprimento 9; perímetro 30."),
("15 m.","15 é a soma de dois lados, não a volta completa."),
("54 m.","54 é a área em m², não o perímetro."),
("18 m.","18 corresponde ao dobro do comprimento, sem os dois lados menores.")]),
(M, MM+"Inequações do 1º grau", UFJ+" Q11",
"""### Compare alternativas de custos e intervalos
Imagine dois planos: A cobra 80 fixos mais 5 por unidade, B cobra 20 fixos mais 11 por unidade. A será estritamente mais econômico quando 80+5x < 20+11x. Resulta 60 < 6x, ou x > 10. No ponto 10 os planos empatam. Se x é inteiro, o primeiro valor é 11; se for tempo contínuo, qualquer valor maior que 10 funciona e não existe menor real estritamente maior que 10.

**Erro frequente:** ao dividir a expressão por número negativo, troque o sentido da desigualdade. Distinguir > de ≥ evita marcar o ponto de igualdade.""",
"Um serviço A tem custo 120+4n e B tem custo 45+9n. Para n inteiro não negativo, qual a menor quantidade em que A é estritamente mais barato?",
[("16.","120+4n<45+9n implica n>15; menor inteiro é 16."),
("15.","Em n=15, ambos custam 180; não é estritamente menor."),
("14.","Em n=14, A custa 176 e B custa 171; A é mais caro."),
("75.","75 é a diferença de taxas fixas, ainda falta dividir pela diferença unitária.")]),
(M, MM+"Inequações do 2º grau", BIR,
"""### Sinal quando não há duas raízes distintas
Após igualar a expressão a zero, observe Δ e o coeficiente a. Se Δ<0, a parábola não cruza o eixo x e o sinal é sempre o de a. Se Δ=0, toca o eixo uma vez, sem mudança de sinal. Se Δ>0, o sinal fora das raízes é o de a e entre elas é o oposto.

**Exemplo:** x²−6x+9=(x−3)². É sempre não negativo; >0 vale exceto em x=3, enquanto ≤0 vale apenas em x=3. Para −(x−3)², inverta os sinais. Examine o uso de igualdade antes de incluir os extremos.""",
"Qual é o conjunto-solução real de −x²+8x−16 ≥ 0?",
[("{4}.","A expressão é −(x−4)², sempre ≤0; a desigualdade só vale quando é zero."),
("Todos os números reais.","Para x≠4, o quadrado positivo torna a expressão negativa."),
("Todos os reais exceto 4.","Fora de 4, a expressão é estritamente negativa."),
("x≥4.","Por exemplo, x=5 produz −1, contrariando a desigualdade.")]),
(M, MM+"Função do 1º grau", UFJ+" Q11; "+BIR,
"""### Encontre a função com dois pontos
Se f(2)=17 e f(5)=29, a taxa de variação é (29−17)/(5−2)=4. Escreva f(x)=4x+b. Substituindo x=2: 17=8+b; b=9. Então f(x)=4x+9. A diferença de valores da função dividida pela diferença de entradas é constante; o intercepto b representa f(0).

**Como a banca varia:** pode fornecer tabela ou gráfico, não a fórmula. Em problema de custo, b é parcela fixa, a é custo por unidade. Não divida f(x) por x para descobrir a taxa se existe custo fixo.""",
"Uma função afim tem f(3)=22 e f(7)=38. Qual expressão representa f?",
[("f(x)=4x+10.","a=16/4=4; 22=12+b, logo b=10."),
("f(x)=10x+4.","Em x=3, o valor seria 34, incompatível."),
("f(x)=4x+22.","22 é o valor em x=3, não o intercepto."),
("f(x)=16x+10.","16 é a mudança total de f em quatro unidades, não a variação por unidade.")]),
(M, MM+"Análise combinatória", BIR,
"""### Contagem com restrição e complemento
O princípio multiplicativo conta caminhos sucessivos; quando uma restrição dificulta a contagem direta, subtraia os casos proibidos do total. Com quatro letras distintas, códigos de três letras sem repetição têm 4×3×2=24 possibilidades. Se A deve aparecer, conte o total menos os códigos sem A: 24−(3×2×1)=18.

**Checklist:** ordem importa? Pode repetir? Há requisito “ao menos um”, “exatamente um”, “juntos”? Para uma comissão de três em seis pessoas sem cargos, C(6,3)=20; se duas pessoas específicas não podem ficar juntas, retire C(4,1)=4 dos 20.""",
"Quantos grupos de três pessoas entre seis candidatos distintos incluem pelo menos uma de duas pessoas determinadas?",
[("16.","Total C(6,3)=20; sem nenhuma das duas C(4,3)=4; diferença 16."),
("20.","Conta também os quatro grupos que excluem as duas pessoas."),
("4.","Conta apenas os grupos proibidos, não o complemento."),
("24.","Excede o próprio total de grupos sem restrição.")]),
(M, MM+"Princípio da Regressão ou Reversão", BIR,
"""### Volte pelo caminho inverso, inclusive com frações
Se alguém gastou metade do saldo, depois 30 reais, e ficou com 50 reais, volte a partir do resultado: antes do segundo gasto tinha 50+30=80; antes de gastar metade tinha 80÷(1/2)=160. Confira no caminho original: 160/2−30=50. “Gastou 20%” deixa 80% do valor, então a inversão consiste em dividir por 0,8, e não em aumentar 20%.

**Dica:** desenhe as setas das operações. Invertê-las fora da ordem geralmente dá outro valor. Este princípio é resolução de problemas por reversão, não análise de regressão estatística.""",
"Uma reserva perdeu 25% do saldo inicial; depois recebeu 90 unidades e passou a 540. Qual era o valor inicial?",
[("600.","Retire 90: 450. Divida pela fração restante 0,75: 600."),
("562,5.","Aumentar 450 em 25% não desfaz uma redução de 25%."),
("720.","Dividiu 540 por 0,75 sem desfazer primeiro o acréscimo de 90."),
("450.","É o saldo intermediário, depois da perda e antes do acréscimo.")]),
(M, MM+"Lógica matemática qualitativa", CRM+" Q9",
"""### Ordenação parcial e conclusão necessária
Se A veio antes de B e B antes de C, podemos concluir A antes de C por transitividade. Porém, se sabemos somente D antes de E, não podemos comparar D com A, B ou C. Desenhe as cadeias em linhas separadas; só una elementos conectados por informação expressa.

**Teste de necessidade:** tente criar dois cenários compatíveis, um em que a conclusão seja verdadeira e outro em que seja falsa. Se conseguir, ela não decorre necessariamente. Exemplo: A<B<C e D<E permitem A,D,B,E,C ou D,E,A,B,C. A vem antes de C em ambos, mas A antes de D não é garantido.""",
"Em uma ordem de atendimento, F precede H; G precede F; J precede K. Sem outras informações, o que é necessariamente verdadeiro?",
[("G precede H.","G precede F e F precede H; a transitividade garante a conclusão."),
("J precede G.","As duas cadeias não possuem informação que as relacione."),
("K precede J.","Contradiz diretamente J precede K."),
("H precede K.","Não é possível determinar a ordem relativa entre H e K.")]),
(M, MM+"Conjuntos numéricos", CRM+" Q8",
"""### Frações, decimais e sinais
Para somar frações, use denominador comum; 3/5−1/4=(12−5)/20=7/20=0,35. Fração representa razão e pode gerar dízima periódica: 1/3=0,333... é racional, apesar da expansão infinita. Irracional possui expansão decimal infinita não periódica. Número inteiro é também racional, pois n=n/1.

**Exemplo aplicado:** entradas 7/8 de uma unidade e saídas de 0,4 e 1/5: converta 7/8=0,875 e 1/5=0,2; saldo 0,275. Se exigirem a fração, 0,275=275/1000=11/40. Trate cada sinal separadamente; não some denominadores.""",
"Qual é o resultado de 5/6−0,25−1/3, em fração irredutível?",
[("1/4.","5/6−2/6=1/2; 1/2−1/4=1/4."),
("1/2.","É a diferença entre as duas frações, antes de descontar 0,25."),
("7/12.","Esse resultado vem de subtrair 0,25 sem descontar corretamente 1/3."),
("−1/4.","O saldo correto é positivo: 0,50−0,25=0,25.")]),
(M, MM+"Matrizes, determinantes e sistemas lineares", BIR,
"""### Sistemas possíveis, impossíveis e indeterminados
Em duas equações lineares de duas incógnitas, determinante dos coeficientes diferente de zero garante uma solução. Determinante zero exige investigar: se uma reta é múltipla da outra inclusive no termo independente, há infinitas soluções; se os coeficientes são proporcionais mas os termos independentes não, não há solução.

**Exemplo:** x+y=5 e 2x+2y=10 representam a mesma reta; infinitos pares resolvem. Se a segunda fosse 2x+2y=12, subtrair duas vezes a primeira produziria 0=2: impossível. Na prova, não marque automaticamente “sem solução” ao calcular determinante zero.""",
"Como classificar o sistema 3x+y=7 e 6x+2y=15?",
[("Impossível, sem solução.","O dobro da primeira exige 6x+2y=14, mas a segunda exige 15."),
("Possível determinado, porque duas equações sempre fixam dois valores.","As duas equações têm coeficientes proporcionais e são incompatíveis."),
("Possível indeterminado, porque o determinante é zero.","Determinante zero também permite incompatibilidade, como neste caso."),
("Possui exatamente duas soluções.","Um sistema linear real desse tipo não tem duas soluções isoladas.")]),
(M, MM+"Polinômios", BIR,
"""### Raiz, resto e fator sem divisão longa
O teorema do resto diz que o resto da divisão de P(x) por x−a é P(a). Assim x−a é fator se e somente se P(a)=0. Para P(x)=2x³−3x²−2x+3, avalie P(1)=2−3−2+3=0; x−1 é fator. Agrupar termos dá (x²−1)(2x−3)=(x−1)(x+1)(2x−3).

**Armadilha de sinal:** para dividir por x+2, avalie P(−2), não P(2). Grau do produto de polinômios não nulos é soma dos graus; grau da soma pode diminuir se os termos líderes se cancelarem.""",
"Se P(x)=x³−2x+4, qual é o resto da divisão por x+2?",
[("0.","Substitua x=−2: −8+4+4=0."),
("8.","Esse valor corresponde a substituir x=2, que não é a raiz do divisor."),
("−8.","Considera só x³ e ignora os demais termos."),
("2.","Não basta retirar o número do divisor; é necessário avaliar P(−2).")]),
(M, MM+"Razões especiais", BIR,
"""### Unidades e taxas não podem ser misturadas
Velocidade média escalar é distância total dividida pelo tempo total, não a média aritmética automática das velocidades. Um trajeto de 60 km a 60 km/h, seguido de 60 km a 30 km/h, leva 1+2=3 horas; média=120/3=40 km/h. Para converter km/h em m/s, divida por 3,6; para m/s em km/h, multiplique por 3,6.

**Escala:** 1:25.000 significa 1 cm no mapa para 25.000 cm reais, ou 250 m. Antes de operar, iguale unidades de medida. Em vazão, por exemplo, 12 L/min por 30 s equivale a 6 L, e não 360 L.""",
"Um veículo percorreu 80 km em 1 hora e mais 40 km em 2 horas. Qual a velocidade média escalar de todo o percurso?",
[("40 km/h.","Distância total=120 km; tempo total=3 h; 120/3=40."),
("50 km/h.","É a média aritmética de 80 e 20 km/h; os tempos são diferentes."),
("120 km/h.","120 é a distância em km, não a velocidade."),
("20 km/h.","É a velocidade da segunda etapa, não a taxa global.")]),
(M, MM+"Trigonometria", BIR,
"""### Descubra qual razão usar pelo desenho
Em triângulo retângulo, hipotenusa fica oposta ao ângulo de 90°. Em relação ao ângulo escolhido, cateto oposto fica do outro lado e adjacente encosta no vértice. Seno relaciona oposto/hipotenusa; cosseno adjacente/hipotenusa; tangente oposto/adjacente. Ângulos notáveis: sen30°=1/2, cos30°=√3/2, tg45°=1.

**Exemplo:** uma rampa de 10 m forma 30° com o chão. Altura é cateto oposto; sen30°=h/10; h=5 m. A distância horizontal é 10cos30°=5√3 m. Se a informação fosse a distância horizontal, usaríamos tangente.""",
"Uma escada de 8 m forma 60° com o chão. Qual é a distância horizontal do pé da escada à parede vertical, supondo triângulo retângulo?",
[("4 m.","O cateto adjacente é 8cos60°=8×1/2=4."),
("4√3 m.","É a altura vertical, 8sen60°, não a distância horizontal."),
("8 m.","8 m é o comprimento da hipotenusa."),
("16 m.","Um cateto não pode ser maior que a hipotenusa de 8 m.")]),
(G, GG+"Política: organização federativa brasileira", BIR,
"""### Competências municipais em casos concretos
A Constituição distingue autonomia dos entes federativos de soberania nacional. O art. 30 atribui aos municípios, entre outras responsabilidades, legislar sobre assuntos de interesse local e organizar serviços públicos locais; também prevê suplementação da legislação federal e estadual no que couber. Saúde e educação são exemplos de atuação articulada entre entes.

**Caso:** Birigui pode organizar o transporte coletivo municipal e disciplinar uso do solo dentro das suas competências constitucionais; não pode emitir moeda nacional. Leia o [art. 30 da Constituição](https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm). A autonomia municipal não significa independência do ordenamento brasileiro.""",
"Qual medida corresponde tipicamente a uma competência municipal?",
[("Organizar a prestação do transporte coletivo de interesse local.","É serviço de interesse local previsto no art. 30 da Constituição."),
("Criar sua própria moeda nacional soberana.","A emissão monetária não é competência municipal."),
("Firmar tratado internacional como Estado soberano.","Município é ente autônomo, não Estado soberano internacional."),
("Substituir unilateralmente a Constituição Federal por lei ordinária municipal.","A legislação municipal está subordinada à Constituição.")]),
(G, GG+"Política: eleições e cidadania", BIR,
"""### Compare cargos, mecanismos e indicadores
Eleição majoritária escolhe ocupantes de cargos executivos e senadores conforme regras aplicáveis; para vereadores, deputados estaduais e federais, o sistema é proporcional. Participação cidadã não se limita à eleição: audiências, conselhos e controle social também integram a vida pública. A Constituição trata dos direitos políticos no art. 14.

**Exemplo de leitura:** de 80 mil eleitores aptos, comparecem 64 mil; a abstenção é 16 mil, ou 20% do eleitorado apto. Não confunda abstenção com votos brancos e nulos, registrados por quem compareceu. Confira regras atualizadas no [TSE](https://www.tse.jus.br/).""",
"Em um município, 90 mil eleitores estavam aptos; 72 mil compareceram. Qual interpretação está correta?",
[("A abstenção foi de 20% dos eleitores aptos.","18 mil não compareceram; 18/90=0,20."),
("A abstenção foi de 25% dos aptos.","25% resulta de dividir ausentes pelos presentes, denominador errado."),
("Todos os 18 mil ausentes votaram em branco.","Quem não compareceu não registrou voto branco."),
("Todos os comparecentes deram votos válidos.","Comparecimento não permite separar votos válidos, brancos e nulos.")]),
(G, GG+"Economia: juros e política monetária", BIR,
"""### Diferencie instrumento, objetivo e indicador
O Copom decide a meta da Selic. O Banco Central explica que essa taxa influencia a economia por canais como crédito, expectativas, câmbio e decisões de consumo e investimento, com defasagens. A meta de inflação se refere à evolução de um índice de preços, não à taxa de juros. O IPCA registra variações de preços conforme metodologia do IBGE; não mede a Selic.

**Como estudar notícia:** identifique data da decisão, valor anterior e novo, diferença em pontos percentuais e justificativa. Uma taxa que vai de 10% a 11% sobe 1 ponto percentual (10% de aumento relativo). Fonte: [BCB — transmissão monetária](https://www.bcb.gov.br/controleinflacao/transmissaopoliticamonetaria). Não confunda tendência com efeito instantâneo garantido.""",
"Uma notícia afirma que a meta da Selic subiu de 10% para 10,5% ao ano. Qual interpretação econômica é adequada?",
[("A alta foi de 0,5 ponto percentual; ela pode influenciar o crédito e a demanda ao longo do tempo.","A diferença direta é 0,5 p.p.; os canais de transmissão não são imediatos."),
("O IPCA necessariamente caiu 0,5 ponto percentual naquele dia.","Juros e inflação são medidas distintas; não há efeito mecânico instantâneo."),
("Todos os empréstimos subiram exatamente para 10,5% ao ano.","Taxas ao consumidor dependem de risco, custos e outras condições."),
("O Copom passou a definir o preço individual de cada produto.","A política monetária não fixa diretamente todos os preços.")]),
(G, GG+"Sociedade: SUS, atenção primária e prevenção", BIR,
"""### Atenção primária, prevenção e rede municipal
A atenção primária reúne promoção, prevenção, cuidado e coordenação na rede de saúde; especialidades e hospitais fazem parte de outros pontos da rede. Universalidade é acesso para todos; equidade considera diferentes necessidades; integralidade articula cuidado e prevenção. Fonte: [Ministério da Saúde](https://www.gov.br/saude/pt-br/composicao/saps/atencao-primaria).

**Atualidade municipal (02/12/2026):** a [Prefeitura de Birigui](https://www.birigui.sp.gov.br/noticia/view/11604/birigui-recebe-selo-prata-e-premio-luiza-matida-por-acoes-de-prevencao-ao-hiv-e-a-sifilis) informou o recebimento de reconhecimento estadual por boas práticas em HIV/Aids e indicadores de eliminação da transmissão vertical de HIV e sífilis. É exemplo concreto de articulação entre atenção básica, serviço especializado e vigilância; um prêmio não prova que todas as necessidades de saúde foram resolvidas.""",
"Uma rede municipal acompanha gestantes na atenção básica e coordena exames e encaminhamentos com serviços especializados. Qual princípio é melhor ilustrado pelo conjunto articulado de ações?",
[("Integralidade e coordenação do cuidado.","Integra ações preventivas e assistenciais em diferentes serviços."),
("Exclusão da atenção primária da rede de saúde.","A atenção primária participa ativamente do acompanhamento."),
("Centralização de todos os serviços em um hospital.","O enunciado descreve múltiplos pontos de atendimento."),
("Impossibilidade de participação municipal no SUS.","A gestão municipal tem atuação no sistema descentralizado.")]),
(G, GG+"Tecnologia: cibersegurança e cidadania", BIR,
"""### Reconheça incidente, proteção e responsabilidade
Engenharia social explora confiança, pressão ou urgência. Autenticação multifator combina fatores distintos; duas senhas não são necessariamente dois fatores. Privacidade envolve finalidades e controle sobre dados, não simplesmente segredo. Em serviços públicos digitais, vale distinguir disponibilidade (acesso ao serviço autorizado) e confidencialidade (proteção contra acesso indevido).

**Caso:** uma mensagem falsa imita a prefeitura e solicita código de autenticação. O cidadão deve conferir o canal oficial independentemente do link recebido, não enviar códigos e comunicar suspeita ao serviço. A [Cartilha de Segurança para Internet do CERT.br](https://cartilha.cert.br/) reúne orientações de prevenção. A prova pode descrever a situação sem usar o nome phishing.""",
"Uma mensagem imita um portal público e solicita que o cidadão entregue senha e código temporário. Qual conceito melhor caracteriza a tentativa?",
[("Engenharia social para obter credenciais, com possível phishing.","A mensagem procura induzir a vítima a revelar fatores de acesso."),
("Autenticação multifator legítima por exigir duas informações.","Solicitar fatores por mensagem não verificada não comprova legitimidade."),
("Criptografia de dados em repouso.","Não há descrição de cifragem do armazenamento."),
("Redundância de infraestrutura para disponibilidade.","A situação diz respeito a manipulação e credenciais, não duplicação de recursos.")]),
(G, GG+"Energia: eficiência e consumo", PROM_SUP+" Q21; "+BIR,
"""### Potência, energia e demanda não são sinônimos
Potência indica ritmo instantâneo de uso da energia (W ou kW); consumo integra potência ao longo do tempo (kWh). Um aparelho de 750 W ligado por quatro horas a potência constante usa 0,75×4=3 kWh. Para comparar eficiência, considere o mesmo serviço prestado. Demanda simultânea muitos equipamentos pode pressionar a rede mesmo quando o consumo diário total é estável.

**Aplicação:** substituir dez lâmpadas de 60 W por dez de 10 W mantidas seis horas reduz 3 kWh por dia, supondo iluminação equivalente. Economia de kWh não é automaticamente igual à redução percentual da conta, que inclui outras parcelas. Consulte [ANEEL](https://www.gov.br/aneel/pt-br) e [EPE](https://www.epe.gov.br/pt).""",
"Em uma sala, quatro equipamentos de 250 W funcionam simultaneamente durante três horas, a potência constante. Qual consumo total?",
[("3 kWh.","Potência total=1.000 W=1 kW; energia=1×3=3 kWh."),
("0,75 kWh.","É o consumo de apenas um dos quatro equipamentos."),
("1 kWh.","1 kW é a potência total; falta multiplicar por três horas."),
("3.000 kWh.","3.000 Wh equivalem a 3 kWh, não 3.000 kWh.")]),
(G, GG+"Meio ambiente: clima e eventos extremos", BIR,
"""### Perigo, exposição, vulnerabilidade e adaptação
Chuvas intensas são um perigo; pessoas e serviços situados em áreas atingíveis estão expostos; drenagem insuficiente e fragilidade de construções podem elevar vulnerabilidade. Risco não é determinado apenas pela intensidade do evento. Mitigação climática atua nas emissões e remoções; adaptação reduz efeitos e exposição aos impactos. Um único episódio meteorológico não estabelece tendência climática de longo prazo.

**Caso:** mapear áreas de inundação, treinar equipes e instalar alertas são medidas de redução de risco e adaptação; substituir uma fonte fóssil por outra de menor emissão pode contribuir à mitigação. Fontes para revisão: [Cemaden](https://www.gov.br/cemaden/pt-br) e [INMET](https://portal.inmet.gov.br/).""",
"Uma prefeitura instala sensores de nível de rios e cria rotas de evacuação para áreas sujeitas a inundação. Qual classificação é mais precisa?",
[("Medidas de adaptação e redução de risco de desastres.","Visam diminuir impactos e exposição das pessoas ao perigo."),
("Medidas exclusivamente de mitigação das emissões nacionais.","Sensores e rotas não têm como objetivo direto reduzir emissões."),
("Medidas que eliminam a ocorrência física de toda chuva extrema.","Monitoramento e evacuação não impedem fenômenos meteorológicos."),
("Medidas que dispensam planejamento territorial e prevenção.","Alertas complementam, não substituem, outras ações de prevenção.")]),
]
