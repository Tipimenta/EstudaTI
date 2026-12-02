"""V69 — revisão didática pontual de 24 aulas, com exemplos, tabelas e cálculos.
Altera apenas os parágrafos originais identificados; mantém a aula restante e o histórico.
Não representa auditoria factual integral das aulas.
"""
from db import tx,now
KEY="content_birigui_lesson_clarity_v69"
PATCHES=[
  {
    "subject": "Raciocínio Lógico",
    "title": "Tabelas-verdade e conectivos",
    "old": "Com P e Q existem quatro combinações: VV, VF, FV e FF. `P∧Q` só é verdadeiro em VV; `P∨Q` inclusivo é verdadeiro quando pelo menos um deles é verdadeiro e só é falso em FF. `¬P` inverte o valor de P. A condicional `P→Q` é **falsa somente em VF**, quando a condição prometida ocorreu mas a consequência não. A bicondicional `P↔Q` é verdadeira quando P e Q possuem mesmo valor, nos casos VV e FF. Escreva linha por linha antes de tentar decorar uma coluna inteira.",
    "new": "Comece escrevendo as quatro combinações de P e Q. Em seguida, resolva cada coluna separadamente. **V = verdadeiro; F = falso.**\n\n| P | Q | ¬P | P ∧ Q | P ∨ Q | P → Q | P ↔ Q |\n|---|---|---|---|---|---|---|\n| V | V | F | V | V | V | V |\n| V | F | F | F | V | F | F |\n| F | V | V | F | V | V | F |\n| F | F | V | F | F | V | V |\n\nLeia as colunas como perguntas:\n\n- **E (∧):** as duas condições foram cumpridas?\n- **OU (∨):** pelo menos uma foi cumprida? As duas também valem.\n- **SE... ENTÃO (→):** a promessa foi descumprida? Só é falsa quando P acontece e Q não.\n- **SE E SOMENTE SE (↔):** P e Q têm o mesmo valor?\n- **NÃO (¬):** inverta o valor.\n\nPara uma fórmula composta, calcule primeiro o que estiver entre parênteses. Não tente adivinhar a última coluna diretamente."
  },
  {
    "subject": "Raciocínio Lógico",
    "title": "Condicional, contrapartida e contrapositiva",
    "old": "A tabela da condicional tem apenas um caso falso: P verdadeiro, Q falso. A contrapositiva fica falsa nesse mesmo caso, por isso preserva todos os valores. Uma forma equivalente é `¬P∨Q`. A **negação** da condicional expressa sua falha: `P∧¬Q`, isto é, a condição ocorreu e o resultado prometido não. Isso é diferente da **inversa** `¬P→¬Q`. Compare 'Se é quadrado, então é retângulo'; sua contrapositiva 'Se não é retângulo, então não é quadrado' é correta; a recíproca não.",
    "new": "Use uma afirmação que você consegue verificar: **Se uma figura é quadrado (P), então é retângulo (Q)**.\n\n| Operação | Fórmula | Leitura | Equivale à original? |\n|---|---|---|---|\n| Original | P → Q | Se é quadrado, é retângulo | Sim |\n| Recíproca | Q → P | Se é retângulo, é quadrado | Não, em geral |\n| Inversa | ¬P → ¬Q | Se não é quadrado, não é retângulo | Não, em geral |\n| Contrapositiva | ¬Q → ¬P | Se não é retângulo, não é quadrado | Sim |\n| Negação | P ∧ ¬Q | É quadrado e não é retângulo | Não: é a negação |\n\nUm retângulo de 2 × 3 é um contraexemplo da recíproca e da inversa: é retângulo, mas não é quadrado. Isso não invalida a condicional original.\n\nA condicional material é falsa somente em P verdadeira e Q falsa. A contrapositiva é falsa exatamente nessa mesma situação. A forma ¬P ∨ Q também equivale à original.\n\n> Para negar uma regra, descreva o caso em que ela falha. Para obter sua contrapositiva, inverta a ordem e negue os dois termos."
  },
  {
    "subject": "Raciocínio Lógico",
    "title": "Leis de De Morgan e negação",
    "old": "Se `P='tem senha'` e `Q='tem token'`, negar P e Q resulta em `¬P∨¬Q`: 'não tem senha ou não tem token'. Negar P ou Q resulta em `¬P∧¬Q`: 'não tem senha e não tem token'. Veja com P verdadeira e Q falsa: 'P e Q' é falso, sua negação é verdadeira; '¬P ou ¬Q' também é verdadeira porque ¬Q é verdadeiro. Para quantificadores: negar 'Todos os servidores funcionam' significa 'Existe pelo menos um servidor que não funciona', e negar 'Existe servidor com falha' significa 'Nenhum servidor tem falha'.",
    "new": "Imagine que P significa “tem senha” e Q significa “tem token”. Compare negar cada condição com negar a expressão completa.\n\n| Afirmação | Negação equivalente | Em palavras |\n|---|---|---|\n| P ∧ Q | ¬P ∨ ¬Q | Falta senha ou falta token |\n| P ∨ Q | ¬P ∧ ¬Q | Não tem senha e não tem token |\n| Todos funcionam | Pelo menos um não funciona | Basta uma exceção |\n| Existe falha | Nenhuma falha existe | Não há contraexemplo |\n\nTeste uma linha: P verdadeira, Q falsa. P ∧ Q é falsa; sua negação é verdadeira. Na fórmula ¬P ∨ ¬Q, temos F ∨ V, que também é verdadeira.\n\n**Método de prova:** coloque a negação diante da expressão inteira; negue cada componente; troque E por OU (ou OU por E). Para quantificadores, troque universal por existencial ou vice-versa e negue a propriedade. Não altere o universo de pessoas ou objetos."
  },
  {
    "subject": "Raciocínio Lógico",
    "title": "Conjuntos e inclusão-exclusão",
    "old": "Se 24 estudam Redes e 7 também estudam Banco, então **somente Redes = 24 − 7 = 17**. Se 19 estudam Banco e 7 estudam Redes, **somente Banco = 19 − 7 = 12**. O total que estuda as duas é 7. Somando os grupos separados, 17 + 7 + 12 = 36, o mesmo resultado da fórmula.",
    "new": "Organize as pessoas em quatro regiões que não se sobrepõem. Assim cada candidato aparece uma única vez.\n\n| Região | Cálculo | Pessoas |\n|---|---|---|\n| Apenas Redes | 24 − 7 | 17 |\n| Ambas | Informação do enunciado | 7 |\n| Apenas Banco | 19 − 7 | 12 |\n| Nenhuma | 40 − (17 + 7 + 12) | 4 |\n| Total | 17 + 7 + 12 + 4 | 40 |\n\nA união corresponde às três primeiras regiões: 36. Exatamente uma matéria corresponde apenas à primeira e à terceira: 17 + 12 = 29. O complemento da união contém 4 pessoas.\n\nObserve que não podemos descobrir quantos estão fora de ambos sem conhecer o tamanho do universo. Esse é um dado indispensável."
  },
  {
    "subject": "Raciocínio Lógico",
    "title": "Combinação e permutação",
    "old": "O **fatorial** de n, escrito n!, é produto de n até 1; `5! = 5×4×3×2×1 = 120`. Uma **permutação simples** de n objetos distintos ordena todos: `P(n)=n!`. Uma **combinação simples** de n objetos tomados p a p escolhe subconjunto sem ordem: `C(n,p)=n!/[p!(n−p)!]`. Um **arranjo simples** considera selecionar p objetos e atribuir posições distintas: `A(n,p)=n!/(n−p)!`. Para cinco candidatos e três cargos, arranjo `5×4×3=60`; para apenas escolher três, combinação `60/3! = 10`.",
    "new": "O fatorial n! multiplica os inteiros positivos até n. Por exemplo, 5! = 5 × 4 × 3 × 2 × 1 = 120; por definição, 0! = 1.\n\n| Situação (sem repetição) | Ordem importa? | Contagem |\n|---|---|---|\n| Ordenar todos os 5 objetos | Sim | 5! = 120 |\n| Escolher 3 pessoas para 3 cargos distintos | Sim | A(5,3) = 5 × 4 × 3 = 60 |\n| Escolher 3 integrantes sem cargos | Não | C(5,3) = 60 ÷ 3! = 10 |\n\n**Permutação simples:** P(n) = n!. **Arranjo simples:** A(n,p) = n!/(n−p)!. **Combinação simples:** C(n,p) = n!/[p!(n−p)!], para 0 ≤ p ≤ n.\n\nAntes da fórmula, faça um teste: Ana e Bruno formando dupla é o mesmo grupo que Bruno e Ana; Ana presidente e Bruno vice não é o mesmo resultado que Bruno presidente e Ana vice. Essa troca revela se a ordem importa."
  },
  {
    "subject": "Raciocínio Lógico",
    "title": "Probabilidade condicional e independência",
    "old": "Para duas retiradas azuis sem reposição, a primeira tem probabilidade `2/5`. Depois da primeira azul, resta uma azul dentre quatro bolas: `1/4`. A probabilidade conjunta é `2/5×1/4=1/10`. Os eventos não são independentes porque a primeira retirada alterou a composição. Se houvesse **reposição**, cada retirada começaria com duas azuis em cinco, e probabilidade de duas azuis seria `2/5×2/5=4/25` quando sorteios são independentes.",
    "new": "Na caixa há 2 azuis (A) e 3 vermelhas (V). Desenhe o caminho que leva ao resultado “duas azuis”:\n\n| Etapa | Favoráveis | Possíveis | Probabilidade |\n|---|---|---|---|\n| Primeira retirada azul | 2 | 5 | 2/5 |\n| Segunda azul, dada a primeira azul | 1 | 4 | 1/4 |\n\nPara ocorrerem as duas retiradas, multiplique as probabilidades ao longo desse caminho: (2/5) × (1/4) = 1/10.\n\nSe a primeira bola fosse devolvida e a segunda retirada fosse independente, teríamos novamente 2 azuis entre 5: (2/5) × (2/5) = 4/25.\n\n**Por que o denominador muda?** Sem reposição, sabemos que uma bola específica já saiu. A segunda chance precisa considerar o que restou, não a urna inicial. Esse é o significado de condicionar a segunda retirada à primeira."
  },
  {
    "subject": "Raciocínio Lógico",
    "title": "Progressões e sequências",
    "old": "Na PA, o termo na posição n é `a_n = a_1 + (n−1)r`. Se a1=5 e r=3, o quinto termo é `5 + 4×3=17`. Na PG, `a_n = a_1×q^(n−1)`; se a1=2, q=3, o quarto termo é 2×27=54. A soma da PA pode ser calculada por `S_n = n(a_1+a_n)/2` quando aplicável. A soma finita da PG para q diferente de 1 pode usar `S_n = a_1(q^n−1)/(q−1)`. Essas fórmulas representam acumulação de diferenças ou multiplicações sucessivas, não símbolos arbitrários.",
    "new": "Compare duas sequências a partir do mesmo primeiro termo, 2.\n\n| Posição n | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|\n| PA: soma 3 | 2 | 5 | 8 | 11 | 14 |\n| PG: multiplica por 3 | 2 | 6 | 18 | 54 | 162 |\n\nNa **PA**, a_n = a_1 + (n−1)r. Com a1 = 5 e r = 3, o quinto termo é 5 + 4 × 3 = 17.\n\nNa **PG**, a_n = a_1 × q^(n−1) para n ≥ 2; a_1 é dado. Com a1 = 2 e q = 3, o quarto termo é 2 × 3³ = 54.\n\nPara somar os primeiros n termos:\n\n- PA: S_n = n(a_1+a_n)/2.\n- PG com q ≠ 1: S_n = a_1(q^n−1)/(q−1).\n- PG com q = 1: S_n = n × a_1.\n\nO índice n indica posição, não número de saltos. Do primeiro ao quinto termo, você percorre quatro intervalos."
  },
  {
    "subject": "Raciocínio Lógico",
    "title": "Regra de três e taxas",
    "old": "Na impressão, a taxa é `120/3 = 40 etiquetas por minuto`. Em 5 minutos teremos `40×5 = 200`. A **regra de três** organiza essa proporcionalidade quando existe fator comum. Para inversa, se quatro pessoas concluem uma tarefa em seis horas e oito pessoas igualmente produtivas trabalham na mesma tarefa, o tempo ideal seria três horas; o produto `pessoas×tempo` permanece constante. Isso exige hipótese de produtividade idêntica e tarefa divisível, e não vale automaticamente em qualquer atividade humana.",
    "new": "**Caso 1 — proporcionalidade direta.** Uma máquina imprime 120 etiquetas em 3 minutos. A taxa é 120 ÷ 3 = 40 etiquetas/minuto.\n\n| Tempo | Produção à mesma taxa |\n|---|---|\n| 1 minuto | 40 etiquetas |\n| 3 minutos | 120 etiquetas |\n| 5 minutos | 200 etiquetas |\n\n**Caso 2 — proporcionalidade inversa.** Quatro pessoas fazem uma tarefa em 6 horas. Com trabalho fixo e produtividade individual igual, precisamos de 4 × 6 = 24 pessoa-horas.\n\n| Pessoas | Horas | Produto |\n|---|---|---|\n| 4 | 6 | 24 |\n| 8 | 3 | 24 |\n| 12 | 2 | 24 |\n\nNa relação direta, o quociente produção/tempo é constante. Na inversa, o produto pessoas × tempo é constante. A segunda relação pressupõe tarefa divisível, produtividade igual e ausência de interferência relevante. Não vale automaticamente para qualquer atividade humana."
  },
  {
    "subject": "Língua Portuguesa",
    "title": "Crase e regência",
    "old": "**Por que há crase?** O acento grave indica, em muitos casos, a fusão de preposição a com artigo feminino a/as. Em 'Vou à clínica', o verbo ir pede preposição a e 'clínica' admite artigo a: a+a=à. Teste trocando por masculino: 'vou ao hospital' sugere a fusão correspondente. Em 'Entreguei o exame a Maria', pode haver variação conforme o uso de artigo com nome próprio e contexto; não aplique regra cega. Antes de verbos, como 'começou a estudar', em geral não existe artigo feminino e não há crase. Locuções femininas como 'à noite' e 'às vezes' costumam receber acento, conforme regras de uso. Não confunda crase (fenômeno) com acento grave (sinal).",
    "new": "Faça duas perguntas, nesta ordem:\n\n1. O termo anterior exige ou admite a preposição **a** nesta construção?\n2. O termo seguinte admite artigo feminino **a/as** ou uma forma que se combine com a preposição, como aquele/aquela/aquilo?\n\n| Frase | Análise | Resultado |\n|---|---|---|\n| Fui à clínica | ir a + a clínica | Crase |\n| Visitei a clínica | visitar, nesse uso, não pede preposição | Só artigo |\n| Entreguei a ela | preposição, mas sem artigo diante de ela | Sem crase |\n| Começou a estudar | preposição antes de infinitivo | Sem crase |\n| Referi-me àquela norma | a + aquela | Crase |\n\nO teste do masculino ajuda: fui ao hospital → fui à clínica; visitei o hospital → visitei a clínica. Com nome próprio feminino, como Maria, o uso do artigo pode variar e tornar o acento facultativo em certos contextos. Locuções femininas consagradas, como à noite e às vezes, seguem regras próprias.\n\n**Não confunda:** crase é a fusão; acento grave é o sinal que a indica na escrita."
  },
  {
    "subject": "Língua Portuguesa",
    "title": "Concordância verbal e haver/fazer",
    "old": "Uma locução verbal também respeita a impessoalidade de **haver** existencial: **'Deve haver alternativas'**, e não *'Devem haver alternativas'*. O auxiliar assume o singular. Se trocarmos por **existir**, a concordância muda: **'Devem existir alternativas'**. Trocar palavras sem ajustar a estrutura pode gerar erro.",
    "new": "Compare as construções antes de decorar a palavra “haver”.\n\n| Sentido | Forma correta | Por quê? |\n|---|---|---|\n| Existência | Há vagas. | Haver impessoal, sem sujeito |\n| Existência no passado | Havia vagas. | Complemento plural não comanda o verbo |\n| Existência com auxiliar | Deve haver vagas. | Impessoalidade alcança o auxiliar |\n| Verbo existir | Devem existir vagas. | Vagas é sujeito plural |\n| Tempo decorrido | Faz três meses. | Fazer impessoal nesse sentido |\n| Tempo com auxiliar | Deve fazer dois meses. | Auxiliar permanece no singular |\n\nLeia “devem existir vagas” como “vagas devem existir”: a inversão revela o sujeito. Não é possível fazer a mesma análise com o haver existencial, pois ele não possui sujeito.\n\nNão use o numeral de “três meses” para escolher o plural de fazer. O que importa é a função sintática."
  },
  {
    "subject": "Língua Portuguesa",
    "title": "Pontuação: orações e restrições",
    "old": "**Vírgula distingue oração restritiva de explicativa.** 'Os servidores que estavam desligados foram reiniciados' seleciona apenas os servidores desligados; 'Os servidores, que estavam desligados, foram reiniciados' pode apresentar a condição como informação acessória sobre todos os servidores referidos. Uma oração subordinada adjetiva restritiva, em regra, não fica isolada por vírgulas; a explicativa fica. Aposto explicativo também costuma ser isolado: 'Ana, coordenadora do setor, assinou'. Não separe sujeito e verbo: 'Os profissionais da recepção, chegaram' é inadequado nessa estrutura. A pontuação é sintática e semântica, não simplesmente pausa de leitura; orações deslocadas e intercalações exigem análise própria.",
    "new": "Imagine um conjunto de 10 servidores. Quatro estavam desligados.\n\n| Redação | Interpretação |\n|---|---|\n| Os servidores que estavam desligados foram reiniciados. | Seleciona o subconjunto dos desligados; no cenário, 4. |\n| Os servidores, que estavam desligados, foram reiniciados. | Apresenta a condição como explicação sobre todos os servidores referidos. |\n\nA segunda frase não descreve adequadamente os 10 servidores do cenário se somente quatro estavam desligados. A diferença não é apenas de pausa: altera o alcance da informação.\n\nOutras vírgulas têm funções diferentes: “Ana, coordenadora do setor, assinou” contém aposto explicativo; “Equipe, revisem os dados” contém vocativo. Já “Os profissionais da recepção, chegaram” separa incorretamente sujeito e verbo.\n\nUma expressão intercalada pode ser isolada por duas vírgulas. Procure a estrutura sintática antes de julgar a pontuação."
  },
  {
    "subject": "Língua Portuguesa",
    "title": "Coesão: referência e conectivos",
    "old": "**Coesão liga elementos; coerência mantém sentido.** Coesão referencial ocorre quando pronome ou expressão retoma referente: 'A médica avaliou o exame. Ela assinou o laudo.' Coesão sequencial conecta relações: 'portanto' indica conclusão, 'porém' oposição, 'porque' causa/explicação conforme construção, 'embora' concessão. Trocar 'porque' por 'apesar de' pode inverter relação lógica mesmo que a frase continue gramatical. Um texto pode repetir palavras e ainda ser coerente, ou usar conectivos e ser contraditório. Leia a frase antes e depois da substituição, identifique o referente de cada pronome e teste se quantificadores, negações e tempo verbal foram preservados. 'Esse' e 'aquele' variam segundo referências espaciais, temporais e discursivas.",
    "new": "Observe como a escolha de uma palavra modifica a relação entre duas ideias.\n\n| Relação | Conectivo | Exemplo |\n|---|---|---|\n| Causa | porque | O serviço caiu porque faltou energia. |\n| Conclusão | portanto | Faltou energia; portanto, o serviço caiu. |\n| Oposição | porém | Faltou energia, porém o serviço continuou. |\n| Concessão | embora | Embora faltasse energia, o serviço continuou. |\n| Condição | se | Se faltar energia, acione a contingência. |\n\nCoesão referencial: “A médica avaliou o exame. Ela assinou o laudo.” Ela retoma médica. Coesão sequencial: o conectivo orienta a relação entre proposições. Coerência exige que as ideias sejam compatíveis no contexto, não apenas conectadas.\n\nEm reescrita, confira três pontos: o referente dos pronomes, a relação entre orações e a preservação de quantificadores, negações e tempos verbais. Demonstrativos como esse e aquele dependem também de referência espacial, temporal ou discursiva."
  },
  {
    "subject": "Língua Portuguesa",
    "title": "Sintaxe: oração e funções",
    "old": "**Encontre os termos pelo verbo.** Em 'A equipe enviou o laudo ao médico', 'a equipe' é sujeito, 'enviou' verbo, 'o laudo' objeto direto (sem preposição exigida) e 'ao médico' objeto indireto (com preposição a exigida pelo verbo enviar nessa construção). Predicado é o que se declara sobre o sujeito e inclui o verbo e complementos. Adjunto adnominal caracteriza substantivo; adjunto adverbial indica circunstâncias como tempo, lugar e modo. Predicativo atribui característica ao sujeito ou objeto: 'O exame ficou pronto'. Não determine função sintática apenas pela ordem: 'Chegaram os pacientes' tem sujeito posposto. Verbos impessoais, como 'há' indicando existência, não possuem sujeito.",
    "new": "Separe a oração em partes antes de classificar:\n\n**A equipe enviou o laudo ao médico ontem.**\n\n| Trecho | Função | Como reconhecer |\n|---|---|---|\n| A equipe | Sujeito | Núcleo equipe orienta a concordância |\n| enviou | Verbo | Núcleo verbal da ação |\n| o laudo | Objeto direto | O que foi enviado, sem preposição exigida |\n| ao médico | Objeto indireto | Destinatário introduzido por preposição |\n| ontem | Adjunto adverbial | Circunstância de tempo |\n\nO predicado é “enviou o laudo ao médico ontem”. Compare adjunto adnominal, que caracteriza um substantivo (“o laudo técnico”), com predicativo, que atribui característica ao sujeito ou objeto (“o laudo ficou pronto”).\n\nNão dependa da posição das palavras: “Chegaram os pacientes” tem sujeito posposto. E “Há pacientes” usa haver impessoal, sem sujeito."
  },
  {
    "subject": "Redes de Computadores",
    "title": "CIDR e cálculo de hosts",
    "old": "Para descobrir o bloco, subtraia o prefixo de 32: `32 − 27 = 5`. Assim, cada sub-rede desse tamanho contém 32 endereços. No último octeto, os blocos começam em 0, 32, 64, 96 e assim por diante. O número 37 está no intervalo de 32 a 63: a **rede** é `10.20.4.32` e o **broadcast** tradicional é `10.20.4.63`. Numa sub-rede IPv4 convencional, os endereços utilizáveis vão de `.33` a `.62`, somando 30. A fórmula de hosts `2⁵−2` desconta rede e broadcast; existem exceções específicas, como `/31`, então não a trate como regra universal.",
    "new": "**Exemplo completo: 10.20.4.37/27.** Um IPv4 tem 32 bits; /27 reserva 27 para o prefixo, restando 5. Portanto, o bloco contém 2⁵ = 32 endereços.\n\n| Bloco no último octeto | Intervalo |\n|---|---|\n| 1 | 0–31 |\n| 2 | 32–63 |\n| 3 | 64–95 |\n| 4 | 96–127 |\n\nO valor 37 está no segundo bloco. Assim:\n\n| Item | Endereço |\n|---|---|\n| Rede | 10.20.4.32 |\n| Primeiro host convencional | 10.20.4.33 |\n| Último host convencional | 10.20.4.62 |\n| Broadcast | 10.20.4.63 |\n| Máscara | 255.255.255.224 |\n\nSão 32 endereços totais e 30 utilizáveis no modelo convencional (32 − 2). O /31 usado em enlaces ponto a ponto e o /32 têm usos próprios; não aplique automaticamente a subtração de dois a esses prefixos."
  },
  {
    "subject": "Redes de Computadores",
    "title": "ARP, tabela MAC e encaminhamento",
    "old": "Quando não há entrada válida no cache ARP, o computador pode enviar um **ARP Request** em broadcast no enlace local, perguntando quem possui o IPv4 desejado. A interface apropriada responde com um **ARP Reply**, informando seu MAC. O computador então pode preparar o quadro destinado a esse endereço. O **switch**, por sua vez, aprende associações de **MAC de origem → porta física** ao receber quadros e usa sua tabela MAC para encaminhar para a porta conhecida do destinatário. São dois processos distintos: ARP relaciona IPv4 e MAC; o switch aprende por onde os MACs aparecem.",
    "new": "Separe as duas tabelas: uma fica no host ou roteador que resolve vizinhos IPv4; a outra pertence ao switch que aprende endereços no enlace.\n\n| Mecanismo | O que relaciona | Exemplo |\n|---|---|---|\n| Cache ARP | IPv4 do vizinho → MAC | 192.168.1.1 → MAC do gateway |\n| Tabela MAC do switch | MAC aprendido → porta (na VLAN) | MAC do gateway → porta 5 |\n\n**Caminho da comunicação:** o host precisa do MAC local; envia ARP Request em broadcast se não tiver uma entrada válida. O vizinho apropriado responde com ARP Reply informando seu MAC. O host monta o quadro Ethernet.\n\nO switch aprende o **MAC de origem** ao receber o quadro. Para encaminhar, consulta o **MAC de destino** na tabela da VLAN; se conhecido, usa a porta correspondente. Se for unicast desconhecido, normalmente inunda as portas elegíveis da VLAN, exceto a de entrada.\n\nARP não ensina a rota IP e o switch não precisa consultar ARP para comutar quadros."
  },
  {
    "subject": "Redes de Computadores",
    "title": "DNS: registros e resolução",
    "old": "O registro **A** associa um nome a um endereço IPv4; **AAAA** associa a IPv6. Um **CNAME** registra um nome canônico como alvo de outro nome, sujeito às regras de coexistência de registros. O **MX** identifica servidores responsáveis pelo recebimento de e-mails de um domínio; **NS** identifica servidores de nomes relacionados à autoridade de uma zona. A consulta pode ser feita a um **resolvedor recursivo**, que busca ou devolve uma resposta em cache. **TTL** (*Time To Live*) representa o tempo por que uma resposta pode permanecer em cache, ajudando a reduzir consultas repetidas.",
    "new": "DNS responde perguntas sobre nomes. Não é um serviço que fornece automaticamente configuração IP ao computador.\n\n| Registro | Pergunta respondida | Exemplo ilustrativo |\n|---|---|---|\n| A | Qual IPv4 deste nome? | portal.exemplo.test → 192.0.2.10 |\n| AAAA | Qual IPv6 deste nome? | portal.exemplo.test → 2001:db8::10 |\n| CNAME | Qual é o nome canônico deste alias? | www → portal.exemplo.test |\n| MX | Quem recebe e-mail para este domínio? | mail.exemplo.test |\n| NS | Quais servidores de nomes atendem esta zona? | ns1.exemplo.test |\n\nO resolvedor recursivo consulta o cache ou busca a resposta na hierarquia DNS. O TTL indica por quanto tempo o registro pode permanecer em cache, sujeito ao comportamento do resolvedor.\n\nCNAME é um alias de nome, sujeito às regras de coexistência de registros; não é redirecionamento HTTP. MX aponta para nomes de servidores, não diretamente para endereços IP. Use A ou AAAA para resolver esses nomes quando necessário."
  },
  {
    "subject": "Redes de Computadores",
    "title": "DHCP e DORA",
    "old": "Na obtenção clássica de endereço IPv4, o cliente ainda não conhece seu IP e pode iniciar a descoberta por **DHCPDISCOVER**. Servidores que recebem a descoberta podem enviar **DHCPOFFER**, propondo endereço e parâmetros. O cliente anuncia sua escolha com **DHCPREQUEST**. O servidor confirma o uso com **DHCPACK**.",
    "new": "Quando o computador entra em uma rede IPv4 sem configuração, precisa obter um endereço e outros parâmetros. O diálogo clássico é DORA:\n\n| Ordem | Mensagem | Quem envia | Significado |\n|---|---|---|---|\n| 1 | Discover | Cliente | Há algum servidor DHCP? |\n| 2 | Offer | Servidor | Posso oferecer esta configuração. |\n| 3 | Request | Cliente | Solicito a configuração escolhida. |\n| 4 | ACK | Servidor | Confirmei a concessão. |\n\nA configuração pode incluir máscara, gateway, DNS e tempo de concessão. Oferta ainda não é confirmação definitiva. Em DHCPv4, a descoberta inicial usa normalmente broadcast; a presença de relay permite atender outras sub-redes. Renovações nem sempre repetem todas as quatro mensagens."
  },
  {
    "subject": "Sistemas Operacionais e Virtualização",
    "title": "RAID e disponibilidade",
    "old": "No **RAID 1**, conhecido como espelhamento, a gravação é mantida em cópias em discos do conjunto. Imagine dois discos de 1 TB: em uma configuração de espelho simples, os dois guardam os mesmos dados, de modo que a capacidade útil é aproximadamente **1 TB**, não 2 TB.",
    "new": "Antes de memorizar níveis, imagine discos idênticos de 1 TB e compare capacidade e proteção.\n\n| Arranjo ilustrativo | Capacidade útil aproximada | Falhas de disco toleradas |\n|---|---|---|\n| RAID 0, 2 discos | 2 TB | Nenhuma |\n| RAID 1, espelho de 2 discos | 1 TB | Uma |\n| RAID 5, 4 discos | 3 TB | Uma |\n| RAID 6, 4 discos | 2 TB | Duas |\n| RAID 10, 4 discos em pares espelhados | 2 TB | Uma garantida; outras dependem dos pares |\n\nNo RAID 1, ambos os discos guardam cópias dos mesmos dados. A capacidade não dobra. RAID 5 usa paridade distribuída; RAID 6, dupla paridade; RAID 10 combina espelhamento e distribuição. Os números são ideais, antes de overhead do sistema e diferenças de tamanho.\n\n**RAID protege contra certos tipos de falha de disco; não é backup.** Uma exclusão indevida pode afetar todas as cópias do arranjo."
  },
  {
    "subject": "Segurança da Informação",
    "title": "Criptografia simétrica, assimétrica e hash",
    "old": "Na cifra **simétrica**, participantes que precisam decifrar compartilham chave apropriada; AES é um algoritmo conhecido. Na **assimétrica**, usa-se par de chaves matematicamente relacionado: **pública** e **privada**. Em criptografia de chave pública, a operação realizada por uma chave possui papel diferente da outra conforme o esquema. **Assinatura digital** permite verificar autenticidade e integridade de mensagem sob suposições de segurança do algoritmo, usando a chave privada para assinar e a pública para verificar. Uma função **hash** como SHA-256 não é cifra reversível: normalmente não se 'descriptografa' o hash para recuperar o arquivo.",
    "new": "Antes de escolher uma tecnologia, identifique a propriedade que deseja obter.\n\n| Mecanismo | Chaves / operação | Finalidade típica |\n|---|---|---|\n| Cifra simétrica (AES) | Chave secreta compartilhada | Confidencialidade |\n| Criptografia assimétrica | Par de chaves pública e privada, conforme esquema | Cifração, estabelecimento de chaves ou assinatura, conforme algoritmo |\n| Assinatura digital | Chave privada assina; pública verifica | Autenticidade e integridade verificáveis |\n| Hash (SHA-256) | Resumo de tamanho fixo, sem chave no hash comum | Comparação de integridade; componente de outros mecanismos |\n\nImagine um documento: cifrá-lo impede leitura indevida se as chaves forem protegidas; assiná-lo permite verificar autoria e alteração sob as condições de confiança; calcular um hash permite comparar com um resumo confiável.\n\nHash não é cifra reversível. Um hash sozinho não comprova autoria, pois qualquer pessoa que modifique o documento pode recalculá-lo. Para armazenamento de senhas, use funções apropriadas com salt e custo ajustável, não apenas SHA-256 direto."
  },
  {
    "subject": "Banco de Dados e SQL",
    "title": "JOIN e cardinalidade",
    "old": "Um JOIN com condição inadequada pode criar explosão de linhas: se não relacionar corretamente IDs, dados de muitos clientes podem combinar com pedidos errados. Isso influencia `COUNT(*)`, que conta linhas do resultado, e `COUNT(p.id)`, que conta valores não nulos da coluna de pedidos. Para listar clientes sem pedido, um LEFT JOIN com `WHERE p.id IS NULL` é uma solução típica. Entenda primeiro a correspondência entre entidades antes de escolher tipo de JOIN.",
    "new": "Visualize duas tabelas: Clientes (Ana, Bruno, Carla) e Pedidos (Ana: 101 e 102; Bruno: 103). Carla não tem pedido.\n\n| Cliente | Pedido no LEFT JOIN |\n|---|---|\n| Ana | 101 |\n| Ana | 102 |\n| Bruno | 103 |\n| Carla | NULL |\n\nINNER JOIN retornaria as três primeiras linhas. LEFT JOIN preserva Carla, completando as colunas de pedido com NULL.\n\n- COUNT(*) sobre esse resultado: 4 linhas.\n- COUNT(p.id): 3 pedidos, pois NULL não entra nessa contagem.\n- WHERE p.id IS NULL: Carla, assumindo p.id não nulo nos pedidos existentes.\n\nUma condição ON inadequada pode combinar pedidos e clientes sem relação e multiplicar linhas. Antes de contar, determine o que cada linha do resultado representa. O crescimento de linhas em uma relação um-para-muitos não é, por si só, erro."
  },
  {
    "subject": "Banco de Dados e SQL",
    "title": "GROUP BY e HAVING",
    "old": "Quando a condição envolve `COUNT(*) > 5`, em SQL de consulta agrupada o lugar típico é **HAVING**, não WHERE. Quando envolve `status='pago'`, pode ser WHERE antes de agregar. Não conclua que GROUP BY ordena resultados; uma ordem determinística exige ORDER BY. Bancas também cobram que COUNT(coluna) desconsidera NULL, ao passo que COUNT(*) conta linhas.",
    "new": "Pense em uma lista de pedidos pagos e pendentes. Queremos apenas clientes com pelo menos dois pedidos pagos.\n\n```sql\nSELECT cliente_id, COUNT(*) AS total\nFROM pedidos\nWHERE status = 'pago'\nGROUP BY cliente_id\nHAVING COUNT(*) >= 2\nORDER BY total DESC;\n```\n\n| Etapa lógica | O que faz |\n|---|---|\n| FROM | Obtém as linhas de pedidos |\n| WHERE | Descarta pedidos não pagos |\n| GROUP BY | Reúne linhas do mesmo cliente |\n| HAVING | Descarta grupos com menos de dois pedidos |\n| SELECT | Apresenta cliente e contagem |\n| ORDER BY | Ordena os resultados |\n\nÉ uma ordem lógica para entender a consulta, não uma afirmação sobre a ordem física do plano de execução. COUNT(coluna) ignora NULL; COUNT(*) conta linhas. GROUP BY por si só não garante ordenação."
  },
  {
    "subject": "Banco de Dados e SQL",
    "title": "Transações ACID e isolamento",
    "old": "O macete é associar cada propriedade a uma pergunta: tudo ou nada? (**A**); regras continuam válidas? (**C**); concorrentes se enxergam indevidamente? (**I**); o confirmado permanece? (**D**).",
    "new": "Use a mesma transferência de R$ 100 para diferenciar as quatro letras.\n\n| Propriedade | Pergunta | Exemplo |\n|---|---|---|\n| Atomicidade | Tudo ou nada? | Débito e crédito confirmam juntos ou são desfeitos. |\n| Consistência | As regras de integridade são respeitadas? | Restrições e invariantes aplicáveis continuam válidos se a transação é correta. |\n| Isolamento | Como transações concorrentes interagem? | Evitar ou controlar observações de estados intermediários conforme o nível adotado. |\n| Durabilidade | O confirmado permanece? | Após COMMIT, as alterações resistem às falhas previstas pelo mecanismo e configuração. |\n\nBEGIN inicia a unidade de trabalho; COMMIT confirma; ROLLBACK desfaz alterações não confirmadas. A aplicação ainda precisa definir corretamente suas regras de negócio: ACID não corrige uma transferência programada com valor errado.\n\nIsolamento não significa que todas as transações necessariamente executam uma de cada vez. Níveis de isolamento e mecanismos de concorrência determinam os fenômenos permitidos."
  },
  {
    "subject": "Governança e Gestão de TI",
    "title": "ITIL: incidente, problema e mudança",
    "old": "Uma falha no sistema de senha pode ser incidente, e o suporte utiliza contorno para restabelecer atendimento. Se a falha volta diariamente, a equipe investiga logs e dependências para gerenciar problema. Se descobre necessidade de nova versão, planeja uma mudança com avaliação de risco, janela, testes e reversão. **Impacto** informa quantas pessoas e serviços foram afetados; **urgência** informa a rapidez necessária. Ambos podem orientar a prioridade do incidente.",
    "new": "Acompanhe uma falha fictícia no portal de serviços.\n\n| Momento | O que aconteceu | Prática relacionada |\n|---|---|---|\n| 8h | Portal indisponível; suporte aplica contorno e restaura acesso | Incidente |\n| 10h | Equipe investiga por que a falha voltou nos últimos dias | Problema |\n| Depois | Correção permanente é avaliada, autorizada conforme risco e implantada | Habilitação de mudança |\n| Rotina | Servidor solicita criação de conta conforme procedimento | Requisição de serviço |\n\nUm incidente busca minimizar impacto e restaurar serviço; problema trata causas reais ou potenciais de incidentes; mudança considera riscos e condições para alteração. O mesmo evento pode desencadear essas práticas sem que sejam sinônimos.\n\nImpacto descreve consequências e abrangência; urgência descreve a rapidez necessária. Ambos ajudam a definir prioridade conforme critérios da organização. A implantação pode exigir testes e plano de reversão adequados ao risco."
  },
  {
    "subject": "Governança e Gestão de TI",
    "title": "Indicadores: SLA, SLO e SLI",
    "old": "Imagine que, em um mês, 99.000 de 100.000 pedidos relevantes receberam resposta de sucesso conforme definição. O SLI de sucesso é **99%**. Se a meta SLO é **99,9%**, houve diferença de 0,9 ponto percentual, e o objetivo não foi atingido. Um SLA pode especificar esse compromisso, critérios, janelas excluídas, responsabilidades e consequências da não conformidade. A definição do denominador importa: contar todas as requisições, inclusive monitoramento irrelevante, pode distorcer o resultado.",
    "new": "Imagine 100.000 requisições relevantes no mês, das quais 99.000 atendem ao critério de sucesso.\n\n| Termo | Significado | No exemplo |\n|---|---|---|\n| SLI | Indicador medido | 99.000 ÷ 100.000 = 99% |\n| SLO | Objetivo ou meta | 99,9% de sucesso |\n| SLA | Acordo com compromissos e condições | Cláusulas, medição, responsabilidades e consequências acordadas |\n\nO objetivo não foi alcançado: 99,9% − 99% = 0,9 ponto percentual. Se o SLO admite 0,1% de falhas, o orçamento seria 100 falhas em 100.000 requisições. Foram observadas 1.000.\n\nO SLA pode incluir o SLO, mas não é sinônimo de indicador nem de meta interna. Defina denominador, janela de medição e exclusões: misturar tipos de requisição pode produzir uma métrica enganosa."
  }
]

def repair(db):
    stats={"updated":0,"already_reviewed":0,"missing_or_changed":0}
    for p in PATCHES:
        row=db.one("""SELECT l.id,l.body FROM lessons l JOIN topics t ON t.id=l.topic_id
                       JOIN subjects s ON s.id=t.subject_id
                       WHERE t.name=? AND s.name=? AND l.status='publicado'""",
                   (p["title"],p["subject"]))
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

def seed_clarity_v69_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
