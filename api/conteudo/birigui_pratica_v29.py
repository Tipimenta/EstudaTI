"""Prática V29: legislação e cidadania, com fundamentos e fontes oficiais.
Referências: https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm
https://planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14129.htm
https://planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm
https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm
https://planalto.gov.br/ccivil_03/constituicao/constituicaocompilado.htm
https://www.un.org/en/about-us/un-charter/chapter-1
"""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v29 (legislação e cidadania)"
CASES=[
  [
    "LAI, Governo Digital e transparência com privacidade (aprofundamento)",
    "Um relatório solicitado ao órgão público contém dados de acesso permitido e uma parte legalmente sigilosa. Qual medida concilia acesso e proteção?",
    [
      [
        "Fornecer a parte acessível, ocultando a informação protegida",
        "A LAI, art. 7º, §2º, assegura acesso à parte não sigilosa mediante ocultação da parte protegida."
      ],
      [
        "Negar automaticamente acesso ao relatório inteiro",
        "A restrição parcial não impede necessariamente o acesso ao restante."
      ],
      [
        "Divulgar a parte sigilosa sem avaliação",
        "O sigilo aplicável deve ser respeitado."
      ],
      [
        "Exigir justificativa política do solicitante",
        "O art. 10, §3º, veda exigir motivos de pedidos de interesse público."
      ]
    ]
  ],
  [
    "LAI, Governo Digital e transparência com privacidade (aprofundamento)",
    "Um portal publica relatórios de despesas por iniciativa do próprio órgão, sem pedidos individuais. Qual conceito está representado?",
    [
      [
        "Transparência ativa",
        "A LAI, art. 8º, prevê divulgação proativa de informações de interesse coletivo ou geral."
      ],
      [
        "Transparência passiva exclusivamente",
        "Transparência passiva responde a solicitações."
      ],
      [
        "Classificação automática de sigilo",
        "Publicar não equivale a classificar."
      ],
      [
        "Revogação da publicidade",
        "A iniciativa amplia publicidade."
      ]
    ]
  ],
  [
    "LAI, Governo Digital e transparência com privacidade (aprofundamento)",
    "Dois órgãos abrangidos pela Lei de Governo Digital pretendem compartilhar dados para simplificar um serviço. Qual condição deve orientar a integração?",
    [
      [
        "Respeitar restrições legais, segurança e proteção de dados pessoais",
        "A Lei 14.129/2021, arts. 38 e 39, condiciona a interoperabilidade à legislação e proteção aplicáveis."
      ],
      [
        "Compartilhar irrestritamente todos os registros",
        "Integração não autoriza acesso irrestrito."
      ],
      [
        "Ignorar as finalidades do tratamento",
        "A finalidade permanece relevante."
      ],
      [
        "Eliminar controles de acesso para facilitar integração",
        "Controles de acesso preservam a segurança."
      ]
    ]
  ],
  [
    "LGPD e administração pública",
    "Uma prefeitura trata dados necessários à execução de atribuição legal de serviço público. Qual afirmação é adequada?",
    [
      [
        "A finalidade pública e a competência legal devem fundamentar o tratamento, observada a LGPD",
        "O art. 23 da LGPD vincula o tratamento à finalidade pública e ao interesse público no exercício de atribuições legais."
      ],
      [
        "Consentimento é sempre a única base possível",
        "A LGPD prevê outras hipóteses legais."
      ],
      [
        "Todo dado tratado pela prefeitura torna-se público",
        "Dados pessoais mantêm proteção."
      ],
      [
        "Órgãos públicos estão integralmente dispensados da LGPD",
        "O poder público possui deveres próprios de proteção."
      ]
    ]
  ],
  [
    "LGPD e administração pública",
    "Um órgão divulga informações sobre como trata dados pessoais, sua finalidade e procedimentos aplicáveis. Qual objetivo essa prática atende?",
    [
      [
        "Transparência do tratamento de dados",
        "O art. 23, I, prevê informações claras e atualizadas sobre tratamento público."
      ],
      [
        "Autorização irrestrita para comercializar dados",
        "Transparência não autoriza comercialização."
      ],
      [
        "Dispensa de medidas de segurança",
        "Segurança continua exigível."
      ],
      [
        "Substituição das competências do órgão",
        "A divulgação não muda a competência legal."
      ]
    ]
  ],
  [
    "LGPD e administração pública",
    "Ao planejar cadastro para serviço público, a equipe pretende pedir vários dados sem relação com a atribuição executada. Qual princípio recomenda reduzir a coleta?",
    [
      [
        "Necessidade",
        "A LGPD, art. 6º, III, limita a coleta e o tratamento ao necessário."
      ],
      [
        "Livre acesso como autorização universal",
        "Livre acesso é direito do titular, não autorização universal."
      ],
      [
        "Publicidade irrestrita",
        "Publicidade não elimina proteção."
      ],
      [
        "Autonomia contratual absoluta",
        "A autonomia não afasta os princípios legais."
      ]
    ]
  ],
  [
    "LGPD: bases legais e princípios",
    "Uma empresa precisa guardar informações pessoais exigidas por norma aplicável. Qual hipótese legal pode fundamentar esse tratamento de dados não sensíveis?",
    [
      [
        "Cumprimento de obrigação legal ou regulatória pelo controlador",
        "A LGPD, art. 7º, II, prevê cumprimento de obrigação legal ou regulatória."
      ],
      [
        "Consentimento como única alternativa",
        "Consentimento não é a única base."
      ],
      [
        "Publicidade de todos os dados pessoais",
        "Obrigação de guardar não significa publicar."
      ],
      [
        "Transferência irrestrita de dados",
        "Transferência depende de condições legais."
      ]
    ]
  ],
  [
    "LGPD: bases legais e princípios",
    "Dados coletados para uma finalidade específica passam a ser usados em finalidade incompatível, sem fundamento adequado. Qual princípio é diretamente afetado?",
    [
      [
        "Adequação e finalidade",
        "O art. 6º, I e II, exige finalidades legítimas e compatibilidade do tratamento com elas."
      ],
      [
        "Disponibilidade de hardware exclusivamente",
        "Hardware não define legitimidade de tratamento."
      ],
      [
        "Velocidade de processamento",
        "Desempenho não legitima o uso."
      ],
      [
        "Hierarquia administrativa",
        "Hierarquia não substitui fundamento legal."
      ]
    ]
  ],
  [
    "LGPD: bases legais e princípios",
    "Uma organização mantém cadastros inexatos e desatualizados. Qual princípio da LGPD é diretamente relevante para corrigir esse problema?",
    [
      [
        "Qualidade dos dados",
        "O art. 6º, V, trata de exatidão, relevância e atualização conforme a finalidade."
      ],
      [
        "Livre concorrência exclusivamente",
        "Livre concorrência não descreve o princípio perguntado."
      ],
      [
        "Anonimização obrigatória de todo dado",
        "Nem todo tratamento exige anonimização."
      ],
      [
        "Consentimento irrevogável",
        "Consentimento pode ser revogado nos termos legais."
      ]
    ]
  ],
  [
    "LGPD: conceitos e agentes",
    "Uma clínica define finalidades e meios essenciais do tratamento, e uma contratada processa registros seguindo suas instruções. Qual par identifica os papéis descritos?",
    [
      [
        "Clínica controladora e contratada operadora",
        "O art. 5º, VI e VII, diferencia quem decide sobre tratamento de quem atua em nome do controlador."
      ],
      [
        "Clínica titular e contratada autoridade nacional",
        "Titular é a pessoa natural a quem se referem os dados."
      ],
      [
        "Ambas necessariamente titulares dos dados",
        "Pessoas jurídicas não são titulares de dados pessoais nessa definição."
      ],
      [
        "Contratada controladora apenas por usar computadores próprios",
        "Infraestrutura própria não determina, por si só, o papel."
      ]
    ]
  ],
  [
    "LGPD: conceitos e agentes",
    "Um registro médico vinculado a pessoa natural identificada pertence a qual categoria da LGPD?",
    [
      [
        "Dado pessoal sensível relacionado à saúde",
        "O art. 5º, II, inclui dados de saúde na categoria sensível."
      ],
      [
        "Dado anonimizado por definição",
        "O vínculo com pessoa identificada afasta a anonimização descrita."
      ],
      [
        "Dado empresarial sem proteção pessoal",
        "O conteúdo se refere à pessoa natural."
      ],
      [
        "Dado público por estar em meio digital",
        "Digitalização não implica publicidade."
      ]
    ]
  ],
  [
    "LGPD: conceitos e agentes",
    "Qual é uma atividade do encarregado de proteção de dados, de acordo com a LGPD?",
    [
      [
        "Apoiar a comunicação com titulares e autoridade nacional e orientar sobre práticas de proteção",
        "O art. 41 trata de comunicação, orientação e demais atribuições do encarregado."
      ],
      [
        "Assumir automaticamente todas as decisões do controlador",
        "O papel não transfere automaticamente decisões do controlador."
      ],
      [
        "Decidir sozinho todos os processos judiciais",
        "O encarregado não exerce jurisdição."
      ],
      [
        "Substituir a autoridade nacional de proteção de dados",
        "A autoridade mantém competências próprias."
      ]
    ]
  ],
  [
    "LGPD: direitos dos titulares",
    "Um titular constata que seu endereço pessoal está incorreto no cadastro de um controlador. Qual direito do art. 18 permite solicitar a atualização?",
    [
      [
        "Correção de dados inexatos ou desatualizados",
        "O art. 18, III, prevê correção de dados incompletos, inexatos ou desatualizados."
      ],
      [
        "Obrigar a publicação do cadastro integral",
        "Correção não exige divulgação pública."
      ],
      [
        "Acessar os dados pessoais de todos os demais titulares",
        "O direito se refere aos dados do próprio titular."
      ],
      [
        "Revogar toda obrigação legal do controlador",
        "Obrigações legais não são automaticamente revogadas."
      ]
    ]
  ],
  [
    "LGPD: direitos dos titulares",
    "O titular deseja saber se determinada empresa trata seus dados pessoais. Qual direito está previsto expressamente no art. 18?",
    [
      [
        "Confirmação da existência de tratamento",
        "O art. 18, I, prevê confirmação da existência de tratamento."
      ],
      [
        "Escolha de qualquer senha administrativa da empresa",
        "Credenciais administrativas não integram esse direito."
      ],
      [
        "Acesso irrestrito ao código-fonte de terceiros",
        "Acesso a dados pessoais não equivale a acesso irrestrito a código-fonte."
      ],
      [
        "Proibição de qualquer tratamento previsto em lei",
        "Outras hipóteses legais podem fundamentar tratamento."
      ]
    ]
  ],
  [
    "LGPD: direitos dos titulares",
    "Um titular revoga consentimento antes concedido. Qual conclusão é adequada sobre eliminação de dados?",
    [
      [
        "Pode requerer eliminação dos dados tratados com consentimento, observadas as exceções legais de conservação",
        "Os arts. 8º, §5º, 16 e 18, VI e IX, distinguem revogação e hipóteses de conservação."
      ],
      [
        "Todos os registros devem ser eliminados instantaneamente, inclusive os de conservação legal obrigatória",
        "A lei prevê exceções de conservação."
      ],
      [
        "Consentimento nunca pode ser revogado",
        "O consentimento pode ser revogado."
      ],
      [
        "Revogação torna públicos os dados coletados",
        "Revogação não autoriza divulgação."
      ]
    ]
  ],
  [
    "Lei 14.129 e governo digital",
    "Qual finalidade é favorecida pela interoperabilidade de sistemas públicos conforme a Lei 14.129/2021?",
    [
      [
        "Reduzir exigências redundantes de documentos quando houver meios legítimos de consultar dados",
        "O art. 24, IV, trata da eliminação de exigências desnecessárias, inclusive por interoperabilidade."
      ],
      [
        "Solicitar repetidamente a mesma informação sem necessidade",
        "Repetição desnecessária contraria simplificação."
      ],
      [
        "Divulgar credenciais de servidores públicos",
        "Credenciais devem ser protegidas."
      ],
      [
        "Dispensar todas as garantias de privacidade",
        "A lei preserva requisitos de segurança e LGPD."
      ]
    ]
  ],
  [
    "Lei 14.129 e governo digital",
    "Um órgão oferece comunicação eletrônica mediante opção do usuário, nos termos do art. 42 da Lei de Governo Digital. Qual afirmação está correta?",
    [
      [
        "O usuário pode optar pelo fim dessas comunicações eletrônicas, conforme a previsão legal",
        "O art. 42, §2º, permite optar pelo fim das comunicações eletrônicas."
      ],
      [
        "A opção eletrônica é irrevogável em todos os casos",
        "A previsão expressa admite desistência."
      ],
      [
        "O órgão deve disponibilizar obrigatoriamente meio inexistente",
        "O §1º trata da disponibilidade dos meios."
      ],
      [
        "Toda comunicação perde valor jurídico por ser eletrônica",
        "Meio eletrônico não implica invalidade automática."
      ]
    ]
  ],
  [
    "Lei 14.129 e governo digital",
    "Um município pretende adotar os comandos da Lei 14.129/2021. Qual cuidado de enquadramento é pertinente?",
    [
      [
        "Verificar a adoção das disposições por ato normativo próprio, conforme o art. 2º, III",
        "O art. 2º, III, contempla outros entes quando adotam os comandos por atos normativos próprios."
      ],
      [
        "Presumir que todos os dispositivos federais incidem automaticamente em qualquer município",
        "A aplicação possui condição expressa para esses entes."
      ],
      [
        "Presumir que a lei proíbe adoção municipal",
        "A lei admite adoção."
      ],
      [
        "Ignorar a legislação local sobre serviços digitais",
        "Normas locais são relevantes."
      ]
    ]
  ],
  [
    "Lei 14.133 e contratações de TI",
    "Para aquisição de bens comuns de TI com padrões de desempenho e qualidade objetivamente definíveis por especificações usuais de mercado, qual modalidade a Lei 14.133 indica, observadas as condições legais?",
    [
      [
        "Pregão",
        "O art. 29 determina pregão para objetos comuns, ressalvadas as exceções legais."
      ],
      [
        "Leilão",
        "Leilão se relaciona à alienação de bens."
      ],
      [
        "Concurso para trabalho técnico artístico necessariamente",
        "Concurso tem finalidade distinta."
      ],
      [
        "Diálogo competitivo obrigatoriamente",
        "Diálogo competitivo é reservado a hipóteses próprias."
      ]
    ]
  ],
  [
    "Lei 14.133 e contratações de TI",
    "Qual objetivo deve orientar a seleção de proposta em licitação, conforme art. 11 da Lei 14.133?",
    [
      [
        "Resultado vantajoso para a Administração, considerando o ciclo de vida do objeto",
        "A lei busca resultado mais vantajoso, tratamento isonômico e outros objetivos definidos."
      ],
      [
        "Escolher qualquer proposta sem critérios",
        "A seleção segue critérios previstos."
      ],
      [
        "Privilegiar fornecedor previamente escolhido",
        "Favorecimento indevido contraria isonomia."
      ],
      [
        "Desconsiderar riscos de sobrepreço",
        "Prevenir sobrepreço é objetivo legal."
      ]
    ]
  ],
  [
    "Lei 14.133 e contratações de TI",
    "Durante a execução de contrato de TI, quem acompanha e fiscaliza a execução nos termos do art. 117?",
    [
      [
        "Um ou mais fiscais designados pela Administração, conforme requisitos legais",
        "O art. 117 prevê fiscalização por representantes especialmente designados."
      ],
      [
        "Qualquer fornecedor sem designação",
        "O contratado não substitui fiscalização administrativa."
      ],
      [
        "Somente o usuário que fez a primeira solicitação",
        "Usuário não é necessariamente fiscal designado."
      ],
      [
        "Exclusivamente o setor de cobrança da contratada",
        "Cobrança não caracteriza fiscalização."
      ]
    ]
  ],
  [
    "Lei 14.133/2021: ETP, TR e contratos de TI (aprofundamento)",
    "No estudo técnico preliminar, qual informação ajuda a justificar a solução escolhida?",
    [
      [
        "Análise das alternativas de mercado, necessidade e viabilidade da solução",
        "O art. 18 orienta planejamento e estudo da solução mais adequada."
      ],
      [
        "Somente a marca escolhida antecipadamente",
        "Escolha antecipada sem justificativa prejudica análise."
      ],
      [
        "Apenas assinatura do fornecedor preferido",
        "Assinatura de fornecedor não demonstra adequação."
      ],
      [
        "Somente comprovante de pagamento futuro",
        "Pagamento não fundamenta planejamento."
      ]
    ]
  ],
  [
    "Lei 14.133/2021: ETP, TR e contratos de TI (aprofundamento)",
    "Qual documento descreve, para contratação de bens e serviços, objeto, requisitos e modelo de execução e gestão, entre outros elementos?",
    [
      [
        "Termo de referência",
        "O art. 6º, XXIII, define o termo de referência e seus elementos."
      ],
      [
        "Comprovante de depósito bancário",
        "Comprovante não especifica objeto."
      ],
      [
        "Ata de encerramento de contrato já extinto",
        "Encerramento não define a contratação futura."
      ],
      [
        "Nota de reparo de equipamento",
        "Nota de reparo não substitui o TR."
      ]
    ]
  ],
  [
    "Lei 14.133/2021: ETP, TR e contratos de TI (aprofundamento)",
    "Um contrato prevê teste de funcionamento antes do recebimento definitivo. Qual conduta preserva o controle de aceite?",
    [
      [
        "Conferir o atendimento dos requisitos e registrar resultados e divergências conforme procedimento contratual",
        "O art. 140 disciplina recebimento e admite rejeição de objeto em desacordo com contrato."
      ],
      [
        "Declarar recebimento definitivo antes de qualquer conferência exigida",
        "O aceite deve observar os requisitos pertinentes."
      ],
      [
        "Dispensar teste porque o fornecedor afirma qualidade",
        "Declaração não substitui verificação prevista."
      ],
      [
        "Alterar critérios sem registro após receber o produto",
        "Mudanças de critérios exigem controle e fundamento."
      ]
    ]
  ],
  [
    "Lei 14.133: fases e planejamento",
    "Na sequência ordinária do art. 17 da Lei 14.133, qual fase antecede a divulgação do edital?",
    [
      [
        "Fase preparatória",
        "O procedimento começa pela preparação, antes da divulgação."
      ],
      [
        "Fase recursal",
        "A fase recursal ocorre posteriormente."
      ],
      [
        "Homologação",
        "Homologação encerra a sequência ordinária."
      ],
      [
        "Julgamento",
        "Julgamento é posterior às propostas."
      ]
    ]
  ],
  [
    "Lei 14.133: fases e planejamento",
    "Na sequência ordinária da licitação, qual fase ocorre depois da apresentação de propostas e lances e antes da habilitação?",
    [
      [
        "Julgamento",
        "O art. 17 coloca julgamento antes da habilitação na ordem ordinária."
      ],
      [
        "Fase preparatória",
        "A preparação ocorre antes do edital."
      ],
      [
        "Divulgação do edital",
        "A divulgação precede propostas."
      ],
      [
        "Homologação",
        "A homologação sucede a fase recursal."
      ]
    ]
  ],
  [
    "Lei 14.133: fases e planejamento",
    "A habilitação pode anteceder propostas e julgamento na Lei 14.133?",
    [
      [
        "Sim, mediante ato motivado com benefícios explicitados e previsão expressa no edital",
        "O art. 17, §1º, prevê inversão condicionada a motivação e edital."
      ],
      [
        "Não, em nenhuma hipótese",
        "A lei admite a inversão."
      ],
      [
        "Sim, sempre sem motivação ou previsão",
        "A inversão exige condições."
      ],
      [
        "Somente depois da homologação",
        "Habilitação não fica para depois da homologação."
      ]
    ]
  ],
  [
    "Lei de Acesso à Informação (LAI)",
    "Quando a informação pública solicitada está disponível e o acesso é permitido, qual providência a LAI estabelece como regra inicial?",
    [
      [
        "Conceder acesso imediato",
        "O art. 11 determina acesso imediato à informação disponível."
      ],
      [
        "Aguardar obrigatoriamente vinte dias",
        "O prazo subsidiário aplica-se quando acesso imediato não é possível."
      ],
      [
        "Exigir prova de interesse econômico do cidadão",
        "A LAI não exige interesse econômico específico."
      ],
      [
        "Negar o acesso por ausência de justificativa do pedido",
        "O art. 10, §3º, veda exigências sobre motivos de pedido de interesse público."
      ]
    ]
  ],
  [
    "Lei de Acesso à Informação (LAI)",
    "Não sendo possível conceder acesso imediato, qual prazo a LAI prevê para resposta, admitida a prorrogação legal?",
    [
      [
        "Até 20 dias, prorrogáveis por mais 10 com justificativa expressa e ciência do requerente",
        "O art. 11, §§1º e 2º, prevê 20 dias e prorrogação justificada de 10."
      ],
      [
        "Até 5 dias, sem possibilidade de prorrogação",
        "Não corresponde ao prazo legal citado."
      ],
      [
        "Até 90 dias automaticamente",
        "A lei não fixa 90 dias para essa hipótese."
      ],
      [
        "Prazo indeterminado a critério do órgão",
        "Há prazo legal."
      ]
    ]
  ],
  [
    "Lei de Acesso à Informação (LAI)",
    "Ao negar acesso a informação solicitada, qual providência deve adotar o órgão nos termos da LAI?",
    [
      [
        "Indicar as razões da recusa e informar possibilidade, prazo e condições de recurso quando cabível",
        "Os arts. 11 e 15 asseguram informação sobre a recusa e possibilidade de recurso."
      ],
      [
        "Omitir toda fundamentação",
        "A recusa deve ser fundamentada."
      ],
      [
        "Apagar o pedido recebido",
        "O pedido deve ser processado."
      ],
      [
        "Exigir que o solicitante abandone o direito de recorrer",
        "O direito de recorrer é previsto na lei."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Segurança pública e cidadania",
    "Segundo o art. 144 da Constituição, qual afirmação caracteriza a segurança pública?",
    [
      [
        "É dever do Estado, direito e responsabilidade de todos",
        "O caput do art. 144 reúne dever estatal, direito e responsabilidade coletiva."
      ],
      [
        "É exclusivamente responsabilidade individual, sem dever estatal",
        "O Estado tem dever constitucional."
      ],
      [
        "É atividade exclusivamente privada",
        "Segurança pública é função constitucional."
      ],
      [
        "É direito reservado apenas a agentes policiais",
        "O direito é de todos."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Segurança pública e cidadania",
    "Qual medida de cidadania favorece a prevenção de violência sem substituir as atribuições legais das autoridades?",
    [
      [
        "Promover canais de comunicação, prevenção comunitária e encaminhamento responsável de ocorrências",
        "Participação comunitária pode apoiar prevenção, respeitando direitos e competências institucionais."
      ],
      [
        "Divulgar dados pessoais de suspeitos sem verificação",
        "Exposição indevida pode causar violações de direitos."
      ],
      [
        "Realizar punições privadas sem processo legal",
        "Punições devem observar devido processo."
      ],
      [
        "Impedir a comunicação de ocorrências às autoridades",
        "Comunicar ocorrências pode apoiar atuação competente."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Política: Executivo, Legislativo e Judiciário",
    "Segundo o art. 2º da Constituição Federal, como se relacionam os Poderes da União?",
    [
      [
        "São independentes e harmônicos entre si",
        "O art. 2º estabelece independência e harmonia entre Legislativo, Executivo e Judiciário."
      ],
      [
        "Subordinam-se integralmente ao Executivo",
        "Não há subordinação geral ao Executivo."
      ],
      [
        "São órgãos privados sem atribuições constitucionais",
        "São poderes constituídos."
      ],
      [
        "Possuem necessariamente a mesma função típica",
        "Suas funções típicas são distintas."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Política: eleições e cidadania",
    "Conforme art. 14, §1º, da Constituição, o voto é facultativo para qual grupo?",
    [
      [
        "Eleitores maiores de 16 e menores de 18 anos",
        "O voto é facultativo para maiores de 16 e menores de 18, além dos outros grupos previstos na Constituição."
      ],
      [
        "Todos os servidores públicos entre 18 e 60 anos",
        "O cargo público não torna voto facultativo."
      ],
      [
        "Todos os eleitores alfabetizados entre 20 e 40 anos",
        "Esse grupo está em regra sujeito ao voto obrigatório."
      ],
      [
        "Todos os candidatos a cargo eletivo",
        "Candidatura não é condição constitucional de facultatividade."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Política: organização federativa brasileira",
    "Segundo o art. 18 da Constituição, quais entes integram a organização político-administrativa brasileira?",
    [
      [
        "União, Estados, Distrito Federal e Municípios",
        "O art. 18 inclui os quatro entes, todos autônomos nos termos constitucionais."
      ],
      [
        "Somente União e Estados",
        "Exclui Distrito Federal e Municípios."
      ],
      [
        "Somente Estados e Municípios",
        "Exclui União e Distrito Federal."
      ],
      [
        "União e regiões metropolitanas como únicos entes autônomos",
        "Regiões metropolitanas não substituem os entes federativos."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Relações internacionais: ONU e organismos multilaterais",
    "Qual finalidade está expressamente prevista no artigo 1º da Carta das Nações Unidas?",
    [
      [
        "Manter a paz e a segurança internacionais e promover cooperação entre nações",
        "O art. 1º prevê paz, segurança e cooperação internacional."
      ],
      [
        "Substituir todos os governos nacionais por um único governo",
        "A Carta não estabelece governo mundial substitutivo."
      ],
      [
        "Administrar obrigatoriamente todas as eleições nacionais",
        "A organização não administra obrigatoriamente todas as eleições."
      ],
      [
        "Impedir qualquer cooperação econômica internacional",
        "Cooperação internacional integra suas finalidades."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Sociedade: SUS, atenção primária e prevenção",
    "Segundo o art. 196 da Constituição, qual relação é estabelecida entre saúde e Estado?",
    [
      [
        "Saúde é direito de todos e dever do Estado, assegurada mediante políticas sociais e econômicas pertinentes",
        "O art. 196 prevê direito universal e dever estatal, inclusive redução do risco de doenças e acesso às ações e serviços."
      ],
      [
        "Saúde pública é direito exclusivo de contribuintes da previdência",
        "O direito constitucional não depende dessa contribuição."
      ],
      [
        "O dever estatal se limita a construir hospitais privados",
        "O dever é mais amplo."
      ],
      [
        "A prevenção não integra políticas públicas de saúde",
        "A redução de riscos é prevista expressamente."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,48000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==37
    return out
