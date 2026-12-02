"""V62: comentários individuais de legislação e governo digital.
Referências oficiais: LGPD, arts. 5, 6, 7, 8, 11, 16, 18, 23 e 46;
Lei 14.133/2021, arts. 6, 18, 28, 33, 41 e 117; LAI, arts. 7, 8 e 31;
Lei 14.129/2021, arts. 2 e 3; Constituição Federal, art. 37.
https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm
https://planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm
https://planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm
https://planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14129.htm
https://www4.planalto.gov.br/legislacao/portal-legis/legislacao-1/constituicao
Preserva enunciado, alternativas, gabarito e histórico.
"""
from db import tx, now, dumps, loads, fingerprint

KEY="content_birigui_editorial_v62"
ROWS=[
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LGPD e administração pública",
    "statement": "Na LGPD, dado referente à saúde de pessoa identificável é classificado como:",
    "options": [
      "Dado anonimizado por definição",
      "Dado pessoal sensível",
      "Dado público irrestrito",
      "Dado empresarial sem proteção"
    ],
    "answer": "B",
    "explanation": "Dados de saúde de pessoa identificável são sensíveis na LGPD.",
    "rationales": [
      "Identificação da pessoa exclui a hipótese de anonimato por definição.",
      "Dados de saúde de pessoa identificável são sensíveis na LGPD.",
      "A condição de dado sensível exige proteção mesmo quando a informação circula publicamente.",
      "Informação de saúde individual não é mero dado empresarial. (LGPD, art. 5º, II)"
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LGPD e administração pública",
    "statement": "Qual princípio determina uso do mínimo necessário de dados pessoais?",
    "options": [
      "Necessidade",
      "Publicidade irrestrita",
      "Acumulação",
      "Generalidade"
    ],
    "answer": "A",
    "explanation": "Princípio da necessidade limita o tratamento ao mínimo necessário.",
    "rationales": [
      "Princípio da necessidade limita o tratamento ao mínimo necessário.",
      "Publicidade não autoriza coleta irrestrita.",
      "Acumular dados sem necessidade contraria a limitação da coleta.",
      "Generalidade não é o princípio que limita a extensão do tratamento. (LGPD, art. 6º, III)"
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LGPD: conceitos e agentes",
    "statement": "Quem, pela LGPD, toma decisões referentes ao tratamento de dados pessoais?",
    "options": [
      "Controlador",
      "Operador necessariamente",
      "Titular quando não decide finalidade",
      "Fornecedor de internet sempre"
    ],
    "answer": "A",
    "explanation": "Controlador define decisões sobre tratamento.",
    "rationales": [
      "Controlador define decisões sobre tratamento.",
      "Operador realiza o tratamento em nome do controlador.",
      "Titular é a pessoa natural a quem os dados se referem; não é necessariamente controlador.",
      "Fornecedor de internet não assume automaticamente decisões de tratamento. (LGPD, art. 5º, V–VII)"
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LGPD: conceitos e agentes",
    "statement": "Dados de saúde associados a pessoa identificável são:",
    "options": [
      "Dados totalmente anônimos",
      "Dados da pessoa jurídica apenas",
      "Dados de domínio público sem proteção",
      "Dados pessoais sensíveis"
    ],
    "answer": "D",
    "explanation": "A LGPD inclui dados referentes à saúde entre sensíveis.",
    "rationales": [
      "A associação à pessoa identificável impede classificá-los automaticamente como anônimos.",
      "Dados de saúde de pessoa natural não são exclusivamente empresariais.",
      "A natureza sensível não desaparece pela mera divulgação.",
      "A LGPD inclui dados referentes à saúde entre sensíveis."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LGPD: bases legais e princípios",
    "statement": "Qual princípio LGPD limita dados ao mínimo necessário?",
    "options": [
      "Necessidade",
      "Ilimitabilidade",
      "Universalidade de coleta",
      "Publicação irrestrita"
    ],
    "answer": "A",
    "explanation": "Necessidade exige tratamento pertinente, proporcional e não excessivo.",
    "rationales": [
      "Necessidade exige tratamento pertinente, proporcional e não excessivo.",
      "A LGPD prevê limites, não ilimitabilidade.",
      "Coletar universalmente contraria a pertinência à finalidade.",
      "Publicação irrestrita não é autorizada pelo princípio da necessidade."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LGPD: bases legais e princípios",
    "statement": "Qual afirmação sobre consentimento na LGPD está correta?",
    "options": [
      "Autoriza qualquer compartilhamento sem informação",
      "É uma entre várias bases legais possíveis",
      "É obrigatório em todo tratamento",
      "Dispensa finalidade específica"
    ],
    "answer": "B",
    "explanation": "A lei prevê diferentes hipóteses para tratamento.",
    "rationales": [
      "Consentimento exige informação e delimitação da finalidade.",
      "A lei prevê diferentes hipóteses para tratamento.",
      "A lei admite outras bases, como obrigação legal e execução de políticas públicas.",
      "Autorizações genéricas para tratamento são nulas. (LGPD, arts. 7º, 8º e 11)"
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LGPD: direitos dos titulares",
    "statement": "Qual é um direito previsto para titulares de dados pela LGPD?",
    "options": [
      "Impedir todos os backups legais automaticamente",
      "Exigir divulgação pública de terceiros",
      "Eliminar qualquer obrigação legal de guarda",
      "Solicitar correção de dados incompletos ou desatualizados"
    ],
    "answer": "D",
    "explanation": "Correção é direito previsto na LGPD.",
    "rationales": [
      "Backup não é automaticamente proibido a pedido do titular.",
      "O direito de acesso aos próprios dados não equivale a expor dados de terceiros.",
      "A legislação admite conservação em hipóteses determinadas.",
      "Correção é direito previsto na LGPD."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LGPD: direitos dos titulares",
    "statement": "Uma solicitação de exclusão de dados:",
    "options": [
      "Dispensa validação de identidade",
      "Anula automaticamente todas as obrigações contratuais",
      "Deve ser avaliada considerando obrigações legais de conservação",
      "É sempre atendida apagando tudo imediatamente"
    ],
    "answer": "C",
    "explanation": "Existem hipóteses legais de retenção e exceções.",
    "rationales": [
      "É necessário verificar legitimidade do solicitante para evitar exclusão indevida.",
      "O pedido não extingue por si só obrigações contratuais ou legais.",
      "Existem hipóteses legais de retenção e exceções.",
      "Eliminação tem condições e exceções legais; ver arts. 16 e 18 da LGPD."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LGPD: princípios, bases legais e agentes (aprofundamento)",
    "statement": "Na LGPD, informação individual sobre diagnóstico de saúde é classificada em regra como:",
    "options": [
      "Dado pessoal sensível",
      "Dado anônimo independentemente do contexto",
      "Dado público sem restrições",
      "Dado não pessoal por padrão"
    ],
    "answer": "A",
    "explanation": "Dados referentes à saúde são sensíveis; o tratamento exige enquadramento jurídico e proteção apropriados.",
    "rationales": [
      "Dados referentes à saúde são sensíveis; o tratamento exige enquadramento jurídico e proteção apropriados.",
      "Diagnóstico associado a indivíduo não é anônimo por definição.",
      "A divulgação prévia não elimina automaticamente a proteção legal.",
      "Informação de saúde de pessoa identificável é pessoal e sensível."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LGPD: bases legais e setor público",
    "statement": "Qual princípio da LGPD orienta limitar o tratamento ao mínimo necessário?",
    "options": [
      "Necessidade",
      "Anonimização obrigatória em todos os casos",
      "Publicidade irrestrita",
      "Uso indefinido"
    ],
    "answer": "A",
    "explanation": "Necessidade limita dados pertinentes e não excessivos à finalidade.",
    "rationales": [
      "Necessidade limita dados pertinentes e não excessivos à finalidade.",
      "A anonimização é um recurso possível, não obrigação universal de todo tratamento.",
      "Publicidade tem limites, inclusive os relativos à proteção de dados pessoais.",
      "Conservação indefinida não decorre do princípio da necessidade."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LGPD: controlador, operador e encarregado",
    "statement": "Quem determina finalidades e meios essenciais de tratamento de dados pessoais?",
    "options": [
      "Titular",
      "Autoridade policial",
      "Controlador",
      "Operador em todos os casos"
    ],
    "answer": "C",
    "explanation": "Controlador determina decisões do tratamento.",
    "rationales": [
      "Titular é a pessoa natural a que os dados se referem.",
      "Autoridade policial não é necessariamente a responsável pela decisão nesse tratamento.",
      "Controlador determina decisões do tratamento.",
      "Operador atua em nome do controlador; o papel depende da operação concreta."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Oficina: LGPD no atendimento público: base, finalidade e transparência",
    "statement": "Ao integrar dados pessoais para política pública, qual conduta é mais adequada?",
    "options": [
      "Demonstrar finalidade, base legal e necessidade dos dados",
      "Dispensar medidas de segurança por se tratar de órgão público",
      "Presumir que todo dado do órgão é público e irrestrito",
      "Exigir consentimento como única base legal possível"
    ],
    "answer": "A",
    "explanation": "Tratamento exige fundamento jurídico e observância de princípios e medidas de proteção; ser órgão público não dispensa análise.",
    "rationales": [
      "Tratamento exige fundamento jurídico e observância de princípios e medidas de proteção; ser órgão público não dispensa análise.",
      "Órgãos públicos também devem proteger os dados tratados.",
      "Posse pelo Estado não torna todo dado de acesso irrestrito.",
      "Consentimento não é a única hipótese; a LGPD prevê tratamento para fins públicos conforme requisitos legais."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Oficina: LGPD no atendimento público: base, finalidade e transparência",
    "statement": "Qual medida se alinha ao princípio da necessidade na LGPD?",
    "options": [
      "Dar acesso integral a qualquer servidor sem função definida",
      "Coletar todos os dados disponíveis para eventual uso futuro indefinido",
      "Publicar históricos identificáveis para facilitar relatórios internos",
      "Tratar apenas dados adequados e necessários à finalidade legítima"
    ],
    "answer": "D",
    "explanation": "Necessidade limita dados ao mínimo pertinente à finalidade do tratamento.",
    "rationales": [
      "Acesso deve ser adequado às atribuições e necessidades da função.",
      "Finalidade futura indefinida não justifica coleta excessiva.",
      "Relatórios devem evitar exposição identificável desnecessária.",
      "Necessidade limita dados ao mínimo pertinente à finalidade do tratamento."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Lei 14.133 e contratações de TI",
    "statement": "No planejamento da contratação pública, o ETP procura principalmente:",
    "options": [
      "Avaliar necessidade e alternativas",
      "Substituir o contrato assinado",
      "Emitir folha de pagamento",
      "Encerrar processo judicial"
    ],
    "answer": "A",
    "explanation": "ETP ajuda a caracterizar o problema e avaliar alternativas.",
    "rationales": [
      "ETP ajuda a caracterizar o problema e avaliar alternativas.",
      "Contrato formaliza obrigações após o planejamento, quando cabível.",
      "Folha de pagamento não avalia alternativas de contratação.",
      "Encerramento de processo judicial não é finalidade de ETP. (Lei 14.133, art. 6º, XX)"
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Lei 14.133 e contratações de TI",
    "statement": "Qual documento costuma especificar o objeto e as condições de uma aquisição?",
    "options": [
      "Termo de Referência",
      "Certidão de nascimento",
      "Mapa de férias",
      "Portaria de exoneração"
    ],
    "answer": "A",
    "explanation": "Termo de Referência descreve objeto, requisitos e condições da contratação.",
    "rationales": [
      "Termo de Referência descreve objeto, requisitos e condições da contratação.",
      "Certidão de nascimento documenta registro civil.",
      "Mapa de férias organiza afastamentos.",
      "Portaria de exoneração trata desligamento de cargo."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Lei 14.133: fases e planejamento",
    "statement": "Qual é a função central do Estudo Técnico Preliminar?",
    "options": [
      "Caracterizar problema e avaliar solução/viabilidade",
      "Servir como nota fiscal de pagamento",
      "Substituir fiscalização de contratos",
      "Criar usuário no Active Directory"
    ],
    "answer": "A",
    "explanation": "ETP fundamenta planejamento e escolha da solução.",
    "rationales": [
      "ETP fundamenta planejamento e escolha da solução.",
      "Nota fiscal comprova operação econômica, não estudo preparatório.",
      "Fiscalização acompanha a execução; não é substituída pelo ETP.",
      "Criar conta de domínio é atividade administrativa de TI."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Lei 14.133: fases e planejamento",
    "statement": "Qual documento detalha objeto e requisitos de contratação?",
    "options": [
      "Termo de Referência",
      "Folha de ponto",
      "Certificado TLS",
      "Registro PTR"
    ],
    "answer": "A",
    "explanation": "TR especifica objeto e condições da aquisição.",
    "rationales": [
      "TR especifica objeto e condições da aquisição.",
      "Folha de ponto registra jornada.",
      "Certificado TLS auxilia autenticação e segurança de comunicação.",
      "PTR é registro DNS de resolução reversa."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Licitações: modalidades e julgamento",
    "statement": "Qual alternativa é uma modalidade da Lei 14.133/2021?",
    "options": [
      "Pregão",
      "Tomada de preços como modalidade atual da nova lei",
      "Convite como modalidade atual da nova lei",
      "Cotação informal obrigatória"
    ],
    "answer": "A",
    "explanation": "Pregão integra rol de modalidades da nova lei.",
    "rationales": [
      "Pregão integra rol de modalidades da nova lei.",
      "Tomada de preços não integra o rol do art. 28 da Lei 14.133.",
      "Convite não consta entre as modalidades da Lei 14.133.",
      "Cotação pode subsidiar pesquisa de preços; não é modalidade do art. 28."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Licitações: modalidades e julgamento",
    "statement": "Qual item corresponde a critério de julgamento e não modalidade?",
    "options": [
      "Menor preço",
      "Concorrência",
      "Pregão",
      "Leilão"
    ],
    "answer": "A",
    "explanation": "Menor preço é critério de julgamento.",
    "rationales": [
      "Menor preço é critério de julgamento.",
      "Concorrência é modalidade, não critério de julgamento.",
      "Pregão é modalidade de licitação.",
      "Leilão é modalidade; seu critério é o maior lance. (Arts. 28 e 33)"
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Lei 14.133/2021: ETP, TR e contratos de TI (aprofundamento)",
    "statement": "Qual documento da fase preparatória se destina a estudar necessidade e viabilidade de alternativas de solução?",
    "options": [
      "Ordem de pagamento",
      "Nota fiscal de serviço já executado",
      "Estudo Técnico Preliminar (ETP)",
      "Termo de posse do fiscal"
    ],
    "answer": "C",
    "explanation": "ETP fundamenta necessidade, alternativas e viabilidade da solução a contratar, na forma da legislação.",
    "rationales": [
      "Ordem de pagamento pertence à etapa financeira.",
      "Nota fiscal de serviço já executado não fundamenta a escolha inicial.",
      "ETP fundamenta necessidade, alternativas e viabilidade da solução a contratar, na forma da legislação.",
      "Designação de fiscal não constitui avaliação de alternativas."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Lei 14.133/2021: ETP, TR e contratos de TI (aprofundamento)",
    "statement": "Qual requisito é coerente com um Termo de Referência de serviço de backup?",
    "options": [
      "Definir objeto, retenção, testes de restauração e critérios de aceite",
      "Dispensar condições de medição do contrato",
      "Não especificar responsabilidades de segurança",
      "Escolher qualquer marca sem critérios"
    ],
    "answer": "A",
    "explanation": "TR precisa descrever condições e requisitos para seleção, execução e fiscalização do objeto.",
    "rationales": [
      "TR precisa descrever condições e requisitos para seleção, execução e fiscalização do objeto.",
      "Medição é necessária para verificar atendimento ao objeto, conforme condições contratuais.",
      "Responsabilidades de segurança devem ser definidas quando pertinentes ao serviço.",
      "Indicação de marca exige justificativa e hipóteses legais aplicáveis, não escolha arbitrária."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Lei 14.133: ETP, TR e fiscalização",
    "statement": "Qual documento descreve especificações e condições da contratação a partir do planejamento?",
    "options": [
      "Folha de ponto",
      "Requisição de senha",
      "Ata de teste de software isolada",
      "Termo de Referência"
    ],
    "answer": "D",
    "explanation": "TR estabelece objeto e requisitos para contratação aplicável.",
    "rationales": [
      "Folha de ponto não especifica requisitos de aquisição.",
      "Pedido de senha trata acesso a sistemas.",
      "Ata isolada de teste não substitui o documento de planejamento.",
      "TR estabelece objeto e requisitos para contratação aplicável."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Oficina: ETP, termo de referência e fiscalização de contratação de TI",
    "statement": "Uma prefeitura quer comprar backup de marca previamente escolhida sem análise. Qual etapa ajuda a fundamentar necessidade e alternativas?",
    "options": [
      "Execução de pagamento sem objeto definido",
      "Termo de recebimento sem contratação",
      "Atestado de férias de servidor",
      "Estudo Técnico Preliminar"
    ],
    "answer": "D",
    "explanation": "ETP auxilia planejamento da necessidade e avaliação de soluções viáveis, conforme regime aplicável.",
    "rationales": [
      "Pagar sem definir o objeto não é planejamento adequado.",
      "Recebimento pressupõe objeto contratado e entregue.",
      "Atestado de férias não fundamenta escolha técnica.",
      "ETP auxilia planejamento da necessidade e avaliação de soluções viáveis, conforme regime aplicável."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Oficina: ETP, termo de referência e fiscalização de contratação de TI",
    "statement": "Qual especificação é mais verificável num termo de referência de backup?",
    "options": [
      "Utilizar somente a marca preferida sem justificativa",
      "Fornecer solução de qualidade excelente",
      "Garantir risco zero em qualquer cenário futuro",
      "Comprovar restauração de amostra em prazo e ambiente definidos"
    ],
    "answer": "D",
    "explanation": "Critério de aceitação mensurável permite verificar a entrega; frases vagas não permitem aferição objetiva.",
    "rationales": [
      "Preferência de marca sem justificativa não é critério técnico suficiente.",
      "Excelente é adjetivo subjetivo sem métrica de aceitação.",
      "Risco zero absoluto não constitui requisito verificável.",
      "Critério de aceitação mensurável permite verificar a entrega; frases vagas não permitem aferição objetiva."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Lei de Acesso à Informação (LAI)",
    "statement": "Qual lei disciplina acesso à informação pública no Brasil?",
    "options": [
      "Lei 9.099/1995",
      "Lei 8.245/1991",
      "Lei 11.340/2006",
      "Lei 12.527/2011"
    ],
    "answer": "D",
    "explanation": "A LAI corresponde à Lei 12.527/2011.",
    "rationales": [
      "Lei 9.099/1995 disciplina Juizados Especiais.",
      "Lei 8.245/1991 trata locações de imóveis urbanos.",
      "Lei 11.340/2006 é a Lei Maria da Penha.",
      "A LAI corresponde à Lei 12.527/2011."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Lei de Acesso à Informação (LAI)",
    "statement": "Qual prática é exemplo de transparência ativa?",
    "options": [
      "Ocultar todo gasto público",
      "Exigir senha pessoal dos usuários para ver orçamento",
      "Publicar informações exigidas independentemente de pedido",
      "Responder apenas a mandado judicial"
    ],
    "answer": "C",
    "explanation": "Transparência ativa publica proativamente informações legais.",
    "rationales": [
      "Ocultar indiscriminadamente despesas contraria a transparência pública.",
      "Informação pública de divulgação obrigatória não deve depender de senha pessoal.",
      "Transparência ativa publica proativamente informações legais.",
      "Transparência ativa independe de ordem judicial ou pedido individual. (LAI, art. 8º)"
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Lei 14.129 e governo digital",
    "statement": "Qual diploma trata de princípios e instrumentos de Governo Digital?",
    "options": [
      "Lei 8.078/1990",
      "Lei 13.146/2015 exclusivamente",
      "Lei 14.129/2021",
      "Lei 14.133/2021"
    ],
    "answer": "C",
    "explanation": "A Lei 14.129/2021 trata de Governo Digital.",
    "rationales": [
      "Lei 8.078/1990 é o Código de Defesa do Consumidor.",
      "Lei 13.146/2015 é a Lei Brasileira de Inclusão, relevante à acessibilidade, mas não o diploma específico de Governo Digital.",
      "A Lei 14.129/2021 trata de Governo Digital.",
      "Lei 14.133/2021 trata licitações e contratos administrativos."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Lei 14.129 e governo digital",
    "statement": "Qual objetivo é coerente com transformação digital no setor público?",
    "options": [
      "Duplicar exigências sem necessidade",
      "Simplificar serviços com interoperabilidade e acessibilidade",
      "Obrigar impressão de todo requerimento digital",
      "Impedir acesso por dispositivos móveis"
    ],
    "answer": "B",
    "explanation": "Governo digital busca maior eficiência e melhor acesso.",
    "rationales": [
      "Duplicar exigências contraria simplificação.",
      "Governo digital busca maior eficiência e melhor acesso.",
      "Impressão obrigatória de todo documento digital cria barreiras desnecessárias.",
      "Restringir dispositivos móveis pode reduzir acessibilidade e alcance do serviço."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Ética, impessoalidade e princípios administrativos",
    "statement": "Qual princípio expressamente previsto no art. 37 exige atuação sem favorecimento pessoal?",
    "options": [
      "Vantagem individual",
      "Partidarismo",
      "Impessoalidade",
      "Afinidade"
    ],
    "answer": "C",
    "explanation": "Impessoalidade veda preferências pessoais indevidas.",
    "rationales": [
      "Vantagem individual não é princípio constitucional da administração.",
      "Partidarismo não é princípio do art. 37.",
      "Impessoalidade veda preferências pessoais indevidas.",
      "Afinidade pessoal não justifica favorecimento."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Ética, impessoalidade e princípios administrativos",
    "statement": "Qual é o conjunto de princípios explícitos do caput do art. 37?",
    "options": [
      "Autonomia, rapidez, lucratividade e sigilo",
      "Exclusivamente transparência e hierarquia",
      "Legalidade, impessoalidade, moralidade, publicidade e eficiência",
      "Somente legalidade e segurança"
    ],
    "answer": "C",
    "explanation": "O caput lista os cinco princípios conhecidos pela sigla LIMPE.",
    "rationales": [
      "Lucratividade e sigilo não compõem a lista constitucional do caput.",
      "Transparência e hierarquia não substituem os cinco princípios expressos.",
      "O caput lista os cinco princípios conhecidos pela sigla LIMPE.",
      "A lista não se limita a legalidade e segurança."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LAI, Governo Digital e transparência com privacidade (aprofundamento)",
    "statement": "A divulgação proativa de informações de interesse coletivo em portal público é chamada:",
    "options": [
      "Anonimização reversível",
      "Segredo industrial automático",
      "Transparência passiva",
      "Transparência ativa"
    ],
    "answer": "D",
    "explanation": "Transparência ativa consiste em publicar informações sem necessidade de pedido específico.",
    "rationales": [
      "Anonimização é técnica de proteção de dados, não classificação da forma de transparência.",
      "Sigilo depende de fundamento legal; não descreve divulgação proativa.",
      "Transparência passiva responde a pedidos individuais.",
      "Transparência ativa consiste em publicar informações sem necessidade de pedido específico."
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "LAI, Governo Digital e transparência com privacidade (aprofundamento)",
    "statement": "Como conciliar LAI e LGPD em documento público que contém dados pessoais desnecessários à finalidade de acesso?",
    "options": [
      "Ignorar a LAI porque existe LGPD",
      "Divulgar qualquer dado de saúde sem restrições",
      "Avaliar acesso à parte pública com proteção de dados pessoais conforme regras legais",
      "Negar automaticamente todos os documentos do órgão"
    ],
    "answer": "C",
    "explanation": "A análise pode permitir acesso parcial, com proteção ou restrição dos dados pessoais conforme a lei.",
    "rationales": [
      "LAI e LGPD devem ser interpretadas conjuntamente, não descartadas automaticamente.",
      "Dados de saúde exigem proteção e análise das hipóteses legais.",
      "A análise pode permitir acesso parcial, com proteção ou restrição dos dados pessoais conforme a lei.",
      "A negativa integral sem avaliar possibilidade de acesso parcial não é regra geral. (LAI, arts. 7º, §2º, e 31)"
    ]
  },
  {
    "subject": "Legislação e Governo Digital",
    "topic": "Transparência, LAI e proteção de dados",
    "statement": "Qual modalidade de transparência ocorre sem pedido prévio do cidadão?",
    "options": [
      "Discricionária sem parâmetros",
      "Judicial exclusivamente",
      "Passiva",
      "Ativa"
    ],
    "answer": "D",
    "explanation": "Ativa é a publicação proativa de informações legalmente exigidas.",
    "rationales": [
      "Divulgação deve respeitar parâmetros legais, não mera discricionariedade.",
      "Não depende exclusivamente de decisão judicial.",
      "Transparência passiva depende de pedido.",
      "Ativa é a publicação proativa de informações legalmente exigidas."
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
        if (not row or row["origin"]!="autoral" or (row["source"] or "")!="" or row["topic"]!=q["topic"]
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

def seed_editorial_v62_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
