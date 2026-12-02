"""Correções pontuais após conferência do material autoral de matemática.
Substitui somente trechos originais exatos; não altera IDs, questões ou histórico.
"""
from db import tx,now
KEY="content_birigui_math_precision_2027_v1"
PATCHES=[
  [
    "Equações do 1º grau",
    "Multiplicar ou dividir por zero é inválido; ao resolver problema de idade ou quantidade, a raiz algébrica pode não satisfazer domínio físico.",
    "Dividir por zero é indefinido. Multiplicar os dois membros por zero produz 0=0 e perde a equivalência com a equação inicial. Ao resolver problemas de idade ou quantidade, confira o domínio da solução."
  ],
  [
    "Função do 1º grau",
    "Função afim f(x)=ax+b, a≠0, é reta de coeficiente angular a e intercepto b. O zero ocorre em x=−b/a, e a variação por unidade de x é a.",
    "A função afim f(x)=ax+b tem gráfico de reta, coeficiente angular a e intercepto b. Quando a≠0, é de primeiro grau e tem zero em x=−b/a. Se a=0, é constante: tem todos os reais como zeros se b=0, e nenhum se b≠0."
  ],
  [
    "Probabilidade",
    "Em espaço amostral finito com resultados equiprováveis, P(A)=favoráveis/possíveis. Para eventos independentes, P(A∩B)=P(A)P(B); para exclusão, P(A∪B)=P(A)+P(B)−P(A∩B).",
    "Em espaço amostral finito com resultados equiprováveis, P(A)=favoráveis/possíveis. Para quaisquer eventos, P(A∪B)=P(A)+P(B)−P(A∩B). Se forem mutuamente exclusivos, a interseção tem probabilidade zero. Se forem independentes, P(A∩B)=P(A)P(B)."
  ],
  [
    "Probabilidade",
    "Dois dados justos têm 36 resultados ordenados; soma 7 ocorre em seis pares, chance 6/36=1/6. Probabilidade de obter pelo menos uma cara em duas moedas é 1−P(duas coroas)=3/4.",
    "Dois dados justos lançados independentemente têm 36 resultados ordenados equiprováveis; a soma 7 ocorre em seis pares, logo P=6/36=1/6. Para duas moedas justas lançadas independentemente, P(pelo menos uma cara)=1−P(duas coroas)=1−(1/2)²=3/4."
  ],
  [
    "Progressões aritmética e geométrica",
    "PA tem diferença constante d: aₙ=a₁+(n−1)d. PG tem razão q: aₙ=a₁qⁿ⁻¹. Fórmulas de soma dependem de n, da razão e do tipo de progressão.",
    "PA tem diferença constante d: aₙ=a₁+(n−1)d, e Sₙ=n(a₁+aₙ)/2. PG tem multiplicador constante q: aₙ=a₁q^(n−1) para n≥2, com a₁ dado; Sₙ=a₁(1−qⁿ)/(1−q) para q≠1 e Sₙ=n·a₁ para q=1. A soma infinita convergente da PG, quando |q|<1, é a₁/(1−q)."
  ],
  [
    "Geometria plana e espacial",
    "Na geometria plana calcule perímetros e áreas: retângulo A=base×altura; triângulo A=base×altura/2; círculo A=πr². Na espacial, prismas retos têm volume área da base×altura.",
    "Na geometria plana, perímetro mede contorno; área mede superfície. Retângulo A=base×altura; triângulo A=base×altura/2; círculo A=πr². Na espacial, prismas e cilindros têm volume área da base×altura perpendicular, inclusive quando oblíquos. Pirâmides e cones têm um terço desse volume para a mesma área da base e altura perpendicular."
  ],
  [
    "Geometria plana e espacial",
    "Área em m², volume em m³; não confunda raio e diâmetro e verifique se o sólido é reto e sem cortes antes de aplicar fórmula simplificada.",
    "Área em m², volume em m³. Não confunda raio e diâmetro; use altura perpendicular, não a aresta inclinada. Em sólidos recortados, decomponha e subtraia as partes conforme o problema."
  ],
  [
    "Razões especiais",
    "Velocidade média e velocidade instantânea não são iguais; unidades devem ser coerentes. Em grandezas inversamente proporcionais, conserve produto, não quociente.",
    "Velocidade média escalar é distância total dividida pelo tempo total e não é necessariamente a média aritmética das velocidades dos trechos. A velocidade vetorial média usa deslocamento. Em grandezas inversamente proporcionais, conserve produto, não quociente."
  ]
]

def seed_math_precision_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        lessons=set()
        cards=set()
        for title,old,new in PATCHES:
            row=db.one("""SELECT t.id,l.body,l.summary FROM topics t
                JOIN lessons l ON l.topic_id=t.id
                JOIN subjects s ON s.id=t.subject_id
                WHERE s.name='Raciocínio Lógico' AND t.name=? AND l.status='publicado'""",
                ("ACCESS 2027: Matemática · "+title,))
            if not row:
                raise ValueError("Aula de matemática ausente: "+title)
            body=row["body"].replace(old,new)
            summary=(row["summary"] or "").replace(old[:380],new[:380])
            if body!=row["body"] or summary!=(row["summary"] or ""):
                db.x("UPDATE lessons SET body=?,summary=?,updated_at=? WHERE topic_id=?",
                     (body,summary,now(),row["id"]))
                lessons.add(row["id"])
            for card in db.q("SELECT id,back FROM flashcards WHERE topic_id=? AND origin='autoral'",(row["id"],)):
                back=card["back"].replace(old,new)
                if back!=card["back"]:
                    db.x("UPDATE flashcards SET back=? WHERE id=?",(back,card["id"]))
                    cards.add(card["id"])
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,"lessons_changed":len(lessons),"cards_changed":len(cards),"points":len(PATCHES)}
