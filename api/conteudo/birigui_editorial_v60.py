"""V60: comentários individuais de Conhecimentos Gerais; preserva questões e histórico."""
from db import tx, now, dumps, loads, fingerprint

KEY="content_birigui_editorial_v60"
ROWS=[
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Birigui: população e indicadores municipais",
    "statement": "No IBGE, a população de Birigui registrada no Censo 2022 foi de:",
    "options": [
      "118.979 habitantes",
      "123.655 habitantes",
      "530.031 habitantes",
      "224.480 habitantes"
    ],
    "answer": "A",
    "explanation": "O Censo 2022 registra 118.979; 123.655 é estimativa de 2026.",
    "rationales": [
      "O Censo 2022 registra 118.979; 123.655 é estimativa de 2026.",
      "Estimativa de outro ano não substitui a contagem censitária de 2022.",
      "Não é o total censitário informado para Birigui no ano solicitado.",
      "O valor não corresponde ao município e ao recorte temporal solicitados."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Birigui: economia regional e trabalho",
    "statement": "Qual interpretação correta para PIB per capita municipal?",
    "options": [
      "Renda garantida a cada morador",
      "PIB anual do município dividido por população",
      "Salário mínimo médio dos servidores",
      "Número de vagas abertas no município"
    ],
    "answer": "B",
    "explanation": "É razão entre PIB e população, não distribuição individual de renda.",
    "rationales": [
      "O PIB per capita não representa transferência de dinheiro nem renda individual garantida.",
      "É razão entre PIB e população, não distribuição individual de renda.",
      "Salário mínimo e remuneração de servidores são medidas distintas da produção municipal por habitante.",
      "Vagas abertas medem demanda por trabalho, não valor da produção por habitante."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Política: organização federativa brasileira",
    "statement": "Qual órgão exerce o Poder Legislativo municipal?",
    "options": [
      "Prefeitura",
      "Câmara Municipal",
      "Assembleia Legislativa Estadual",
      "Congresso Nacional"
    ],
    "answer": "B",
    "explanation": "A Câmara Municipal é composta por vereadores e exerce funções legislativas e fiscalizadoras locais.",
    "rationales": [
      "A Prefeitura integra o Executivo municipal.",
      "A Câmara Municipal é composta por vereadores e exerce funções legislativas e fiscalizadoras locais.",
      "A Assembleia Legislativa atua no âmbito estadual.",
      "O Congresso Nacional exerce o Legislativo federal."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Política: Executivo, Legislativo e Judiciário",
    "statement": "Uma lei municipal aprovada em votação é ato típico de qual Poder?",
    "options": [
      "Judiciário",
      "Legislativo",
      "Executivo federal",
      "Ministério Público"
    ],
    "answer": "B",
    "explanation": "Elaboração e votação de leis integram a função típica legislativa.",
    "rationales": [
      "O Judiciário exerce tipicamente a função jurisdicional.",
      "Elaboração e votação de leis integram a função típica legislativa.",
      "O Executivo federal não é responsável pela votação de uma lei municipal.",
      "O Ministério Público defende a ordem jurídica e não exerce a função típica de votar leis."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Política: eleições e cidadania",
    "statement": "Nas eleições municipais são escolhidos:",
    "options": [
      "Presidente e deputados",
      "Governador e senadores",
      "Prefeito, vice-prefeito e vereadores",
      "Ministros de Estado"
    ],
    "answer": "C",
    "explanation": "Os mandatos municipais correspondem a chefia do Executivo local e Câmara de Vereadores.",
    "rationales": [
      "Presidente e deputados são escolhidos em eleições gerais.",
      "Governadores e senadores são eleitos em eleições gerais.",
      "Os mandatos municipais correspondem a chefia do Executivo local e Câmara de Vereadores.",
      "Ministros de Estado são nomeados, não escolhidos por voto municipal."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Economia: inflação e custo de vida",
    "statement": "Se um índice de preços sobe de 100 para 110, a variação é:",
    "options": [
      "1%",
      "5%",
      "10%",
      "110%"
    ],
    "answer": "C",
    "explanation": "(110−100)/100×100=10%.",
    "rationales": [
      "1% de 100 corresponde a 1 ponto do índice.",
      "5% de 100 corresponde a 5 pontos.",
      "(110−100)/100×100=10%.",
      "110% representa o índice final em relação ao inicial, não o percentual de aumento."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Economia: juros e política monetária",
    "statement": "Qual órgão brasileiro é responsável pela política monetária no âmbito de suas competências?",
    "options": [
      "Banco Central do Brasil",
      "Câmara Municipal",
      "IBGE",
      "Tribunal de Justiça"
    ],
    "answer": "A",
    "explanation": "O Banco Central, com o Copom, atua na definição e operação da política monetária.",
    "rationales": [
      "O Banco Central, com o Copom, atua na definição e operação da política monetária.",
      "Câmara Municipal legisla e fiscaliza localmente.",
      "IBGE produz estatísticas e indicadores, mas não executa política monetária.",
      "Tribunal de Justiça exerce função jurisdicional."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Sociedade: educação e indicadores sociais",
    "statement": "Uma taxa de escolarização de 6 a 14 anos mede principalmente:",
    "options": [
      "Toda a população com diploma",
      "A participação escolar dessa faixa etária",
      "A média salarial dos professores",
      "A taxa de emprego da região"
    ],
    "answer": "B",
    "explanation": "A razão se refere a uma faixa etária e à condição de frequentar escola, não à conclusão escolar.",
    "rationales": [
      "Diploma mede conclusão de determinado nível de ensino, não frequência escolar.",
      "A razão se refere a uma faixa etária e à condição de frequentar escola, não à conclusão escolar.",
      "Remuneração docente é indicador de trabalho e renda.",
      "Emprego regional mede condição no mercado de trabalho, não frequência escolar."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Sociedade: SUS, atenção primária e prevenção",
    "statement": "Qual conceito se refere à atenção segundo necessidades distintas para reduzir desigualdades?",
    "options": [
      "Equidade",
      "Arrecadação",
      "Litigância",
      "Inflação"
    ],
    "answer": "A",
    "explanation": "Equidade considera diferentes necessidades e busca reduzir desigualdades injustas.",
    "rationales": [
      "Equidade considera diferentes necessidades e busca reduzir desigualdades injustas.",
      "Arrecadação refere-se à obtenção de receitas.",
      "Litigância diz respeito a controvérsias e processos jurídicos.",
      "Inflação é a elevação generalizada dos preços."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Tecnologia: transformação digital de serviços",
    "statement": "O melhor indicador de resultado para um serviço público digital é:",
    "options": [
      "Número de linhas de código",
      "Percentual de solicitações concluídas corretamente",
      "Quantidade de cores da interface",
      "Número de slogans"
    ],
    "answer": "B",
    "explanation": "Conclusão correta representa valor funcional, diferentemente de medidas decorativas ou exclusivamente técnicas.",
    "rationales": [
      "Linhas de código medem tamanho do software, não sucesso do atendimento.",
      "Conclusão correta representa valor funcional, diferentemente de medidas decorativas ou exclusivamente técnicas.",
      "Número de cores não informa se o usuário concluiu o serviço.",
      "Slogans são comunicação institucional, não medida de resolução."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Tecnologia: cibersegurança e cidadania",
    "statement": "Qual atitude é mais segura diante de mensagem suspeita pedindo token bancário?",
    "options": [
      "Enviar token para confirmar",
      "Verificar por canal oficial independente",
      "Clicar para checar urgência",
      "Publicar código em grupo"
    ],
    "answer": "B",
    "explanation": "A verificação independente evita confiar no canal que pode estar controlado pelo fraudador.",
    "rationales": [
      "Enviar token pode permitir que terceiros autorizem uma operação indevida.",
      "A verificação independente evita confiar no canal que pode estar controlado pelo fraudador.",
      "Abrir link da mensagem pode encaminhar a página fraudulenta.",
      "Compartilhar o código expõe a credencial a outras pessoas."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Energia: matriz elétrica e matriz energética",
    "statement": "Qual indicador expressa energia consumida ou produzida ao longo de intervalo?",
    "options": [
      "MW",
      "MWh",
      "Volt",
      "Ampère"
    ],
    "answer": "B",
    "explanation": "MWh é unidade de energia; MW é potência.",
    "rationales": [
      "MW mede potência, ou taxa de transferência de energia.",
      "MWh é unidade de energia; MW é potência.",
      "Volt mede diferença de potencial elétrico.",
      "Ampère mede corrente elétrica."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Energia: eficiência e consumo",
    "statement": "Um equipamento de 2 kW ligado por 3h consome:",
    "options": [
      "2 kWh",
      "3 kWh",
      "5 kWh",
      "6 kWh"
    ],
    "answer": "D",
    "explanation": "Energia=potência×tempo: 2×3=6 kWh.",
    "rationales": [
      "2 kWh correspondem a uma hora de funcionamento a 2 kW.",
      "3 é o tempo em horas, não a energia calculada.",
      "5 resulta de somar potência e tempo, grandezas diferentes.",
      "Energia=potência×tempo: 2×3=6 kWh."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Meio ambiente: desenvolvimento sustentável",
    "statement": "Qual combinação melhor representa desenvolvimento sustentável?",
    "options": [
      "Só crescimento econômico",
      "Só preservação sem dimensão social",
      "Dimensões ambiental, social e econômica",
      "Somente publicidade institucional"
    ],
    "answer": "C",
    "explanation": "O conceito envolve equilíbrio de dimensões e efeitos intertemporais.",
    "rationales": [
      "Crescimento isolado não garante proteção ambiental ou inclusão social.",
      "Preservação ambiental isolada não contempla todas as dimensões.",
      "O conceito envolve equilíbrio de dimensões e efeitos intertemporais.",
      "Publicidade não substitui ações e resultados sustentáveis."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Meio ambiente: clima e eventos extremos",
    "statement": "Construir sistema de alerta e drenagem para enchentes é sobretudo:",
    "options": [
      "Mitigação",
      "Adaptação",
      "Previsão de PIB",
      "Criptografia"
    ],
    "answer": "B",
    "explanation": "Busca reduzir exposição e dano aos impactos, portanto é medida de adaptação.",
    "rationales": [
      "Mitigação climática visa reduzir emissões ou aumentar remoções de gases de efeito estufa.",
      "Busca reduzir exposição e dano aos impactos, portanto é medida de adaptação.",
      "PIB mede atividade econômica, não a finalidade da drenagem.",
      "Criptografia protege informações, não reduz risco físico de enchentes."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Relações internacionais: ONU e organismos multilaterais",
    "statement": "Qual organização foi criada para promover cooperação internacional e manutenção da paz?",
    "options": [
      "ONU",
      "IBGE",
      "Copom",
      "Câmara Municipal"
    ],
    "answer": "A",
    "explanation": "A Organização das Nações Unidas possui finalidade de cooperação e segurança coletiva.",
    "rationales": [
      "A Organização das Nações Unidas possui finalidade de cooperação e segurança coletiva.",
      "IBGE é órgão brasileiro de estatística.",
      "Copom atua na política monetária brasileira.",
      "Câmara Municipal exerce funções legislativas locais."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Segurança pública e cidadania",
    "statement": "Taxa de 20 ocorrências em 10.000 moradores equivale a quantas por 100 mil?",
    "options": [
      "20",
      "100",
      "200",
      "2.000"
    ],
    "answer": "C",
    "explanation": "20/10000×100000=200 ocorrências por 100 mil.",
    "rationales": [
      "20 é a contagem observada, antes da padronização.",
      "100 seria a taxa de 10 ocorrências em 10 mil habitantes.",
      "20/10000×100000=200 ocorrências por 100 mil.",
      "2.000 implicaria multiplicar a contagem por 100, mas o fator correto é 10."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Arte, literatura e patrimônio cultural",
    "statement": "Qual exemplo é mais típico de patrimônio cultural imaterial?",
    "options": [
      "Edifício histórico",
      "Modo tradicional de fazer transmitido entre gerações",
      "Ponte de concreto",
      "Arquivo de hardware"
    ],
    "answer": "B",
    "explanation": "Saberes, celebrações e práticas podem integrar patrimônio imaterial.",
    "rationales": [
      "Edifício histórico é exemplo típico de patrimônio material.",
      "Saberes, celebrações e práticas podem integrar patrimônio imaterial.",
      "A estrutura física de uma ponte constitui bem material.",
      "Um arquivo técnico de hardware não exemplifica, por si, um saber tradicional transmitido entre gerações."
    ]
  },
  {
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Notícias e checagem de fontes",
    "statement": "Qual prática é correta para revisar atualidades?",
    "options": [
      "Usar só título da manchete",
      "Registrar fato, data e fonte original",
      "Aceitar qualquer post viral",
      "Ignorar retificações"
    ],
    "answer": "B",
    "explanation": "Rastrear fonte e data ajuda separar fato, interpretação e circulação posterior.",
    "rationales": [
      "O título pode omitir condições, contexto ou a data do fato.",
      "Rastrear fonte e data ajuda separar fato, interpretação e circulação posterior.",
      "Popularidade não comprova veracidade.",
      "Retificações podem corrigir informações anteriores e precisam ser consideradas."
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

def seed_editorial_v60_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
