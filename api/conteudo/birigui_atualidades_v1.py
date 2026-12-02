"""Atualidades de 2026, datadas e referenciadas; conteúdo autoral."""
from db import tx,now
from .loader import load_pack
from .birigui_pratica_v1 import item
from .birigui_access_spec import ROLE
KEY="content_birigui_atualidades_2026_v1"
ROWS=[
  {
    "topic": "ACCESS 2027: Atualidades · Birigui: população e indicadores municipais",
    "date": "28/08/2026",
    "url": "https://www.ibge.gov.br/estatisticas/sociais/populacao/9103-estimativas-de-populacao",
    "note": "O IBGE publicou em 28/08/2026 as estimativas municipais referentes a 01/07/2026. São estimativas anuais, distintas da contagem censitária. Para questões de Birigui, confirme a tabela do município (código 3506508) e o ano de referência; não use automaticamente o dado exibido em uma página sem conferir o período.",
    "qs": [
      [
        "Uma tabela do IBGE publicada em 28/08/2026 traz estimativas municipais. Qual é a data de referência dessa edição?",
        [
          [
            "01/07/2026",
            "É a referência da estimativa anual."
          ],
          [
            "28/08/2026",
            "É a publicação, não a referência."
          ],
          [
            "01/01/2026",
            "Não corresponde à referência informada."
          ],
          [
            "31/12/2026",
            "É posterior à publicação."
          ]
        ]
      ],
      [
        "Qual é a natureza das estimativas municipais do IBGE divulgadas em agosto de 2026?",
        [
          [
            "Estimativas anuais apoiadas em projeções e informações demográficas.",
            "A metodologia usa tendências demográficas, não nova contagem de todos os domicílios."
          ],
          [
            "Novo censo domiciliar completo.",
            "Estimativa não equivale a censo."
          ],
          [
            "Número de eleitores cadastrados.",
            "População residente e eleitorado são universos diferentes."
          ],
          [
            "Total de nascimentos no ano.",
            "Esse indicador não corresponde à população total."
          ]
        ]
      ]
    ]
  },
  {
    "topic": "ACCESS 2027: Atualidades · Política: eleições e cidadania",
    "date": "25/09/2026",
    "url": "https://www.tse.jus.br/comunicacao/noticias/2026/Setembro/por-dentro-das-eleicoes-saiba-como-a-justica-eleitoral-totaliza-e-proclama-os-resultados",
    "note": "O calendário das eleições gerais de 2026 previu primeiro turno em 04/10 e segundo turno, onde necessário, em 25/10. Diferencie eleição geral de municipal. Apuração conta os votos registrados; totalização reúne resultados para o resultado eleitoral. Consulte dados oficiais do TSE em vez de pesquisas de intenção de voto para saber resultados.",
    "qs": [
      [
        "Conforme o calendário das eleições gerais de 2026, quais foram as datas previstas de primeiro e eventual segundo turno?",
        [
          [
            "4 e 25 de outubro.",
            "Datas do calendário eleitoral divulgado pelo TSE."
          ],
          [
            "1º e 15 de setembro.",
            "Não são as datas do calendário geral."
          ],
          [
            "4 e 11 de outubro.",
            "Segundo turno previsto para 25."
          ],
          [
            "15 e 29 de novembro.",
            "Calendário incorreto."
          ]
        ]
      ],
      [
        "A Justiça Eleitoral reúne dados de votação das seções para compor o resultado. Esse processo é chamado de:",
        [
          [
            "Totalização.",
            "Agrega os resultados de votação."
          ],
          [
            "Alistamento.",
            "Cadastro eleitoral."
          ],
          [
            "Diplomação.",
            "Formaliza a condição de eleito no momento próprio."
          ],
          [
            "Pesquisa de intenção de voto.",
            "É sondagem, não contagem oficial."
          ]
        ]
      ]
    ]
  },
  {
    "topic": "ACCESS 2027: Atualidades · Sociedade: educação e indicadores sociais",
    "date": "26/02/2026",
    "url": "https://www.gov.br/inep/pt-br/centrais-de-conteudo/noticias/censo-escolar/brasil-atingiu-maior-percentual-de-estudantes-em-tempo-integral",
    "note": "O Inep divulgou em 26/02/2026 os resultados do Censo Escolar 2025. Na rede pública, a proporção de matrículas presenciais em tempo integral passou de 15,1% em 2021 para 25,8% em 2025. A diferença é 10,7 pontos percentuais; a variação relativa é outra medida. O indicador não prova, sozinho, melhora de aprendizagem.",
    "qs": [
      [
        "O Censo Escolar 2025 divulgado em fevereiro de 2026 apontou aumento de 15,1% para 25,8% nas matrículas presenciais em tempo integral da rede pública, em relação a 2021. Qual a diferença?",
        [
          [
            "10,7 pontos percentuais.",
            "Subtraia 15,1 de 25,8."
          ],
          [
            "10,7% de crescimento relativo.",
            "Pontos percentuais não são a taxa relativa."
          ],
          [
            "40,9 pontos percentuais.",
            "Somou os percentuais."
          ],
          [
            "25,8 pontos percentuais.",
            "Confunde nível final com diferença."
          ]
        ]
      ],
      [
        "Qual órgão produz e divulga o Censo Escolar da Educação Básica?",
        [
          [
            "Inep.",
            "Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira."
          ],
          [
            "Banco Central.",
            "Atua em política monetária e sistema financeiro."
          ],
          [
            "TSE.",
            "Justiça Eleitoral."
          ],
          [
            "EPE.",
            "Pesquisa e planejamento energético."
          ]
        ]
      ],
      [
        "Sobre o indicador de tempo integral, qual inferência é metodologicamente adequada?",
        [
          [
            "Maior participação de matrículas em tempo integral não demonstra isoladamente aumento de aprendizagem.",
            "Indicadores de oferta e aprendizagem medem dimensões diferentes."
          ],
          [
            "Todo aluno passou a estudar em tempo integral.",
            "A proporção é menor que 100%."
          ],
          [
            "A diferença de 10,7 pontos percentuais representa 10,7 alunos.",
            "Percentuais não são contagem absoluta."
          ],
          [
            "O dado de 2025 é um censo de 2026.",
            "2026 é o ano de divulgação dos resultados."
          ]
        ]
      ]
    ]
  },
  {
    "topic": "ACCESS 2027: Atualidades · Energia: matriz elétrica e matriz energética",
    "date": "2026",
    "url": "https://www.epe.gov.br/pt/publicacoes-dados-abertos/publicacoes/Balanco-Energetico-Nacional-BEN",
    "note": "O Balanço Energético Nacional 2026 da EPE reúne informações referentes ao ano-base anterior (2025). O BEN registra fluxos de oferta, transformação e consumo de energia; a geração elétrica é apenas um recorte. Em questões, compare o ano-base e a unidade e não confunda oferta total de energia com geração de eletricidade.",
    "qs": [
      [
        "Qual instituição publica o Balanço Energético Nacional (BEN)?",
        [
          [
            "Empresa de Pesquisa Energética (EPE).",
            "A EPE é responsável pela elaboração e publicação do BEN."
          ],
          [
            "Instituto Nacional de Estudos Educacionais (Inep).",
            "Pesquisa educacional."
          ],
          [
            "Tribunal Superior Eleitoral (TSE).",
            "Justiça Eleitoral."
          ],
          [
            "Conselho Nacional de Justiça (CNJ).",
            "Administração e controle judiciário."
          ]
        ]
      ],
      [
        "O Relatório Síntese BEN 2026 corresponde a qual ano-base?",
        [
          [
            "2025.",
            "O relatório é publicado depois do ano-base."
          ],
          [
            "2026.",
            "Confunde publicação e período de referência."
          ],
          [
            "2027.",
            "Período posterior à divulgação."
          ],
          [
            "2010.",
            "Não é o ano-base da edição."
          ]
        ]
      ],
      [
        "Qual conjunto de dados corresponde ao escopo do BEN?",
        [
          [
            "Oferta, transformação e consumo de energia no país.",
            "A contabilidade energética abrange esses fluxos."
          ],
          [
            "Somente faturas de energia de residências.",
            "Escopo é mais amplo."
          ],
          [
            "Apenas produção agrícola.",
            "Não é balanço agrícola."
          ],
          [
            "Somente número de usinas elétricas.",
            "Não se limita à geração elétrica."
          ]
        ]
      ]
    ]
  }
]
def seed_birigui_atualidades_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        rid=db.val("SELECT r.id FROM roles r JOIN exams e ON e.id=r.exam_id WHERE r.name=? AND e.org=?",(ROLE,"Prefeitura de Birigui/SP"))
        ts=[]
        reviewed=0
        for row in ROWS:
            topic=db.one("""SELECT t.id,l.body FROM role_topics rt JOIN topics t ON t.id=rt.topic_id
                JOIN lessons l ON l.topic_id=t.id AND l.status='publicado' WHERE rt.role_id=? AND t.name=?""",(rid,row["topic"]))
            if not topic:
                raise ValueError("Tema de atualidades ausente: "+row["topic"])
            marker="## Atualidades — revisão 01/12/2026"
            if marker not in topic["body"]:
                db.x("UPDATE lessons SET body=?,updated_at=? WHERE topic_id=?",
                  (topic["body"]+"\n\n"+marker+"\n\n"+row["note"]+"\n\n**Fonte oficial (publicação "+row["date"]+"):** "+row["url"]+"\n",now(),topic["id"]))
                reviewed+=1
            questions=[]
            for i,(prompt,options) in enumerate(row["qs"]):
                _,q=item(row["topic"],prompt,options,i+topic["id"])
                q["source"]="Atualidades 2026 — autoral | "+row["url"]
                questions.append(q)
            ts.append({"name":row["topic"],"questions":questions})
        stats=load_pack(db,{"subjects":[{"name":"Conhecimentos Gerais","topics":ts}]})
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats,"reviewed":reviewed}
