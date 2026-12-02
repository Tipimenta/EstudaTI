"""Prática V27: 60 casos de administração de sistemas e governança de TI."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v27 (sistemas operacionais e governança)"
CASES=[
  [
    "Active Directory, DNS e políticas de acesso (aprofundamento)",
    "Uma estação consegue acessar a internet, mas não localiza controladores do domínio AD ao ingressar no domínio. Qual verificação inicial é mais adequada?",
    [
      [
        "Conferir o servidor DNS utilizado pela estação e a resolução dos registros SRV do domínio",
        "O AD utiliza DNS, incluindo registros SRV, para localizar serviços de domínio."
      ],
      [
        "Alterar o nome de todos os usuários",
        "Nomes de usuários não determinam a descoberta dos controladores."
      ],
      [
        "Desativar o serviço de diretório",
        "Desativar diretório prejudica o ingresso."
      ],
      [
        "Excluir imediatamente a conta do computador",
        "Excluir a conta não resolve necessariamente a descoberta DNS."
      ]
    ]
  ],
  [
    "Active Directory, DNS e políticas de acesso (aprofundamento)",
    "Uma GPO configura opções de segurança para computadores de uma OU. Um computador foi movido para outra OU. Qual fator deve ser analisado para prever a política efetiva?",
    [
      [
        "Vínculos, herança, precedência e filtros aplicáveis à nova localização",
        "A aplicação de GPO depende do escopo e das regras de processamento, além de filtros."
      ],
      [
        "Somente o endereço MAC da interface",
        "MAC não determina o vínculo da política."
      ],
      [
        "Somente o fabricante do computador",
        "Fabricante não determina herança de GPO."
      ],
      [
        "A data em que o usuário criou sua senha",
        "A data da senha não define a precedência das políticas."
      ]
    ]
  ],
  [
    "Active Directory, DNS e políticas de acesso (aprofundamento)",
    "Um administrador precisa verificar as políticas efetivamente aplicadas a um computador Windows integrado ao domínio. Qual recurso é mais diretamente útil?",
    [
      [
        "gpresult",
        "gpresult apresenta informações sobre o conjunto resultante de políticas."
      ],
      [
        "nslookup usado isoladamente",
        "nslookup consulta DNS, não o resultado das políticas."
      ],
      [
        "ping ao próprio endereço",
        "Ping testa conectividade, não GPO."
      ],
      [
        "format",
        "format manipula sistemas de arquivos e não audita políticas."
      ]
    ]
  ],
  [
    "Active Directory, LDAP e Kerberos",
    "Em um domínio AD, um aplicativo deseja pesquisar atributos de uma conta no diretório. Qual protocolo é diretamente associado a consultas de diretório?",
    [
      [
        "LDAP",
        "LDAP permite consultar e modificar entradas do diretório conforme permissões."
      ],
      [
        "ICMP",
        "ICMP transporta mensagens de controle de rede."
      ],
      [
        "SMTP",
        "SMTP trata transferência de correio."
      ],
      [
        "NTP",
        "NTP sincroniza relógios."
      ]
    ]
  ],
  [
    "Active Directory, LDAP e Kerberos",
    "Qual função do KDC no Kerberos está relacionada à autenticação em um domínio?",
    [
      [
        "Emitir tickets de autenticação e de serviço conforme o protocolo",
        "O KDC integra serviços de autenticação e concessão de tickets."
      ],
      [
        "Atribuir automaticamente todos os endereços IPv4",
        "Atribuição dinâmica de IP é função associada ao DHCP."
      ],
      [
        "Armazenar exclusivamente arquivos de usuários",
        "Armazenamento de arquivos não caracteriza o KDC."
      ],
      [
        "Realizar somente resolução DNS reversa",
        "DNS reverso não emite tickets Kerberos."
      ]
    ]
  ],
  [
    "Active Directory, LDAP e Kerberos",
    "Estações do domínio apresentam falhas Kerberos após grande divergência dos relógios. Qual ação é pertinente?",
    [
      [
        "Verificar sincronização de horário e a tolerância de desvio configurada",
        "Kerberos depende de referências temporais para verificar tickets e mensagens."
      ],
      [
        "Aumentar o tamanho de todas as partições",
        "Partições não corrigem desvio temporal."
      ],
      [
        "Desabilitar definitivamente a autenticação",
        "Desabilitar autenticação cria risco e não resolve a causa."
      ],
      [
        "Modificar o formato de todos os nomes de arquivos",
        "Nomes de arquivos não explicam a divergência dos relógios."
      ]
    ]
  ],
  [
    "Active Directory: OU, grupos e GPO",
    "Qual recurso é especialmente adequado para conceder a vários usuários as mesmas permissões sobre uma pasta compartilhada?",
    [
      [
        "Grupo de segurança ao qual são atribuídas as permissões necessárias",
        "Grupos de segurança permitem administrar permissões coletivamente."
      ],
      [
        "OU utilizada diretamente como identidade na ACL",
        "Uma OU organiza objetos e não funciona como grupo de segurança na ACL."
      ],
      [
        "Nome do domínio sem identificação de membros",
        "O nome do domínio não delimita os usuários autorizados."
      ],
      [
        "Registro DNS A de cada usuário",
        "Registro A relaciona nome e endereço IP."
      ]
    ]
  ],
  [
    "Active Directory: OU, grupos e GPO",
    "Uma unidade de TI precisa aplicar configurações distintas às estações de dois setores. Qual organização pode facilitar o vínculo de políticas específicas?",
    [
      [
        "Separar os objetos de computador em OUs adequadas e vincular GPOs conforme a necessidade",
        "OUs são contêineres administrativos que permitem organizar objetos e vincular políticas."
      ],
      [
        "Colocar todas as estações no mesmo grupo de distribuição de e-mail sem outras medidas",
        "Grupos de distribuição não substituem a organização e o vínculo das GPOs."
      ],
      [
        "Utilizar somente nomes de arquivos distintos",
        "Nomes de arquivos não estabelecem escopo administrativo."
      ],
      [
        "Excluir todas as políticas de domínio",
        "Excluir políticas compromete controles existentes."
      ]
    ]
  ],
  [
    "Active Directory: OU, grupos e GPO",
    "Qual vantagem resulta da delegação de controle sobre uma OU a uma equipe de suporte?",
    [
      [
        "Permitir tarefas administrativas delimitadas sem conceder privilégios globais desnecessários",
        "Delegação permite atribuir direitos específicos dentro de um escopo administrativo."
      ],
      [
        "Transformar todos os operadores em administradores de domínio",
        "Administração de domínio não é requisito de delegação."
      ],
      [
        "Eliminar toda necessidade de auditoria",
        "Ações delegadas ainda precisam de controle e auditoria."
      ],
      [
        "Conceder obrigatoriamente acesso a todos os setores",
        "O escopo deve limitar permissões conforme responsabilidades."
      ]
    ]
  ],
  [
    "Administração Windows e Linux",
    "Um serviço deixa de funcionar após reiniciar o servidor. Qual sequência de diagnóstico é mais adequada?",
    [
      [
        "Verificar estado do serviço, configuração de inicialização, dependências e registros de erro",
        "A investigação ordenada distingue problemas de inicialização, dependência e configuração."
      ],
      [
        "Reinstalar imediatamente todo o sistema sem verificar registros",
        "Reinstalação prematura pode causar indisponibilidade e perda de evidências."
      ],
      [
        "Apagar as configurações de rede antes de consultar logs",
        "Apagar rede pode criar outras falhas."
      ],
      [
        "Encerrar todos os processos indiscriminadamente",
        "Encerramento indiscriminado prejudica outros serviços."
      ]
    ]
  ],
  [
    "Administração Windows e Linux",
    "Qual associação entre utilitário Windows e finalidade está correta?",
    [
      [
        "Visualizador de Eventos — consulta de registros de sistema e aplicativos",
        "O Visualizador de Eventos apresenta registros úteis para diagnóstico."
      ],
      [
        "Gerenciador de Disco — análise exclusiva de mensagens SMTP",
        "Gerenciador de Disco administra volumes e discos."
      ],
      [
        "Bloco de Notas — gerenciamento de permissões de domínio",
        "Bloco de Notas edita texto."
      ],
      [
        "Calculadora — controle de serviços",
        "Calculadora não administra serviços."
      ]
    ]
  ],
  [
    "Administração Windows e Linux",
    "Qual prática é adequada antes de uma alteração relevante na configuração de um servidor de produção?",
    [
      [
        "Registrar o estado atual, avaliar impacto, planejar reversão e validar após a mudança",
        "Controle de mudanças reduz risco e permite recuperar o estado anterior."
      ],
      [
        "Alterar sem registro para economizar tempo",
        "Ausência de registro prejudica diagnóstico e reversão."
      ],
      [
        "Desativar os backups preventivamente",
        "Backups podem apoiar recuperação."
      ],
      [
        "Aplicar a mesma mudança em todos os servidores sem avaliar dependências",
        "Servidores podem possuir configurações e dependências distintas."
      ]
    ]
  ],
  [
    "Linux: permissões e usuários",
    "Um arquivo possui permissões -rw-r----- e pertence a ana:suporte. Quais são as permissões dos membros de suporte que não são proprietários, considerando apenas os bits tradicionais?",
    [
      [
        "Leitura",
        "O trio do grupo é r--, permitindo apenas leitura."
      ],
      [
        "Leitura e escrita",
        "O bit de escrita do grupo está ausente."
      ],
      [
        "Execução",
        "Não há bit x no trio do grupo."
      ],
      [
        "Nenhum acesso",
        "O grupo possui r."
      ]
    ]
  ],
  [
    "Linux: permissões e usuários",
    "Qual comando altera o grupo proprietário de relatorio.txt para auditoria, caso o usuário possua autorização?",
    [
      [
        "chgrp auditoria relatorio.txt",
        "chgrp modifica o grupo proprietário de um arquivo."
      ],
      [
        "chmod auditoria relatorio.txt",
        "chmod altera modos de permissão."
      ],
      [
        "mkdir auditoria relatorio.txt",
        "mkdir cria diretórios."
      ],
      [
        "ps auditoria relatorio.txt",
        "ps consulta processos."
      ]
    ]
  ],
  [
    "Linux: permissões e usuários",
    "Em um diretório Linux, qual efeito está associado à permissão x, quando considerada junto aos demais controles de acesso?",
    [
      [
        "Permitir a travessia ou busca de entradas pelo nome",
        "O bit x permite atravessar o diretório; outras permissões determinam listagem, alteração e acesso aos arquivos."
      ],
      [
        "Garantir leitura do conteúdo de qualquer arquivo interno",
        "Arquivos internos possuem permissões próprias."
      ],
      [
        "Permitir obrigatoriamente a exclusão de qualquer entrada",
        "Exclusão depende de permissões e outros controles do diretório."
      ],
      [
        "Transformar todos os arquivos internos em executáveis",
        "O modo do diretório não altera automaticamente arquivos internos."
      ]
    ]
  ],
  [
    "Linux: processos, permissões, systemd e rede (aprofundamento)",
    "Um servidor Linux apresenta alto consumo de CPU e lentidão. Qual combinação inicial de ferramentas pode identificar processos mais consumidores?",
    [
      [
        "top e ps, com métricas e opções apropriadas",
        "top e ps permitem examinar processos e uso de recursos."
      ],
      [
        "chmod e chgrp",
        "chmod e chgrp alteram permissões e grupos."
      ],
      [
        "mkdir e rmdir",
        "mkdir e rmdir administram diretórios."
      ],
      [
        "dig e host exclusivamente",
        "dig e host consultam DNS."
      ]
    ]
  ],
  [
    "Linux: processos, permissões, systemd e rede (aprofundamento)",
    "Um processo deve receber uma solicitação de encerramento normal antes de medidas mais severas. Qual sinal é usualmente utilizado?",
    [
      [
        "SIGTERM",
        "SIGTERM solicita encerramento e pode permitir tratamento pelo processo."
      ],
      [
        "SIGKILL como única primeira opção",
        "SIGKILL não permite tratamento pelo processo e costuma ser reservado a situações necessárias."
      ],
      [
        "SIGSTOP para encerrar definitivamente",
        "SIGSTOP suspende a execução, sem encerrar."
      ],
      [
        "SIGCONT para finalizar o processo",
        "SIGCONT retoma processo suspenso."
      ]
    ]
  ],
  [
    "Linux: processos, permissões, systemd e rede (aprofundamento)",
    "Qual comando pode mostrar sockets TCP e UDP em escuta no Linux, com opções apropriadas?",
    [
      [
        "ss -lntu",
        "ss consulta sockets; l, n, t e u selecionam escuta, saída numérica, TCP e UDP."
      ],
      [
        "chmod -R",
        "chmod altera permissões."
      ],
      [
        "df -h",
        "df informa espaço de sistemas de arquivos."
      ],
      [
        "tar -cf",
        "tar cria arquivos agregados."
      ]
    ]
  ],
  [
    "Linux: systemd e logs",
    "Em um sistema com systemd, qual comando consulta registros de uma unidade chamada exemplo.service?",
    [
      [
        "journalctl -u exemplo.service",
        "journalctl -u filtra registros associados à unidade informada."
      ],
      [
        "chmod -u exemplo.service",
        "chmod modifica permissões."
      ],
      [
        "ls -u exemplo.service",
        "ls lista entradas de arquivos."
      ],
      [
        "ip -u exemplo.service",
        "ip administra aspectos da rede."
      ]
    ]
  ],
  [
    "Linux: systemd e logs",
    "Um serviço deve iniciar agora e também nas próximas inicializações, desde que sua unidade permita habilitação. Qual comando reúne essas ações?",
    [
      [
        "systemctl enable --now exemplo.service",
        "enable configura habilitação e --now também inicia a unidade."
      ],
      [
        "systemctl status exemplo.service",
        "status consulta o estado."
      ],
      [
        "systemctl stop exemplo.service",
        "stop encerra a unidade."
      ],
      [
        "journalctl -u exemplo.service",
        "journalctl consulta registros."
      ]
    ]
  ],
  [
    "Linux: systemd e logs",
    "Após modificar um arquivo de unidade systemd, qual ação faz o gerenciador reler as definições antes de aplicar a mudança ao serviço?",
    [
      [
        "systemctl daemon-reload",
        "daemon-reload recarrega as definições de unidades; reiniciar ou recarregar o serviço pode ser necessário depois."
      ],
      [
        "journalctl --vacuum-time=1d",
        "Vacuum remove registros antigos conforme critérios."
      ],
      [
        "chmod +x /var/log",
        "Permissões de logs não recarregam unidades."
      ],
      [
        "systemctl list-units",
        "list-units consulta unidades."
      ]
    ]
  ],
  [
    "Nuvem: IaaS, PaaS, SaaS",
    "Uma equipe utiliza máquinas virtuais fornecidas por um provedor, mas administra o sistema operacional e suas aplicações. Qual modelo predomina?",
    [
      [
        "IaaS",
        "IaaS fornece infraestrutura virtual e normalmente deixa a administração do sistema convidado ao cliente."
      ],
      [
        "SaaS",
        "SaaS disponibiliza aplicação pronta para uso."
      ],
      [
        "PaaS necessariamente",
        "PaaS abstrai mais componentes do ambiente de execução."
      ],
      [
        "DaaS como única classificação",
        "A descrição caracteriza infraestrutura como serviço."
      ]
    ]
  ],
  [
    "Nuvem: IaaS, PaaS, SaaS",
    "Uma equipe publica código em um ambiente gerenciado pelo provedor, sem administrar diretamente o sistema operacional do servidor. Qual modelo é mais diretamente representado?",
    [
      [
        "PaaS",
        "PaaS oferece plataforma gerenciada para desenvolvimento e execução de aplicações."
      ],
      [
        "IaaS exclusivamente",
        "IaaS normalmente exige mais administração do sistema convidado."
      ],
      [
        "Compra tradicional de servidor físico",
        "O cenário descreve serviço de nuvem."
      ],
      [
        "SaaS necessariamente",
        "A equipe publica seu próprio código, não apenas utiliza uma aplicação pronta."
      ]
    ]
  ],
  [
    "Nuvem: IaaS, PaaS, SaaS",
    "Uma instituição contrata uma aplicação de correio eletrônico pronta, acessível pelo navegador. Qual responsabilidade continua pertinente mesmo no modelo SaaS?",
    [
      [
        "Gerenciar contas, acessos, configurações de uso e tratamento dos dados sob sua responsabilidade",
        "SaaS transfere parte da operação ao provedor, mas não elimina responsabilidades do cliente."
      ],
      [
        "Administrar obrigatoriamente cada disco físico do provedor",
        "Discos físicos normalmente são responsabilidade do provedor."
      ],
      [
        "Considerar todos os dados automaticamente públicos",
        "Modelo de serviço não determina publicidade."
      ],
      [
        "Dispensar avaliação de riscos e requisitos contratuais",
        "Riscos e contratos continuam relevantes."
      ]
    ]
  ],
  [
    "Processos, threads e escalonamento",
    "Threads de um mesmo processo normalmente compartilham qual recurso?",
    [
      [
        "Espaço de endereçamento e recursos do processo, mantendo pilhas e contextos próprios",
        "Threads compartilham recursos do processo, mas possuem contexto de execução individual."
      ],
      [
        "Um único contador de programa obrigatoriamente idêntico",
        "Cada thread pode executar instruções em pontos diferentes."
      ],
      [
        "Uma única pilha obrigatoriamente compartilhada",
        "Threads normalmente possuem pilhas próprias."
      ],
      [
        "Somente o nome do usuário, sem compartilhar memória",
        "Compartilhamento de memória é característica importante."
      ]
    ]
  ],
  [
    "Processos, threads e escalonamento",
    "Em um escalonamento Round Robin, qual mecanismo ajuda a distribuir tempo de CPU entre processos prontos?",
    [
      [
        "Quantum de execução e retorno à fila quando o tempo se esgota",
        "O quantum permite alternância de execução entre processos prontos."
      ],
      [
        "Execução de cada processo obrigatoriamente até terminar",
        "Execução até terminar descreve outra política."
      ],
      [
        "Escolha exclusiva pelo tamanho do arquivo executável",
        "Tamanho do executável não define Round Robin."
      ],
      [
        "Bloqueio definitivo de processos que aguardam I/O",
        "Processos bloqueados podem retornar ao estado pronto."
      ]
    ]
  ],
  [
    "Processos, threads e escalonamento",
    "Um processo está aguardando dados de uma operação de entrada e saída. Qual estado descreve essa condição em um modelo clássico de estados?",
    [
      [
        "Bloqueado ou em espera",
        "O processo aguarda um evento antes de voltar à fila de prontos."
      ],
      [
        "Executando obrigatoriamente na CPU",
        "A espera por I/O pode retirar o processo da CPU."
      ],
      [
        "Encerrado definitivamente",
        "A espera não implica encerramento."
      ],
      [
        "Pronto necessariamente para consumir CPU",
        "Ele ainda depende da conclusão do evento."
      ]
    ]
  ],
  [
    "RAID e disponibilidade",
    "Um servidor utiliza dois discos de 2 TB em RAID 1 convencional. Qual capacidade útil nominal resulta, desconsiderando metadados?",
    [
      [
        "2 TB",
        "O espelhamento mantém uma cópia dos mesmos dados nos dois discos."
      ],
      [
        "4 TB",
        "4 TB corresponde à soma física, não à capacidade útil espelhada."
      ],
      [
        "1 TB",
        "A capacidade útil corresponde a um disco inteiro."
      ],
      [
        "6 TB",
        "6 TB supera a capacidade física disponível."
      ]
    ]
  ],
  [
    "RAID e disponibilidade",
    "Um arranjo RAID 5 com quatro discos iguais de 4 TB possui qual capacidade útil nominal, desconsiderando metadados?",
    [
      [
        "12 TB",
        "RAID 5 usa capacidade equivalente a um disco para paridade: (4−1)×4=12 TB."
      ],
      [
        "16 TB",
        "16 TB desconsidera a paridade."
      ],
      [
        "8 TB",
        "8 TB não corresponde à fórmula de RAID 5."
      ],
      [
        "4 TB",
        "4 TB representa apenas um disco."
      ]
    ]
  ],
  [
    "RAID e disponibilidade",
    "Um arquivo é excluído acidentalmente de um volume RAID 1. Por que o espelhamento não substitui o backup nesse cenário?",
    [
      [
        "A exclusão lógica pode ser reproduzida nas duas cópias do espelho",
        "RAID melhora tolerância a certas falhas físicas, mas não mantém necessariamente versões recuperáveis."
      ],
      [
        "O RAID 1 sempre mantém histórico de todas as versões",
        "Histórico exige mecanismos adicionais."
      ],
      [
        "O segundo disco permanece obrigatoriamente desconectado",
        "Discos espelhados normalmente participam do arranjo."
      ],
      [
        "Espelhamento torna impossível excluir arquivos",
        "Exclusões são possíveis em volumes espelhados."
      ]
    ]
  ],
  [
    "Agilidade: Scrum e Kanban",
    "Uma equipe Scrum precisa ordenar o Product Backlog para maximizar valor. Qual responsabilidade é diretamente associada ao Product Owner?",
    [
      [
        "Gerenciamento eficaz do Product Backlog, incluindo sua ordenação",
        "O Product Owner é responsável pela maximização do valor e gestão eficaz do backlog."
      ],
      [
        "Determinar sozinho como cada desenvolvedor implementará o código",
        "Developers organizam seu trabalho."
      ],
      [
        "Atuar obrigatoriamente como chefe hierárquico dos Developers",
        "Scrum não exige hierarquia entre essas responsabilidades."
      ],
      [
        "Realizar individualmente todos os testes",
        "Testes não são responsabilidade exclusiva do Product Owner."
      ]
    ]
  ],
  [
    "Agilidade: Scrum e Kanban",
    "Uma equipe Kanban percebe muitas tarefas iniciadas e poucas concluídas. Qual prática ajuda a identificar e reduzir esse acúmulo?",
    [
      [
        "Limitar trabalho em progresso e acompanhar o fluxo",
        "Limites de WIP favorecem foco, evidenciam gargalos e ajudam a melhorar o fluxo."
      ],
      [
        "Aumentar continuamente a quantidade de tarefas simultâneas",
        "Mais trabalho simultâneo pode aumentar espera."
      ],
      [
        "Ocultar as tarefas bloqueadas",
        "Visibilidade de bloqueios é importante."
      ],
      [
        "Medir somente quantas tarefas foram iniciadas",
        "Inícios não medem adequadamente entregas."
      ]
    ]
  ],
  [
    "Agilidade: Scrum e Kanban",
    "Qual finalidade principal da Sprint Retrospective no Scrum?",
    [
      [
        "Planejar melhorias de qualidade e eficácia do trabalho da equipe",
        "A retrospectiva inspeciona o modo de trabalho e planeja melhorias."
      ],
      [
        "Aprovar unilateralmente todas as novas contratações",
        "Contratações não são sua finalidade."
      ],
      [
        "Substituir o Product Backlog por um cronograma imutável",
        "O Product Backlog continua evoluindo."
      ],
      [
        "Realizar somente demonstração de produto para interessados",
        "A inspeção do resultado com interessados caracteriza principalmente a Sprint Review."
      ]
    ]
  ],
  [
    "COBIT: governança versus gestão",
    "Um conselho avalia necessidades dos interessados, estabelece direção e acompanha resultados da TI. Em COBIT, qual função está exemplificada?",
    [
      [
        "Governança",
        "Avaliar, direcionar e monitorar são atividades da governança."
      ],
      [
        "Operação técnica exclusivamente",
        "Operação executa atividades de gestão."
      ],
      [
        "Suporte de primeiro nível exclusivamente",
        "Suporte é parte operacional da gestão."
      ],
      [
        "Programação de sistemas",
        "Programação não caracteriza por si só governança."
      ]
    ]
  ],
  [
    "COBIT: governança versus gestão",
    "Uma equipe define recursos, planeja implementação e opera serviços conforme a direção institucional. Qual função predomina?",
    [
      [
        "Gestão",
        "Gestão planeja, constrói, executa e monitora atividades alinhadas à direção."
      ],
      [
        "Governança exclusivamente",
        "Governança estabelece e acompanha a direção."
      ],
      [
        "Auditoria externa obrigatoriamente",
        "Auditoria externa é outra atividade."
      ],
      [
        "Fiscalização legislativa",
        "Fiscalização legislativa não caracteriza a execução descrita."
      ]
    ]
  ],
  [
    "COBIT: governança versus gestão",
    "Qual relação entre objetivos corporativos e objetivos de TI é desejável na governança?",
    [
      [
        "Alinhamento e rastreabilidade das contribuições da TI para resultados institucionais",
        "O alinhamento ajuda a justificar decisões e acompanhar benefícios."
      ],
      [
        "Definição independente de objetivos de TI sem considerar a instituição",
        "Objetivos desconectados podem desperdiçar recursos."
      ],
      [
        "Avaliação de TI somente pelo número de equipamentos",
        "Equipamentos são insumos, não necessariamente resultados."
      ],
      [
        "Confusão entre compra de tecnologia e entrega de valor",
        "Aquisição não garante geração de valor."
      ]
    ]
  ],
  [
    "Contratos · Gestão de fornecedores e contratos de TI",
    "Um fornecedor informa cumprimento do SLA, mas não fornece registros que sustentem a medição. Qual ação de gestão é adequada?",
    [
      [
        "Solicitar evidências e confrontar a medição com critérios contratuais",
        "A gestão precisa verificar evidências conforme método e condições pactuadas."
      ],
      [
        "Aceitar a declaração como prova suficiente em todos os casos",
        "Declaração isolada pode não demonstrar atendimento."
      ],
      [
        "Alterar o SLA retroativamente para concordar com o fornecedor",
        "Alterações contratuais exigem procedimento adequado."
      ],
      [
        "Eliminar os indicadores de desempenho",
        "Indicadores permitem acompanhar resultados."
      ]
    ]
  ],
  [
    "Contratos · Gestão de fornecedores e contratos de TI",
    "Um serviço terceirizado depende de conhecimento mantido exclusivamente pelo fornecedor. Qual medida reduz risco de transição contratual?",
    [
      [
        "Prever documentação, transferência de conhecimento e entrega de dados em condições definidas",
        "Requisitos de transição reduzem dependência e apoiam continuidade."
      ],
      [
        "Proibir qualquer documentação técnica",
        "Documentação favorece transferência."
      ],
      [
        "Exigir que todo conhecimento permaneça com um único funcionário externo",
        "Concentração de conhecimento aumenta risco."
      ],
      [
        "Dispensar planejamento de encerramento do contrato",
        "Encerramento precisa ser planejado."
      ]
    ]
  ],
  [
    "Contratos · Gestão de fornecedores e contratos de TI",
    "Uma reunião de acompanhamento identifica entregas atrasadas e suas causas. Qual registro favorece a gestão posterior?",
    [
      [
        "Ata ou relatório com ocorrências, responsáveis, prazos e ações acordadas",
        "Registro de compromissos e ocorrências permite acompanhamento e rastreabilidade."
      ],
      [
        "Somente lista de presença sem decisões",
        "Presença não registra decisões."
      ],
      [
        "Somente captura da tela inicial do sistema",
        "Tela inicial não documenta o atraso."
      ],
      [
        "Apenas mensagem informal sem identificar compromissos",
        "Sem identificação de compromisso fica difícil cobrar execução."
      ]
    ]
  ],
  [
    "Gestão de contratos de TI",
    "Um contrato prevê pagamentos vinculados a entregas verificáveis. Qual prática favorece controle da execução?",
    [
      [
        "Confrontar entregas e evidências de aceite com as condições do contrato antes do atesto",
        "A verificação documentada relaciona cobrança à execução contratual."
      ],
      [
        "Atestar com base apenas no envio da cobrança",
        "Cobrança não prova entrega."
      ],
      [
        "Considerar todo item entregue antes de recebê-lo",
        "Antecipar confirmação sem evidência prejudica controle."
      ],
      [
        "Alterar informalmente os critérios para cada cobrança",
        "Critérios precisam seguir o procedimento contratual."
      ]
    ]
  ],
  [
    "Gestão de contratos de TI",
    "Um fornecedor solicita alteração do escopo durante a execução. Qual conduta é adequada?",
    [
      [
        "Avaliar justificativa, impactos, competências e procedimento formal aplicável",
        "Mudanças devem ser avaliadas e formalizadas conforme regras aplicáveis."
      ],
      [
        "Autorizar verbalmente qualquer mudança sem análise",
        "Autorização informal pode comprometer o controle."
      ],
      [
        "Eliminar o registro do escopo inicial",
        "Escopo inicial é referência para avaliação."
      ],
      [
        "Ignorar todo impacto no prazo e custo",
        "Prazo e custo são aspectos relevantes."
      ]
    ]
  ],
  [
    "Gestão de contratos de TI",
    "Qual indicador é diretamente verificável para acompanhar cumprimento de prazo de atendimento de chamados?",
    [
      [
        "Percentual de chamados elegíveis atendidos dentro do prazo definido, com método de cálculo explícito",
        "A métrica relaciona atendimento tempestivo à população e critérios definidos."
      ],
      [
        "Número de funcionários do fornecedor sem relação com atendimento",
        "Quadro de pessoal não demonstra cumprimento de prazo."
      ],
      [
        "Cor do painel de chamados",
        "Aparência não mede prazo."
      ],
      [
        "Quantidade de reuniões sem relação com prazo",
        "Reuniões não demonstram atendimento."
      ]
    ]
  ],
  [
    "Governança x gestão, COBIT e PDTI (aprofundamento)",
    "Um PDTI identifica a necessidade de substituir infraestrutura que sustenta um serviço crítico. Qual elemento transforma a necessidade em ação acompanhável?",
    [
      [
        "Meta, projeto ou ação definida com prioridade, responsáveis, recursos e indicadores",
        "Planejamento operacionalizável relaciona necessidades, recursos, responsabilidades e acompanhamento."
      ],
      [
        "Somente nome comercial de equipamentos",
        "Marca não define resultado institucional."
      ],
      [
        "Lista de desejos sem responsável ou previsão de execução",
        "Lista sem responsabilidade não favorece execução."
      ],
      [
        "Exclusão da avaliação de riscos",
        "Riscos orientam priorização e continuidade."
      ]
    ]
  ],
  [
    "Governança x gestão, COBIT e PDTI (aprofundamento)",
    "Uma ação prevista no PDTI perdeu relevância porque a estratégia institucional mudou. Qual prática é adequada?",
    [
      [
        "Reavaliar alinhamento e prioridades, formalizando ajustes conforme a governança",
        "O plano precisa acompanhar mudanças relevantes de contexto com controle e aprovação."
      ],
      [
        "Executar obrigatoriamente a ação original mesmo sem benefício",
        "Planejamento não exige manter iniciativas sem valor."
      ],
      [
        "Modificar o plano sem registro",
        "Registro preserva rastreabilidade."
      ],
      [
        "Ignorar a estratégia institucional",
        "Alinhamento estratégico é central."
      ]
    ]
  ],
  [
    "Governança x gestão, COBIT e PDTI (aprofundamento)",
    "Uma organização pretende acompanhar benefício de digitalização de um serviço. Qual indicador é mais diretamente relacionado ao resultado para usuários?",
    [
      [
        "Tempo médio de conclusão do serviço, comparado à referência e à meta",
        "Tempo de conclusão pode indicar melhoria do serviço quando definido e medido adequadamente."
      ],
      [
        "Número de cabos adquiridos",
        "Cabos são insumos."
      ],
      [
        "Quantidade de páginas do PDTI",
        "Extensão documental não mede benefício."
      ],
      [
        "Número de marcas de equipamentos instalados",
        "Marcas não demonstram resultado para usuários."
      ]
    ]
  ],
  [
    "ITIL, incidentes e mudanças",
    "Após falha em um serviço essencial, a equipe restaura rapidamente a operação com uma solução temporária. Qual objetivo de gestão está evidenciado?",
    [
      [
        "Gerenciamento de incidentes, com restabelecimento do serviço",
        "A gestão de incidentes busca minimizar impacto e restaurar o serviço."
      ],
      [
        "Investigação definitiva de todos os problemas necessariamente concluída",
        "Solução temporária não prova eliminação da causa."
      ],
      [
        "Gestão financeira exclusivamente",
        "O cenário não trata de finanças."
      ],
      [
        "Encerramento de todos os contratos de TI",
        "Contratos não são o foco da restauração."
      ]
    ]
  ],
  [
    "ITIL, incidentes e mudanças",
    "Uma atualização de servidor pode afetar diversos serviços. Qual prática de mudança favorece redução de risco?",
    [
      [
        "Avaliar impacto, autorizar conforme critérios, planejar implantação e reversão",
        "Controle de mudanças considera riscos e condições de implementação."
      ],
      [
        "Implantar sem análise por ser uma atualização",
        "Atualizações podem introduzir falhas."
      ],
      [
        "Excluir testes e registros anteriores",
        "Testes e registros apoiam avaliação e retorno."
      ],
      [
        "Aplicar a mudança simultaneamente em todos os ambientes sem justificativa",
        "Implantação em massa pode aumentar impacto."
      ]
    ]
  ],
  [
    "ITIL, incidentes e mudanças",
    "Uma falha voltou a ocorrer em semanas diferentes, apesar de cada incidente ter sido resolvido. Qual prática trata mais diretamente a investigação da causa?",
    [
      [
        "Gerenciamento de problemas",
        "Gerenciamento de problemas busca reduzir probabilidade e impacto de incidentes por meio da investigação e gestão das causas."
      ],
      [
        "Gerenciamento de incidentes como única atividade",
        "Resolver incidentes não implica eliminar causas."
      ],
      [
        "Gestão de licenças exclusivamente",
        "Licenças não são necessariamente a causa."
      ],
      [
        "Gestão de capacidade exclusivamente",
        "Capacidade pode ser investigada, mas não é a prática geral descrita."
      ]
    ]
  ],
  [
    "ITIL: incidente e requisição",
    "Um usuário autorizado solicita instalação de software previamente aprovado no catálogo de serviços, sem falha existente. Como classificar a demanda?",
    [
      [
        "Requisição de serviço",
        "Trata-se de pedido de uma ação de serviço prevista e autorizada."
      ],
      [
        "Incidente de segurança necessariamente",
        "O pedido não implica comprometimento de segurança."
      ],
      [
        "Problema conhecido necessariamente",
        "Não foi descrita causa de incidente."
      ],
      [
        "Interrupção não planejada de serviço",
        "Não existe interrupção descrita."
      ]
    ]
  ],
  [
    "ITIL: incidente e requisição",
    "Uma impressora utilizada no atendimento deixa de funcionar inesperadamente. Qual classificação inicial é mais apropriada?",
    [
      [
        "Incidente",
        "A falha inesperada interrompe ou degrada um serviço."
      ],
      [
        "Requisição de novo serviço sem falha",
        "Existe uma falha em serviço atual."
      ],
      [
        "Plano estratégico de TI",
        "Plano estratégico tem outro objetivo."
      ],
      [
        "Mudança normal necessariamente",
        "A resolução pode envolver mudança, mas a ocorrência é incidente."
      ]
    ]
  ],
  [
    "ITIL: incidente e requisição",
    "Dois incidentes possuem a mesma urgência, mas um interrompe atendimento de todo um setor e outro afeta uma estação com alternativa disponível. Qual critério pode justificar prioridade diferente?",
    [
      [
        "Impacto no negócio e regras de priorização definidas",
        "Prioridade pode combinar impacto e urgência conforme critérios estabelecidos."
      ],
      [
        "Ordem alfabética do solicitante",
        "Nome não mede impacto."
      ],
      [
        "Cor do equipamento afetado",
        "Cor não caracteriza criticidade."
      ],
      [
        "Quantidade de caracteres da descrição",
        "Tamanho da descrição não mede consequências."
      ]
    ]
  ],
  [
    "ITIL: incidente, problema, mudança e serviço (aprofundamento)",
    "Uma solução de contorno permite manter operação enquanto a causa de falha recorrente é investigada. Qual afirmação está correta?",
    [
      [
        "A solução de contorno pode reduzir impacto sem eliminar necessariamente a causa do problema",
        "Workaround reduz ou elimina impacto, sem necessariamente corrigir a causa subjacente."
      ],
      [
        "A solução de contorno garante resolução definitiva",
        "O caráter temporário não implica correção definitiva."
      ],
      [
        "A investigação de problema deve ser proibida após restaurar o serviço",
        "Investigar recorrência pode prevenir incidentes futuros."
      ],
      [
        "Todo contorno é necessariamente uma aquisição contratual",
        "Contorno não depende obrigatoriamente de aquisição."
      ]
    ]
  ],
  [
    "ITIL: incidente, problema, mudança e serviço (aprofundamento)",
    "Uma atividade de manutenção repetitiva, de baixo risco, com procedimento conhecido e pré-autorizado conforme política, caracteriza qual tipo de mudança em ITIL 4?",
    [
      [
        "Mudança padrão",
        "Mudanças padrão são preautorizadas, de baixo risco e seguem procedimento estabelecido."
      ],
      [
        "Mudança emergencial necessariamente",
        "Emergência exige tratamento urgente, não mera repetição."
      ],
      [
        "Mudança normal sem avaliação prévia necessariamente",
        "A pré-autorização caracteriza mudança padrão."
      ],
      [
        "Incidente crítico necessariamente",
        "Manutenção planejada não é necessariamente incidente."
      ]
    ]
  ],
  [
    "ITIL: incidente, problema, mudança e serviço (aprofundamento)",
    "Qual informação deve ser considerada ao definir o valor de um serviço de TI?",
    [
      [
        "Resultados desejados pelos consumidores, considerando utilidade, garantia, custos e riscos pertinentes",
        "Valor depende de resultados e contexto dos interessados, não apenas dos recursos utilizados."
      ],
      [
        "Somente o preço do servidor adquirido",
        "Preço é um insumo econômico."
      ],
      [
        "Somente número de funcionalidades descritas",
        "Funcionalidades não garantem resultados."
      ],
      [
        "Somente quantidade de horas da equipe técnica",
        "Horas de trabalho não demonstram benefício por si só."
      ]
    ]
  ],
  [
    "ITIL: problema, mudança e CMDB",
    "Uma equipe consulta relações entre servidor, aplicação e serviço antes de autorizar atualização. Qual capacidade de gestão de configuração está sendo utilizada?",
    [
      [
        "Identificação de itens de configuração e suas relações para análise de impacto",
        "Informações de configuração e relações ajudam a identificar serviços afetados."
      ],
      [
        "Substituição de todas as permissões por senhas compartilhadas",
        "Senhas compartilhadas não representam gestão de configuração."
      ],
      [
        "Controle de estoque exclusivamente por cor",
        "Estoque por cor não identifica dependências."
      ],
      [
        "Exclusão de dependências para simplificar documentação",
        "Dependências são relevantes para análise."
      ]
    ]
  ],
  [
    "ITIL: problema, mudança e CMDB",
    "Qual prática ajuda a manter confiáveis as informações registradas em uma CMDB?",
    [
      [
        "Atualizar registros em mudanças controladas e reconciliar dados com evidências do ambiente",
        "Atualização e reconciliação reduzem divergências entre registro e configuração real."
      ],
      [
        "Cadastrar ativos uma única vez e nunca revisar",
        "Configurações mudam ao longo do tempo."
      ],
      [
        "Duplicar todos os registros indiscriminadamente",
        "Duplicidade prejudica qualidade."
      ],
      [
        "Permitir alterações sem identificação nem validação",
        "Alterações precisam de controle."
      ]
    ]
  ],
  [
    "ITIL: problema, mudança e CMDB",
    "A análise de um problema identifica um erro conhecido e documenta uma solução de contorno. Qual benefício operacional resulta desse registro?",
    [
      [
        "Apoiar o diagnóstico e a restauração mais rápida de incidentes relacionados",
        "Conhecimento documentado facilita resolução e redução de impacto."
      ],
      [
        "Garantir que o erro nunca mais ocorrerá",
        "Erro conhecido pode continuar presente."
      ],
      [
        "Eliminar necessidade de correção definitiva quando pertinente",
        "Correções definitivas podem continuar necessárias."
      ],
      [
        "Transformar automaticamente todo incidente em requisição",
        "Classificações de demandas não mudam automaticamente."
      ]
    ]
  ],
  [
    "Indicadores: SLA, SLO e SLI",
    "Um painel calcula o percentual de requisições HTTP bem-sucedidas em determinado período. Qual conceito representa a medida observada?",
    [
      [
        "SLI",
        "SLI é indicador quantitativo de nível de serviço observado."
      ],
      [
        "SLO exclusivamente",
        "SLO é objetivo definido para um indicador."
      ],
      [
        "SLA exclusivamente",
        "SLA é acordo que pode incluir objetivos e consequências."
      ],
      [
        "RPO necessariamente",
        "RPO trata recuperação de dados."
      ]
    ]
  ],
  [
    "Indicadores: SLA, SLO e SLI",
    "Uma equipe estabelece meta de 99,95% de sucesso nas requisições mensais, medida por indicador definido. Qual conceito é diretamente representado pela meta?",
    [
      [
        "SLO",
        "SLO é objetivo de nível de serviço expresso em termos de indicador e período."
      ],
      [
        "SLI como valor já observado",
        "SLI mede o resultado real."
      ],
      [
        "Registro de incidente",
        "Registro de incidente documenta ocorrência."
      ],
      [
        "RTO obrigatoriamente",
        "RTO trata tempo de recuperação."
      ]
    ]
  ],
  [
    "Indicadores: SLA, SLO e SLI",
    "Um contrato estabelece compromissos de disponibilidade, método de medição e consequências previstas quando níveis acordados não são atingidos. Qual conceito é mais adequado?",
    [
      [
        "SLA",
        "SLA formaliza níveis de serviço acordados entre partes e respectivas condições."
      ],
      [
        "SLI como simples métrica isolada",
        "Métrica isolada não representa o acordo."
      ],
      [
        "SLO interno sem acordo",
        "Objetivo interno não equivale ao compromisso contratual."
      ],
      [
        "CMDB",
        "CMDB registra informações de configuração."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,46000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==60
    return out
