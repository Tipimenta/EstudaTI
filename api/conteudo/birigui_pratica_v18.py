"""Prática V18: reforço de sete tópicos prioritários de Português e Raciocínio Lógico."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v18 (Português e Raciocínio Lógico)"
CASES=[
  [
    "Compreensão textual · Tema, tese, argumentos e conclusão",
    "Leia: 'Embora o atendimento digital reduza filas, o município deve preservar canais presenciais para atender quem não tem acesso à internet.' Qual é a tese?",
    [
      [
        "Preservar canais presenciais juntamente com o atendimento digital.",
        "A recomendação central é preservar alternativas de atendimento."
      ],
      [
        "Eliminar o atendimento digital.",
        "O texto reconhece a vantagem do digital."
      ],
      [
        "Aumentar filas presenciais.",
        "Não defende aumento de filas."
      ],
      [
        "Todos os cidadãos possuem internet.",
        "O texto reconhece a existência de exclusão digital."
      ]
    ]
  ],
  [
    "Compreensão textual · Tema, tese, argumentos e conclusão",
    "Leia: 'O laboratório passou a registrar falhas. Em três meses, o tempo médio de reparo caiu de oito para cinco horas. Por isso, convém manter o registro.' Qual trecho funciona como evidência para a conclusão?",
    [
      [
        "A queda do tempo médio de oito para cinco horas.",
        "A redução observada é o dado apresentado para sustentar a recomendação."
      ],
      [
        "A expressão por isso.",
        "O conectivo sinaliza conclusão, não é a evidência."
      ],
      [
        "A recomendação de manter o registro.",
        "Esse trecho apresenta a própria conclusão."
      ],
      [
        "A palavra laboratório.",
        "A palavra apenas identifica o local."
      ]
    ]
  ],
  [
    "Compreensão textual · Tema, tese, argumentos e conclusão",
    "Leia: 'A digitalização traz benefícios, desde que acompanhada de treinamento.' Qual relação é introduzida por desde que?",
    [
      [
        "Condição",
        "O treinamento é apresentado como condição para os benefícios."
      ],
      [
        "Causa comprovada",
        "O período não apresenta comprovação causal."
      ],
      [
        "Comparação",
        "Não compara grandezas."
      ],
      [
        "Conclusão",
        "Não introduz conclusão."
      ]
    ]
  ],
  [
    "Compreensão textual · Tema, tese, argumentos e conclusão",
    "Leia: 'A equipe afirma que os testes são dispensáveis. Entretanto, a última atualização provocou falhas não previstas.' Qual função tem o segundo período?",
    [
      [
        "Contrapor um fato à afirmação anterior.",
        "Entretanto introduz contraste, e as falhas questionam a dispensa dos testes."
      ],
      [
        "Repetir a afirmação anterior.",
        "O segundo período não reafirma a dispensa."
      ],
      [
        "Apresentar definição de teste.",
        "Não define teste."
      ],
      [
        "Estabelecer ordem cronológica de treinamento.",
        "O foco é a oposição entre afirmação e evidência."
      ]
    ]
  ],
  [
    "Compreensão textual · Texto verbal, não verbal e multimodal",
    "Um gráfico de barras apresenta meses, números e alturas proporcionais. Qual recurso não verbal comunica principalmente a comparação?",
    [
      [
        "A altura relativa das barras.",
        "A representação visual das alturas permite comparar magnitudes."
      ],
      [
        "A ortografia dos nomes dos meses.",
        "A grafia é recurso verbal."
      ],
      [
        "O título escrito isoladamente.",
        "O título contextualiza, mas não representa as magnitudes."
      ],
      [
        "A pontuação da legenda.",
        "A pontuação não codifica os valores."
      ]
    ]
  ],
  [
    "Compreensão textual · Texto verbal, não verbal e multimodal",
    "Uma placa contém apenas uma silhueta de pedestre cortada por uma faixa vermelha. Qual linguagem predomina?",
    [
      [
        "Não verbal.",
        "O significado é transmitido por símbolo e forma visual."
      ],
      [
        "Verbal escrita.",
        "Não há palavras."
      ],
      [
        "Narrativa literária.",
        "Não apresenta enredo."
      ],
      [
        "Discurso direto.",
        "Não reproduz fala."
      ]
    ]
  ],
  [
    "Compreensão textual · Texto verbal, não verbal e multimodal",
    "Uma campanha exibe um reservatório vazio e a frase 'Cada gota conta'. Qual efeito resulta da combinação?",
    [
      [
        "A imagem contextualiza e reforça a mensagem verbal.",
        "A composição orienta a interpretação sobre economia de água."
      ],
      [
        "A frase perde necessariamente seu sentido.",
        "A imagem pode reforçar a frase."
      ],
      [
        "O texto se torna exclusivamente não verbal.",
        "Há linguagem escrita."
      ],
      [
        "A imagem comprova uma taxa estatística exata.",
        "Não são apresentados dados quantitativos."
      ]
    ]
  ],
  [
    "Compreensão textual · Texto verbal, não verbal e multimodal",
    "Uma tabela informa que janeiro teve 20 chamados e fevereiro teve 30. Um gráfico sem escala mostra barras de alturas iguais. Qual avaliação é adequada?",
    [
      [
        "Há incoerência entre a representação gráfica e os valores informados.",
        "As alturas iguais não refletem a diferença, caso representem os mesmos totais."
      ],
      [
        "Os dados demonstram igualdade.",
        "20 e 30 são diferentes."
      ],
      [
        "A linguagem visual sempre prevalece sobre números.",
        "É preciso conferir coerência entre os modos."
      ],
      [
        "Não é possível comparar os valores escritos.",
        "Os números permitem comparação."
      ]
    ]
  ],
  [
    "Concordância verbal: sujeito composto e impessoalidade",
    "Qual frase está de acordo com a norma-padrão?",
    [
      [
        "Faz três anos que o sistema foi instalado.",
        "Fazer indicando tempo decorrido é impessoal e fica no singular."
      ],
      [
        "Fazem três anos que o sistema foi instalado.",
        "Nesse sentido, fazer não concorda com anos."
      ],
      [
        "Houveram três falhas.",
        "Haver existencial é impessoal."
      ],
      [
        "Existia três falhas.",
        "Existir concorda com o sujeito plural."
      ]
    ]
  ],
  [
    "Concordância verbal: sujeito composto e impessoalidade",
    "Qual frase apresenta concordância adequada?",
    [
      [
        "Devem existir novas alternativas.",
        "Existir possui sujeito plural, que orienta a concordância da locução."
      ],
      [
        "Devem haver novas alternativas.",
        "Haver existencial torna a locução impessoal."
      ],
      [
        "Deve existir novas alternativas.",
        "O sujeito é novas alternativas, no plural."
      ],
      [
        "Houveram novas alternativas.",
        "Haver existencial permanece no singular."
      ]
    ]
  ],
  [
    "Concordância verbal: sujeito composto e impessoalidade",
    "Em 'O servidor e a estação permaneceram ligados', por que o verbo está no plural?",
    [
      [
        "O sujeito composto está anteposto ao verbo.",
        "Dois núcleos do sujeito anteposto exigem concordância plural."
      ],
      [
        "A palavra estação está no plural.",
        "Estação está no singular."
      ],
      [
        "Permanecer é sempre impessoal.",
        "Permanecer admite sujeito."
      ],
      [
        "O predicativo exige qualquer verbo no plural.",
        "A concordância verbal depende do sujeito."
      ]
    ]
  ],
  [
    "Concordância verbal: sujeito composto e impessoalidade",
    "Assinale a frase correta na norma-padrão.",
    [
      [
        "Vendem-se equipamentos usados.",
        "Com verbo transitivo direto e se apassivador, equipamentos usados é sujeito plural."
      ],
      [
        "Vende-se equipamentos usados.",
        "O verbo deve concordar com o sujeito paciente."
      ],
      [
        "Precisam-se de técnicos.",
        "Precisar de com se indeterminador fica no singular."
      ],
      [
        "Tratam-se de novos contratos.",
        "Tratar-se de nessa construção permanece no singular."
      ]
    ]
  ],
  [
    "Análise combinatória: arranjos e combinações",
    "De oito candidatos, serão escolhidos presidente e secretário, sem acumulação de cargos. Quantas escolhas?",
    [
      [
        "56",
        "Há 8 opções para presidente e 7 para secretário: 8×7=56."
      ],
      [
        "28",
        "28 conta pares sem distinguir cargos."
      ],
      [
        "64",
        "64 permite a mesma pessoa ocupar ambos."
      ],
      [
        "16",
        "16 soma escolhas em vez de multiplicar."
      ]
    ]
  ],
  [
    "Análise combinatória: arranjos e combinações",
    "De sete servidores, três integrarão comissão sem cargos distintos. Quantas comissões?",
    [
      [
        "35",
        "C(7,3)=7×6×5/(3×2×1)=35."
      ],
      [
        "210",
        "210 considera ordenação dos três."
      ],
      [
        "21",
        "21 escolhe dois."
      ],
      [
        "343",
        "343 permite repetição e considera ordem."
      ]
    ]
  ],
  [
    "Análise combinatória: arranjos e combinações",
    "Quantos códigos de três algarismos distintos podem ser formados com 1,2,3,4,5?",
    [
      [
        "60",
        "Cinco opções, depois quatro, depois três: 60."
      ],
      [
        "10",
        "10 corresponde a combinações de três."
      ],
      [
        "125",
        "125 admite repetição."
      ],
      [
        "15",
        "15 soma as opções."
      ]
    ]
  ],
  [
    "Análise combinatória: arranjos e combinações",
    "Quantas duplas não ordenadas podem ser escolhidas entre seis pessoas?",
    [
      [
        "15",
        "C(6,2)=6×5/2=15."
      ],
      [
        "30",
        "30 conta cada dupla em duas ordens."
      ],
      [
        "36",
        "36 admite repetição e ordem."
      ],
      [
        "12",
        "12 não aplica o princípio de contagem."
      ]
    ]
  ],
  [
    "Condicional, contrapartida e contrapositiva",
    "A afirmação 'Se o backup foi restaurado, então houve teste de recuperação' é equivalente a qual proposição?",
    [
      [
        "Se não houve teste de recuperação, então o backup não foi restaurado.",
        "A contrapositiva ¬Q→¬P é equivalente a P→Q."
      ],
      [
        "Se houve teste, então o backup foi restaurado.",
        "É a recíproca, não equivalente em geral."
      ],
      [
        "Se o backup não foi restaurado, então não houve teste.",
        "É a inversa, não equivalente em geral."
      ],
      [
        "O backup foi restaurado e não houve teste.",
        "É a negação da condicional."
      ]
    ]
  ],
  [
    "Condicional, contrapartida e contrapositiva",
    "Em qual situação P→Q é falsa?",
    [
      [
        "P verdadeira e Q falsa.",
        "A implicação só é falsa quando o antecedente é verdadeiro e o consequente falso."
      ],
      [
        "P falsa e Q verdadeira.",
        "Com antecedente falso, a condicional material é verdadeira."
      ],
      [
        "P falsa e Q falsa.",
        "Com antecedente falso, a condicional material é verdadeira."
      ],
      [
        "P verdadeira e Q verdadeira.",
        "Ambos verdadeiros satisfazem a condição."
      ]
    ]
  ],
  [
    "Condicional, contrapartida e contrapositiva",
    "Sabendo P→Q e Q, o que se conclui necessariamente sobre P?",
    [
      [
        "Nada sobre seu valor lógico.",
        "Afirmar o consequente não permite inferir o antecedente."
      ],
      [
        "P é verdadeira.",
        "Seria a falácia da afirmação do consequente."
      ],
      [
        "P é falsa.",
        "P pode ser verdadeira."
      ],
      [
        "P e Q são sempre equivalentes.",
        "A implicação unilateral não garante equivalência."
      ]
    ]
  ],
  [
    "Condicional, contrapartida e contrapositiva",
    "Se P→Q é verdadeira e P é verdadeira, qual conclusão é válida?",
    [
      [
        "Q é verdadeira.",
        "Modus ponens permite concluir Q."
      ],
      [
        "Q é falsa.",
        "Contradiz a condicional verdadeira com P verdadeira."
      ],
      [
        "P é falsa.",
        "Contradiz a premissa."
      ],
      [
        "Q é necessariamente indeterminada.",
        "Q é determinada pelas premissas."
      ]
    ]
  ],
  [
    "Leis de De Morgan e negação",
    "Qual é a negação de 'A rede funciona ou o sistema está disponível'?",
    [
      [
        "A rede não funciona e o sistema não está disponível.",
        "¬(P∨Q)=¬P∧¬Q."
      ],
      [
        "A rede não funciona ou o sistema não está disponível.",
        "Essa expressão nega uma conjunção."
      ],
      [
        "A rede funciona e o sistema está disponível.",
        "Não nega as proposições."
      ],
      [
        "A rede funciona ou o sistema não está disponível.",
        "Não nega corretamente os dois termos."
      ]
    ]
  ],
  [
    "Leis de De Morgan e negação",
    "Qual expressão equivale a ¬(P ∧ Q)?",
    [
      [
        "¬P ∨ ¬Q",
        "A negação da conjunção troca e por ou e nega os termos."
      ],
      [
        "¬P ∧ ¬Q",
        "É negação de uma disjunção."
      ],
      [
        "P ∨ Q",
        "Não nega os termos."
      ],
      [
        "P ∧ Q",
        "É a expressão original."
      ]
    ]
  ],
  [
    "Leis de De Morgan e negação",
    "Qual é a negação de 'Se estudo, então aprendo'?",
    [
      [
        "Estudo e não aprendo.",
        "A negação de P→Q é P∧¬Q."
      ],
      [
        "Não estudo e aprendo.",
        "Não corresponde à condição de falsidade."
      ],
      [
        "Se não estudo, então não aprendo.",
        "É a inversa."
      ],
      [
        "Não estudo ou aprendo.",
        "É a própria forma equivalente da condicional."
      ]
    ]
  ],
  [
    "Leis de De Morgan e negação",
    "Considere ¬(¬P ∨ Q). Qual simplificação é correta?",
    [
      [
        "P ∧ ¬Q",
        "De Morgan produz ¬¬P∧¬Q e elimina a dupla negação."
      ],
      [
        "¬P ∧ Q",
        "Não aplica corretamente as negações."
      ],
      [
        "P ∨ ¬Q",
        "Deve resultar em conjunção."
      ],
      [
        "¬P ∨ Q",
        "É a expressão interna original."
      ]
    ]
  ],
  [
    "Probabilidade · Eventos independentes e probabilidade condicional",
    "Uma urna possui três bolas azuis e duas vermelhas. Retiram-se duas sem reposição. Qual a probabilidade de ambas serem azuis?",
    [
      [
        "3/10",
        "(3/5)×(2/4)=3/10."
      ],
      [
        "9/25",
        "Esse produto usa reposição ou independência."
      ],
      [
        "3/5",
        "É a chance da primeira retirada."
      ],
      [
        "1/5",
        "Não corresponde ao produto das probabilidades condicionais."
      ]
    ]
  ],
  [
    "Probabilidade · Eventos independentes e probabilidade condicional",
    "Dois eventos independentes têm probabilidades 0,4 e 0,5. Qual a probabilidade de ambos ocorrerem?",
    [
      [
        "0,2",
        "P(A∩B)=0,4×0,5=0,2."
      ],
      [
        "0,9",
        "A soma não calcula interseção."
      ],
      [
        "0,1",
        "É a diferença entre as probabilidades."
      ],
      [
        "0,4",
        "Considera somente A."
      ]
    ]
  ],
  [
    "Probabilidade · Eventos independentes e probabilidade condicional",
    "Em uma turma, 20 estudam SQL e 8 desses também estudam redes. Entre os que estudam SQL, qual percentual estuda redes?",
    [
      [
        "40%",
        "A condição restringe o denominador a 20: 8/20=40%."
      ],
      [
        "8%",
        "Oito é quantidade, não percentual."
      ],
      [
        "60%",
        "É o complemento."
      ],
      [
        "20%",
        "Vinte é a quantidade total condicionante."
      ]
    ]
  ],
  [
    "Probabilidade · Eventos independentes e probabilidade condicional",
    "Uma moeda justa é lançada três vezes, independentemente. Dado que o primeiro lançamento foi cara, qual a chance de o segundo também ser cara?",
    [
      [
        "1/2",
        "A independência mantém a probabilidade do segundo lançamento."
      ],
      [
        "1/4",
        "Calcula a chance conjunta de duas caras sem condicionar."
      ],
      [
        "1/8",
        "Corresponde a três resultados específicos conjuntos."
      ],
      [
        "1",
        "O primeiro lançamento não determina o segundo."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,37000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==28
    return out
