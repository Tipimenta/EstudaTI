"""Prática V23: reforço de sete tópicos de baixa cobertura."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v23 (governança, dados e redação)"
CASES=[
  [
    "Auditoria · Evidências de auditoria, controle e plano de ação",
    "Uma organização declara que testa a recuperação de backups mensalmente. Qual evidência demonstra melhor a execução do controle?",
    [
      [
        "Registro datado do teste, resultados, responsáveis e verificação da restauração",
        "O registro demonstra realização e resultado, permitindo confrontar prática e procedimento."
      ],
      [
        "Documento que apenas define a frequência mensal",
        "A política demonstra planejamento, não a execução."
      ],
      [
        "Nota fiscal do software de backup",
        "A compra não prova testes de recuperação."
      ],
      [
        "Lista de servidores sem registros de testes",
        "A lista não demonstra execução nem resultado."
      ]
    ]
  ],
  [
    "Auditoria · Evidências de auditoria, controle e plano de ação",
    "Um auditor encontra uma diferença entre o procedimento aprovado e a prática observada. Qual descrição caracteriza melhor uma constatação?",
    [
      [
        "Critério aplicável, condição observada e evidência verificável",
        "A constatação relaciona o critério à condição sustentada por evidências."
      ],
      [
        "Opinião pessoal sem identificação do critério",
        "Opinião isolada não constitui evidência suficiente."
      ],
      [
        "Conclusão baseada apenas na reputação da equipe",
        "Reputação não substitui verificação."
      ],
      [
        "Recomendação sem mencionar o problema encontrado",
        "Recomendação não descreve a condição observada."
      ]
    ]
  ],
  [
    "Auditoria · Evidências de auditoria, controle e plano de ação",
    "Um plano de ação prevê corrigir permissões excessivas. Qual conjunto permite acompanhar efetivamente a ação?",
    [
      [
        "Ação definida, responsável, prazo, evidência de conclusão e verificação de eficácia",
        "Esses elementos permitem acompanhamento, comprovação de execução e avaliação da eficácia."
      ],
      [
        "Somente uma declaração de intenção",
        "Intenção não estabelece execução verificável."
      ],
      [
        "Apenas o nome da ferramenta de segurança",
        "Ferramenta não comprova a correção."
      ],
      [
        "Somente a data da auditoria anterior",
        "Data da auditoria não define a ação."
      ]
    ]
  ],
  [
    "Auditoria · Evidências de auditoria, controle e plano de ação",
    "Qual procedimento permite avaliar a eficácia operacional de um controle de revisão periódica de acessos?",
    [
      [
        "Selecionar registros de períodos distintos e conferir a execução e o tratamento das exceções",
        "Amostras de execução e tratamento das exceções ajudam a avaliar a operação do controle."
      ],
      [
        "Ler apenas o título da política",
        "O título não demonstra funcionamento."
      ],
      [
        "Perguntar se o sistema possui interface amigável",
        "Usabilidade não comprova revisão de acessos."
      ],
      [
        "Verificar somente se o servidor está ligado",
        "Disponibilidade do servidor não demonstra revisão."
      ]
    ]
  ],
  [
    "COBIT: objetivos de governança e gestão",
    "Qual conjunto corresponde ao domínio de governança do COBIT 2019?",
    [
      [
        "EDM: avaliar, direcionar e monitorar",
        "EDM agrupa os objetivos de governança."
      ],
      [
        "APO: alinhar, planejar e organizar",
        "APO pertence à gestão."
      ],
      [
        "BAI: construir, adquirir e implementar",
        "BAI pertence à gestão."
      ],
      [
        "DSS: entregar, servir e suportar",
        "DSS pertence à gestão."
      ]
    ]
  ],
  [
    "COBIT: objetivos de governança e gestão",
    "Uma equipe monitora incidentes, solicitações e serviços operacionais de TI. Qual domínio de gestão se relaciona diretamente a essas atividades?",
    [
      [
        "DSS",
        "DSS reúne atividades relacionadas à entrega, suporte e operação de serviços."
      ],
      [
        "EDM",
        "EDM trata a governança."
      ],
      [
        "APO exclusivamente",
        "APO trata alinhamento, planejamento e organização."
      ],
      [
        "BAI exclusivamente",
        "BAI trata construção, aquisição e implementação."
      ]
    ]
  ],
  [
    "COBIT: objetivos de governança e gestão",
    "Qual domínio COBIT reúne objetivos de monitoramento, avaliação e análise da gestão?",
    [
      [
        "MEA",
        "MEA reúne objetivos de monitoramento, avaliação e análise."
      ],
      [
        "DSS",
        "DSS concentra entrega e suporte."
      ],
      [
        "BAI",
        "BAI concentra aquisição e implementação."
      ],
      [
        "EDM",
        "EDM exerce governança, não é o domínio de gestão perguntado."
      ]
    ]
  ],
  [
    "COBIT: objetivos de governança e gestão",
    "A direção define prioridades e acompanha benefícios e riscos enquanto a equipe executa projetos e operações. Qual distinção está representada?",
    [
      [
        "Governança direciona e monitora; gestão planeja e executa conforme a direção",
        "Governança e gestão têm responsabilidades complementares e distintas."
      ],
      [
        "Governança e gestão são sempre a mesma função",
        "O modelo diferencia os dois conjuntos de objetivos."
      ],
      [
        "Governança executa todas as tarefas técnicas diretamente",
        "Execução técnica pertence tipicamente à gestão."
      ],
      [
        "Gestão dispensa alinhamento aos objetivos institucionais",
        "Gestão deve alinhar-se à direção institucional."
      ]
    ]
  ],
  [
    "Contratações · ETP, termo de referência e fiscalização em TI",
    "Na fase de planejamento de uma aquisição de TI, qual documento estuda a necessidade e a solução mais adequada, quando exigível?",
    [
      [
        "Estudo técnico preliminar",
        "O ETP fundamenta a análise da necessidade e da viabilidade da solução."
      ],
      [
        "Atesto de recebimento definitivo",
        "Recebimento é posterior à execução."
      ],
      [
        "Nota de pagamento",
        "Pagamento não realiza o estudo inicial."
      ],
      [
        "Relatório de execução já encerrada",
        "O relatório é produzido em fase posterior."
      ]
    ]
  ],
  [
    "Contratações · ETP, termo de referência e fiscalização em TI",
    "Uma instituição precisa especificar requisitos de desempenho, forma de entrega e critérios objetivos de aceitação. Qual documento é especialmente adequado?",
    [
      [
        "Termo de referência",
        "O termo de referência descreve elementos necessários à contratação, incluindo requisitos e critérios aplicáveis."
      ],
      [
        "Comprovante bancário",
        "Comprovante financeiro não define requisitos."
      ],
      [
        "Ata de presença de treinamento",
        "Ata de presença não especifica objeto."
      ],
      [
        "Registro de chamados sem especificação",
        "Chamados isolados não definem os critérios."
      ]
    ]
  ],
  [
    "Contratações · ETP, termo de referência e fiscalização em TI",
    "Durante a execução contratual, um serviço apresenta indisponibilidade superior ao limite estabelecido. Qual atuação inicial é apropriada para a fiscalização?",
    [
      [
        "Registrar a ocorrência, confrontar os indicadores com o contrato e seguir o procedimento previsto",
        "A fiscalização deve documentar a ocorrência e agir conforme competências e condições pactuadas."
      ],
      [
        "Alterar unilateralmente os indicadores para evitar divergência",
        "Não cabe ajustar critérios arbitrariamente."
      ],
      [
        "Declarar conformidade sem examinar os registros",
        "Conformidade exige evidência."
      ],
      [
        "Eliminar os registros de indisponibilidade",
        "Eliminar registros prejudica fiscalização."
      ]
    ]
  ],
  [
    "Contratações · ETP, termo de referência e fiscalização em TI",
    "Qual requisito de disponibilidade permite uma verificação objetiva?",
    [
      [
        "Disponibilidade mensal de pelo menos 99,5%, com método de medição e exclusões definidos",
        "Meta, período, fórmula e exclusões permitem aferição."
      ],
      [
        "O sistema deve ser muito bom",
        "É uma avaliação vaga."
      ],
      [
        "O sistema nunca deve incomodar o usuário",
        "Não estabelece condição mensurável."
      ],
      [
        "O serviço deve usar uma tecnologia interessante",
        "Preferência subjetiva não mede disponibilidade."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Especificação técnica e critérios de aceite em TI",
    "Para especificar um sistema de arquivos que atenderá 200 usuários simultâneos, qual abordagem reduz ambiguidade?",
    [
      [
        "Definir carga, tempo de resposta, cenário de teste e limite aceitável",
        "Critérios mensuráveis e condições de teste permitem verificar atendimento."
      ],
      [
        "Pedir desempenho excelente sem parâmetros",
        "Excelente é subjetivo."
      ],
      [
        "Listar somente cores da interface",
        "Cores não estabelecem desempenho."
      ],
      [
        "Exigir a maior capacidade disponível sem definir demanda",
        "Capacidade sem contexto dificulta dimensionamento."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Especificação técnica e critérios de aceite em TI",
    "Um fornecedor entrega equipamento com especificações diferentes das previstas. Qual procedimento é tecnicamente adequado?",
    [
      [
        "Comparar requisitos e evidências de entrega, registrando divergências para decisão competente",
        "O aceite deve considerar requisitos e evidências, conforme o procedimento aplicável."
      ],
      [
        "Aceitar automaticamente porque o equipamento liga",
        "Funcionamento básico não comprova todos os requisitos."
      ],
      [
        "Alterar o documento de requisitos sem registro",
        "Mudanças precisam de controle e competência."
      ],
      [
        "Desconsiderar a divergência porque houve pagamento",
        "Pagamento não substitui verificação técnica."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Especificação técnica e critérios de aceite em TI",
    "Qual critério de aceite testa recuperação de serviço após falha simulada?",
    [
      [
        "Restaurar serviço em até duas horas e verificar integridade dos dados conforme cenário definido",
        "O critério liga tempo de recuperação, integridade e cenário verificável."
      ],
      [
        "Verificar se a tela de login tem cor azul",
        "A cor não comprova recuperação."
      ],
      [
        "Confirmar que o fornecedor enviou uma apresentação",
        "Apresentação não demonstra restauração."
      ],
      [
        "Contar apenas os cabos instalados",
        "Cabos não demonstram recuperação de serviço."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Especificação técnica e critérios de aceite em TI",
    "Qual diferença existe entre requisito funcional e requisito de desempenho?",
    [
      [
        "O funcional descreve o que o sistema faz; desempenho define condições mensuráveis da operação",
        "A função descreve comportamento e desempenho caracteriza como ele atende condições de carga e tempo."
      ],
      [
        "O funcional descreve somente a cor e desempenho somente o preço",
        "As categorias não se limitam a cor ou preço."
      ],
      [
        "São necessariamente sinônimos",
        "Tratam dimensões diferentes."
      ],
      [
        "Desempenho sempre define o nome do fabricante",
        "Fabricante não define desempenho."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Segurança de dados e governança de dados no Poder Público",
    "Uma unidade mantém informações pessoais de cidadãos para executar serviço público. Qual medida promove governança dos dados?",
    [
      [
        "Definir finalidade, responsáveis, acessos autorizados, qualidade e retenção aplicável",
        "Governança estabelece responsabilidades, regras de uso e ciclo de vida dos dados."
      ],
      [
        "Permitir acesso irrestrito a qualquer colaborador",
        "Acesso deve respeitar necessidade e autorização."
      ],
      [
        "Manter todos os registros indefinidamente sem avaliar necessidade",
        "Retenção depende de finalidade e regras aplicáveis."
      ],
      [
        "Dispensar inventário de dados",
        "Inventário ajuda a identificar responsabilidades e riscos."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Segurança de dados e governança de dados no Poder Público",
    "Um conjunto de dados públicos contém colunas identificadoras desnecessárias à divulgação estatística. Qual abordagem é adequada antes da publicação?",
    [
      [
        "Avaliar necessidade e risco de identificação, aplicar proteção adequada e verificar o resultado",
        "A publicação precisa conciliar transparência com proteção e avaliar possibilidade de identificação."
      ],
      [
        "Publicar tudo porque a instituição é pública",
        "Publicidade não elimina proteção legal."
      ],
      [
        "Trocar apenas o título da planilha",
        "Título não protege conteúdo."
      ],
      [
        "Presumir que ocultar a coluna de nome garante anonimato",
        "Outros atributos podem permitir reidentificação."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Segurança de dados e governança de dados no Poder Público",
    "Dois departamentos mantêm versões divergentes do mesmo cadastro. Qual ação de governança contribui para resolver a inconsistência?",
    [
      [
        "Definir fonte autorizada, responsabilidade pela qualidade e regras de atualização",
        "Responsabilidade, fonte e regras de atualização reduzem divergências."
      ],
      [
        "Criar cópias adicionais sem controle",
        "Mais cópias sem gestão podem ampliar inconsistências."
      ],
      [
        "Eliminar toda validação dos campos",
        "Validação ajuda a garantir qualidade."
      ],
      [
        "Escolher a versão mais recente sem avaliar procedência",
        "Data mais recente não garante confiabilidade."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Segurança de dados e governança de dados no Poder Público",
    "Um agente precisa acessar registros pessoais apenas para uma tarefa específica. Qual controle se alinha ao princípio do menor privilégio?",
    [
      [
        "Conceder permissões limitadas à tarefa, revisar e retirar quando cessar a necessidade",
        "Menor privilégio limita permissões ao necessário e requer revisão."
      ],
      [
        "Conceder perfil administrativo permanente",
        "Administração permanente é excessiva para a tarefa."
      ],
      [
        "Compartilhar uma conta administrativa coletiva",
        "Conta coletiva prejudica responsabilização."
      ],
      [
        "Permitir acesso integral a todos os sistemas",
        "Acesso integral contraria limitação de privilégio."
      ]
    ]
  ],
  [
    "Fundamentos · Confidencialidade, integridade, disponibilidade e autenticidade",
    "Uma alteração não autorizada modifica o resultado armazenado de um cálculo. Qual propriedade é diretamente comprometida?",
    [
      [
        "Integridade",
        "Integridade protege exatidão e completude das informações."
      ],
      [
        "Disponibilidade exclusivamente",
        "Os dados podem continuar acessíveis."
      ],
      [
        "Confidencialidade exclusivamente",
        "Não foi descrita exposição a terceiros."
      ],
      [
        "Autenticidade do hardware exclusivamente",
        "O problema direto é a alteração do resultado."
      ]
    ]
  ],
  [
    "Fundamentos · Confidencialidade, integridade, disponibilidade e autenticidade",
    "Um serviço permanece inacessível aos usuários autorizados por falha de armazenamento. Qual propriedade foi afetada diretamente?",
    [
      [
        "Disponibilidade",
        "Disponibilidade envolve acesso quando necessário pelos autorizados."
      ],
      [
        "Confidencialidade",
        "Não há indicação de divulgação indevida."
      ],
      [
        "Não repúdio exclusivamente",
        "Não se trata de comprovação de autoria."
      ],
      [
        "Anonimato",
        "Anonimato não é o atributo afetado."
      ]
    ]
  ],
  [
    "Fundamentos · Confidencialidade, integridade, disponibilidade e autenticidade",
    "Um funcionário sem autorização lê um documento restrito sem alterar seu conteúdo. Qual propriedade é violada diretamente?",
    [
      [
        "Confidencialidade",
        "Confidencialidade limita acesso a entidades autorizadas."
      ],
      [
        "Integridade exclusivamente",
        "O cenário não apresenta alteração."
      ],
      [
        "Disponibilidade exclusivamente",
        "O documento permanece acessível."
      ],
      [
        "Desempenho",
        "Não há medida de desempenho envolvida."
      ]
    ]
  ],
  [
    "Fundamentos · Confidencialidade, integridade, disponibilidade e autenticidade",
    "Um cliente valida o certificado e a identidade do servidor antes de enviar informações. Qual propriedade está sendo verificada diretamente?",
    [
      [
        "Autenticidade",
        "A validação busca confirmar a identidade do servidor segundo a cadeia de confiança."
      ],
      [
        "Capacidade de armazenamento",
        "Certificados não medem armazenamento."
      ],
      [
        "Disponibilidade permanente",
        "Não garantem serviço permanentemente acessível."
      ],
      [
        "Anonimização",
        "Identificação é distinta de anonimização."
      ]
    ]
  ],
  [
    "Redação oficial · Linguagem clara, impessoal e padrão ofício",
    "Qual trecho é mais adequado a uma comunicação administrativa objetiva?",
    [
      [
        "Solicitamos o envio do relatório até 10 de janeiro, pelo sistema eletrônico.",
        "O texto apresenta ação, objeto, prazo e canal com clareza e formalidade."
      ],
      [
        "Venho, com enorme satisfação pessoal, pedir o favorzinho de mandar o relatório.",
        "Diminutivo e manifestação pessoal prejudicam o padrão formal."
      ],
      [
        "A gente queria que vocês mandassem alguma coisa logo.",
        "Coloquialidade e falta de precisão dificultam compreensão."
      ],
      [
        "Mande isso aí assim que der.",
        "A referência e o prazo são vagos."
      ]
    ]
  ],
  [
    "Redação oficial · Linguagem clara, impessoal e padrão ofício",
    "Qual característica é mais compatível com impessoalidade na redação oficial?",
    [
      [
        "Tratar o assunto institucional sem opiniões pessoais irrelevantes",
        "Impessoalidade concentra a comunicação no interesse e nas atribuições institucionais."
      ],
      [
        "Eliminar a identificação do órgão emissor",
        "Identificação do emissor é necessária."
      ],
      [
        "Usar sempre construções longas e rebuscadas",
        "Linguagem rebuscada pode dificultar clareza."
      ],
      [
        "Omitir todas as responsabilidades administrativas",
        "Responsabilidades precisam ser compreensíveis."
      ]
    ]
  ],
  [
    "Redação oficial · Linguagem clara, impessoal e padrão ofício",
    "Qual reformulação torna a frase 'Em virtude do fato de que o sistema não estava funcionando, a equipe não conseguiu finalizar a tarefa' mais concisa sem mudar o sentido?",
    [
      [
        "Como o sistema estava indisponível, a equipe não concluiu a tarefa.",
        "A reformulação conserva a relação causal e reduz termos redundantes."
      ],
      [
        "A equipe concluiu a tarefa porque o sistema funcionava.",
        "Inverte os fatos."
      ],
      [
        "O sistema estava indisponível, mas a tarefa foi concluída.",
        "Altera o resultado."
      ],
      [
        "A equipe não concluiu a tarefa, embora o sistema estivesse disponível.",
        "Altera a condição e a relação lógica."
      ]
    ]
  ],
  [
    "Redação oficial · Linguagem clara, impessoal e padrão ofício",
    "Ao redigir uma solicitação de manutenção, qual informação deve receber prioridade?",
    [
      [
        "Descrição objetiva do problema, impacto e providência solicitada",
        "A comunicação deve permitir compreender o problema e a ação esperada."
      ],
      [
        "Elogios extensos sem relação com o pedido",
        "Elogios não esclarecem a demanda."
      ],
      [
        "Termos técnicos usados apenas para impressionar",
        "Jargão desnecessário prejudica compreensão."
      ],
      [
        "Abreviações não explicadas e sem contexto",
        "Abreviações obscuras prejudicam clareza."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,42000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==28
    return out
