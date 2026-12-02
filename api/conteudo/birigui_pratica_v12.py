"""V12 — 20 casos de aplicação e 48 variações de 12 mecanismos calculados.
Exercícios autorais; não correspondem a questões oficiais ACCESS.
"""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v12 (diagnóstico e cálculo)"
CASES = [
  [
    "Windows · GPO, unidades organizacionais e aplicação de políticas",
    "Duas GPOs conflitantes estão vinculadas a uma OU. Antes de mudar as permissões, qual evidência mostra o resultado aplicado à máquina?",
    [
      [
        "Relatório de política resultante, como gpresult /h",
        "Permite inspecionar as configurações efetivas e investigar precedência."
      ],
      [
        "Somente lista de usuários do domínio",
        "Não demonstra o resultado da política no computador."
      ],
      [
        "Somente o conteúdo do arquivo hosts",
        "Não determina o resultado de processamento das GPOs."
      ],
      [
        "A versão do navegador",
        "Não identifica precedência nem escopo de políticas."
      ]
    ]
  ],
  [
    "Windows · AD DS, DNS SRV e Kerberos",
    "Um computador ingressado no domínio usa exclusivamente DNS público. Resolve sites, mas não encontra controladores do domínio interno. Qual teste deve ser priorizado?",
    [
      [
        "Consultar registros SRV do domínio usando o DNS interno autorizado",
        "A descoberta de serviços do domínio depende dos registros apropriados."
      ],
      [
        "Desativar Kerberos em todo o domínio",
        "Não resolve a localização do serviço e enfraquece a configuração."
      ],
      [
        "Criar conta local com o mesmo nome do usuário",
        "Conta local não corrige descoberta do controlador."
      ],
      [
        "Trocar a máscara de rede sem diagnosticar",
        "Não há evidência de que a máscara seja a causa."
      ]
    ]
  ],
  [
    "Serviços · systemd, journalctl e diagnósticos Linux",
    "Um serviço deve ser iniciado agora e configurado para ativação futura. A unidade suporta enable. Qual ação reúne as duas operações?",
    [
      [
        "systemctl enable --now nome.service",
        "Habilita a unidade e solicita a ativação imediata."
      ],
      [
        "systemctl daemon-reload",
        "Relê arquivos de unidades, não habilita e inicia por si só."
      ],
      [
        "journalctl -u nome.service",
        "Consulta registros associados à unidade."
      ],
      [
        "systemctl disable nome.service",
        "Remove vínculos de habilitação conforme a unidade."
      ]
    ]
  ],
  [
    "Serviços · DNS, DHCP e sequência de diagnóstico",
    "Um DHCPv4 não responde à primeira tentativa de renovação. A concessão ainda está válida, e chegou T2. Qual comportamento esperado?",
    [
      [
        "Entrar em rebinding e tentar renovar com servidores disponíveis",
        "A fase de rebinding permite buscar servidor alternativo antes da expiração."
      ],
      [
        "Abandonar obrigatoriamente o endereço no T2",
        "T2 ocorre antes da expiração da concessão."
      ],
      [
        "Consultar exclusivamente o DNS autoritativo",
        "DNS não concede parâmetros DHCP."
      ],
      [
        "Usar ARP para obter uma nova concessão",
        "ARP não realiza negociação DHCP."
      ]
    ]
  ],
  [
    "Roteamento · Rota mais específica, rotas estáticas e OSPF",
    "A tabela de encaminhamento contém duas rotas instaladas correspondentes ao destino, uma /24 e uma /28. A /24 apresenta menor métrica. Sem políticas especiais, qual rota encaminha o pacote?",
    [
      [
        "A /28, por correspondência de prefixo mais longo",
        "A especificidade do prefixo prevalece entre rotas de encaminhamento correspondentes."
      ],
      [
        "A /24 sempre que sua métrica for menor",
        "Métrica não torna o prefixo mais longo."
      ],
      [
        "A rota padrão obrigatoriamente",
        "É menos específica que ambas as rotas."
      ],
      [
        "Ambas em ordem de chegada dos pacotes",
        "A seleção não é definida pela ordem de chegada."
      ]
    ]
  ],
  [
    "Operação · Backup lógico, WAL, PITR e replicação",
    "Um PostgreSQL tem backup base válido e WAL arquivado até hoje, exceto um segmento necessário que desapareceu. Qual conclusão?",
    [
      [
        "A lacuna pode impedir a recuperação até o alvo desejado",
        "PITR depende da cadeia necessária de WAL e de uma base válida."
      ],
      [
        "O WAL mais recente substitui todos os anteriores",
        "Registros posteriores não substituem arbitrariamente segmentos ausentes."
      ],
      [
        "O backup lógico sempre recompõe o WAL ausente",
        "Exportação lógica não reconstitui a sequência física de registros."
      ],
      [
        "Uma réplica elimina a necessidade de testar recuperação",
        "Replicação pode reproduzir erros e não garante restauração histórica."
      ]
    ]
  ],
  [
    "Desempenho · Índices B-tree, composto e EXPLAIN",
    "No PostgreSQL 18, o índice B-tree composto (setor, data) existe, mas a consulta filtra só data. Qual afirmação é mais precisa?",
    [
      [
        "O otimizador pode escolher o índice, inclusive skip scan, dependendo das estimativas",
        "A coluna inicial costuma ser importante, mas não é uma proibição absoluta."
      ],
      [
        "O índice jamais pode ser usado sem setor",
        "Generalização incorreta; planos variam e skip scan é uma possibilidade."
      ],
      [
        "O índice é obrigatoriamente usado",
        "A escolha depende de custos e da carga."
      ],
      [
        "O índice garante ordenação por data isoladamente em qualquer plano",
        "Sem ORDER BY a ordem do resultado não é garantida."
      ]
    ]
  ],
  [
    "IPv6 e SLAAC",
    "Um roteador IPv6 recebe pacote maior que a MTU da próxima interface. Qual comportamento é esperado para encaminhamento convencional?",
    [
      [
        "Descartar o pacote e sinalizar Packet Too Big quando aplicável",
        "Roteadores IPv6 não fragmentam pacotes em trânsito; a origem adapta o envio."
      ],
      [
        "Fragmentar o pacote no roteador",
        "A fragmentação IPv6 é realizada pela origem, não pelo roteador intermediário."
      ],
      [
        "Converter o pacote obrigatoriamente para IPv4",
        "Não há conversão automática obrigatória por causa da MTU."
      ],
      [
        "Aumentar a MTU do enlace sem negociação",
        "Não é o comportamento exigido pelo protocolo."
      ]
    ]
  ],
  [
    "Segurança de redes · VLAN, trunk e roteamento inter-VLAN",
    "Dois computadores estão em VLANs distintas, com endereços de sub-redes diferentes. O switch apenas opera em camada 2. O que é necessário para comunicação IP entre eles?",
    [
      [
        "Dispositivo com função de roteamento entre as VLANs e regras de acesso adequadas",
        "Separação em domínios de enlace exige encaminhamento de camada 3 para redes distintas."
      ],
      [
        "Apenas trocar os cabos Ethernet",
        "Cabos não alteram a separação lógica entre VLANs."
      ],
      [
        "Configurar todos com o mesmo endereço IP",
        "Cria conflitos e não resolve roteamento."
      ],
      [
        "Eliminar todo controle de acesso",
        "Roteamento não exige liberar indiscriminadamente o tráfego."
      ]
    ]
  ],
  [
    "SQL · GROUP BY, HAVING e agregações",
    "Uma consulta precisa listar setores com mais de cinco chamados encerrados. Qual posição dos filtros é adequada?",
    [
      [
        "Filtrar status em WHERE antes do agrupamento e COUNT em HAVING",
        "WHERE seleciona linhas; HAVING restringe os grupos agregados."
      ],
      [
        "Aplicar COUNT(*) > 5 em WHERE sem subconsulta",
        "Agregação do grupo ainda não está disponível nessa etapa."
      ],
      [
        "Substituir GROUP BY por ORDER BY",
        "Ordenar não agrega registros por setor."
      ],
      [
        "Aplicar filtro somente no título do relatório",
        "Não modifica a consulta nem a contagem."
      ]
    ]
  ],
  [
    "Memória · Memória virtual, páginas e page fault",
    "Um processo acessa página válida ainda não residente em memória física. Qual explicação é adequada?",
    [
      [
        "Pode ocorrer page fault tratado pelo sistema para disponibilizar a página",
        "Ausência de página residente não significa automaticamente acesso ilegal."
      ],
      [
        "Toda falha de página comprova RAM defeituosa",
        "Mecanismos normais de memória virtual podem gerar page faults."
      ],
      [
        "O processo deve sempre ser encerrado imediatamente",
        "Páginas válidas podem ser carregadas sob demanda."
      ],
      [
        "A memória virtual deixa de usar tradução de endereços",
        "A tradução é parte essencial do mecanismo."
      ]
    ]
  ],
  [
    "Virtualização · Hipervisor, vCPU, memória e migração P2V",
    "Uma VM tem quatro vCPUs e divide host com outras VMs. Qual conclusão é correta?",
    [
      [
        "Quatro vCPUs não garantem quatro núcleos físicos dedicados",
        "A capacidade efetiva depende de alocação, escalonamento e concorrência no hipervisor."
      ],
      [
        "Toda vCPU equivale a núcleo físico exclusivo",
        "Recursos virtuais podem ser compartilhados."
      ],
      [
        "A VM não pode disputar tempo de CPU",
        "Disputa por processamento pode ocorrer."
      ],
      [
        "A quantidade de vCPUs determina sozinha a latência",
        "Memória, I/O, carga e configuração também influenciam."
      ]
    ]
  ],
  [
    "Criptografia · Cifra simétrica, AES e modos autenticados",
    "Uma aplicação precisa proteger o sigilo e detectar alterações maliciosas em mensagens. Qual abordagem é apropriada?",
    [
      [
        "Usar modo autenticado adequado com chaves e nonces gerenciados conforme especificação",
        "AEAD combina cifragem e autenticação sob condições corretas de uso."
      ],
      [
        "Apenas codificar em Base64",
        "Codificação não é criptografia nem autenticação."
      ],
      [
        "Usar CRC como único controle contra alteração maliciosa",
        "CRC não oferece autenticação criptográfica."
      ],
      [
        "Reutilizar deliberadamente nonces em todos os modos",
        "Alguns modos perdem segurança quando nonces se repetem."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Firewalls, IDS, IPS, logs e proteção de endpoints",
    "Um sistema detecta padrão suspeito e apenas emite alerta, sem impedir o tráfego. Qual descrição melhor corresponde a esse comportamento?",
    [
      [
        "Detecção de intrusão sem bloqueio, característica de IDS",
        "O mecanismo descrito detecta e notifica, sem prevenção ativa."
      ],
      [
        "Backup incremental",
        "Backup trata cópias de dados, não detecção de tráfego."
      ],
      [
        "NAT de origem",
        "Tradução de endereços não caracteriza detecção de intrusão."
      ],
      [
        "Criptografia simétrica",
        "Cifragem protege dados conforme algoritmo, não equivale a alerta."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Arquitetura de computadores: CPU, registradores, cache e RAM",
    "Aumentar cache reduz alguns acessos à RAM. Qual fator explica quando essa melhoria tende a ajudar?",
    [
      [
        "Localidade temporal e espacial dos acessos",
        "Reutilização de dados e proximidade de endereços favorecem acertos em cache."
      ],
      [
        "Cache substitui permanentemente o armazenamento persistente",
        "Cache é memória rápida, não substituto universal de armazenamento."
      ],
      [
        "Todo acesso gera falta de cache",
        "A finalidade é justamente aproveitar acertos."
      ],
      [
        "A latência de memória sempre se torna zero",
        "Mesmo acertos em cache possuem custo."
      ]
    ]
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "A equipe testa restauração em ambiente isolado, valida autenticação, relatórios e integrações e compara tempos às metas. Qual valor essa atividade oferece?",
    [
      [
        "Evidência funcional de recuperabilidade no cenário testado",
        "A validação inclui dependências e objetivos, sem provar sucesso universal."
      ],
      [
        "Garantia de ausência de qualquer falha futura",
        "Testes não cobrem automaticamente todos os cenários."
      ],
      [
        "Prova de que backup não será mais necessário",
        "Teste não substitui cópias periódicas."
      ],
      [
        "Motivo para excluir controles de continuidade",
        "O teste faz parte da manutenção da continuidade."
      ]
    ]
  ],
  [
    "Processos · Processos, threads e escalonamento",
    "Um escalonador Round Robin reduz muito o quantum. Mantida a carga, qual efeito pode surgir?",
    [
      [
        "Maior custo relativo de trocas de contexto",
        "Quanta menores podem aumentar a frequência de troca de processos."
      ],
      [
        "Eliminação de todas as esperas de I/O",
        "Escalonamento de CPU não elimina latências de I/O."
      ],
      [
        "Transformação em algoritmo não preemptivo",
        "Round Robin continua preemptivo conforme seu quantum."
      ],
      [
        "Aumento obrigatório de throughput em qualquer carga",
        "O custo de troca pode prejudicar rendimento."
      ]
    ]
  ],
  [
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "Um RAID degradado tem disco de reserva disponível. Após iniciar rebuild, qual precaução é adequada?",
    [
      [
        "Monitorar integridade, carga e progresso; manter backup recuperável independente",
        "Rebuild pode afetar desempenho e o conjunto pode estar vulnerável a falhas."
      ],
      [
        "Tratar hot spare como cópia versionada",
        "Reserva não é histórico de arquivos."
      ],
      [
        "Excluir backups anteriores por existir redundância",
        "Redundância não substitui recuperação de versões."
      ],
      [
        "Presumir que a reconstrução já terminou ao começar",
        "A reconstrução precisa completar e ser verificada."
      ]
    ]
  ],
  [
    "Aplicações · SQL Injection, XSS e validação contextual",
    "Um relatório recebe nome de usuário e o concatena a SQL. Qual controle protege a interpretação da consulta?",
    [
      [
        "Parâmetros vinculados em consulta preparada",
        "O valor é tratado como dado, não como parte da sintaxe SQL."
      ],
      [
        "Aumentar tamanho máximo de senha",
        "Não impede interpretação de entrada como SQL."
      ],
      [
        "Apenas esconder a página por CSS",
        "Não altera a consulta executada no servidor."
      ],
      [
        "Usar codificação HTML como único controle",
        "Codificação de HTML trata contexto de saída, não sintaxe SQL."
      ]
    ]
  ],
  [
    "APIs · HTTP, REST, idempotência e erros",
    "Um cliente envia DELETE idempotente, perde a resposta e repete a operação. A segunda resposta é 404 porque o recurso não existe mais. Isso contradiz necessariamente idempotência?",
    [
      [
        "Não; o efeito pretendido permanece a ausência do recurso",
        "Idempotência não exige código de resposta idêntico em toda repetição."
      ],
      [
        "Sim; toda repetição deve retornar o mesmo status",
        "Confunde efeito pretendido com resposta observada."
      ],
      [
        "Sim; DELETE nunca é idempotente",
        "DELETE é idempotente na semântica HTTP."
      ],
      [
        "Não; todo método HTTP é idempotente",
        "Há métodos que não são idempotentes por definição."
      ]
    ]
  ],
  [
    "DHCP e DORA",
    "Um DHCPv4 concede endereço por 16 horas. Sem opções de tempos diferentes dos padrões RFC 2131, após quantas horas da concessão ocorre T2?",
    [
      [
        "14",
        "T2=0,875×16=14 h."
      ],
      [
        "8",
        "T1 padrão, não T2."
      ],
      [
        "16",
        "É a duração total da concessão."
      ],
      [
        "4",
        "25% não é o T2 padrão."
      ]
    ]
  ],
  [
    "Roteamento · Rota mais específica, rotas estáticas e OSPF",
    "Uma tabela contém 10.0.0.0/24 via A, 10.0.0.4/30 via B e 10.0.0.0/0 via C. Destino 10.0.0.5. Qual prefixo correspondente vence?",
    [
      [
        "/30",
        "O destino está entre .4 e .7; /30 é mais específico que /24."
      ],
      [
        "/24",
        "Corresponde, mas é menos específico."
      ],
      [
        "/0",
        "Rota padrão é menos específica."
      ],
      [
        "/31",
        "Não existe entrada com esse prefixo na tabela."
      ]
    ]
  ],
  [
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "Um conjunto RAID 6 tem 6 discos ativos de 4 TB e um disco adicional de reserva, também de 4 TB. Sem overhead, qual capacidade útil em TB?",
    [
      [
        "16",
        "6 discos ativos menos dois equivalentes de paridade: (6−2)×4=16 TB."
      ],
      [
        "20",
        "Calcula como se houvesse somente uma paridade."
      ],
      [
        "24",
        "Ignora a paridade."
      ],
      [
        "28",
        "Soma também a reserva, sem descontar paridade."
      ]
    ]
  ],
  [
    "Memória · Memória virtual, páginas e page fault",
    "Um espaço de memória ocupa 5 páginas completas de 32 KiB. Qual tamanho total em KiB?",
    [
      [
        "160",
        "5×32=160 KiB."
      ],
      [
        "32",
        "Considera somente uma página."
      ],
      [
        "5",
        "Confunde quantidade de páginas com tamanho."
      ],
      [
        "163840",
        "Expressa o total em bytes, não KiB."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Arquitetura de computadores: CPU, registradores, cache e RAM",
    "Em um modelo simplificado, 82% dos acessos custam 2 ns e os restantes custam 50 ns no total. Qual latência média em ns?",
    [
      [
        "10.64",
        "Média ponderada: (82×2+18×50)/100=10.64 ns."
      ],
      [
        "2",
        "Considera somente acertos."
      ],
      [
        "50",
        "Considera somente faltas."
      ],
      [
        "26",
        "Média simples presume probabilidades iguais."
      ]
    ]
  ],
  [
    "Virtualização · Hipervisor, vCPU, memória e migração P2V",
    "Um host dispõe de 40 GiB de RAM. Reserva 8 GiB para hipervisor; cada VM exige reserva integral de 6 GiB. Sem overcommit, qual máximo de VMs por RAM?",
    [
      [
        "5",
        "Parte inteira de (40−8)/6: 5."
      ],
      [
        "6",
        "Essa VM excede a memória restante."
      ],
      [
        "4",
        "Ainda caberia pelo menos mais uma VM."
      ],
      [
        "32",
        "É memória disponível em GiB, não número de VMs."
      ]
    ]
  ],
  [
    "Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua",
    "Em uma janela, 2000 requisições válidas tiveram 1990 sucessos. Qual SLI de sucesso percentual observado?",
    [
      [
        "99.5",
        "1990/2000×100=99,5%."
      ],
      [
        "0.5",
        "É percentual de falhas."
      ],
      [
        "100",
        "Ignora as falhas observadas."
      ],
      [
        "95",
        "Não corresponde à divisão."
      ]
    ]
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "Uma restauração transfere 12 GB a 3 GB/min constantes e depois executa validação funcional de 15 min. Sem sobreposição, qual tempo total em minutos?",
    [
      [
        "19",
        "12/3+15=19 min."
      ],
      [
        "4",
        "Omitiu validação."
      ],
      [
        "15",
        "Omitiu transferência."
      ],
      [
        "27",
        "Confunde volume com minutos."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Trigonometria",
    "Uma escada idealizada de 10 m apoia-se em parede perpendicular ao chão. O pé dista 6 m da parede e a altura é 8 m. Qual seno do ângulo entre escada e chão?",
    [
      [
        "4/5",
        "Cateto oposto/hipotenusa=8/10=4/5."
      ],
      [
        "3/5",
        "É o cosseno."
      ],
      [
        "4/3",
        "É a tangente."
      ],
      [
        "5/4",
        "Inverte o seno."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Polinômios",
    "Qual resto da divisão de P(x)=x²+2x+2 por x−3?",
    [
      [
        "17",
        "Teorema do resto: P(3)=17."
      ],
      [
        "9",
        "Omitiu os demais termos."
      ],
      [
        "8",
        "Omitiu x²."
      ],
      [
        "0",
        "O divisor não é fator porque P(a) não é zero."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares",
    "Qual determinante da matriz 2×2 com primeira linha (5, 2) e segunda linha (3, 6)?",
    [
      [
        "24",
        "Produto da diagonal principal menos secundária: 5×6−2×3."
      ],
      [
        "36",
        "Somou as diagonais."
      ],
      [
        "30",
        "Omitiu a diagonal secundária."
      ],
      [
        "-24",
        "Inverteu a subtração."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Geometria analítica",
    "Uma reta passa pelos pontos (1, 2) e (7, 14). Qual coeficiente angular?",
    [
      [
        "2",
        "((14)−2)/((7)−1)=12/6=2."
      ],
      [
        "0.5",
        "Inverteu a razão."
      ],
      [
        "12",
        "É a variação vertical, não a razão."
      ],
      [
        "6",
        "É a variação horizontal."
      ]
    ]
  ],
  [
    "DHCP e DORA",
    "Um DHCPv4 concede endereço por 24 horas. Sem opções de tempos diferentes dos padrões RFC 2131, após quantas horas da concessão ocorre T2?",
    [
      [
        "21",
        "T2=0,875×24=21 h."
      ],
      [
        "12",
        "T1 padrão, não T2."
      ],
      [
        "24",
        "É a duração total da concessão."
      ],
      [
        "6",
        "25% não é o T2 padrão."
      ]
    ]
  ],
  [
    "Roteamento · Rota mais específica, rotas estáticas e OSPF",
    "Uma tabela contém 10.0.0.0/24 via A, 10.0.0.8/29 via B e 10.0.0.0/0 via C. Destino 10.0.0.9. Qual prefixo correspondente vence?",
    [
      [
        "/29",
        "O destino está entre .8 e .15; /29 é mais específico que /24."
      ],
      [
        "/24",
        "Corresponde, mas é menos específico."
      ],
      [
        "/0",
        "Rota padrão é menos específica."
      ],
      [
        "/30",
        "Não existe entrada com esse prefixo na tabela."
      ]
    ]
  ],
  [
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "Um conjunto RAID 6 tem 7 discos ativos de 4 TB e um disco adicional de reserva, também de 4 TB. Sem overhead, qual capacidade útil em TB?",
    [
      [
        "20",
        "7 discos ativos menos dois equivalentes de paridade: (7−2)×4=20 TB."
      ],
      [
        "24",
        "Calcula como se houvesse somente uma paridade."
      ],
      [
        "28",
        "Ignora a paridade."
      ],
      [
        "32",
        "Soma também a reserva, sem descontar paridade."
      ]
    ]
  ],
  [
    "Memória · Memória virtual, páginas e page fault",
    "Um espaço de memória ocupa 7 páginas completas de 48 KiB. Qual tamanho total em KiB?",
    [
      [
        "336",
        "7×48=336 KiB."
      ],
      [
        "48",
        "Considera somente uma página."
      ],
      [
        "7",
        "Confunde quantidade de páginas com tamanho."
      ],
      [
        "344064",
        "Expressa o total em bytes, não KiB."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Arquitetura de computadores: CPU, registradores, cache e RAM",
    "Em um modelo simplificado, 83% dos acessos custam 2 ns e os restantes custam 50 ns no total. Qual latência média em ns?",
    [
      [
        "10.16",
        "Média ponderada: (83×2+17×50)/100=10.16 ns."
      ],
      [
        "2",
        "Considera somente acertos."
      ],
      [
        "50",
        "Considera somente faltas."
      ],
      [
        "26",
        "Média simples presume probabilidades iguais."
      ]
    ]
  ],
  [
    "Virtualização · Hipervisor, vCPU, memória e migração P2V",
    "Um host dispõe de 60 GiB de RAM. Reserva 8 GiB para hipervisor; cada VM exige reserva integral de 6 GiB. Sem overcommit, qual máximo de VMs por RAM?",
    [
      [
        "8",
        "Parte inteira de (60−8)/6: 8."
      ],
      [
        "9",
        "Essa VM excede a memória restante."
      ],
      [
        "7",
        "Ainda caberia pelo menos mais uma VM."
      ],
      [
        "52",
        "É memória disponível em GiB, não número de VMs."
      ]
    ]
  ],
  [
    "Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua",
    "Em uma janela, 3000 requisições válidas tiveram 2985 sucessos. Qual SLI de sucesso percentual observado?",
    [
      [
        "99.5",
        "2985/3000×100=99,5%."
      ],
      [
        "0.5",
        "É percentual de falhas."
      ],
      [
        "100",
        "Ignora as falhas observadas."
      ],
      [
        "95",
        "Não corresponde à divisão."
      ]
    ]
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "Uma restauração transfere 18 GB a 3 GB/min constantes e depois executa validação funcional de 15 min. Sem sobreposição, qual tempo total em minutos?",
    [
      [
        "21",
        "18/3+15=21 min."
      ],
      [
        "6",
        "Omitiu validação."
      ],
      [
        "15",
        "Omitiu transferência."
      ],
      [
        "33",
        "Confunde volume com minutos."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Trigonometria",
    "Uma escada idealizada de 15 m apoia-se em parede perpendicular ao chão. O pé dista 9 m da parede e a altura é 12 m. Qual seno do ângulo entre escada e chão?",
    [
      [
        "4/5",
        "Cateto oposto/hipotenusa=12/15=4/5."
      ],
      [
        "3/5",
        "É o cosseno."
      ],
      [
        "4/3",
        "É a tangente."
      ],
      [
        "5/4",
        "Inverte o seno."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Polinômios",
    "Qual resto da divisão de P(x)=x²+3x+2 por x−4?",
    [
      [
        "30",
        "Teorema do resto: P(4)=30."
      ],
      [
        "16",
        "Omitiu os demais termos."
      ],
      [
        "14",
        "Omitiu x²."
      ],
      [
        "0",
        "O divisor não é fator porque P(a) não é zero."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares",
    "Qual determinante da matriz 2×2 com primeira linha (6, 2) e segunda linha (3, 7)?",
    [
      [
        "36",
        "Produto da diagonal principal menos secundária: 6×7−2×3."
      ],
      [
        "48",
        "Somou as diagonais."
      ],
      [
        "42",
        "Omitiu a diagonal secundária."
      ],
      [
        "-36",
        "Inverteu a subtração."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Geometria analítica",
    "Uma reta passa pelos pontos (1, 2) e (8, 16). Qual coeficiente angular?",
    [
      [
        "2",
        "((16)−2)/((8)−1)=14/7=2."
      ],
      [
        "0.5",
        "Inverteu a razão."
      ],
      [
        "14",
        "É a variação vertical, não a razão."
      ],
      [
        "7",
        "É a variação horizontal."
      ]
    ]
  ],
  [
    "DHCP e DORA",
    "Um DHCPv4 concede endereço por 32 horas. Sem opções de tempos diferentes dos padrões RFC 2131, após quantas horas da concessão ocorre T2?",
    [
      [
        "28",
        "T2=0,875×32=28 h."
      ],
      [
        "16",
        "T1 padrão, não T2."
      ],
      [
        "32",
        "É a duração total da concessão."
      ],
      [
        "8",
        "25% não é o T2 padrão."
      ]
    ]
  ],
  [
    "Roteamento · Rota mais específica, rotas estáticas e OSPF",
    "Uma tabela contém 10.0.0.0/24 via A, 10.0.0.16/28 via B e 10.0.0.0/0 via C. Destino 10.0.0.17. Qual prefixo correspondente vence?",
    [
      [
        "/28",
        "O destino está entre .16 e .31; /28 é mais específico que /24."
      ],
      [
        "/24",
        "Corresponde, mas é menos específico."
      ],
      [
        "/0",
        "Rota padrão é menos específica."
      ],
      [
        "/29",
        "Não existe entrada com esse prefixo na tabela."
      ]
    ]
  ],
  [
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "Um conjunto RAID 6 tem 8 discos ativos de 4 TB e um disco adicional de reserva, também de 4 TB. Sem overhead, qual capacidade útil em TB?",
    [
      [
        "24",
        "8 discos ativos menos dois equivalentes de paridade: (8−2)×4=24 TB."
      ],
      [
        "28",
        "Calcula como se houvesse somente uma paridade."
      ],
      [
        "32",
        "Ignora a paridade."
      ],
      [
        "36",
        "Soma também a reserva, sem descontar paridade."
      ]
    ]
  ],
  [
    "Memória · Memória virtual, páginas e page fault",
    "Um espaço de memória ocupa 9 páginas completas de 64 KiB. Qual tamanho total em KiB?",
    [
      [
        "576",
        "9×64=576 KiB."
      ],
      [
        "64",
        "Considera somente uma página."
      ],
      [
        "9",
        "Confunde quantidade de páginas com tamanho."
      ],
      [
        "589824",
        "Expressa o total em bytes, não KiB."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Arquitetura de computadores: CPU, registradores, cache e RAM",
    "Em um modelo simplificado, 84% dos acessos custam 2 ns e os restantes custam 50 ns no total. Qual latência média em ns?",
    [
      [
        "9.68",
        "Média ponderada: (84×2+16×50)/100=9.68 ns."
      ],
      [
        "2",
        "Considera somente acertos."
      ],
      [
        "50",
        "Considera somente faltas."
      ],
      [
        "26",
        "Média simples presume probabilidades iguais."
      ]
    ]
  ],
  [
    "Virtualização · Hipervisor, vCPU, memória e migração P2V",
    "Um host dispõe de 80 GiB de RAM. Reserva 8 GiB para hipervisor; cada VM exige reserva integral de 6 GiB. Sem overcommit, qual máximo de VMs por RAM?",
    [
      [
        "12",
        "Parte inteira de (80−8)/6: 12."
      ],
      [
        "13",
        "Essa VM excede a memória restante."
      ],
      [
        "11",
        "Ainda caberia pelo menos mais uma VM."
      ],
      [
        "72",
        "É memória disponível em GiB, não número de VMs."
      ]
    ]
  ],
  [
    "Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua",
    "Em uma janela, 4000 requisições válidas tiveram 3980 sucessos. Qual SLI de sucesso percentual observado?",
    [
      [
        "99.5",
        "3980/4000×100=99,5%."
      ],
      [
        "0.5",
        "É percentual de falhas."
      ],
      [
        "100",
        "Ignora as falhas observadas."
      ],
      [
        "95",
        "Não corresponde à divisão."
      ]
    ]
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "Uma restauração transfere 24 GB a 3 GB/min constantes e depois executa validação funcional de 15 min. Sem sobreposição, qual tempo total em minutos?",
    [
      [
        "23",
        "24/3+15=23 min."
      ],
      [
        "8",
        "Omitiu validação."
      ],
      [
        "15",
        "Omitiu transferência."
      ],
      [
        "39",
        "Confunde volume com minutos."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Trigonometria",
    "Uma escada idealizada de 20 m apoia-se em parede perpendicular ao chão. O pé dista 12 m da parede e a altura é 16 m. Qual seno do ângulo entre escada e chão?",
    [
      [
        "4/5",
        "Cateto oposto/hipotenusa=16/20=4/5."
      ],
      [
        "3/5",
        "É o cosseno."
      ],
      [
        "4/3",
        "É a tangente."
      ],
      [
        "5/4",
        "Inverte o seno."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Polinômios",
    "Qual resto da divisão de P(x)=x²+4x+2 por x−5?",
    [
      [
        "47",
        "Teorema do resto: P(5)=47."
      ],
      [
        "25",
        "Omitiu os demais termos."
      ],
      [
        "22",
        "Omitiu x²."
      ],
      [
        "0",
        "O divisor não é fator porque P(a) não é zero."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares",
    "Qual determinante da matriz 2×2 com primeira linha (7, 2) e segunda linha (3, 8)?",
    [
      [
        "50",
        "Produto da diagonal principal menos secundária: 7×8−2×3."
      ],
      [
        "62",
        "Somou as diagonais."
      ],
      [
        "56",
        "Omitiu a diagonal secundária."
      ],
      [
        "-50",
        "Inverteu a subtração."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Geometria analítica",
    "Uma reta passa pelos pontos (1, 2) e (9, 18). Qual coeficiente angular?",
    [
      [
        "2",
        "((18)−2)/((9)−1)=16/8=2."
      ],
      [
        "0.5",
        "Inverteu a razão."
      ],
      [
        "16",
        "É a variação vertical, não a razão."
      ],
      [
        "8",
        "É a variação horizontal."
      ]
    ]
  ],
  [
    "DHCP e DORA",
    "Um DHCPv4 concede endereço por 40 horas. Sem opções de tempos diferentes dos padrões RFC 2131, após quantas horas da concessão ocorre T2?",
    [
      [
        "35",
        "T2=0,875×40=35 h."
      ],
      [
        "20",
        "T1 padrão, não T2."
      ],
      [
        "40",
        "É a duração total da concessão."
      ],
      [
        "10",
        "25% não é o T2 padrão."
      ]
    ]
  ],
  [
    "Roteamento · Rota mais específica, rotas estáticas e OSPF",
    "Uma tabela contém 10.0.0.0/24 via A, 10.0.0.32/27 via B e 10.0.0.0/0 via C. Destino 10.0.0.33. Qual prefixo correspondente vence?",
    [
      [
        "/27",
        "O destino está entre .32 e .63; /27 é mais específico que /24."
      ],
      [
        "/24",
        "Corresponde, mas é menos específico."
      ],
      [
        "/0",
        "Rota padrão é menos específica."
      ],
      [
        "/28",
        "Não existe entrada com esse prefixo na tabela."
      ]
    ]
  ],
  [
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "Um conjunto RAID 6 tem 9 discos ativos de 4 TB e um disco adicional de reserva, também de 4 TB. Sem overhead, qual capacidade útil em TB?",
    [
      [
        "28",
        "9 discos ativos menos dois equivalentes de paridade: (9−2)×4=28 TB."
      ],
      [
        "32",
        "Calcula como se houvesse somente uma paridade."
      ],
      [
        "36",
        "Ignora a paridade."
      ],
      [
        "40",
        "Soma também a reserva, sem descontar paridade."
      ]
    ]
  ],
  [
    "Memória · Memória virtual, páginas e page fault",
    "Um espaço de memória ocupa 11 páginas completas de 80 KiB. Qual tamanho total em KiB?",
    [
      [
        "880",
        "11×80=880 KiB."
      ],
      [
        "80",
        "Considera somente uma página."
      ],
      [
        "11",
        "Confunde quantidade de páginas com tamanho."
      ],
      [
        "901120",
        "Expressa o total em bytes, não KiB."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Arquitetura de computadores: CPU, registradores, cache e RAM",
    "Em um modelo simplificado, 85% dos acessos custam 2 ns e os restantes custam 50 ns no total. Qual latência média em ns?",
    [
      [
        "9.2",
        "Média ponderada: (85×2+15×50)/100=9.2 ns."
      ],
      [
        "2",
        "Considera somente acertos."
      ],
      [
        "50",
        "Considera somente faltas."
      ],
      [
        "26",
        "Média simples presume probabilidades iguais."
      ]
    ]
  ],
  [
    "Virtualização · Hipervisor, vCPU, memória e migração P2V",
    "Um host dispõe de 100 GiB de RAM. Reserva 8 GiB para hipervisor; cada VM exige reserva integral de 6 GiB. Sem overcommit, qual máximo de VMs por RAM?",
    [
      [
        "15",
        "Parte inteira de (100−8)/6: 15."
      ],
      [
        "16",
        "Essa VM excede a memória restante."
      ],
      [
        "14",
        "Ainda caberia pelo menos mais uma VM."
      ],
      [
        "92",
        "É memória disponível em GiB, não número de VMs."
      ]
    ]
  ],
  [
    "Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua",
    "Em uma janela, 5000 requisições válidas tiveram 4975 sucessos. Qual SLI de sucesso percentual observado?",
    [
      [
        "99.5",
        "4975/5000×100=99,5%."
      ],
      [
        "0.5",
        "É percentual de falhas."
      ],
      [
        "100",
        "Ignora as falhas observadas."
      ],
      [
        "95",
        "Não corresponde à divisão."
      ]
    ]
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "Uma restauração transfere 30 GB a 3 GB/min constantes e depois executa validação funcional de 15 min. Sem sobreposição, qual tempo total em minutos?",
    [
      [
        "25",
        "30/3+15=25 min."
      ],
      [
        "10",
        "Omitiu validação."
      ],
      [
        "15",
        "Omitiu transferência."
      ],
      [
        "45",
        "Confunde volume com minutos."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Trigonometria",
    "Uma escada idealizada de 25 m apoia-se em parede perpendicular ao chão. O pé dista 15 m da parede e a altura é 20 m. Qual seno do ângulo entre escada e chão?",
    [
      [
        "4/5",
        "Cateto oposto/hipotenusa=20/25=4/5."
      ],
      [
        "3/5",
        "É o cosseno."
      ],
      [
        "4/3",
        "É a tangente."
      ],
      [
        "5/4",
        "Inverte o seno."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Polinômios",
    "Qual resto da divisão de P(x)=x²+5x+2 por x−6?",
    [
      [
        "68",
        "Teorema do resto: P(6)=68."
      ],
      [
        "36",
        "Omitiu os demais termos."
      ],
      [
        "32",
        "Omitiu x²."
      ],
      [
        "0",
        "O divisor não é fator porque P(a) não é zero."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares",
    "Qual determinante da matriz 2×2 com primeira linha (8, 2) e segunda linha (3, 9)?",
    [
      [
        "66",
        "Produto da diagonal principal menos secundária: 8×9−2×3."
      ],
      [
        "78",
        "Somou as diagonais."
      ],
      [
        "72",
        "Omitiu a diagonal secundária."
      ],
      [
        "-66",
        "Inverteu a subtração."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Geometria analítica",
    "Uma reta passa pelos pontos (1, 2) e (10, 20). Qual coeficiente angular?",
    [
      [
        "2",
        "((20)−2)/((10)−1)=18/9=2."
      ],
      [
        "0.5",
        "Inverteu a razão."
      ],
      [
        "18",
        "É a variação vertical, não a razão."
      ],
      [
        "9",
        "É a variação horizontal."
      ]
    ]
  ]
]

def build():
    rows=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,31000+i)
        q["source"]=SOURCE
        rows.append((topic,q))
    assert len(rows)==len({q["statement"] for _,q in rows})==68
    return rows
