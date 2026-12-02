"""Prática V19: questões autorais fundamentadas na legislação, não oficiais."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v19 (legislação)"
CASES=[
  [
    "LGPD: controlador, operador e encarregado",
    "Uma prefeitura define finalidades e critérios do tratamento, enquanto empresa contratada processa dados seguindo suas instruções. Quem é o controlador nesse cenário?",
    [
      [
        "A prefeitura",
        "A decisão sobre o tratamento caracteriza a função de controlador. Referência: LGPD, arts. 5, 39 e 41."
      ],
      [
        "A empresa apenas por hospedar dados",
        "Hospedagem por instrução pode caracterizar atuação como operador."
      ],
      [
        "Todo titular cadastrado",
        "Titular é a pessoa a quem os dados se referem."
      ],
      [
        "O fabricante do computador",
        "Fabricar equipamento não determina o papel."
      ]
    ]
  ],
  [
    "LGPD: controlador, operador e encarregado",
    "Qual atividade caracteriza a função do encarregado?",
    [
      [
        "Facilitar comunicação sobre proteção de dados e orientar pessoal",
        "O encarregado atua como canal de comunicação e orientação. Referência: LGPD, arts. 5, 39 e 41."
      ],
      [
        "Substituir todos os órgãos de fiscalização",
        "A fiscalização da autoridade nacional não é substituída."
      ],
      [
        "Escolher sempre a finalidade de todo tratamento",
        "A definição de finalidade é atribuição do controlador."
      ],
      [
        "Eliminar toda obrigação do controlador",
        "A indicação não transfere todas as obrigações."
      ]
    ]
  ],
  [
    "LGPD: controlador, operador e encarregado",
    "Quais são os agentes de tratamento na definição do art. 5º, IX, da LGPD?",
    [
      [
        "Controlador e operador",
        "A lei distingue esses dois agentes de tratamento. Referência: LGPD, arts. 5, 39 e 41."
      ],
      [
        "Titular e encarregado",
        "Titular e encarregado possuem outros papéis."
      ],
      [
        "Encarregado e autoridade nacional",
        "Não são a dupla definida no inciso IX."
      ],
      [
        "Titular e fornecedor de hardware",
        "Não correspondem à definição legal."
      ]
    ]
  ],
  [
    "LGPD: controlador, operador e encarregado",
    "Um operador recebe instruções lícitas do controlador para excluir dados cujo prazo de retenção terminou. Qual conduta é adequada?",
    [
      [
        "Executar conforme instruções e normas aplicáveis, registrando a operação",
        "O operador deve observar instruções e a legislação. Referência: LGPD, arts. 5, 39 e 41."
      ],
      [
        "Conservar todos os dados para uso comercial próprio",
        "Uso próprio extrapola a instrução."
      ],
      [
        "Publicar a base integral",
        "Divulgação indiscriminada não é autorizada."
      ],
      [
        "Transferir a decisão ao titular sem justificativa",
        "Não corresponde ao dever descrito."
      ]
    ]
  ],
  [
    "LGPD: princípios, bases legais e agentes (aprofundamento)",
    "Um formulário solicita dados sem relação com o serviço solicitado. Qual princípio é diretamente afetado pela coleta excessiva?",
    [
      [
        "Necessidade",
        "O tratamento deve limitar-se ao pertinente à finalidade. Referência: LGPD, arts. 6, 7 e 23."
      ],
      [
        "Livre acesso exclusivamente",
        "Livre acesso trata consulta pelo titular."
      ],
      [
        "Qualidade exclusivamente",
        "Qualidade trata exatidão e atualização."
      ],
      [
        "Não discriminação exclusivamente",
        "Não discriminação veda finalidades discriminatórias ilícitas ou abusivas."
      ]
    ]
  ],
  [
    "LGPD: princípios, bases legais e agentes (aprofundamento)",
    "Um órgão trata dados para cumprir obrigação legal. Qual afirmação é correta?",
    [
      [
        "O consentimento não é necessariamente a base aplicável",
        "Cumprimento de obrigação legal é uma hipótese própria de tratamento. Referência: LGPD, arts. 6, 7 e 23."
      ],
      [
        "Todo tratamento exige consentimento",
        "A lei prevê diversas bases."
      ],
      [
        "Nenhum tratamento público se sujeita à LGPD",
        "O setor público também possui regras de tratamento."
      ],
      [
        "Basta publicar o banco integral",
        "Publicidade não significa acesso indiscriminado."
      ]
    ]
  ],
  [
    "LGPD: princípios, bases legais e agentes (aprofundamento)",
    "Um cadastro mantém endereço incorreto apesar de solicitação válida de atualização. Qual princípio é mais diretamente relacionado?",
    [
      [
        "Qualidade dos dados",
        "O princípio exige exatidão e atualização conforme a finalidade. Referência: LGPD, arts. 6, 7 e 23."
      ],
      [
        "Prevenção exclusivamente",
        "Prevenção trata medidas para evitar danos."
      ],
      [
        "Livre iniciativa",
        "Não é o princípio diretamente descrito."
      ],
      [
        "Irretroatividade",
        "Não trata qualidade cadastral."
      ]
    ]
  ],
  [
    "LGPD: princípios, bases legais e agentes (aprofundamento)",
    "Uma organização documenta controles e demonstra sua eficácia em proteção de dados. Qual princípio se evidencia?",
    [
      [
        "Responsabilização e prestação de contas",
        "A demonstração de medidas eficazes integra a responsabilização. Referência: LGPD, arts. 6, 7 e 23."
      ],
      [
        "Presunção de anonimização",
        "Anonimização depende da possibilidade de identificação."
      ],
      [
        "Sigilo absoluto",
        "Sigilo absoluto não é a exigência descrita."
      ],
      [
        "Consentimento tácito obrigatório",
        "Consentimento não é obrigatório para toda base."
      ]
    ]
  ],
  [
    "Proteção de dados · LGPD: conceitos de dado pessoal e sensível",
    "Uma matrícula funcional permite identificar um servidor por consulta a cadastro interno. Como classificá-la nesse contexto?",
    [
      [
        "Dado pessoal",
        "Identificação indireta também caracteriza dado pessoal. Referência: LGPD, art. 5."
      ],
      [
        "Dado necessariamente anonimizado",
        "Existe possibilidade de identificação."
      ],
      [
        "Dado necessariamente sensível",
        "Matrícula por si só não integra necessariamente categorias sensíveis."
      ],
      [
        "Informação exclusivamente de pessoa jurídica",
        "Refere-se a pessoa natural."
      ]
    ]
  ],
  [
    "Proteção de dados · LGPD: conceitos de dado pessoal e sensível",
    "Qual alternativa apresenta dado sensível quando vinculado a uma pessoa natural?",
    [
      [
        "Dado biométrico de autenticação",
        "Biometria vinculada à pessoa pertence às categorias sensíveis. Referência: LGPD, art. 5."
      ],
      [
        "Número de patrimônio do monitor",
        "Identifica equipamento."
      ],
      [
        "Quantidade de impressoras",
        "É contagem de objetos."
      ],
      [
        "Endereço da sede sem referência a pessoa",
        "O cenário não identifica pessoa natural."
      ]
    ]
  ],
  [
    "Proteção de dados · LGPD: conceitos de dado pessoal e sensível",
    "A troca do nome por código reversível mediante tabela guardada pela organização garante anonimização?",
    [
      [
        "Não; a associação permanece possível",
        "A possibilidade de associação por meios disponíveis deve ser considerada. Referência: LGPD, art. 5."
      ],
      [
        "Sim, em qualquer cenário",
        "A reversibilidade impede conclusão automática."
      ],
      [
        "Sim, porque códigos são números",
        "O formato numérico não garante anonimização."
      ],
      [
        "Sim, desde que a tabela seja grande",
        "O tamanho não elimina a possibilidade de associação."
      ]
    ]
  ],
  [
    "Proteção de dados · LGPD: conceitos de dado pessoal e sensível",
    "Quem é o titular em um prontuário de atendimento de uma pessoa?",
    [
      [
        "A pessoa natural a quem os dados se referem",
        "O titular é a pessoa natural referenciada pelos dados. Referência: LGPD, art. 5."
      ],
      [
        "O fabricante do servidor",
        "Equipamento não é titular dos dados."
      ],
      [
        "O operador apenas por processar o registro",
        "Operador tem papel distinto."
      ],
      [
        "A empresa que vendeu o software",
        "Fornecedor não se torna titular por vender software."
      ]
    ]
  ],
  [
    "Lei 14.133: ETP, TR e fiscalização",
    "Qual documento fundamenta a análise inicial do problema e da viabilidade de uma solução a contratar?",
    [
      [
        "Estudo técnico preliminar",
        "O ETP sustenta o planejamento da solução. Referência: Lei 14.133/2021, arts. 6, 18 e 117."
      ],
      [
        "Nota fiscal de entrega",
        "Nota fiscal se relaciona à execução."
      ],
      [
        "Relatório de encerramento contratual",
        "Encerramento ocorre em etapa posterior."
      ],
      [
        "Atestado de pagamento",
        "Pagamento não demonstra a análise inicial."
      ]
    ]
  ],
  [
    "Lei 14.133: ETP, TR e fiscalização",
    "Qual elemento pertence ao termo de referência de uma contratação de serviços de TI?",
    [
      [
        "Critérios de medição e pagamento",
        "O TR estabelece critérios de execução e avaliação. Referência: Lei 14.133/2021, arts. 6, 18 e 117."
      ],
      [
        "Resultado de fiscalização futura já preenchido",
        "Resultados futuros não devem ser presumidos."
      ],
      [
        "Identidade do vencedor antes do julgamento",
        "Não se antecipa indevidamente o vencedor."
      ],
      [
        "Garantia de ausência de qualquer risco",
        "Riscos não são eliminados por declaração."
      ]
    ]
  ],
  [
    "Lei 14.133: ETP, TR e fiscalização",
    "O fiscal identifica execução incompatível com o contrato. Qual atitude corresponde ao art. 117?",
    [
      [
        "Registrar a ocorrência e determinar regularização no âmbito de sua competência",
        "Fiscalização exige registro e providência cabível. Referência: Lei 14.133/2021, arts. 6, 18 e 117."
      ],
      [
        "Ocultar a ocorrência",
        "O registro deve ser preservado."
      ],
      [
        "Alterar informalmente o contrato sem competência",
        "Alterações devem seguir procedimentos e competências."
      ],
      [
        "Atestar cumprimento integral sem evidência",
        "Ateste exige verificação."
      ]
    ]
  ],
  [
    "Lei 14.133: ETP, TR e fiscalização",
    "A providência necessária ultrapassa a competência do fiscal. Qual procedimento é previsto?",
    [
      [
        "Comunicar os superiores em tempo adequado",
        "A lei exige comunicação para adoção de providências competentes. Referência: Lei 14.133/2021, arts. 6, 18 e 117."
      ],
      [
        "Decidir sozinho qualquer alteração",
        "Não amplia automaticamente sua competência."
      ],
      [
        "Ignorar a falha até terminar o contrato",
        "O atraso pode agravar o problema."
      ],
      [
        "Transferir automaticamente o contrato a outro fornecedor",
        "Não há transferência automática."
      ]
    ]
  ],
  [
    "Transparência, LAI e proteção de dados",
    "Documento público solicitado contém trecho sujeito a sigilo e parte acessível. Qual procedimento preserva o direito de acesso?",
    [
      [
        "Fornecer a parte acessível ocultando o trecho protegido",
        "O art. 7º, §2º, garante acesso à parte não sigilosa. Referência: Lei 12.527/2011, arts. 7, 10, 11 e 31."
      ],
      [
        "Negar sempre todo o documento",
        "A restrição parcial não implica negativa total."
      ],
      [
        "Publicar integralmente o trecho protegido",
        "O sigilo deve ser respeitado."
      ],
      [
        "Exigir justificativa política do solicitante",
        "Não se exigem motivos para solicitação de interesse público."
      ]
    ]
  ],
  [
    "Transparência, LAI e proteção de dados",
    "A informação de interesse público está disponível para fornecimento imediato. Qual regra se aplica?",
    [
      [
        "Conceder acesso imediato",
        "O art. 11 prevê acesso imediato quando a informação está disponível. Referência: Lei 12.527/2011, arts. 7, 10, 11 e 31."
      ],
      [
        "Aguardar obrigatoriamente 20 dias",
        "O prazo de resposta se aplica quando acesso imediato não é possível."
      ],
      [
        "Exigir justificativa do interessado",
        "A LAI veda exigência de motivação para interesse público."
      ],
      [
        "Recusar porque não houve recurso",
        "Recurso não é condição para pedido inicial."
      ]
    ]
  ],
  [
    "Transparência, LAI e proteção de dados",
    "Qual prazo ordinário máximo da LAI quando o fornecimento imediato não é possível, antes de eventual prorrogação justificada?",
    [
      [
        "20 dias",
        "O art. 11, §1º, estabelece até 20 dias. Referência: Lei 12.527/2011, arts. 7, 10, 11 e 31."
      ],
      [
        "5 dias",
        "Cinco não é o prazo ordinário descrito."
      ],
      [
        "30 dias",
        "Trinta pode resultar de prorrogação, não é o prazo inicial."
      ],
      [
        "100 dias",
        "Não corresponde à regra."
      ]
    ]
  ],
  [
    "Transparência, LAI e proteção de dados",
    "Qual afirmação distingue transparência e proteção de informações pessoais relativas à intimidade?",
    [
      [
        "A publicidade deve respeitar as restrições legais e exceções aplicáveis",
        "O art. 31 protege intimidade, vida privada, honra e imagem, com hipóteses legais de acesso. Referência: Lei 12.527/2011, arts. 7, 10, 11 e 31."
      ],
      [
        "A LAI determina publicação integral de todos os dados pessoais",
        "A publicidade não é irrestrita."
      ],
      [
        "A LGPD revogou toda transparência administrativa",
        "As normas devem ser compatibilizadas."
      ],
      [
        "Todo dado pessoal é automaticamente sigilo de Estado",
        "Informação pessoal e classificação de sigilo de Estado são categorias distintas."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,38000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==20
    return out
