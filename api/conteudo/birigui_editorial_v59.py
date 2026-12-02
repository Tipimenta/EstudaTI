"""V59: comentários individuais autorais de Português e Matemática; mantém identidade e histórico."""
from db import tx, now, dumps, loads, fingerprint

KEY="content_birigui_editorial_v59"
ROWS=[
  {
    "subject": "Língua Portuguesa",
    "topic": "ACCESS 2027: Português · Regência verbal e nominal",
    "statement": "Em 'Os servidores obedeceram ___ normas internas', a forma adequada na norma-padrão é:",
    "options": [
      "as",
      "às",
      "à",
      "aos"
    ],
    "answer": "B",
    "explanation": "Obedecer rege preposição a; as normas admite artigo as; a+as = às.",
    "rationales": [
      "Falta a preposição a exigida por obedecer; o artigo as sozinho é insuficiente.",
      "Obedecer rege preposição a; as normas admite artigo as; a+as = às.",
      "À é singular, mas normas está no plural.",
      "Aos é masculino plural; normas é feminino plural."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "ACCESS 2027: Português · Crase: fusão da preposição com artigo",
    "statement": "Assinale a frase com crase corretamente empregada:",
    "options": [
      "Começou à trabalhar",
      "Foi à reunião agendada",
      "Entregou a à direção",
      "Enviou o arquivo à todos"
    ],
    "answer": "B",
    "explanation": "'Foi' pode reger preposição a e 'reunião' admite artigo a; há fusão.",
    "rationales": [
      "Antes do infinitivo trabalhar não há artigo feminino para fundir com a preposição.",
      "'Foi' pode reger preposição a e 'reunião' admite artigo a; há fusão.",
      "A sequência a à duplica indevidamente a preposição ou o artigo na frase.",
      "Todos não admite artigo feminino a nesse contexto."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "ACCESS 2027: Português · Ortografia oficial e emprego de letras",
    "statement": "Assinale a palavra corretamente grafada:",
    "options": [
      "Excessão",
      "Privilégio",
      "Previlegio",
      "Excesssão"
    ],
    "answer": "B",
    "explanation": "'Privilégio' é a forma ortográfica correta.",
    "rationales": [
      "Exceção é escrita com ç, não com ss.",
      "'Privilégio' é a forma ortográfica correta.",
      "Privilégio tem i na primeira sílaba e acento agudo.",
      "Exceção não contém a sequência sss."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "ACCESS 2027: Português · Acentuação: oxítonas, paroxítonas e proparoxítonas",
    "statement": "Qual palavra recebe acento por ser proparoxítona?",
    "options": [
      "Café",
      "Fácil",
      "Médico",
      "Papel"
    ],
    "answer": "C",
    "explanation": "MÉ-di-co tem antepenúltima sílaba tônica.",
    "rationales": [
      "Café é oxítona, pois a última sílaba é tônica.",
      "Fácil é paroxítona terminada em l.",
      "MÉ-di-co tem antepenúltima sílaba tônica.",
      "Papel é oxítona terminada em l, sem acento gráfico."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "ACCESS 2027: Português · Concordância verbal",
    "statement": "Na norma-padrão, qual forma é adequada?",
    "options": [
      "Haviam problemas técnicos",
      "Havia problemas técnicos",
      "Fazem dois anos",
      "Existia muitos problemas"
    ],
    "answer": "B",
    "explanation": "Haver com sentido de existir é impessoal e permanece no singular.",
    "rationales": [
      "Haver existencial é impessoal; não concorda com problemas.",
      "Haver com sentido de existir é impessoal e permanece no singular.",
      "Fazer indicando tempo decorrido permanece no singular: faz dois anos.",
      "Existir é pessoal e deve concordar: existiam muitos problemas."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "ACCESS 2027: Português · Concordância nominal",
    "statement": "Assinale frase adequada à norma-padrão:",
    "options": [
      "Seguem anexo as planilhas",
      "Seguem anexas as planilhas",
      "Está anexas as planilhas",
      "Seguem anexa os documentos"
    ],
    "answer": "B",
    "explanation": "'Anexas' concorda com 'planilhas', feminino plural.",
    "rationales": [
      "Anexo como adjetivo deve concordar com planilhas no feminino plural.",
      "'Anexas' concorda com 'planilhas', feminino plural.",
      "O verbo estar deve concordar com o sujeito plural: estão.",
      "Documentos é masculino plural; o adjetivo correto seria anexos."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "ACCESS 2027: Português · Coesão e coerência textual",
    "statement": "Em 'Choveu muito; portanto, o evento foi adiado', portanto expressa:",
    "options": [
      "Oposição",
      "Conclusão/resultado",
      "Condição",
      "Concessão"
    ],
    "answer": "B",
    "explanation": "'Portanto' introduz conclusão decorrente da informação anterior.",
    "rationales": [
      "Oposição seria marcada por conectivo como porém.",
      "'Portanto' introduz conclusão decorrente da informação anterior.",
      "Condição seria marcada por se ou caso.",
      "Concessão seria marcada por embora ou ainda que."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "ACCESS 2027: Português · Pontuação da oração e do período",
    "statement": "Qual opção contém pontuação adequada?",
    "options": [
      "Os técnicos, concluíram o trabalho.",
      "Os técnicos concluíram o trabalho.",
      "Os, técnicos concluíram o trabalho.",
      "Os técnicos concluíram, o trabalho."
    ],
    "answer": "B",
    "explanation": "A frase mantém ligação direta entre sujeito, verbo e objeto.",
    "rationales": [
      "A vírgula separa indevidamente sujeito e verbo.",
      "A frase mantém ligação direta entre sujeito, verbo e objeto.",
      "A vírgula separa o artigo os de seu substantivo técnicos.",
      "A vírgula separa o verbo transitivo de seu objeto direto."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "ACCESS 2027: Português · Figuras de linguagem e denotação/conotação",
    "statement": "Em 'Aquela ideia iluminou a equipe', há principalmente:",
    "options": [
      "Metáfora",
      "Denotação exclusivamente literal",
      "Pleonasmo obrigatório",
      "Equação"
    ],
    "answer": "A",
    "explanation": "Iluminar uma equipe representa inspirar/esclarecer por sentido figurado.",
    "rationales": [
      "Iluminar uma equipe representa inspirar/esclarecer por sentido figurado.",
      "A ideia não emite luz física; a construção é figurada.",
      "Não há repetição de sentido que caracterize pleonasmo.",
      "Equação é uma relação matemática, não a figura presente."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "ACCESS 2027: Português · Tipologia e gênero textual",
    "statement": "O trecho 'Clique em salvar e confirme a operação' tem tipologia predominantemente:",
    "options": [
      "Narrativa",
      "Descritiva",
      "Injuntiva",
      "Argumentativa"
    ],
    "answer": "C",
    "explanation": "O texto instrui o leitor a executar ações.",
    "rationales": [
      "Não relata uma sequência de acontecimentos; dirige uma ação ao leitor.",
      "Não apresenta características de um objeto ou cenário.",
      "O texto instrui o leitor a executar ações.",
      "Não procura defender uma tese mediante argumentos; dá uma instrução."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Equações do 1º grau",
    "statement": "Qual é a solução de 4x−7=2x+9?",
    "options": [
      "x=6",
      "x=8",
      "x=9",
      "x=16"
    ],
    "answer": "B",
    "explanation": "4x−2x=9+7; 2x=16; x=8.",
    "rationales": [
      "Substituindo 6, os membros são 17 e 21; não são iguais.",
      "4x−2x=9+7; 2x=16; x=8.",
      "Substituindo 9, obtêm-se 29 e 27, diferentes.",
      "16 é o valor de 2x; ainda é preciso dividir por 2."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Equações do 2º grau",
    "statement": "As raízes reais de x²−7x+12=0 são:",
    "options": [
      "1 e 12",
      "3 e 4",
      "−3 e −4",
      "2 e 6"
    ],
    "answer": "B",
    "explanation": "Fatorando (x−3)(x−4)=0, obtêm-se x=3 e x=4.",
    "rationales": [
      "1 e 12 têm produto 12, mas soma 13 em vez de 7.",
      "Fatorando (x−3)(x−4)=0, obtêm-se x=3 e x=4.",
      "−3 e −4 têm soma −7, mas as raízes precisam somar 7.",
      "2 e 6 têm produto 12, mas soma 8."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Inequações do 1º grau",
    "statement": "Em −3x≤12, a solução é:",
    "options": [
      "x≤−4",
      "x≥−4",
      "x≥4",
      "x≤4"
    ],
    "answer": "B",
    "explanation": "Divida os dois lados por −3 e inverta ≤ para ≥: x≥−4.",
    "rationales": [
      "A divisão por número negativo inverte o sentido da desigualdade.",
      "Divida os dois lados por −3 e inverta ≤ para ≥: x≥−4.",
      "O limite correto é −4, não 4.",
      "O sinal e o sentido da desigualdade estão incorretos."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Inequações do 2º grau",
    "statement": "A solução de (x−1)(x−4)≥0 é:",
    "options": [
      "1<x<4",
      "x≤1 ou x≥4",
      "x≥1 e x≤4",
      "x<1 e x>4"
    ],
    "answer": "B",
    "explanation": "O produto é não negativo fora do intervalo entre as raízes, incluindo os zeros.",
    "rationales": [
      "Entre 1 e 4 o produto é negativo, não não negativo.",
      "O produto é não negativo fora do intervalo entre as raízes, incluindo os zeros.",
      "No interior do intervalo os fatores têm sinais opostos.",
      "Os extremos exigem união de intervalos e inclusão das raízes."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Função do 1º grau",
    "statement": "Para f(x)=−2x+10, o zero é:",
    "options": [
      "−5",
      "2",
      "5",
      "10"
    ],
    "answer": "C",
    "explanation": "Resolva −2x+10=0: x=5.",
    "rationales": [
      "f(−5)=20, não zero.",
      "f(2)=6, não zero.",
      "Resolva −2x+10=0: x=5.",
      "f(10)=−10, não zero."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Função do 2º grau",
    "statement": "O vértice de f(x)=x²−4x+1 ocorre em x=",
    "options": [
      "−2",
      "0",
      "2",
      "4"
    ],
    "answer": "C",
    "explanation": "xv=−(−4)/(2×1)=2.",
    "rationales": [
      "O eixo de simetria é positivo: −b/(2a)=2.",
      "Em x=0 a função vale 1, mas não é seu mínimo.",
      "xv=−(−4)/(2×1)=2.",
      "Em x=4 a função vale 1, o mesmo valor que em x=0, sem ser vértice."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Geometria analítica",
    "statement": "A distância entre (0,0) e (6,8) é:",
    "options": [
      "8",
      "10",
      "12",
      "14"
    ],
    "answer": "B",
    "explanation": "√(6²+8²)=√100=10.",
    "rationales": [
      "8 é somente a diferença vertical.",
      "√(6²+8²)=√100=10.",
      "12 não corresponde à raiz de 36+64.",
      "14 é a soma das diferenças, não a distância euclidiana."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Análise combinatória",
    "statement": "Uma comissão de 3 pessoas entre 5, sem cargos, pode ser formada de:",
    "options": [
      "10 maneiras",
      "15 maneiras",
      "20 maneiras",
      "60 maneiras"
    ],
    "answer": "A",
    "explanation": "C(5,3)=5!/(3!2!)=10.",
    "rationales": [
      "C(5,3)=5!/(3!2!)=10.",
      "Não há 15 subconjuntos de tamanho 3 entre cinco pessoas.",
      "20 não é o valor de 5!/(3!2!).",
      "60 conta ordens distintas, embora a comissão não tenha cargos."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Probabilidade",
    "statement": "A probabilidade de duas moedas justas mostrarem pelo menos uma cara é:",
    "options": [
      "1/4",
      "1/2",
      "3/4",
      "1"
    ],
    "answer": "C",
    "explanation": "Os quatro resultados são CC, CK, KC e KK; três possuem pelo menos uma cara.",
    "rationales": [
      "1/4 é a probabilidade de nenhuma cara.",
      "1/2 é a probabilidade de exatamente uma cara.",
      "Os quatro resultados são CC, CK, KC e KK; três possuem pelo menos uma cara.",
      "Existe um resultado sem cara; o evento não é certo."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Princípio da Regressão ou Reversão",
    "statement": "Um número é dobrado, acrescido de 5 e resulta em 29. O número original é:",
    "options": [
      "7",
      "10",
      "12",
      "17"
    ],
    "answer": "C",
    "explanation": "(29−5)/2=12.",
    "rationales": [
      "2×7+5=19, não 29.",
      "2×10+5=25, não 29.",
      "(29−5)/2=12.",
      "2×17+5=39, não 29."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Lógica dedutiva, argumentativa e quantitativa",
    "statement": "Se 'Todo A é B' e 'x é A', o que necessariamente segue?",
    "options": [
      "x não é B",
      "x é B",
      "Todo B é A",
      "Nenhum A é B"
    ],
    "answer": "B",
    "explanation": "A inclusão A⊆B implica que um elemento de A também pertence a B.",
    "rationales": [
      "Contradiz a inclusão dada.",
      "A inclusão A⊆B implica que um elemento de A também pertence a B.",
      "A inclusão A⊆B não permite concluir B⊆A.",
      "Contradiz a premissa de que x pertence simultaneamente a A e B."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Lógica matemática qualitativa",
    "statement": "A negação de 'Todos os computadores estão ligados' é:",
    "options": [
      "Nenhum está ligado",
      "Pelo menos um não está ligado",
      "Todos estão desligados",
      "Exatamente um desligado"
    ],
    "answer": "B",
    "explanation": "Negação do quantificador universal é existência de contraexemplo.",
    "rationales": [
      "Nenhum ligado é mais forte que a negação: basta um desligado.",
      "Negação do quantificador universal é existência de contraexemplo.",
      "Todos desligados é um caso particular, não a negação completa.",
      "Pode haver dois ou mais desligados."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Regra de três simples e composta",
    "statement": "Se 6 máquinas produzem 120 peças num intervalo, 9 máquinas equivalentes produziriam:",
    "options": [
      "135",
      "150",
      "180",
      "240"
    ],
    "answer": "C",
    "explanation": "120×(9/6)=180, assumindo mesma produtividade e tempo.",
    "rationales": [
      "135 corresponde a um aumento de apenas 12,5%.",
      "150 representa aumento de 25%, não 50%.",
      "120×(9/6)=180, assumindo mesma produtividade e tempo.",
      "240 seria a produção de 12 máquinas equivalentes."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Sequências lógicas de números, letras e figuras",
    "statement": "Próximo termo de 1,4,9,16,25 é:",
    "options": [
      "30",
      "35",
      "36",
      "49"
    ],
    "answer": "C",
    "explanation": "São quadrados consecutivos 1²,2²,...,6²=36.",
    "rationales": [
      "30 não é quadrado inteiro consecutivo.",
      "35 não é 6².",
      "São quadrados consecutivos 1²,2²,...,6²=36.",
      "49 é 7² e salta o termo 6²."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Conjuntos numéricos",
    "statement": "Qual número é irracional?",
    "options": [
      "0,125",
      "−4",
      "√2",
      "7/3"
    ],
    "answer": "C",
    "explanation": "√2 não pode ser expresso como razão de inteiros.",
    "rationales": [
      "0,125=1/8, portanto racional.",
      "−4 é inteiro e também racional.",
      "√2 não pode ser expresso como razão de inteiros.",
      "7/3 já é uma razão de inteiros."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares",
    "statement": "Determinante de [[2,3],[1,4]] vale:",
    "options": [
      "5",
      "8",
      "11",
      "−5"
    ],
    "answer": "A",
    "explanation": "2×4−3×1=5.",
    "rationales": [
      "2×4−3×1=5.",
      "8 é apenas o produto da diagonal principal.",
      "11 resulta de somar os produtos das diagonais.",
      "−5 troca a ordem da subtração."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Polinômios",
    "statement": "O resto de P(x)=x²+2x+1 dividido por (x−1) é:",
    "options": [
      "1",
      "2",
      "3",
      "4"
    ],
    "answer": "D",
    "explanation": "P(1)=1+2+1=4.",
    "rationales": [
      "1 é apenas o termo constante.",
      "2 é apenas o termo 2x avaliado em x=1.",
      "3 resulta de omitir um dos termos.",
      "P(1)=1+2+1=4."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Razões especiais",
    "statement": "Na escala 1:50000, 2 cm no mapa correspondem a:",
    "options": [
      "100 m",
      "500 m",
      "1 km",
      "10 km"
    ],
    "answer": "C",
    "explanation": "2×50000=100000 cm=1 km.",
    "rationales": [
      "100 m corresponderiam a 10.000 cm, não 100.000.",
      "500 m é a distância representada por 1 cm.",
      "2×50000=100000 cm=1 km.",
      "10 km corresponderiam a 20 cm nessa escala."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Progressões aritmética e geométrica",
    "statement": "O 5º termo da PG 3,6,12,... é:",
    "options": [
      "24",
      "36",
      "48",
      "96"
    ],
    "answer": "C",
    "explanation": "Razão 2: a5=3×2⁴=48.",
    "rationales": [
      "24 é o quarto termo.",
      "36 não pertence à sequência indicada.",
      "Razão 2: a5=3×2⁴=48.",
      "96 é o sexto termo."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Conjuntos: pertinência, inclusão e operações",
    "statement": "Se 20 estudam A, 15 estudam B e 5 ambos, quantos estudam A ou B?",
    "options": [
      "25",
      "30",
      "35",
      "40"
    ],
    "answer": "B",
    "explanation": "20+15−5=30.",
    "rationales": [
      "25 subtrai a interseção duas vezes.",
      "20+15−5=30.",
      "35 conta as cinco pessoas em ambos os grupos duas vezes.",
      "40 adiciona a interseção em vez de subtraí-la."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Geometria plana e espacial",
    "statement": "Volume de caixa 2m×3m×4m é:",
    "options": [
      "9 m³",
      "18 m³",
      "24 m³",
      "48 m³"
    ],
    "answer": "C",
    "explanation": "V=2×3×4=24 m³.",
    "rationales": [
      "9 resulta da soma das dimensões, não do volume.",
      "18 não é o produto dos três comprimentos.",
      "V=2×3×4=24 m³.",
      "48 é o dobro do volume calculado."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Trigonometria",
    "statement": "Num triângulo retângulo 3-4-5, seno do ângulo oposto ao lado 3 é:",
    "options": [
      "3/5",
      "4/5",
      "3/4",
      "5/3"
    ],
    "answer": "A",
    "explanation": "Seno é cateto oposto dividido pela hipotenusa: 3/5.",
    "rationales": [
      "Seno é cateto oposto dividido pela hipotenusa: 3/5.",
      "4/5 é o cosseno do ângulo indicado.",
      "3/4 é a tangente do ângulo indicado.",
      "5/3 é o recíproco do seno, não o seno."
    ]
  }
]

def repair(db):
    stats={"updated":0,"already_reviewed":0,"missing_or_changed":0}
    for q in ROWS:
        fp=fingerprint(q["statement"],q["options"])
        row=db.one("""SELECT q.id,q.statement,q.options,q.answer,q.explanation,q.rationales,q.origin,q.source,
                    t.name AS topic,s.name AS subject FROM questions q
                    JOIN topics t ON t.id=q.topic_id JOIN subjects s ON s.id=q.subject_id
                    WHERE q.fingerprint=?""",(fp,))
        if (not row or row["origin"]!="autoral" or (row["source"] or "")!="Inédita autoral — treino Birigui/ACCESS 2027 (não oficial)" or row["topic"]!=q["topic"]
            or row["subject"]!=q["subject"] or row["statement"]!=q["statement"] or loads(row["options"],[])!=q["options"]
            or row["answer"]!=q["answer"] or row["explanation"]!=q["explanation"]):
            stats["missing_or_changed"]+=1
            continue
        if loads(row["rationales"],[]):
            stats["already_reviewed"]+=1
            continue
        db.x("UPDATE questions SET rationales=? WHERE id=? AND fingerprint=? AND rationales=?",
             (dumps(q["rationales"]),row["id"],fp,row["rationales"]))
        stats["updated"]+=1
    return stats

def seed_editorial_v59_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
