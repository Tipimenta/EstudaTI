"""Trilha inicial PM-SP: Anexo B, edital DP-4/321/26. Implantação aditiva."""
import random
from auth import ApiError
from db import loads, now, tx
from .loader import load_pack
from .pmsp_2027_material import DATA

KEY = "content_pmsp_dp4_321_26_v1"
ORG = "Polícia Militar do Estado de São Paulo"
ROLE = "Aluno-Soldado PM"
MARKER = "PMSP_DP4_321_26"
QUOTAS = {"Língua Portuguesa":20, "Raciocínio Lógico":15, "Conhecimentos Gerais":15,
          "Noções Básicas de Informática":5, "Noções de Administração Pública":5}
REUSE = {
    "Língua Portuguesa": [
        "Compreensão textual · Texto verbal, não verbal e multimodal",
        "Compreensão textual · Tema, tese, argumentos e conclusão",
        "Compreensão textual · Inferência, pressuposição e subentendido",
        "Morfologia · Classes de palavras: substantivo, adjetivo e advérbio",
        "Morfologia · Pronomes: referência, tratamento e colocação",
        "Morfologia · Tempos e modos verbais no sentido do texto",
        "Sintaxe · Predicação verbal e complementos",
        "Sintaxe · Período composto: coordenação e subordinação",
        "Sintaxe · Pontuação em intercalações e adjuntos",
    ],
    "Raciocínio Lógico": [
        "Lógica proposicional · Proposição, sentença aberta e valor lógico",
        "Lógica proposicional · Negação de conjunção e disjunção",
        "Lógica proposicional · Implicação, recíproca, inversa e contrapositiva",
        "Lógica proposicional · Equivalências, tautologia e contradição",
        "Quantificadores · Negação de universal e existencial",
        "Porcentagem · Razões, taxas e percentuais sucessivos",
    ],
}
CF = "https://planalto.gov.br/ccivil_03/constituicao/constituicaocompilado.htm"
CE = "https://www.al.sp.gov.br/repositorio/legislacao/constituicao/1989/constituicao-0-05.10.1989.html"
LAI = "https://planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm"
DEC = "https://www.al.sp.gov.br/repositorio/legislacao/decreto/2023/decreto-68155-09.12.2023.html"

def build_pack():
    subjects, rolesubs = [], []
    serial = 0
    for subject, rows in DATA.items():
        topics = []
        for row in rows:
            title, theory = row["title"], row["theory"]
            name = f"PM-SP 2027 · {title}"
            qs, cards = [], []
            body = f"# {title}\n\n**Foco:** PM-SP / VUNESP — fundamentos do Anexo B. Material introdutório autoral.\n\n## Conceitos essenciais\n\n{theory}\n\n## Exemplos de aplicação\n"
            for q in row["questions"]:
                prompt, correct, *wrong = q
                assert len(wrong) == 4 and len(set([correct, *wrong])) == 5
                pos = serial % 5
                options = list(wrong)
                options.insert(pos, correct)
                serial += 1
                explanation = f"Resposta correta: {correct} {theory}"
                qs.append({"kind":"multipla", "statement":f"Treino PM-SP — {prompt}", "options":options,
                           "answer":"ABCDE"[pos],"explanation":explanation,"origin":"autoral",
                           "source":"PM-SP 2027 — questão autoral de treino, NÃO oficial da VUNESP"})
                body += f"\n**{prompt}**\n\n{correct} {theory}\n"
                cards.append({"front":prompt, "back":correct, "origin":"autoral"})
            cards.append({"front":f"Qual é o conceito central de {title}?", "back":theory, "origin":"autoral"})
            if subject == "Noções de Administração Pública":
                link = CF if title.startswith("CF:") else CE if title.startswith("CE-SP:") else LAI if title.startswith("Lei") else DEC
                body += f"\n## Leitura obrigatória\n\nConsulte a redação consolidada da [norma oficial]({link}). Esta introdução não substitui os artigos completos cobrados no edital.\n"
            body += "\n## Fixação\n\nExplique o mecanismo com suas palavras e responda aos cartões e às questões sem consultar a aula.\n"
            topics.append({"name":name,"general":True,"lesson":{"body":body,"summary":theory,"minutes":12,"origin":"autoral"},
                           "questions":qs,"flashcards":cards})
        subjects.append({"name":subject,"topics":topics})
        rolesubs.append({"name":subject,"weight":QUOTAS[subject],"questions":QUOTAS[subject],
                         "topics":[t["name"] for t in topics]+REUSE.get(subject,[])})
    prompts = [
        ("O uso responsável da tecnologia na sociedade", "Discuta como a tecnologia pode facilitar serviços e acesso à informação sem prejudicar a privacidade e a inclusão.", "Defenda uma tese; apresente argumentos sobre benefícios e riscos; conclua retomando sua posição."),
        ("Educação e convivência cidadã", "Discuta o papel da educação e do respeito às diferenças na convivência democrática.", "Apresente tese, desenvolva argumentos e conclua de modo coerente."),
        ("Mobilidade urbana e qualidade de vida", "Discuta mobilidade urbana, acesso a oportunidades e sustentabilidade.", "Defina a tese e articule efeitos sociais e ambientais, evitando generalizações."),
    ]
    return {"subjects":subjects,"exams":[{"org":ORG,"name":"Concurso Aluno-Soldado PM — Edital DP-4/321/26",
            "banca":"VUNESP","year":2026,"notes":MARKER+"; Anexo B, atualizado 27/11/2026. Trilha inicial; aprofundamento, atualidades factuais e provas anteriores em preparação.",
            "roles":[{"name":ROLE,"level":"Ensino médio","exam_date":"2027-02-28","question_style":"multipla",
                      "description":"Trilha inicial DP-4/321/26. 60 questões (20+15+15+5+5), redação de até 30 linhas; duração conjunta 300 min. Material autoral inicial, não prova oficial.",
                      "subjects":rolesubs}]}],
            "discursives":[{"subject":"Língua Portuguesa","title":"PM-SP — "+title,"prompt":prompt+" Escreva uma dissertação argumentativa de até 30 linhas.",
                            "model_answer":model,"max_lines":30,"origin":"autoral",
                            "rubric":["Tema: aderência à proposta", "Estrutura: gênero, tese, argumentação e coerência", "Língua: norma-padrão e precisão lexical", "Coesão: articulação e encadeamento"]} for title,prompt,model in prompts]}

