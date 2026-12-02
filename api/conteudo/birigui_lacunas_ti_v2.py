"""Complementos editoriais V32: conteúdo autoral, não prova oficial."""
LESSONS = [
  [
    "Engenharia de Software",
    "Engenharia de software: ciclo de vida e manutenção",
    "Engenharia de software organiza a construção e evolução de sistemas para atender necessidades verificáveis. O ciclo de vida inclui concepção, requisitos, projeto, implementação, verificação, implantação, operação e evolução; essas atividades podem se repetir em ciclos iterativos.",
    "Identifique o problema, estabeleça requisitos verificáveis, modele a solução, implemente em incrementos, teste, implante com controle de versão e monitore. Classifique manutenção corretiva (defeito), adaptativa (ambiente), perfectiva (melhoria) e preventiva (redução de problemas futuros).",
    "Um sistema de atendimento deixa de funcionar após mudança de API externa. Adaptar a integração à nova interface é manutenção adaptativa; corrigir um erro de cálculo já existente é corretiva.",
    "Ágil não significa ausência de planejamento ou documentação. Manutenção não se limita a corrigir erros. Implantação não encerra o ciclo de vida.",
    "Uma aplicação precisa ser modificada para funcionar em uma nova versão de seu sistema operacional, sem mudança de requisitos funcionais. Qual manutenção predomina?",
    [
      "Adaptativa",
      "Corretiva",
      "Perfectiva",
      "Preventiva"
    ],
    "A",
    "A alteração responde à mudança do ambiente operacional.",
    [
      "Adaptação a ambiente modificado é o objetivo principal.",
      "Corretiva elimina defeitos identificados no produto.",
      "Perfectiva aprimora atributos ou capacidades do produto.",
      "Preventiva reduz a probabilidade de problemas futuros."
    ]
  ],
  [
    "Engenharia de Software",
    "Documentação técnica e rastreabilidade",
    "Documentação técnica comunica como construir, operar, testar e manter um sistema. Rastreabilidade relaciona necessidades, requisitos, decisões, código, testes e entregas. O objetivo não é acumular documentos, mas preservar conhecimento verificável e atualizado.",
    "Atribua identificadores aos requisitos, associe critérios de aceite e casos de teste, registre decisões arquiteturais e mantenha instruções de operação versionadas. Ao alterar um requisito, localize os artefatos afetados e revise as evidências de teste.",
    "O requisito R12 exige exportação em CSV. O teste T08 verifica separador, codificação e conteúdo. Uma mudança para JSON exige revisar requisito, contrato da API, testes e documentação.",
    "Um comentário no código não substitui documentação de operação. Cobertura de código não demonstra, isoladamente, cobertura dos requisitos.",
    "Qual artefato permite identificar os casos de teste afetados quando um requisito muda?",
    [
      "Matriz de rastreabilidade",
      "Lista de usuários ativos",
      "Inventário de monitores",
      "Relatório de uso de CPU"
    ],
    "A",
    "A matriz estabelece relações entre requisitos e evidências de verificação.",
    [
      "Relaciona requisitos a casos de teste e outros artefatos.",
      "Usuários ativos não identificam dependências de requisitos.",
      "Inventário físico não relaciona requisitos e testes.",
      "Uso de CPU mede desempenho, não rastreabilidade."
    ]
  ],
  [
    "Engenharia de Software",
    "Programação orientada a objetos: polimorfismo e encapsulamento",
    "A orientação a objetos reúne estado e comportamento em abstrações. Encapsulamento protege invariantes por interfaces controladas; polimorfismo permite tratar implementações diferentes por um contrato comum. Herança modela relações de especialização; composição combina objetos colaboradores.",
    "Identifique responsabilidades, defina operações públicas e mantenha detalhes internos protegidos. Use contratos para permitir substituição de implementações; prefira composição quando a relação for de colaboração e não uma especialização válida.",
    "Uma interface Notificador oferece enviar(). Implementações Email e SMS realizam a operação de maneiras diferentes. O serviço de atendimento depende da interface e escolhe a implementação configurada.",
    "Encapsulamento não significa apenas escrever getters e setters. Sobrecarga e sobrescrita são mecanismos diferentes; herança não é obrigatória para todo polimorfismo.",
    "O serviço chama enviar() pela mesma interface, mas a implementação executada depende do objeto concreto. Qual conceito explica o comportamento?",
    [
      "Polimorfismo",
      "Normalização relacional",
      "Paginação de memória",
      "Criptografia simétrica"
    ],
    "A",
    "Implementações diferentes respondem a um contrato comum.",
    [
      "Permite comportamento dependente da implementação concreta.",
      "Normalização organiza relações e dependências em bancos.",
      "Paginação organiza memória em unidades de tamanho definido.",
      "Criptografia simétrica usa chave secreta compartilhada."
    ]
  ],
  [
    "Segurança da Informação",
    "Não repúdio, autenticidade e evidências digitais",
    "Não repúdio é a propriedade de produzir evidências que sustentem autoria ou participação em uma ação, dificultando sua negação posterior. Assinatura digital, identificação confiável, controle da chave e registros íntegros podem contribuir; a força probatória depende do contexto.",
    "Verifique identidade, integridade do documento, validade da assinatura, cadeia de confiança e informações temporais quando pertinentes. Proteja chaves privadas e registros de auditoria; trate comprometimento e revogação conforme a política aplicável.",
    "Um documento assinado é alterado depois do envio. A verificação da assinatura deve falhar para o conteúdo modificado. Isso não significa que a assinatura, sozinha, demonstre todas as circunstâncias da autoria.",
    "Hash sozinho não identifica autor. Criptografia para confidencialidade não prova autoria. Assinatura digital não garante que a pessoa compreendeu o conteúdo.",
    "Qual mecanismo contribui mais diretamente para evidenciar autoria e integridade de um documento, quando corretamente implementado?",
    [
      "Assinatura digital vinculada a identidade confiável",
      "Compactação ZIP sem assinatura",
      "Endereço IP isolado",
      "Cópia do documento sem controle de integridade"
    ],
    "A",
    "A assinatura associa a verificação criptográfica ao conteúdo e à chave, com vínculo de identidade conforme o contexto.",
    [
      "Contribui para verificar integridade e origem da assinatura.",
      "Compactação não estabelece identidade do signatário.",
      "IP isolado não demonstra autoria individual.",
      "Uma cópia não oferece prova confiável de integridade por si só."
    ]
  ],
  [
    "Segurança da Informação",
    "Vulnerabilidades, ameaças e risco residual",
    "Vulnerabilidade é uma fraqueza que pode ser explorada; ameaça é uma circunstância ou agente com potencial de causar dano; risco considera consequências e possibilidade de ocorrência. Controles podem reduzir risco, mas não necessariamente eliminá-lo.",
    "Identifique ativos, ameaças e fraquezas, avalie exposição e impacto, priorize tratamento, aplique controles e verifique sua eficácia. Registre risco residual e a decisão de tratamento pelo responsável competente.",
    "Um serviço desatualizado possui vulnerabilidade conhecida. Uma tentativa de exploração representa ameaça concretizada em atividade hostil; segmentação e atualização podem reduzir exposição e impacto.",
    "Pontuação de severidade técnica não é sinônimo de risco organizacional. Ausência de incidente conhecido não prova ausência de vulnerabilidade.",
    "Um servidor possui software vulnerável, mas está isolado por controles de rede. Qual conclusão é correta?",
    [
      "O isolamento pode reduzir o risco, sem necessariamente eliminar a vulnerabilidade.",
      "A vulnerabilidade desapareceu automaticamente.",
      "O risco é obrigatoriamente zero.",
      "A atualização nunca mais será necessária."
    ],
    "A",
    "Controles compensatórios podem reduzir exposição, enquanto a fraqueza permanece.",
    [
      "Distingue tratamento do risco de eliminação da fraqueza.",
      "O isolamento não modifica automaticamente o código vulnerável.",
      "Persistem cenários residuais e dependências de controles.",
      "Atualização deve ser avaliada no processo de tratamento."
    ]
  ],
  [
    "Legislação e Governo Digital",
    "Especificação técnica e critérios de aceite em TI",
    "Especificação técnica descreve características necessárias de uma solução e condições verificáveis para sua entrega. Em contratação pública, requisitos devem ser fundamentados na necessidade, proporcionais e compatíveis com o regime jurídico aplicável, sem direcionamento indevido.",
    "Defina resultado esperado, requisitos funcionais e não funcionais, interoperabilidade, segurança e critérios de aceite mensuráveis. Relacione cada requisito a uma evidência de conformidade e estabeleça método e condições de teste.",
    "Em vez de exigir servidor muito rápido, especifique uma carga representativa, número de usuários simultâneos e limite de latência, definindo como medir e aceitar o resultado.",
    "Não confunda característica comercial com necessidade pública. Aceite por entrega física não demonstra necessariamente funcionamento. Exigências de marca exigem justificativa nos casos legalmente admitidos.",
    "Qual requisito permite avaliação objetiva de uma solução de atendimento?",
    [
      "Responder em até 2 segundos no percentil 95 sob carga de teste definida",
      "Ser a melhor solução do mercado",
      "Usar tecnologia moderna",
      "Possuir desempenho excelente"
    ],
    "A",
    "Define métrica, limiar e cenário verificáveis, que devem ser detalhados no teste.",
    [
      "Permite medir resultado segundo condições previamente definidas.",
      "Melhor é uma avaliação vaga sem método comparativo.",
      "Modernidade não estabelece desempenho verificável.",
      "Excelente é subjetivo sem métrica e limite."
    ]
  ],
  [
    "Legislação e Governo Digital",
    "Segurança de dados e governança de dados no Poder Público",
    "Governança de dados define responsabilidades, critérios de qualidade, acesso, classificação, uso e acompanhamento ao longo do ciclo de vida. Segurança protege confidencialidade, integridade e disponibilidade. No tratamento público de dados pessoais, finalidade, necessidade, base aplicável e transparência devem ser consideradas em conjunto.",
    "Mapeie conjuntos de dados, finalidade e responsáveis; classifique informações; defina acesso mínimo, retenção e descarte conforme obrigações; registre operações e acompanhe incidentes. Avalie compartilhamentos segundo finalidade e requisitos jurídicos aplicáveis.",
    "Uma secretaria precisa compartilhar dados para executar política pública. Deve justificar necessidade e finalidade, limitar campos ao necessário, controlar destinatários e registrar condições e responsabilidades.",
    "Transparência pública não significa divulgação irrestrita de dados pessoais. Segurança não se resume a senha. Consentimento não é a única hipótese legal de tratamento.",
    "Uma equipe precisa de estatísticas de atendimento, sem identificar cidadãos. Qual abordagem é mais adequada?",
    [
      "Fornecer dados agregados adequados à finalidade, avaliando risco de reidentificação",
      "Enviar todos os CPFs e prontuários",
      "Publicar a base integral em portal aberto",
      "Remover apenas o nome e presumir anonimização definitiva"
    ],
    "A",
    "A minimização reduz exposição; a anonimização deve considerar possibilidade de reidentificação.",
    [
      "Atende à finalidade estatística com menor exposição quando adequado.",
      "Excede a necessidade apresentada no enunciado.",
      "Transparência não autoriza exposição indiscriminada.",
      "Outros atributos podem permitir reidentificação."
    ]
  ]
]
