"""Prática V17: reforço dirigido a oito tópicos com apenas uma questão no inventário V34."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v17 (software, SO, segurança e gestão)"
CASES=[
  [
    "Linux: permissões e umask",
    "Um arquivo é criado com modo solicitado 0666 e umask 0027. Qual modo resulta, sem ACL padrão?",
    [
      [
        "0640",
        "A máscara remove bits: 0666 & ~0027 = 0640."
      ],
      [
        "0666",
        "Ignora a máscara."
      ],
      [
        "0639",
        "Não se subtrai aritmeticamente em octal."
      ],
      [
        "0750",
        "Arquivos não recebem execução por efeito da umask."
      ]
    ]
  ],
  [
    "Linux: permissões e umask",
    "Um diretório tem permissão de execução, mas não de leitura, para determinado usuário. O que pode ocorrer?",
    [
      [
        "Acessar um arquivo de nome conhecido, se as demais permissões permitirem",
        "Execução em diretório permite atravessar o caminho; leitura permite listar nomes."
      ],
      [
        "Listar livremente todos os nomes",
        "Listar exige leitura do diretório."
      ],
      [
        "Alterar qualquer arquivo automaticamente",
        "A alteração depende de outras permissões."
      ],
      [
        "Executar todo arquivo dentro dele",
        "Executar arquivos exige as permissões pertinentes."
      ]
    ]
  ],
  [
    "Linux: permissões e umask",
    "Qual modo octal corresponde a rw-r-----?",
    [
      [
        "0640",
        "Proprietário 6, grupo 4, outros 0."
      ],
      [
        "0660",
        "0660 também permite escrita ao grupo."
      ],
      [
        "0740",
        "0740 inclui execução ao proprietário."
      ],
      [
        "0604",
        "0604 permite leitura a outros."
      ]
    ]
  ],
  [
    "Linux: permissões e umask",
    "O que chmod g+w relatorio acrescenta?",
    [
      [
        "Escrita para o grupo",
        "g identifica grupo e +w adiciona escrita."
      ],
      [
        "Escrita para outros",
        "Outros seriam o."
      ],
      [
        "Execução para proprietário",
        "Execução usa x."
      ],
      [
        "Leitura para todos",
        "Leitura usa r."
      ]
    ]
  ],
  [
    "Virtualização, containers e imagens",
    "Qual recurso distingue normalmente containers de máquinas virtuais completas?",
    [
      [
        "Compartilhamento do kernel do host compatível",
        "Containers normalmente isolam processos sobre um kernel compartilhado."
      ],
      [
        "Obrigatoriedade de kernel convidado independente",
        "VMs completas podem usar kernels próprios."
      ],
      [
        "Ausência de isolamento de processos",
        "Containers aplicam mecanismos de isolamento."
      ],
      [
        "Necessidade de placa física exclusiva",
        "Hardware exclusivo não é exigência geral."
      ]
    ]
  ],
  [
    "Virtualização, containers e imagens",
    "Uma aplicação guarda dados somente na camada gravável do container. O que ocorre ao remover o container sem volume?",
    [
      [
        "Os dados dessa camada podem ser perdidos",
        "A camada gravável pertence ao container; volumes externos permitem persistência independente."
      ],
      [
        "A imagem original incorpora automaticamente todos os dados",
        "A imagem não muda automaticamente."
      ],
      [
        "Os dados são copiados automaticamente para backup",
        "Backup exige mecanismo específico."
      ],
      [
        "A camada vira uma máquina virtual",
        "Não há conversão em VM."
      ]
    ]
  ],
  [
    "Virtualização, containers e imagens",
    "Qual é a diferença entre imagem e container?",
    [
      [
        "Imagem é modelo; container é instância criada a partir dele",
        "A imagem fornece camadas e metadados; a instância possui estado próprio."
      ],
      [
        "Imagem é sempre processo em execução",
        "Uma imagem pode existir sem execução."
      ],
      [
        "Container é apenas o arquivo de configuração da imagem",
        "A instância possui processos e configuração."
      ],
      [
        "São conceitos idênticos",
        "Os ciclos de vida diferem."
      ]
    ]
  ],
  [
    "Virtualização, containers e imagens",
    "Um serviço em container está consumindo CPU de forma excessiva. Qual mecanismo permite limitar recursos em Linux?",
    [
      [
        "cgroups",
        "cgroups controlam e contabilizam recursos de grupos de processos."
      ],
      [
        "Registro DNS MX",
        "MX aponta servidores de correio."
      ],
      [
        "ARP",
        "ARP resolve endereços locais."
      ],
      [
        "Particionamento GPT",
        "GPT descreve partições."
      ]
    ]
  ],
  [
    "Git: commit, branch e merge",
    "O que representa uma branch Git?",
    [
      [
        "Referência móvel para um commit",
        "A referência acompanha novos commits da linha de trabalho."
      ],
      [
        "Cópia física obrigatória de todo repositório",
        "Não exige duplicar todos os arquivos."
      ],
      [
        "Arquivo ZIP gerado a cada alteração",
        "Não é arquivo de compactação."
      ],
      [
        "Permissão de acesso ao servidor",
        "Não determina autorização."
      ]
    ]
  ],
  [
    "Git: commit, branch e merge",
    "Uma alteração foi editada mas não adicionada ao índice. O que git commit normalmente registra, sem opções especiais?",
    [
      [
        "O conteúdo preparado no índice",
        "O commit padrão registra o snapshot preparado na área de staging."
      ],
      [
        "Todos os arquivos do computador",
        "Não acessa todo o computador."
      ],
      [
        "Somente alterações remotas",
        "Não depende de alterações remotas."
      ],
      [
        "Nenhum arquivo já rastreado",
        "Arquivos rastreados preparados são incluídos."
      ]
    ]
  ],
  [
    "Git: commit, branch e merge",
    "Duas branches modificaram a mesma região de um arquivo de formas incompatíveis. Qual procedimento é apropriado?",
    [
      [
        "Resolver o conflito e verificar o resultado antes de concluir o merge",
        "O conflito exige escolher ou combinar mudanças e validar a integração."
      ],
      [
        "Apagar o histórico inteiro",
        "Destruir histórico não é necessário."
      ],
      [
        "Executar push forçado em master obrigatoriamente",
        "Push forçado não resolve a lógica do conflito."
      ],
      [
        "Excluir todos os testes",
        "Testes ajudam a validar."
      ]
    ]
  ],
  [
    "Git: commit, branch e merge",
    "Quando a branch de destino é ancestral da branch de origem, qual integração pode ocorrer sem criar commit de merge?",
    [
      [
        "Fast-forward",
        "O ponteiro de destino pode avançar até o descendente."
      ],
      [
        "Revert obrigatório",
        "Revert desfaz mudanças por novo commit."
      ],
      [
        "Reset de todos os arquivos",
        "Não é necessário descartar arquivos."
      ],
      [
        "Cherry-pick de todos os commits obrigatoriamente",
        "Não é necessário reaplicar commits individualmente."
      ]
    ]
  ],
  [
    "Testes: unidade, integração e sistema",
    "Um teste verifica o cálculo de desconto de uma função isolada. Qual nível é mais adequado?",
    [
      [
        "Unidade",
        "O alvo é um componente isolado."
      ],
      [
        "Integração completa",
        "Integração verifica interação entre componentes."
      ],
      [
        "Sistema completo",
        "Sistema avalia comportamento integrado."
      ],
      [
        "Aceitação operacional",
        "Aceitação verifica critérios de uso e negócio."
      ]
    ]
  ],
  [
    "Testes: unidade, integração e sistema",
    "Um teste verifica se a API grava corretamente um pedido no banco real de teste. Qual nível predomina?",
    [
      [
        "Integração",
        "Verifica a comunicação entre API e banco."
      ],
      [
        "Unidade isolada",
        "Há interação entre componentes."
      ],
      [
        "Inspeção exclusivamente estática",
        "O teste executa software."
      ],
      [
        "Teste de usabilidade exclusivamente",
        "Não avalia apenas experiência do usuário."
      ]
    ]
  ],
  [
    "Testes: unidade, integração e sistema",
    "Após corrigir um erro, qual tipo de teste verifica se funcionalidades anteriormente corretas continuam funcionando?",
    [
      [
        "Regressão",
        "Regressão procura efeitos colaterais de mudanças."
      ],
      [
        "Carga exclusivamente",
        "Carga avalia comportamento sob volume."
      ],
      [
        "Aceitação exclusivamente",
        "Aceitação verifica critérios de negócio."
      ],
      [
        "Instalação exclusivamente",
        "Instalação verifica implantação."
      ]
    ]
  ],
  [
    "Testes: unidade, integração e sistema",
    "Qual conclusão é válida sobre cobertura de linhas de código de 100%?",
    [
      [
        "Todas as linhas instrumentadas foram executadas, mas isso não prova ausência de defeitos",
        "Cobertura de linhas não garante verificações corretas nem cobertura de caminhos."
      ],
      [
        "Todos os requisitos foram demonstrados",
        "Requisitos exigem evidências próprias."
      ],
      [
        "Todos os caminhos possíveis foram verificados",
        "Combinações e decisões podem não ser exercitadas."
      ],
      [
        "A revisão de segurança é desnecessária",
        "Cobertura não substitui revisão."
      ]
    ]
  ],
  [
    "NIST CSF 2.0 e função Govern",
    "Qual função do NIST CSF 2.0 aborda estratégia, política, responsabilidades e supervisão de risco cibernético?",
    [
      [
        "Govern",
        "Govern estabelece direção e supervisão de risco."
      ],
      [
        "Detect",
        "Detect trata identificação de eventos."
      ],
      [
        "Respond",
        "Respond trata ações diante de incidentes."
      ],
      [
        "Recover",
        "Recover aborda recuperação de operações."
      ]
    ]
  ],
  [
    "NIST CSF 2.0 e função Govern",
    "Uma equipe monitora eventos e analisa alertas para identificar atividade anômala. Qual função predomina?",
    [
      [
        "Detect",
        "O objetivo é detectar eventos e anomalias."
      ],
      [
        "Govern",
        "Govern orienta decisões e responsabilidades."
      ],
      [
        "Recover",
        "Recover restaura operações."
      ],
      [
        "Identify",
        "Identify compreende ativos e riscos."
      ]
    ]
  ],
  [
    "NIST CSF 2.0 e função Govern",
    "Após incidente, a organização restaura serviços e verifica a recuperação. Qual função se destaca?",
    [
      [
        "Recover",
        "Recover compreende restauração e comunicação de recuperação."
      ],
      [
        "Identify",
        "Identify trata compreensão de riscos e ativos."
      ],
      [
        "Govern",
        "Govern orienta estratégia."
      ],
      [
        "Protect",
        "Protect implementa salvaguardas."
      ]
    ]
  ],
  [
    "NIST CSF 2.0 e função Govern",
    "Qual interpretação dos perfis atual e alvo do CSF é correta?",
    [
      [
        "Permitem comparar resultados atuais e desejados para orientar prioridades",
        "A comparação ajuda a definir ações e lacunas relevantes."
      ],
      [
        "Representam certificados automáticos de conformidade",
        "Perfis não são certificação automática."
      ],
      [
        "Substituem toda análise de riscos",
        "A análise de risco continua necessária."
      ],
      [
        "Obrigam todas as organizações a usar controles idênticos",
        "Resultados podem ser adaptados ao contexto."
      ]
    ]
  ],
  [
    "Zero Trust e controle de acesso",
    "Qual princípio é coerente com Zero Trust?",
    [
      [
        "Não conceder confiança implícita apenas pela localização na rede",
        "A confiança deve ser avaliada conforme contexto, identidade e recurso."
      ],
      [
        "Confiar permanentemente em todo dispositivo interno",
        "Rede interna não garante confiança."
      ],
      [
        "Desativar autenticação após entrada na rede",
        "A autenticação e autorização continuam relevantes."
      ],
      [
        "Eliminar registro de acesso",
        "Registros apoiam controle e investigação."
      ]
    ]
  ],
  [
    "Zero Trust e controle de acesso",
    "Um funcionário precisa somente consultar chamados. Qual autorização é mais adequada?",
    [
      [
        "Permissão de leitura limitada aos chamados necessários",
        "Menor privilégio limita permissões ao necessário."
      ],
      [
        "Administrador global",
        "Excede a necessidade."
      ],
      [
        "Acesso irrestrito a todos os bancos",
        "Excede o escopo."
      ],
      [
        "Credencial compartilhada com todos",
        "Compartilhamento dificulta responsabilização."
      ]
    ]
  ],
  [
    "Zero Trust e controle de acesso",
    "Após autenticar um usuário, o sistema verifica se ele pode abrir determinado documento. Qual etapa está realizando?",
    [
      [
        "Autorização",
        "Autorização decide permissões sobre recursos."
      ],
      [
        "Autenticação exclusivamente",
        "Autenticação verifica identidade."
      ],
      [
        "Compactação",
        "Compactação reduz representação de dados."
      ],
      [
        "Resolução DNS",
        "DNS resolve nomes."
      ]
    ]
  ],
  [
    "Zero Trust e controle de acesso",
    "Qual medida complementa MFA diante do risco de uma sessão autenticada ser comprometida?",
    [
      [
        "Reavaliar contexto e autorização, limitar privilégios e monitorar sessões",
        "MFA não elimina todos os riscos posteriores à autenticação."
      ],
      [
        "Conceder acesso ilimitado após MFA",
        "Aumenta o impacto de comprometimento."
      ],
      [
        "Desativar logs",
        "Reduz capacidade de investigação."
      ],
      [
        "Compartilhar tokens entre usuários",
        "Viola isolamento de identidades."
      ]
    ]
  ],
  [
    "PDTI e indicadores de gestão",
    "Qual objetivo expressa melhor um resultado mensurável de um plano de TI?",
    [
      [
        "Reduzir o tempo mediano de resolução de chamados de 12 para 8 horas até o prazo definido",
        "Define indicador, situação inicial, alvo e horizonte."
      ],
      [
        "Melhorar tudo",
        "Não especifica critério de sucesso."
      ],
      [
        "Comprar computadores sem avaliar necessidade",
        "Compra é meio, não resultado necessariamente."
      ],
      [
        "Realizar reuniões quando possível",
        "Atividade sem meta não demonstra resultado."
      ]
    ]
  ],
  [
    "PDTI e indicadores de gestão",
    "Ao priorizar iniciativas de um PDTI, qual critério é mais apropriado?",
    [
      [
        "Alinhamento estratégico, riscos, benefícios, custos e capacidade de execução",
        "Priorizar exige considerar valor e viabilidade."
      ],
      [
        "Preferência pessoal do fornecedor",
        "Não representa interesse institucional."
      ],
      [
        "Apenas quantidade de páginas do projeto",
        "Extensão do texto não mede valor."
      ],
      [
        "Sempre escolher a iniciativa mais cara",
        "Preço não garante prioridade."
      ]
    ]
  ],
  [
    "PDTI e indicadores de gestão",
    "Qual indicador mede cumprimento de prazo de atendimento?",
    [
      [
        "Percentual de chamados resolvidos dentro do prazo acordado",
        "Relaciona casos atendidos no prazo ao conjunto avaliado."
      ],
      [
        "Quantidade de cadeiras",
        "Não mede serviço."
      ],
      [
        "Número total de arquivos no servidor",
        "Não mede prazo."
      ],
      [
        "Versão do teclado",
        "Não mede atendimento."
      ]
    ]
  ],
  [
    "PDTI e indicadores de gestão",
    "Um projeto do PDTI deixa de fazer sentido após mudança de necessidade institucional. Qual prática é adequada?",
    [
      [
        "Reavaliar prioridade e registrar revisão justificada do plano",
        "Planejamento deve acompanhar contexto com governança e rastreabilidade."
      ],
      [
        "Executar de qualquer forma porque o plano nunca muda",
        "Planos podem ser revisados."
      ],
      [
        "Apagar todas as evidências de decisão",
        "Evidências sustentam decisões."
      ],
      [
        "Substituir metas por opiniões sem registro",
        "Revisões precisam de critérios."
      ]
    ]
  ],
  [
    "SLA, SLO e indicadores",
    "Um serviço mede 99,8% de disponibilidade em um mês. Qual termo designa essa medição observada?",
    [
      [
        "SLI",
        "SLI é indicador de nível de serviço medido."
      ],
      [
        "SLO",
        "SLO é objetivo para indicador."
      ],
      [
        "SLA necessariamente",
        "SLA é acordo, não a medição isolada."
      ],
      [
        "RPO",
        "RPO trata perda tolerável de dados."
      ]
    ]
  ],
  [
    "SLA, SLO e indicadores",
    "Um serviço tem SLO de 99,5% em janela de 1000 minutos, sem exclusões. Qual indisponibilidade máxima corresponde à meta?",
    [
      [
        "5 minutos",
        "0,5% de 1000 equivale a 5 minutos."
      ],
      [
        "50 minutos",
        "50 minutos equivalem a 5%."
      ],
      [
        "0,5 minuto",
        "0,5 minuto corresponde a 0,05%."
      ],
      [
        "995 minutos",
        "995 minutos é o tempo disponível esperado."
      ]
    ]
  ],
  [
    "SLA, SLO e indicadores",
    "Qual termo designa um acordo entre fornecedor e cliente que estabelece níveis de serviço e responsabilidades?",
    [
      [
        "SLA",
        "SLA formaliza condições e níveis acordados."
      ],
      [
        "SLI",
        "SLI é indicador."
      ],
      [
        "Hash",
        "Hash é resumo criptográfico."
      ],
      [
        "RTO",
        "RTO é objetivo de tempo de recuperação."
      ]
    ]
  ],
  [
    "SLA, SLO e indicadores",
    "Um indicador mede a média de latência, mas poucos usuários sofrem atrasos extremos. Qual medida ajuda a observar a cauda da distribuição?",
    [
      [
        "Percentil 95 ou 99, conforme o objetivo",
        "Percentis altos evidenciam latências que a média pode ocultar."
      ],
      [
        "Somente a média já calculada",
        "A média pode mascarar extremos."
      ],
      [
        "Quantidade de switches sem contexto",
        "Não mede latência percebida."
      ],
      [
        "Contagem de senhas cadastradas",
        "Não mede desempenho do serviço."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,36000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==32
    return out