def seed_pmsp_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?", (KEY,)):
            return {"installed":False}
        for subject,names in REUSE.items():
            for name in names:
                rows = db.q("SELECT t.id FROM topics t JOIN subjects s ON s.id=t.subject_id JOIN lessons l ON l.topic_id=t.id WHERE s.name=? AND t.name=? AND l.status='publicado'", (subject,name))
                if len(rows) != 1:
                    raise ValueError(f"Reuso PM-SP ausente ou ambíguo: {name}")
        stats = load_pack(db, build_pack())
        role = db.one("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE e.org=? AND r.name=?",(ORG,ROLE))
        totals = db.q("""SELECT s.name,COUNT(q.id) AS n FROM role_topics rt JOIN questions q ON q.topic_id=rt.topic_id
                         JOIN subjects s ON s.id=q.subject_id WHERE rt.role_id=? AND q.source LIKE ? GROUP BY s.name""",(role["id"],"PM-SP 2027%"))
        counts = {r["name"]:r["n"] for r in totals}
        if any(counts.get(name,0)<n for name,n in QUOTAS.items()):
            raise ValueError(f"Banco inicial PM-SP insuficiente: {counts}")
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats,"shared_topics":sum(map(len,REUSE.values())), "role_id":role["id"]}

def is_pmsp_role(db, rid):
    return bool(db.one("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.id=? AND e.notes LIKE ?",(rid,"%"+MARKER+"%")))

def official_format(db,uid,rid):
    if not is_pmsp_role(db,rid):
        raise ApiError(400,"Trilha atual não é PM-SP.")
    answered = {r["question_id"] for r in db.q("SELECT DISTINCT question_id FROM answers WHERE user_id=?",(uid,))}
    ids = []
    for subject,n in QUOTAS.items():
        pool = [r["id"] for r in db.q("""SELECT q.id,q.options FROM questions q JOIN subjects s ON s.id=q.subject_id
                    JOIN role_topics rt ON rt.topic_id=q.topic_id WHERE rt.role_id=? AND s.name=?
                    AND q.status='publicada' AND q.kind='multipla' AND q.source LIKE ?""",(rid,subject,"PM-SP 2027%")) if len(loads(r["options"],[]))==5]
        random.shuffle(pool)
        pool.sort(key=lambda qid: qid in answered)
        if len(pool)<n:
            raise ApiError(409,f"Faltam questões de cinco alternativas em {subject}.")
        ids.extend(pool[:n])
    assert len(ids)==60 and len(set(ids))==60
    return ids,{"title":"Simulado PM-SP/VUNESP — 60 questões autorais","style":"multipla","minutes":240}
