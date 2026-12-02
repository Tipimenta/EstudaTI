"""Prática V21: seis tópicos técnicos de baixa cobertura; questões autorais."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v21 (engenharia, segurança e servidores)"
CASES=[
  [
    "ACCESS 2027: TI · Documentação técnica e rastreabilidade",
    "Uma equipe precisa demonstrar quais testes verificam cada requisito contratado. Qual artefato atende mais diretamente a essa necessidade?",
    [
      [
        "Matriz de rastreabilidade entre requisitos e testes",
        "A matriz associa requisitos a casos de teste e permite identificar lacunas de cobertura."
      ],
      [
        "Diagrama de implantação isolado",
        "Mostra a distribuição física ou lógica de componentes, não necessariamente a cobertura."
      ],
      [
        "Lista de credenciais dos usuários",
        "Credenciais não demonstram verificação de requisitos."
      ],
      [
        "Cronograma sem referência aos requisitos",
        "O cronograma indica prazos, mas não comprova cobertura."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Documentação técnica e rastreabilidade",
    "Um requisito muda durante a construção do sistema. Qual ação reduz o risco de documentação desatualizada?",
    [
      [
        "Avaliar o impacto, versionar a mudança e atualizar artefatos relacionados",
        "A rastreabilidade permite identificar dependências e preservar histórico da decisão."
      ],
      [
        "Alterar somente o código sem registrar a decisão",
        "A mudança não fica documentada."
      ],
      [
        "Manter todos os documentos antigos como se fossem vigentes",
        "Versões antigas devem ser distinguíveis das atuais."
      ],
      [
        "Excluir os testes anteriores sem avaliar o impacto",
        "Testes precisam ser avaliados, não eliminados indiscriminadamente."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Documentação técnica e rastreabilidade",
    "Qual conteúdo é mais adequado para um procedimento de recuperação operacional de serviço?",
    [
      [
        "Pré-requisitos, responsáveis, etapas, verificações e critérios de escalonamento",
        "Um procedimento executável indica responsabilidades, sequência e verificação de resultados."
      ],
      [
        "Somente o nome comercial do sistema",
        "Não permite recuperar o serviço."
      ],
      [
        "Somente o código-fonte sem instruções",
        "Código não substitui instruções operacionais."
      ],
      [
        "Apenas a lista de aquisições históricas",
        "Histórico de compras não define a recuperação."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Documentação técnica e rastreabilidade",
    "Um documento de arquitetura registra as razões de escolha de determinada tecnologia, as alternativas consideradas e as consequências. Qual é sua principal utilidade?",
    [
      [
        "Preservar o contexto da decisão arquitetural",
        "Registrar decisão e justificativa facilita revisão e manutenção futuras."
      ],
      [
        "Substituir automaticamente todos os testes",
        "Testes ainda são necessários."
      ],
      [
        "Impedir qualquer alteração futura",
        "Decisões podem ser revisadas com justificativa."
      ],
      [
        "Garantir ausência de falhas de segurança",
        "Documentação não garante segurança por si só."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Engenharia de software: ciclo de vida e manutenção",
    "Uma equipe corrige falha que fazia o sistema calcular impostos incorretamente. Qual tipo de manutenção predomina?",
    [
      [
        "Corretiva",
        "A intervenção corrige defeito observado."
      ],
      [
        "Adaptativa",
        "Adaptativa ajusta o sistema a mudanças de ambiente."
      ],
      [
        "Perfectiva",
        "Perfectiva melhora atributos ou funcionalidades."
      ],
      [
        "Preventiva",
        "Preventiva visa reduzir problemas futuros."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Engenharia de software: ciclo de vida e manutenção",
    "Uma aplicação precisa funcionar em nova versão do sistema operacional porque a versão antiga será descontinuada. Qual tipo de manutenção predomina?",
    [
      [
        "Adaptativa",
        "A mudança adapta o software a um ambiente alterado."
      ],
      [
        "Corretiva exclusivamente",
        "Não é necessariamente correção de erro preexistente."
      ],
      [
        "Perfectiva exclusivamente",
        "O objetivo descrito é compatibilidade ambiental."
      ],
      [
        "Preventiva exclusivamente",
        "Prevenir falhas pode ser benefício, mas adaptação é o objetivo direto."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Engenharia de software: ciclo de vida e manutenção",
    "Qual prática permite reduzir o risco de uma alteração introduzir defeitos em funcionalidades existentes?",
    [
      [
        "Testes de regressão",
        "Testes de regressão verificam comportamento previamente funcional após mudança."
      ],
      [
        "Excluir o histórico de versões",
        "Perder histórico dificulta rastreamento."
      ],
      [
        "Dispensar revisão de código",
        "Revisão ajuda a detectar riscos."
      ],
      [
        "Aumentar o tamanho de todos os arquivos",
        "Tamanho de arquivos não mede correção."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Engenharia de software: ciclo de vida e manutenção",
    "Um produto entrega pequenas versões utilizáveis e incorpora feedback a cada ciclo. Qual característica está evidenciada?",
    [
      [
        "Desenvolvimento iterativo e incremental",
        "Iterações refinam o produto e incrementos adicionam capacidade utilizável."
      ],
      [
        "Entrega única obrigatória no encerramento",
        "O cenário descreve entregas sucessivas."
      ],
      [
        "Ausência de planejamento",
        "Planejamento pode ser contínuo."
      ],
      [
        "Impossibilidade de revisar requisitos",
        "Feedback facilita revisão dos requisitos."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Programação orientada a objetos: polimorfismo e encapsulamento",
    "Uma função chama calcular() em objetos de tipos distintos, e cada tipo executa sua própria implementação compatível. Qual conceito está evidenciado?",
    [
      [
        "Polimorfismo",
        "Uma mesma operação possui implementações conforme o tipo do objeto."
      ],
      [
        "Serialização",
        "Serialização converte estado em representação transmissível."
      ],
      [
        "Normalização relacional",
        "Normalização organiza relações de dados."
      ],
      [
        "Paginação de memória",
        "Paginação organiza memória."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Programação orientada a objetos: polimorfismo e encapsulamento",
    "Uma classe Conta impede escrita direta de saldo e oferece um método sacar que valida o valor. Qual conceito predomina?",
    [
      [
        "Encapsulamento de estado e regras",
        "O estado é protegido e modificado por operações que preservam invariantes."
      ],
      [
        "Herança múltipla obrigatória",
        "Não há necessidade de múltiplas classes-base."
      ],
      [
        "Sobrecarga de rede",
        "Não se trata de comunicação de rede."
      ],
      [
        "Replicação de objetos",
        "Não há cópia de objetos descrita."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Programação orientada a objetos: polimorfismo e encapsulamento",
    "Um Pedido contém uma coleção de itens e delega a eles o cálculo de subtotais. Qual relação estrutural descreve melhor o cenário?",
    [
      [
        "Composição ou agregação, conforme regras de propriedade e ciclo de vida",
        "A relação tem-um ou tem-muitos caracteriza composição ou agregação, conforme o vínculo."
      ],
      [
        "Herança obrigatória de Item por Pedido",
        "Pedido não é uma espécie de item."
      ],
      [
        "Equivalência entre classes",
        "As classes têm responsabilidades distintas."
      ],
      [
        "Polimorfismo por si só",
        "Polimorfismo não descreve sozinho a relação estrutural."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Programação orientada a objetos: polimorfismo e encapsulamento",
    "Um subtipo implementa uma operação de modo que clientes do tipo base não precisem alterar suas expectativas válidas. Qual princípio SOLID se relaciona mais diretamente?",
    [
      [
        "Substituição de Liskov",
        "Subtipos devem respeitar contratos comportamentais esperados do tipo base."
      ],
      [
        "Responsabilidade única",
        "Responsabilidade única trata motivos de mudança."
      ],
      [
        "Segregação de interfaces exclusivamente",
        "Segregação evita interfaces desnecessariamente amplas."
      ],
      [
        "Inversão de dependências exclusivamente",
        "Inversão trata dependência de abstrações."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Não repúdio, autenticidade e evidências digitais",
    "Um arquivo é assinado digitalmente e a assinatura é verificada com a chave pública correspondente. Qual propriedade pode ser apoiada por essa verificação?",
    [
      [
        "Integridade e autenticidade da origem, conforme confiança na chave",
        "A verificação vincula os dados à chave e detecta alterações; a identidade depende da confiança estabelecida."
      ],
      [
        "Confidencialidade automática do arquivo",
        "Assinar não implica cifrar o conteúdo."
      ],
      [
        "Disponibilidade permanente do servidor",
        "Assinatura não garante disponibilidade."
      ],
      [
        "Anonimização obrigatória do autor",
        "A assinatura pode identificar o signatário."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Não repúdio, autenticidade e evidências digitais",
    "Uma equipe registra o hash de um arquivo em momento confiável e compara o valor após a coleta. O que essa comparação ajuda a verificar?",
    [
      [
        "Se os bytes permanecem iguais, dentro das garantias da função hash",
        "Um resumo criptográfico adequado apoia verificação de integridade."
      ],
      [
        "Quem escreveu o arquivo originalmente sem outra evidência",
        "Hash isolado não atribui autoria."
      ],
      [
        "Se o conteúdo é verdadeiro",
        "Integridade não comprova veracidade factual."
      ],
      [
        "Se o arquivo ficará acessível para sempre",
        "Disponibilidade exige outras medidas."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Não repúdio, autenticidade e evidências digitais",
    "Qual medida fortalece a cadeia de custódia de uma evidência digital?",
    [
      [
        "Registrar coleta, responsáveis, transferências, integridade e condições de armazenamento",
        "Registros e controles documentam a trajetória e preservação da evidência."
      ],
      [
        "Copiar o arquivo sem anotar sua procedência",
        "A ausência de procedência prejudica a rastreabilidade."
      ],
      [
        "Editar o original para facilitar a leitura",
        "Modificar o original pode comprometer integridade."
      ],
      [
        "Compartilhar indiscriminadamente a evidência",
        "O acesso deve ser controlado."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Não repúdio, autenticidade e evidências digitais",
    "Um certificado válido associa uma chave pública a determinada identidade segundo a política da autoridade emissora. Qual cuidado permanece necessário?",
    [
      [
        "Verificar a cadeia de confiança, validade e situação de revogação",
        "A confiança depende de verificações do certificado e do contexto."
      ],
      [
        "Considerar confiável qualquer certificado apresentado",
        "Certificados não confiáveis podem ser apresentados."
      ],
      [
        "Supor que a chave privada nunca pode ser comprometida",
        "Chaves privadas podem ser comprometidas."
      ],
      [
        "Dispensar verificação da assinatura dos dados",
        "O certificado não substitui a verificação da assinatura."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Vulnerabilidades, ameaças e risco residual",
    "Uma aplicação utiliza componente desatualizado com falha conhecida. Como classificar a fraqueza que pode ser explorada?",
    [
      [
        "Vulnerabilidade",
        "Vulnerabilidade é uma fraqueza suscetível a exploração."
      ],
      [
        "Impacto realizado",
        "Impacto é consequência de um evento."
      ],
      [
        "Risco residual exclusivamente",
        "Risco residual permanece após tratamento."
      ],
      [
        "Controle compensatório",
        "Controle compensatório reduz risco por medida alternativa."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Vulnerabilidades, ameaças e risco residual",
    "Após instalar um controle de acesso, ainda existe possibilidade de comprometimento por credenciais roubadas. Como se denomina o risco que permanece após tratamento?",
    [
      [
        "Risco residual",
        "O risco residual é aquele remanescente após aplicação de medidas."
      ],
      [
        "Risco inerente necessariamente",
        "Risco inerente é avaliado sem considerar os controles pertinentes."
      ],
      [
        "Ameaça eliminada",
        "A possibilidade de comprometimento persiste."
      ],
      [
        "Ausência de risco",
        "Controles não eliminam necessariamente todo risco."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Vulnerabilidades, ameaças e risco residual",
    "Uma organização desativa uma funcionalidade desnecessária cuja exposição gera risco inaceitável. Qual tratamento predomina?",
    [
      [
        "Evitar o risco associado à atividade descontinuada",
        "Eliminar a atividade que origina o risco caracteriza evitação naquele escopo."
      ],
      [
        "Aceitar o risco sem mudança",
        "Houve alteração concreta da atividade."
      ],
      [
        "Compartilhar o risco com seguradora",
        "Não foi descrita transferência contratual."
      ],
      [
        "Aumentar deliberadamente a exposição",
        "A exposição foi reduzida, não ampliada."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Vulnerabilidades, ameaças e risco residual",
    "Dois riscos têm a mesma probabilidade estimada, mas um pode interromper serviço essencial e outro afeta apenas tarefa secundária. O que justifica prioridades diferentes?",
    [
      [
        "A diferença de impacto e os critérios de criticidade",
        "Avaliação considera consequências e contexto além de probabilidade."
      ],
      [
        "A igualdade de probabilidade obriga prioridade idêntica",
        "Probabilidade é apenas uma dimensão da avaliação."
      ],
      [
        "A ordem alfabética das ameaças",
        "Ordem alfabética não mede risco."
      ],
      [
        "O número de palavras do registro de risco",
        "Comprimento de registro não expressa criticidade."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Servidores físicos e virtuais: ECC, vCPU e dimensionamento",
    "Qual finalidade principal da memória ECC em servidores compatíveis?",
    [
      [
        "Detectar e, conforme o esquema, corrigir certos erros de bits de memória",
        "ECC oferece mecanismos de detecção e correção de erros de memória dentro de seus limites."
      ],
      [
        "Aumentar automaticamente a capacidade do disco",
        "Não altera a capacidade do armazenamento."
      ],
      [
        "Impedir todo ataque de rede",
        "Não é mecanismo de segurança de rede."
      ],
      [
        "Substituir a cópia de segurança",
        "ECC não mantém cópias recuperáveis de dados."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Servidores físicos e virtuais: ECC, vCPU e dimensionamento",
    "Um host físico executa várias VMs com mais vCPUs alocadas do que núcleos físicos. Qual efeito pode ocorrer sob carga simultânea elevada?",
    [
      [
        "Contenção de CPU e aumento do tempo de espera para execução",
        "Sobrealocação pode funcionar em cargas alternadas, mas aumenta contenção sob demanda concorrente."
      ],
      [
        "Criação automática de novos núcleos físicos",
        "vCPUs não criam hardware."
      ],
      [
        "Garantia de desempenho exclusivo para todas as VMs",
        "A capacidade física continua compartilhada."
      ],
      [
        "Eliminação da necessidade de monitoramento",
        "Monitoramento é necessário para dimensionamento."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Servidores físicos e virtuais: ECC, vCPU e dimensionamento",
    "Um servidor de banco apresenta alta latência de armazenamento e baixa utilização de CPU. Qual ação inicial é mais fundamentada?",
    [
      [
        "Investigar IOPS, latência, filas e padrão de acesso ao armazenamento",
        "Os indicadores apontam possível gargalo de I/O que deve ser confirmado por métricas."
      ],
      [
        "Duplicar vCPUs sem investigar",
        "CPU não foi identificada como gargalo."
      ],
      [
        "Aumentar o tamanho da fonte da interface",
        "Interface visual não resolve I/O."
      ],
      [
        "Trocar o endereço DNS como primeira medida obrigatória",
        "DNS não é diretamente implicado pelas métricas."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Servidores físicos e virtuais: ECC, vCPU e dimensionamento",
    "Qual estratégia é mais adequada ao dimensionar um host de virtualização para serviço crítico?",
    [
      [
        "Considerar picos, memória, CPU, I/O, margem de crescimento e falhas previstas",
        "Dimensionamento considera múltiplos recursos, variação de demanda e resiliência."
      ],
      [
        "Somar apenas a quantidade de máquinas virtuais",
        "A contagem de VMs não representa sua carga."
      ],
      [
        "Utilizar somente o consumo médio de CPU",
        "Médias ocultam picos e outros gargalos."
      ],
      [
        "Ignorar requisitos de recuperação",
        "Recuperação influencia capacidade e disponibilidade."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,40000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==24
    return out
