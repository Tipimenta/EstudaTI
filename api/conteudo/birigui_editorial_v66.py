"""V66: revisão específica das 15 questões identificadas pela auditoria V64/V65.
Altera exclusivamente comentários originais conhecidos, mantendo identificadores,
enunciados, alternativas, respostas, fontes e histórico de estudo.
"""
from db import tx, now, dumps, loads, fingerprint

KEY="content_birigui_editorial_v66"
ROWS=[
  {
    "fingerprint": "2716a4d47c2d283775e0",
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Meio ambiente: desenvolvimento sustentável",
    "statement": "Qual medida é principalmente adaptação a impactos climáticos?",
    "options": [
      "Substituir geração fóssil por renovável para reduzir emissões.",
      "Proteger instalações contra inundações.",
      "Aumentar remoção de carbono pela vegetação.",
      "Reduzir vazamentos de metano."
    ],
    "answer": "B",
    "explanation": "Reduz vulnerabilidade.",
    "source": "Birigui — prática individual v1 (autoral, não oficial)",
    "old_rationales": [
      "Mitigação.",
      "Reduz vulnerabilidade.",
      "Mitigação.",
      "Mitigação de emissões."
    ],
    "rationales": [
      "Trocar fonte fóssil por renovável reduz emissões: é mitigação climática.",
      "Proteger instalações contra inundações reduz a vulnerabilidade a impactos já esperados: é adaptação.",
      "Aumentar remoção de carbono atua sobre a concentração de gases de efeito estufa, caracterizando mitigação.",
      "Reduzir vazamentos de metano limita a emissão de um gás de efeito estufa."
    ]
  },
  {
    "fingerprint": "b79b3abcdfbbaf323e45",
    "subject": "Governança e Gestão de TI",
    "topic": "COBIT · COBIT 2019: EDM, APO, BAI, DSS e MEA",
    "statement": "Qual domínio COBIT 2019 é de governança?",
    "options": [
      "DSS.",
      "APO.",
      "BAI.",
      "EDM."
    ],
    "answer": "D",
    "explanation": "Evaluate, Direct and Monitor.",
    "source": "Birigui — prática individual v1 (autoral, não oficial)",
    "old_rationales": [
      "Domínio de gestão.",
      "Domínio de gestão.",
      "Domínio de gestão.",
      "Evaluate, Direct and Monitor."
    ],
    "rationales": [
      "DSS (Deliver, Service and Support) é domínio de gestão de entrega e suporte.",
      "APO (Align, Plan and Organize) é domínio de gestão de alinhamento, planejamento e organização.",
      "BAI (Build, Acquire and Implement) é domínio de gestão de construção, aquisição e implementação.",
      "EDM (Evaluate, Direct and Monitor) é o domínio de governança do COBIT 2019."
    ]
  },
  {
    "fingerprint": "903c5b4a3554a79f6ddc",
    "subject": "Segurança da Informação",
    "topic": "Identidades · MFA, TOTP e FIDO2/WebAuthn",
    "statement": "Qual combinação usa fatores distintos?",
    "options": [
      "Duas senhas diferentes.",
      "Senha e chave física de segurança.",
      "Senha e PIN memorizado.",
      "Duas perguntas secretas."
    ],
    "answer": "B",
    "explanation": "Conhecimento e posse.",
    "source": "Birigui — prática individual v1 (autoral, não oficial)",
    "old_rationales": [
      "Mesmo fator.",
      "Conhecimento e posse.",
      "Ambos conhecimento.",
      "Mesmo fator."
    ],
    "rationales": [
      "Duas senhas continuam pertencendo ao fator conhecimento.",
      "Senha é conhecimento e chave física é posse: são fatores distintos.",
      "Senha e PIN memorizado são duas formas de conhecimento.",
      "Respostas a perguntas secretas também são conhecimento, mesmo que sejam diferentes."
    ]
  },
  {
    "fingerprint": "a93336c8b6d745d2c0c0",
    "subject": "Governança e Gestão de TI",
    "topic": "Governança · Governança versus gestão de TI",
    "statement": "Qual ação é tipicamente de governança?",
    "options": [
      "Restaurar arquivo específico.",
      "Executar inventário isolado.",
      "Avaliar necessidades, direcionar prioridades e monitorar resultados.",
      "Configurar impressora individual."
    ],
    "answer": "C",
    "explanation": "Orientação e supervisão.",
    "source": "Birigui — prática individual v2 (casos conceituais autorais)",
    "old_rationales": [
      "Execução técnica.",
      "Gestão operacional.",
      "Orientação e supervisão.",
      "Gestão operacional."
    ],
    "rationales": [
      "Restaurar arquivo é execução técnica de recuperação, não direcionamento estratégico.",
      "Inventariar ativos é atividade de gestão operacional.",
      "Avaliar necessidades, direcionar prioridades e monitorar resultados corresponde às funções de governança.",
      "Configurar uma impressora é atividade de suporte operacional."
    ]
  },
  {
    "fingerprint": "351361f3cd08b7473bff",
    "subject": "Sistemas Operacionais e Virtualização",
    "topic": "Fundamentos SO · Kernel, espaço de usuário e chamadas de sistema",
    "statement": "Qual função típica do kernel?",
    "options": [
      "Substituir firmware de todo hardware.",
      "Resolver toda regra de negócio.",
      "Editar documentos.",
      "Gerenciar escalonamento, memória e dispositivos."
    ],
    "answer": "D",
    "explanation": "Núcleo do SO.",
    "source": "Birigui — prática individual v2 (casos conceituais autorais)",
    "old_rationales": [
      "Camadas distintas.",
      "Aplicação.",
      "Aplicação.",
      "Núcleo do SO."
    ],
    "rationales": [
      "Firmware é software de baixo nível de dispositivos; sua substituição não é função geral do kernel.",
      "Regras de negócio são normalmente implementadas por aplicações.",
      "Edição de documentos é responsabilidade de software de aplicação.",
      "O kernel gerencia recursos como CPU, memória e dispositivos, mediando acesso aos recursos."
    ]
  },
  {
    "fingerprint": "ca316cc32a5d5cf4de52",
    "subject": "Língua Portuguesa",
    "topic": "Compreensão textual · Inferência, pressuposição e subentendido",
    "statement": "Leia o texto autoral a seguir.\n\nA biblioteca municipal ampliou seu horário de atendimento em duas noites por semana. A decisão foi tomada após pesquisa com moradores que trabalham durante o dia. A direção ressaltou, contudo, que os horários tradicionais permaneceriam disponíveis. O objetivo era ampliar o acesso, não substituir modalidades de atendimento.\n\nQual informação NÃO pode ser concluída do texto?",
    "options": [
      "O novo horário ocorre em duas noites.",
      "A ampliação elevou efetivamente o número de usuários.",
      "A direção manteve horários tradicionais.",
      "Houve pesquisa com moradores."
    ],
    "answer": "B",
    "explanation": "Não há dados de frequência após a mudança.",
    "source": "Birigui — prática individual v4 (textos, casos e atualidades)",
    "old_rationales": [
      "É explícito.",
      "Não há dados de frequência após a mudança.",
      "É explícito.",
      "É explícito."
    ],
    "rationales": [
      "O primeiro período informa explicitamente duas noites por semana.",
      "O texto informa o objetivo de ampliar o acesso, mas não fornece dados de frequência após a mudança.",
      "A direção afirma que os horários tradicionais permaneceriam disponíveis.",
      "A pesquisa com moradores é mencionada como antecedente da decisão."
    ]
  },
  {
    "fingerprint": "7f4b1c4129c0d93fd8c0",
    "subject": "Língua Portuguesa",
    "topic": "Compreensão textual · Inferência, pressuposição e subentendido",
    "statement": "Leia o texto autoral a seguir.\n\nAo digitalizar um formulário, o setor percebeu que parte dos usuários precisava de ajuda para preenchê-lo. Em vez de eliminar o atendimento presencial, manteve um balcão de orientação. A experiência mostrou que a tecnologia pode simplificar processos sem excluir quem precisa de apoio.\n\nQual alternativa constitui extrapolação?",
    "options": [
      "O setor manteve orientação presencial.",
      "Parte dos usuários precisava de ajuda.",
      "Houve digitalização de formulário.",
      "A manutenção do balcão dobrou os custos do setor."
    ],
    "answer": "D",
    "explanation": "Não foram fornecidos custos.",
    "source": "Birigui — prática individual v4 (textos, casos e atualidades)",
    "old_rationales": [
      "É explícito.",
      "É explícito.",
      "É explícito.",
      "Não foram fornecidos custos."
    ],
    "rationales": [
      "A manutenção do balcão de orientação aparece no segundo período.",
      "A necessidade de ajuda de parte dos usuários está expressa no primeiro período.",
      "O primeiro período informa a digitalização de um formulário.",
      "Não foram fornecidos valores de custos, portanto afirmar que dobraram extrapola o texto."
    ]
  },
  {
    "fingerprint": "4092d81102ce549f6ddd",
    "subject": "Língua Portuguesa",
    "topic": "Compreensão textual · Inferência, pressuposição e subentendido",
    "statement": "Leia o texto autoral a seguir.\n\nA oficina ofereceu gratuitamente bicicletas revisadas para empréstimo. O número de interessados superou o de bicicletas disponíveis, por isso foi adotado um sistema de reservas. A medida procurou ordenar os empréstimos, sem modificar o caráter gratuito do serviço.\n\nO texto NÃO informa:",
    "options": [
      "Que foram adotadas reservas.",
      "Que houve excesso de procura.",
      "Que o empréstimo era gratuito.",
      "Quantas bicicletas estavam disponíveis."
    ],
    "answer": "D",
    "explanation": "Nenhum número absoluto foi apresentado.",
    "source": "Birigui — prática individual v4 (textos, casos e atualidades)",
    "old_rationales": [
      "É explícito.",
      "É explícito.",
      "É explícito.",
      "Nenhum número absoluto foi apresentado."
    ],
    "rationales": [
      "O texto informa a adoção de um sistema de reservas.",
      "A procura superior à oferta é explicitada no segundo período.",
      "A gratuidade é afirmada no início e reafirmada no final.",
      "Não há quantidade absoluta de bicicletas disponíveis; apenas a relação entre oferta e procura."
    ]
  },
  {
    "fingerprint": "26c2e5a4668caa8df55c",
    "subject": "Língua Portuguesa",
    "topic": "Compreensão textual · Inferência, pressuposição e subentendido",
    "statement": "Leia o texto autoral a seguir.\n\nA cidade recebeu um festival de música com apresentações em bairros diferentes. A organização explicou que distribuir os palcos permitiria atingir públicos que raramente frequentavam o centro. Apesar da distância entre os locais, o calendário foi organizado para evitar coincidência de horários entre os principais shows.\n\nQual afirmação é excessiva diante das informações?",
    "options": [
      "Nenhum show teve horário coincidente com qualquer outro.",
      "A proposta buscou ampliar alcance.",
      "Havia mais de um local.",
      "Houve planejamento de horários."
    ],
    "answer": "A",
    "explanation": "O texto limita a organização aos principais shows.",
    "source": "Birigui — prática individual v4 (textos, casos e atualidades)",
    "old_rationales": [
      "O texto limita a organização aos principais shows.",
      "É explícito.",
      "É explícito.",
      "É explícito."
    ],
    "rationales": [
      "A organização de horários se refere aos principais shows; o texto não garante ausência de coincidências entre todas as apresentações.",
      "A distribuição dos palcos buscava atingir públicos que raramente frequentavam o centro.",
      "A realização em bairros diferentes demonstra pluralidade de locais.",
      "O calendário organizado para evitar coincidências indica planejamento de horários."
    ]
  },
  {
    "fingerprint": "d6d84f257f76f7748429",
    "subject": "Língua Portuguesa",
    "topic": "ACCESS 2027: Português · Coesão e coerência textual",
    "statement": "Leia o texto autoral a seguir.\n\nNo começo do mês, a associação divulgou a previsão de gastos do evento. Ao final, publicou as despesas efetivas e explicou as diferenças em relação ao planejamento. Não bastava divulgar os números, observou a tesoureira; era preciso torná-los compreensíveis.\n\nO pronome los em torná-los retoma:",
    "options": [
      "Despesas.",
      "Diferenças.",
      "Associação.",
      "Números."
    ],
    "answer": "D",
    "explanation": "É referente plural masculino.",
    "source": "Birigui — prática individual v4 (textos, casos e atualidades)",
    "old_rationales": [
      "Feminino plural.",
      "Feminino plural.",
      "Feminino singular.",
      "É referente plural masculino."
    ],
    "rationales": [
      "Despesas é feminino plural e seria retomado por las, não los.",
      "Diferenças também é feminino plural; além disso, o referente imediatamente expresso é números.",
      "Associação é feminino singular e exigiria pronome feminino singular.",
      "Números é masculino plural e referente explícito em divulgar os números, retomado em torná-los."
    ]
  },
  {
    "fingerprint": "d6c519dfaae2c87b9b7d",
    "subject": "Conhecimentos Gerais",
    "topic": "ACCESS 2027: Atualidades · Birigui: população e indicadores municipais",
    "statement": "Uma reportagem informa crescimento da população estimada sem informar a área. Qual conclusão seria indevida?",
    "options": [
      "Que o indicador é uma estimativa.",
      "Que a metodologia deve ser considerada.",
      "Que a densidade aumentou necessariamente sem verificar alterações territoriais.",
      "Que se deve consultar o ano de referência."
    ],
    "answer": "C",
    "explanation": "Densidade depende também da área.",
    "source": "Birigui — prática individual v4 (textos, casos e atualidades)",
    "old_rationales": [
      "O texto identifica sua natureza.",
      "É necessário.",
      "Densidade depende também da área.",
      "É necessário."
    ],
    "rationales": [
      "O enunciado caracteriza expressamente o indicador como população estimada.",
      "A metodologia de uma estimativa precisa ser considerada na interpretação do indicador.",
      "Densidade é população dividida pela área; sem verificar a área, não se conclui necessariamente aumento da densidade.",
      "O ano de referência é necessário para interpretar e comparar estimativas populacionais."
    ]
  },
  {
    "fingerprint": "28bb4fc94ed75700d60b",
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Geometria analítica",
    "statement": "Qual ponto pertence à circunferência de centro (2, −1) e raio 5?",
    "options": [
      "(7, 4)",
      "(2, 3)",
      "(5, 3)",
      "(−2, −1)"
    ],
    "answer": "C",
    "explanation": "O deslocamento (3,4) tem comprimento √(9+16)=5.",
    "source": "Birigui — prática individual v9 (raciocínio, português e indicadores)",
    "old_rationales": [
      "Está a √50 unidades.",
      "Está a quatro unidades do centro.",
      "O deslocamento (3,4) tem comprimento √(9+16)=5.",
      "Está a quatro unidades do centro."
    ],
    "rationales": [
      "O deslocamento em relação ao centro é (5,5), com distância √50, diferente de 5.",
      "O deslocamento é (0,4), com distância 4, menor que o raio.",
      "O deslocamento é (3,4), com distância √(9+16)=5: o ponto pertence à circunferência.",
      "O deslocamento é (−4,0), com distância 4; o ponto está no interior, não na circunferência."
    ]
  },
  {
    "fingerprint": "c3e8f60a80d30275189a",
    "subject": "Raciocínio Lógico",
    "topic": "ACCESS 2027: Matemática · Conjuntos numéricos",
    "statement": "Qual número é racional, mas não inteiro?",
    "options": [
      "−4",
      "−7/3",
      "π",
      "√3"
    ],
    "answer": "B",
    "explanation": "É quociente de inteiros com denominador não nulo, sem valor inteiro.",
    "source": "Birigui — prática individual v14 (blocos gerais)",
    "old_rationales": [
      "É inteiro.",
      "É quociente de inteiros com denominador não nulo, sem valor inteiro.",
      "É irracional.",
      "É irracional."
    ],
    "rationales": [
      "−4 é racional, mas também inteiro, portanto não satisfaz a condição.",
      "−7/3 é quociente de inteiros com denominador não nulo e não é inteiro.",
      "π é irracional: não pode ser escrito como razão de dois inteiros.",
      "√3 é irracional porque 3 não é quadrado perfeito."
    ]
  },
  {
    "fingerprint": "afd52c36730a154bb96c",
    "subject": "Raciocínio Lógico",
    "topic": "Lógica proposicional · Proposição, sentença aberta e valor lógico",
    "statement": "Qual expressão é sentença aberta, sem atribuição à variável?",
    "options": [
      "Brasília é a capital do Brasil.",
      "2 + 3 = 5",
      "x + 2 = 7",
      "10 é menor que 3."
    ],
    "answer": "C",
    "explanation": "O valor lógico depende de x.",
    "source": "Birigui — prática individual v15 (lacunas V30)",
    "old_rationales": [
      "É proposição verdadeira.",
      "É proposição verdadeira.",
      "O valor lógico depende de x.",
      "É proposição falsa."
    ],
    "rationales": [
      "A afirmação geográfica é uma proposição declarativa com valor verdadeiro.",
      "A igualdade aritmética tem valor verdadeiro determinado, sem variável livre.",
      "O valor de x + 2 = 7 depende da atribuição de x; é sentença aberta.",
      "A comparação 10 < 3 é uma proposição falsa, com valor definido."
    ]
  },
  {
    "fingerprint": "55ebbc8abde0a5282b7e",
    "subject": "Raciocínio Lógico",
    "topic": "Condicional, contrapartida e contrapositiva",
    "statement": "Em qual situação P→Q é falsa?",
    "options": [
      "P verdadeira e Q falsa.",
      "P verdadeira e Q verdadeira.",
      "P falsa e Q verdadeira.",
      "P falsa e Q falsa."
    ],
    "answer": "A",
    "explanation": "A implicação só é falsa quando o antecedente é verdadeiro e o consequente falso.",
    "source": "Birigui — prática individual v18 (Português e Raciocínio Lógico)",
    "old_rationales": [
      "A implicação só é falsa quando o antecedente é verdadeiro e o consequente falso.",
      "Ambos verdadeiros satisfazem a condição.",
      "Com antecedente falso, a condicional material é verdadeira.",
      "Com antecedente falso, a condicional material é verdadeira."
    ],
    "rationales": [
      "Antecedente verdadeiro e consequente falso formam a única linha falsa da implicação material.",
      "Com P e Q verdadeiros, a conclusão é satisfeita e a implicação é verdadeira.",
      "Com P falso e Q verdadeiro, a condicional material é verdadeira.",
      "Com P e Q falsos, o antecedente não é satisfeito e a condicional material permanece verdadeira."
    ]
  }
]

