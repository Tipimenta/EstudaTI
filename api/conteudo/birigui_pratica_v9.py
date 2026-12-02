"""Prática V9: situações originais e exercícios de aplicação, sem questões oficiais."""
from .birigui_pratica_v1 import item
SOURCE = "Birigui — prática individual v9 (raciocínio, português e indicadores)"
CASES = [
  [
    "ACCESS 2027: Matemática · Geometria analítica",
    "Uma estação A está em (−3, 4) e B em (5, −2). Qual é o ponto médio do segmento AB?",
    [
      [
        "(1, 1)",
        "Média das coordenadas: (−3+5)/2=1 e (4−2)/2=1."
      ],
      [
        "(2, 2)",
        "Somou coordenadas sem dividir por dois."
      ],
      [
        "(4, −3)",
        "É metade de um vetor de deslocamento, não o ponto médio."
      ],
      [
        "(−1, 1)",
        "Inverteu o sinal da média das abscissas."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Geometria analítica",
    "Uma reta perpendicular a y=3x+4 passa pela origem. Qual sua equação?",
    [
      [
        "y=−x/3",
        "Coeficientes angulares de retas perpendiculares não verticais têm produto −1."
      ],
      [
        "y=3x",
        "É paralela à reta dada."
      ],
      [
        "y=−3x",
        "O produto das inclinações seria −9."
      ],
      [
        "y=x/3",
        "O produto das inclinações seria +1."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Geometria analítica",
    "Qual ponto pertence à circunferência de centro (2, −1) e raio 5?",
    [
      [
        "(5, 3)",
        "O deslocamento (3,4) tem comprimento √(9+16)=5."
      ],
      [
        "(2, 3)",
        "Está a quatro unidades do centro."
      ],
      [
        "(7, 4)",
        "Está a √50 unidades."
      ],
      [
        "(−2, −1)",
        "Está a quatro unidades do centro."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Polinômios",
    "Um polinômio P(x)=x³+ax+6 é divisível por x−2. Qual é a?",
    [
      [
        "−7",
        "P(2)=8+2a+6=0, então a=−7."
      ],
      [
        "7",
        "Produziria P(2)=28."
      ],
      [
        "−4",
        "Desconsidera o termo constante."
      ],
      [
        "−3",
        "Desconsidera o termo cúbico."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Polinômios",
    "Qual fator é comum a P(x)=x²−9 e Q(x)=x²−6x+9?",
    [
      [
        "x−3",
        "P=(x−3)(x+3), Q=(x−3)²."
      ],
      [
        "x+3",
        "Não divide Q."
      ],
      [
        "x",
        "Nenhum dos polinômios tem termo constante zero."
      ],
      [
        "x−9",
        "Não é fator de nenhum dos dois."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Polinômios",
    "O polinômio x³−2x²−5x+6 possui raiz 1. Qual é o quociente da divisão por x−1?",
    [
      [
        "x²−x−6",
        "(x−1)(x²−x−6)=x³−2x²−5x+6."
      ],
      [
        "x²−2x−5",
        "A divisão não consiste em retirar o termo constante."
      ],
      [
        "x²+x−6",
        "O produto não tem o coeficiente de x² original."
      ],
      [
        "x²−x+6",
        "O termo constante do produto teria sinal incorreto."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Lógica dedutiva, argumentativa e quantitativa",
    "Todos os analistas são servidores. Nenhum servidor do conjunto considerado é terceirizado. O que se conclui necessariamente?",
    [
      [
        "Nenhum analista desse conjunto é terceirizado",
        "Analistas estão contidos nos servidores, disjuntos dos terceirizados."
      ],
      [
        "Todo servidor é analista",
        "A inclusão não implica reciprocidade."
      ],
      [
        "Todo terceirizado é analista",
        "Contraria a disjunção se houver terceirizados."
      ],
      [
        "Existe pelo menos um analista",
        "As premissas universais não asseguram existência."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Lógica dedutiva, argumentativa e quantitativa",
    "Se a conexão estiver ativa, o monitor exibirá verde. O monitor não exibe verde. Admitindo a premissa verdadeira, qual conclusão é válida?",
    [
      [
        "A conexão não está ativa",
        "É modus tollens: P→Q e ¬Q implicam ¬P."
      ],
      [
        "A conexão está ativa",
        "Contraria a consequência necessária."
      ],
      [
        "O monitor está necessariamente desligado",
        "A premissa não informa por que não exibe verde."
      ],
      [
        "A conexão está ativa e o monitor exibe verde",
        "Contraria a observação."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Lógica dedutiva, argumentativa e quantitativa",
    "Se a fila estiver cheia, há espera. Há espera. Qual é a conclusão lógica sobre a fila?",
    [
      [
        "Não se pode determinar se está cheia",
        "Afirmar o consequente não permite concluir o antecedente."
      ],
      [
        "Está necessariamente cheia",
        "É a falácia da afirmação do consequente."
      ],
      [
        "Está necessariamente vazia",
        "A espera não implica fila vazia."
      ],
      [
        "Não há espera",
        "Contraria a segunda premissa."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Lógica matemática qualitativa",
    "Qual é a negação de (P ∧ Q) ∨ R?",
    [
      [
        "(¬P ∨ ¬Q) ∧ ¬R",
        "De Morgan nega primeiro a disjunção externa e depois a conjunção interna."
      ],
      [
        "(¬P ∧ ¬Q) ∨ ¬R",
        "Não troca os conectivos adequadamente."
      ],
      [
        "¬P ∨ ¬Q ∨ ¬R",
        "A disjunção externa negada exige conjunção."
      ],
      [
        "P ∧ Q ∧ ¬R",
        "Não nega a primeira expressão."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Lógica matemática qualitativa",
    "Para quais valores P e Q a implicação P→Q é falsa?",
    [
      [
        "P verdadeiro e Q falso",
        "É o único caso que viola a promessa condicional."
      ],
      [
        "P falso e Q verdadeiro",
        "A implicação é verdadeira com antecedente falso."
      ],
      [
        "Ambos verdadeiros",
        "A consequência é satisfeita."
      ],
      [
        "Ambos falsos",
        "Na lógica proposicional clássica, a implicação é verdadeira."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Lógica matemática qualitativa",
    "Qual expressão é uma tautologia na lógica clássica?",
    [
      [
        "(P→Q) ∨ P",
        "Equivale a ¬P∨Q∨P, sempre verdadeira."
      ],
      [
        "P ∧ ¬P",
        "É uma contradição."
      ],
      [
        "P ∧ Q",
        "É falsa quando pelo menos uma proposição é falsa."
      ],
      [
        "P→¬P",
        "É falsa quando P é verdadeira."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares",
    "Se A=[[1,2],[0,3]] e B=[[2,0],[1,1]], qual é o elemento da primeira linha e segunda coluna de AB?",
    [
      [
        "2",
        "Produto escalar [1,2]·[0,1]=2."
      ],
      [
        "0",
        "Corresponde a multiplicar apenas os primeiros elementos."
      ],
      [
        "3",
        "Não é o produto escalar solicitado."
      ],
      [
        "4",
        "É outro elemento do produto."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares",
    "Um sistema possui equações x+y=5 e 2x+2y=10. Quantas soluções reais ele tem?",
    [
      [
        "Infinitas",
        "A segunda equação é múltipla da primeira e descreve a mesma reta."
      ],
      [
        "Nenhuma",
        "As equações são compatíveis."
      ],
      [
        "Exatamente uma",
        "Não há duas restrições independentes."
      ],
      [
        "Exatamente duas",
        "A reta possui infinitos pontos."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares",
    "Uma matriz quadrada A de ordem 2 tem determinante −3. Qual é det(2A)?",
    [
      [
        "−12",
        "Cada uma das duas linhas é multiplicada por 2; det(2A)=2²det(A)."
      ],
      [
        "−6",
        "Aplica o fator 2 apenas uma vez."
      ],
      [
        "12",
        "Perde o sinal do determinante."
      ],
      [
        "−3",
        "O escalonamento altera o determinante."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Análise combinatória",
    "Cinco pessoas distintas devem ocupar cinco lugares em fila. Duas pessoas específicas precisam ficar juntas. Quantas filas existem?",
    [
      [
        "48",
        "Trate o par como bloco: 4! posições × 2! ordens internas."
      ],
      [
        "24",
        "Esquece as duas ordens dentro do bloco."
      ],
      [
        "120",
        "Conta todas as filas, sem restrição."
      ],
      [
        "20",
        "Não conta permutações completas."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Análise combinatória",
    "Uma senha didática possui dois caracteres distintos escolhidos entre A, B, C, D e E, seguidos de um algarismo entre 0 e 9. Quantas combinações ordenadas existem?",
    [
      [
        "200",
        "5×4×10, pois as letras não se repetem."
      ],
      [
        "250",
        "Permite repetição das letras."
      ],
      [
        "100",
        "Ignora a ordem das letras."
      ],
      [
        "50",
        "Considera apenas uma letra."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Análise combinatória",
    "Uma equipe de três pessoas será formada entre quatro técnicos e três analistas, com exatamente dois técnicos. Quantas equipes distintas existem?",
    [
      [
        "18",
        "C(4,2)×C(3,1)=6×3=18."
      ],
      [
        "35",
        "Conta todas as escolhas de três entre sete."
      ],
      [
        "36",
        "Distingue a ordem dos dois técnicos indevidamente."
      ],
      [
        "12",
        "Não calcula corretamente as duplas de técnicos."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Probabilidade",
    "Uma caixa tem quatro peças boas e duas defeituosas. Duas são retiradas sem reposição, ao acaso. Qual a chance de exatamente uma ser defeituosa?",
    [
      [
        "8/15",
        "Há 4×2 pares favoráveis e C(6,2)=15 pares possíveis."
      ],
      [
        "1/15",
        "É a chance de retirar as duas defeituosas."
      ],
      [
        "2/15",
        "Subestima o número de pares favoráveis."
      ],
      [
        "4/9",
        "Corresponde a retirada independente com reposição."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Probabilidade",
    "Um dado justo é lançado. Sabendo que o resultado é par, qual a probabilidade de ser maior que 3?",
    [
      [
        "2/3",
        "Entre {2,4,6}, dois resultados satisfazem a condição."
      ],
      [
        "1/3",
        "Usa apenas um resultado favorável."
      ],
      [
        "1/2",
        "É a probabilidade não condicionada de ser maior que 3."
      ],
      [
        "1/6",
        "Considera um único resultado no espaço original."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Probabilidade",
    "Eventos A e B são independentes, com P(A)=0,4 e P(B)=0,5. Qual P(A∪B)?",
    [
      [
        "0,7",
        "0,4+0,5−(0,4×0,5)=0,7."
      ],
      [
        "0,9",
        "Não desconta a interseção."
      ],
      [
        "0,2",
        "É a probabilidade da interseção."
      ],
      [
        "0,1",
        "É a diferença das probabilidades."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Inequações do 2º grau",
    "Qual conjunto resolve (x−2)(x+4)>0?",
    [
      [
        "x<−4 ou x>2",
        "Produto positivo quando os fatores têm o mesmo sinal, fora das raízes."
      ],
      [
        "−4<x<2",
        "Os fatores têm sinais contrários nesse intervalo."
      ],
      [
        "x≤−4 ou x≥2",
        "Inclui raízes, que não atendem à desigualdade estrita."
      ],
      [
        "x>−4",
        "Inclui valores entre as raízes."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Inequações do 2º grau",
    "Qual conjunto resolve −(x−3)²≥0?",
    [
      [
        "{3}",
        "O quadrado é não negativo; seu oposto só pode ser não negativo quando vale zero."
      ],
      [
        "Todos os reais",
        "O oposto é negativo fora de x=3."
      ],
      [
        "x≥3",
        "Para x>3 a expressão é negativa."
      ],
      [
        "Conjunto vazio",
        "x=3 satisfaz a igualdade."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Inequações do 2º grau",
    "Qual conjunto resolve x²+4x+5≤0?",
    [
      [
        "Conjunto vazio",
        "(x+2)²+1 é estritamente positivo para todo real."
      ],
      [
        "x=−2",
        "Nesse ponto a expressão vale 1."
      ],
      [
        "x≤−2",
        "A expressão continua positiva."
      ],
      [
        "Todos os reais",
        "A expressão nunca é não positiva."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Crase: fusão da preposição com artigo",
    "Complete na norma-padrão: O relatório foi entregue ___ diretora e ___ dois assessores.",
    [
      [
        "à / a",
        "Entregar a + a diretora; antes de dois assessores não há artigo feminino."
      ],
      [
        "a / à",
        "Inverte os contextos de ocorrência."
      ],
      [
        "à / à",
        "Acento grave não cabe antes de dois assessores."
      ],
      [
        "a / a",
        "Falta a fusão antes de diretora."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Crase: fusão da preposição com artigo",
    "Qual frase emprega corretamente o acento grave em pronome demonstrativo?",
    [
      [
        "A decisão se refere àquilo que foi acordado.",
        "Referir-se a + aquilo = àquilo."
      ],
      [
        "O técnico examinou àquilo.",
        "Examinar é transitivo direto nesse emprego."
      ],
      [
        "O setor avaliou àquele documento.",
        "Avaliar exige complemento direto nesse contexto."
      ],
      [
        "Nós discutimos àquela proposta.",
        "Discutir a proposta não exige preposição a."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Crase: fusão da preposição com artigo",
    "Em qual opção o acento grave é obrigatório no contexto apresentado?",
    [
      [
        "A reunião começará às nove horas.",
        "Indicação definida de horário: a + as nove horas."
      ],
      [
        "O servidor foi a pé.",
        "Locução com substantivo masculino, sem crase."
      ],
      [
        "O serviço ficará disponível a partir de segunda-feira.",
        "Antes de infinitivo não há artigo."
      ],
      [
        "O documento foi enviado a todos os interessados.",
        "Antes de todos não cabe artigo feminino."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Tipologia e gênero textual",
    "Um texto apresenta resultados de uma pesquisa, explica o método e descreve tabelas, sem defender uma tese. Qual tipologia predomina?",
    [
      [
        "Expositiva",
        "O objetivo central é informar e explicar."
      ],
      [
        "Injuntiva",
        "Não orienta o leitor por comandos."
      ],
      [
        "Narrativa",
        "Não predomina um encadeamento de ações de personagens."
      ],
      [
        "Argumentativa",
        "Não há defesa central de uma tese."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Tipologia e gênero textual",
    "Um manual instrui o leitor a verificar cabos, iniciar o sistema e confirmar indicadores. Qual tipologia predomina?",
    [
      [
        "Injuntiva",
        "As instruções orientam ações do destinatário."
      ],
      [
        "Narrativa",
        "Não conta uma história."
      ],
      [
        "Argumentativa",
        "Não busca convencer mediante defesa de tese."
      ],
      [
        "Descritiva",
        "A função principal não é enumerar características."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Tipologia e gênero textual",
    "Em um editorial, o autor defende ampliar o investimento em bibliotecas e apresenta razões. Qual elemento caracteriza sua organização?",
    [
      [
        "Tese sustentada por argumentos",
        "A defesa de uma posição caracteriza a argumentação."
      ],
      [
        "Sequência de comandos obrigatórios",
        "Isso caracterizaria predominantemente uma instrução."
      ],
      [
        "Descrição estática sem opinião",
        "O texto apresenta posicionamento."
      ],
      [
        "Relato ficcional sem tese",
        "O gênero editorial não exige ficção e aqui há tese."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Pontuação da oração e do período",
    "Qual frase apresenta vírgula empregada corretamente para isolar expressão explicativa intercalada?",
    [
      [
        "O sistema, isto é, a plataforma interna, será atualizado.",
        "A expressão explicativa fica delimitada por vírgulas."
      ],
      [
        "O sistema será, atualizado amanhã.",
        "Separa auxiliar e particípio."
      ],
      [
        "Os técnicos, revisaram o sistema.",
        "Separa sujeito e predicado."
      ],
      [
        "A equipe revisou, o servidor.",
        "Separa verbo e objeto direto."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Pontuação da oração e do período",
    "Compare: Os candidatos que estudaram passaram. Os candidatos, que estudaram, passaram. Qual diferença de sentido é produzida pelas vírgulas?",
    [
      [
        "A primeira restringe o grupo; a segunda explica uma característica atribuída ao grupo referido.",
        "Orações relativas restritivas e explicativas têm alcances diferentes."
      ],
      [
        "As duas obrigatoriamente significam que apenas alguns passaram.",
        "A explicativa não restringe o grupo."
      ],
      [
        "As vírgulas transformam a oração em vocativo.",
        "A oração continua relativa."
      ],
      [
        "A primeira não contém oração subordinada.",
        "Que estudaram é oração subordinada adjetiva."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Pontuação da oração e do período",
    "Qual frase usa ponto e vírgula adequadamente para separar partes de uma enumeração que já contêm vírgulas internas?",
    [
      [
        "Compare três indicadores: disponibilidade, em porcentagem; latência, em milissegundos; vazão, em megabits por segundo.",
        "O ponto e vírgula distingue itens internamente pontuados."
      ],
      [
        "O servidor; foi reiniciado.",
        "Separa sujeito de predicado."
      ],
      [
        "O setor comprou; cabos e fontes.",
        "Separa verbo do objeto."
      ],
      [
        "A equipe; técnica chegou.",
        "Separa substantivo e adjetivo."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Acentuação: oxítonas, paroxítonas e proparoxítonas",
    "Qual par é formado apenas por palavras paroxítonas acentuadas pela regra de terminação em l?",
    [
      [
        "fácil e útil",
        "Ambas têm tonicidade na penúltima sílaba e terminam em l."
      ],
      [
        "café e útil",
        "Café é oxítona."
      ],
      [
        "público e fácil",
        "Público é proparoxítona."
      ],
      [
        "papéis e útil",
        "Papéis é oxítona."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Acentuação: oxítonas, paroxítonas e proparoxítonas",
    "Qual palavra mantém o acento diferencial na terceira pessoa do singular do pretérito perfeito?",
    [
      [
        "pôde",
        "Distingue o passado pôde do presente pode."
      ],
      [
        "pára",
        "O antigo diferencial de parar foi abolido."
      ],
      [
        "pêlo",
        "O antigo acento diferencial foi abolido."
      ],
      [
        "vôo",
        "A grafia atual é voo."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Acentuação: oxítonas, paroxítonas e proparoxítonas",
    "Qual palavra recebe acento por conter i tônico em hiato, sozinho na sílaba?",
    [
      [
        "saída",
        "Sa-í-da contém i tônico em hiato."
      ],
      [
        "série",
        "É paroxítona terminada em ditongo na análise escolar usual."
      ],
      [
        "avó",
        "É oxítona terminada em o."
      ],
      [
        "médico",
        "É proparoxítona."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Sociedade: educação e indicadores sociais",
    "Um município elevou a matrícula escolar, mas os indicadores de aprendizagem ficaram estáveis. Qual conclusão é adequada?",
    [
      [
        "Acesso e aprendizagem são dimensões diferentes e devem ser analisadas conjuntamente.",
        "Mais matrículas não asseguram melhora automática de aprendizagem."
      ],
      [
        "Todo aluno necessariamente aprendeu mais.",
        "Não decorre do aumento de matrículas."
      ],
      [
        "O aumento de matrícula é irrelevante.",
        "Acesso é uma dimensão importante."
      ],
      [
        "Os indicadores são incompatíveis.",
        "É possível que evoluam de modos distintos."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Sociedade: educação e indicadores sociais",
    "Um relatório compara 80% de frequência entre estudantes matriculados com 80% da população em idade escolar matriculada. Por que os percentuais não são equivalentes?",
    [
      [
        "Os denominadores e os eventos medidos são diferentes.",
        "Frequência dos matriculados não equivale à cobertura de matrícula da população."
      ],
      [
        "Toda porcentagem mede a mesma população.",
        "O denominador define a referência."
      ],
      [
        "A frequência sempre inclui quem não está matriculado.",
        "Depende do universo definido."
      ],
      [
        "Os indicadores são obrigatoriamente iguais por terem o mesmo valor.",
        "Igual valor numérico não implica significado igual."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Sociedade: educação e indicadores sociais",
    "Uma política identifica estudantes que abandonaram a escola e oferece busca ativa. Qual problema procura enfrentar diretamente?",
    [
      [
        "Exclusão escolar e interrupção das trajetórias educacionais.",
        "A busca ativa procura localizar e reintegrar estudantes."
      ],
      [
        "A inflação dos alimentos exclusivamente.",
        "Não é o objetivo educacional direto."
      ],
      [
        "O aumento da potência elétrica instalada.",
        "Não se relaciona à matrícula."
      ],
      [
        "A troca automática de todo o currículo.",
        "Não decorre da medida."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Meio ambiente: clima e eventos extremos",
    "Uma cidade amplia áreas permeáveis e instala sistemas de alerta para enchentes. Qual conceito descreve principalmente essas ações?",
    [
      [
        "Adaptação e redução do risco de desastres",
        "Reduzem exposição ou vulnerabilidade a impactos climáticos."
      ],
      [
        "Emissão direta de carbono obrigatória",
        "Não é o propósito principal."
      ],
      [
        "Mitigação exclusivamente pela captura de carbono",
        "As ações descritas tratam impactos e riscos."
      ],
      [
        "Eliminação garantida de todos os eventos extremos",
        "Ações reduzem riscos, não garantem risco zero."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Meio ambiente: clima e eventos extremos",
    "Dois bairros recebem a mesma chuva intensa. Um apresenta maior dano por ocupar áreas inundáveis sem infraestrutura. O que explica a diferença?",
    [
      [
        "Exposição e vulnerabilidade distintas",
        "O risco decorre da interação entre ameaça, exposição e vulnerabilidade."
      ],
      [
        "A chuva necessariamente foi diferente",
        "O enunciado estabelece precipitação igual."
      ],
      [
        "O risco é idêntico sempre que a ameaça é igual",
        "Exposição e vulnerabilidade também importam."
      ],
      [
        "A infraestrutura nunca interfere no dano",
        "Pode reduzir impactos."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Meio ambiente: clima e eventos extremos",
    "Qual distinção entre tempo meteorológico e clima é adequada?",
    [
      [
        "Tempo descreve condições atmosféricas de curto prazo; clima considera padrões de longo prazo.",
        "Escalas temporais e estatísticas são distintas."
      ],
      [
        "Um dia frio invalida qualquer tendência de aquecimento.",
        "Um evento isolado não determina tendência climática."
      ],
      [
        "Clima significa apenas temperatura máxima diária.",
        "Clima envolve múltiplas variáveis e períodos."
      ],
      [
        "Tempo e clima são conceitos sempre intercambiáveis.",
        "Não possuem a mesma escala de análise."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Economia: inflação e custo de vida",
    "Em uma economia hipotética, a inflação anual cai de 8% para 4%, mantendo-se positiva. O que ocorre com o nível geral de preços medido pelo índice?",
    [
      [
        "Continua aumentando, mas a ritmo menor.",
        "Desinflação é redução da taxa positiva, não necessariamente queda de preços."
      ],
      [
        "Cai obrigatoriamente 4%.",
        "Isso confundiria desinflação com deflação."
      ],
      [
        "Fica exatamente constante.",
        "A taxa ainda é positiva."
      ],
      [
        "Dobra necessariamente.",
        "Não decorre da taxa informada."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Economia: inflação e custo de vida",
    "Uma família recebeu reajuste nominal de 10%, enquanto os preços do seu conjunto de referência subiram 10%. Qual alteração real aproximada e exata sob esses fatores?",
    [
      [
        "Zero",
        "1,10/1,10−1=0."
      ],
      [
        "10% de ganho",
        "Ignora a inflação."
      ],
      [
        "20% de ganho",
        "Soma as taxas indevidamente."
      ],
      [
        "10% de perda",
        "Ignora o reajuste nominal."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Economia: inflação e custo de vida",
    "Um índice de preços sobe 5% no primeiro mês e 5% no seguinte. Qual alta acumulada?",
    [
      [
        "10,25%",
        "1,05×1,05−1=0,1025."
      ],
      [
        "10%",
        "Soma simples não considera a base alterada."
      ],
      [
        "5%",
        "Considera apenas um mês."
      ],
      [
        "25%",
        "Multiplica os percentuais de modo inadequado."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Energia: eficiência e consumo",
    "Dois equipamentos entregam a mesma iluminação. Um consome 15 W e outro 60 W durante oito horas. Qual economia de energia resulta da troca do segundo pelo primeiro nesse período?",
    [
      [
        "0,36 kWh",
        "(60−15)×8/1000=0,36 kWh."
      ],
      [
        "0,48 kWh",
        "É o consumo do equipamento de 60 W."
      ],
      [
        "0,12 kWh",
        "É o consumo do equipamento de 15 W."
      ],
      [
        "360 kWh",
        "O resultado 360 está em Wh."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Energia: eficiência e consumo",
    "Um equipamento opera a potência constante de 2 kW por 30 minutos. Qual energia consome?",
    [
      [
        "1 kWh",
        "30 minutos=0,5 h; 2×0,5=1 kWh."
      ],
      [
        "60 kWh",
        "Usa minutos como horas."
      ],
      [
        "4 kWh",
        "Divide a potência pelo tempo em horas."
      ],
      [
        "2 kWh",
        "Equivale a uma hora de funcionamento."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Energia: eficiência e consumo",
    "Uma instituição reduz o consumo mensal, mas mantém o pico de potência. Qual afirmação é correta?",
    [
      [
        "Energia acumulada e demanda máxima são grandezas distintas.",
        "A redução de kWh não garante redução do maior kW instantâneo."
      ],
      [
        "A demanda máxima obrigatoriamente caiu na mesma proporção.",
        "Não decorre da redução de energia."
      ],
      [
        "A energia mensal é medida apenas em kW.",
        "Energia pode ser medida em kWh."
      ],
      [
        "A potência máxima é sempre a soma mensal de kWh.",
        "Confunde grandezas e unidades."
      ]
    ]
  ]
]
NOTES = [
  [
    "ACCESS 2027: Matemática · Geometria analítica",
    "",
    "### Oficina: reta e circunferência\nVetor AB = (xB−xA,yB−yA), distância = √(Δx²+Δy²), ponto médio = ((xA+xB)/2,(yA+yB)/2). Para retas não verticais, m=Δy/Δx. Paralelas têm mesma inclinação; perpendiculares têm produto −1. Uma vertical é perpendicular a uma horizontal. Na circunferência, teste (x−a)²+(y−b)²=r². Não confunda raio com diâmetro ou ponto médio com vetor."
  ],
  [
    "ACCESS 2027: Matemática · Polinômios",
    "",
    "### Oficina: resto, raiz e fator\nSe dividir P(x) por x−a, o resto é P(a). Quando P(a)=0, x−a é fator. Exemplo: P(x)=x³−2x²−5x+6 e P(1)=0. Divisão sintética dos coeficientes 1, −2, −5, 6 por 1 dá quociente 1, −1, −6 e resto zero. P=(x−1)(x−3)(x+2). Verifique pelo produto e pelas raízes. Um termo ausente deve ter coeficiente zero."
  ],
  [
    "ACCESS 2027: Matemática · Análise combinatória",
    "",
    "### Oficina: restrições antes da fórmula\nEscolha primeiro se a ordem importa. Para cargos distintos, use arranjos; para equipes sem função, combinações. Elementos obrigatoriamente juntos podem formar um bloco: conte as posições do bloco e depois sua ordem interna. Exatamente dois técnicos entre quatro e um analista entre três: C(4,2)×C(3,1)=18. Confira se repetição é permitida antes de multiplicar."
  ],
  [
    "ACCESS 2027: Matemática · Probabilidade",
    "",
    "### Oficina: espaço amostral condicionado\nEm P(A|B), restrinja o universo aos resultados de B; depois calcule a proporção favorável a A. Em retiradas sem reposição, a composição muda a cada etapa. Para união, P(A∪B)=P(A)+P(B)−P(A∩B). Somente se independentes, P(A∩B)=P(A)P(B). Eventos mutuamente exclusivos de probabilidade positiva não são independentes."
  ],
  [
    "ACCESS 2027: Matemática · Lógica dedutiva, argumentativa e quantitativa",
    "",
    "### Oficina: argumentos e contraexemplos\nP→Q e P implicam Q (modus ponens); P→Q e ¬Q implicam ¬P (modus tollens). P→Q e Q não implicam P. Para testar, construa contraexemplo com P falso e Q verdadeiro. Premissas universais não implicam existência sem premissa existencial na lógica moderna. Em diagramas de conjuntos, todo A é B significa A⊆B, e não B⊆A."
  ],
  [
    "ACCESS 2027: Português · Tipologia e gênero textual",
    "",
    "### Oficina: gênero versus organização\nNotícia, editorial, manual e ofício são gêneros sociais; exposição, argumentação, narração, descrição e injunção são tipos de organização. Um gênero pode combinar sequências. Observe a finalidade predominante: informar, defender uma posição, relatar eventos, caracterizar algo ou orientar ações. Uma reportagem com citações não se torna automaticamente diálogo; um exemplo narrativo dentro de um editorial pode sustentar uma tese."
  ],
  [
    "ACCESS 2027: Atualidades · Economia: inflação e custo de vida",
    "",
    "### Oficina de índices\nInflação positiva indica aumento do nível de preços medido. Desinflação é desaceleração; deflação é variação negativa. Para duas altas de 5%, multiplique fatores: 1,05²=1,1025. Para ganho real, divida o fator nominal pelo fator de preços. Um reajuste de 10% com inflação de 10% mantém o poder de compra no conjunto de referência. Não use um índice agregado como descrição exata de toda família."
  ],
  [
    "ACCESS 2027: Atualidades · Energia: eficiência e consumo",
    "",
    "### Oficina: potência e energia\nPotência em kW mede taxa de uso de energia; energia em kWh acumula potência ao longo do tempo. Para potência constante, E=P×t. Converta W para kW e minutos para horas. Um equipamento de 2 kW por meia hora usa 1 kWh. Redução de consumo não implica necessariamente redução de pico. Compare eficiência mantendo o mesmo resultado útil, como iluminação equivalente."
  ]
]
def build():
    out=[]
    for title,statement,pairs in CASES:
        title,q=item(title,statement,pairs,27000+len(out))
        q["source"]=SOURCE
        out.append((title,q))
    assert len(out)==48 and len({q["statement"] for _,q in out})==48
    return out