def repair(db):
    stats={"updated":0,"already_reviewed":0,"missing_or_changed":0}
    for q in ROWS:
        fp=fingerprint(q["statement"],q["options"])
        if fp!=q["fingerprint"]:
            raise ValueError("Impressão digital divergente")
        row=db.one("""SELECT q.id,q.statement,q.options,q.answer,q.explanation,q.rationales,q.origin,q.source,
                      t.name AS topic,s.name AS subject FROM questions q
                      JOIN topics t ON t.id=q.topic_id JOIN subjects s ON s.id=q.subject_id
                      WHERE q.fingerprint=?""",(fp,))
        if (not row or row["origin"]!="autoral" or row["source"]!=q["source"]
            or row["topic"]!=q["topic"] or row["subject"]!=q["subject"]
            or row["statement"]!=q["statement"] or loads(row["options"],[])!=q["options"]
            or row["answer"]!=q["answer"] or row["explanation"]!=q["explanation"]):
            stats["missing_or_changed"]+=1
            continue
        reasons=loads(row["rationales"],[])
        if reasons==q["rationales"]:
            stats["already_reviewed"]+=1
            continue
        if reasons!=q["old_rationales"]:
            stats["missing_or_changed"]+=1
            continue
        db.x("UPDATE questions SET rationales=? WHERE id=? AND fingerprint=? AND rationales=?",
             (dumps(q["rationales"]),row["id"],fp,row["rationales"]))
        stats["updated"]+=1
    return stats

def seed_editorial_v66_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
