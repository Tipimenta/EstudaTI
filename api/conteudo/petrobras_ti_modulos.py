"""Módulos autorais para a preparação de nível superior — referência Petrobras 2021.

O programa de 2021 serve exclusivamente como referência histórica; os textos,
exemplos e exercícios são originais. Os tópicos comuns já existentes permanecem
em seus IDs originais. Estes módulos aprofundam assuntos adicionais.
"""

EN = "Língua Inglesa"
RL = "Raciocínio Lógico"
REDES = "Redes de Computadores"
SO = "Sistemas Operacionais e Virtualização"
GESTAO = "Governança e Gestão de TI"
SEG = "Segurança da Informação"
BD = "Banco de Dados e SQL"
ENG = "Engenharia de Software"

# subject, title, theory, example, pitfall, true item + explanation,
# false item + explanation, case prompt, correct option, distractors
MODULES = [
    (EN, "Leitura estratégica: ideia central, propósito e inferência",
     """Em questões de compreensão, primeiro identifique quem escreve, para quem e com qual finalidade. O título e as primeiras frases ajudam a prever o tema, mas a ideia central é o argumento que organiza o texto inteiro. Skimming é a leitura global; scanning é buscar uma informação localizada, como um prazo ou nome. Não traduza cada palavra: conecte sujeito, verbo e complementos. Uma inferência é uma conclusão sustentada pelas pistas do texto, não uma opinião pessoal.
     
     Compare fact (fato apresentado), opinion (avaliação) e evidence (evidência). Modalidades como may e might indicam possibilidade, enquanto must pode indicar obrigação ou dedução forte conforme contexto. Cuidado com enunciados que transformam uma afirmação limitada em regra universal.""",
     """Texto autoral: "The IT team tested a new backup strategy. Although the initial costs increased, recovery times fell significantly. The company will keep the strategy while monitoring its effectiveness." A finalidade é informar resultados e decisão. A redução do tempo sustenta a manutenção da estratégia, mas o texto não diz que todos os riscos desapareceram. Although sinaliza contraste entre custo e benefício.""",
     "Palavras como only, always e never restringem ou absolutizam o significado; não as acrescente quando o texto diz some, often ou may.",
     "No texto da aula, a empresa pretende manter a estratégia enquanto acompanha sua eficácia.", "Will keep ... while monitoring expressa exatamente essa decisão.",
     "O texto informa que a adoção da estratégia eliminou todos os riscos de perda de dados.", "O texto só relata menor tempo de recuperação e acompanhamento; não garante eliminação de riscos.",
     "Qual é a melhor síntese do texto da aula?", "A estratégia melhorou a recuperação, apesar do aumento inicial de custos.", ["A empresa decidiu abandonar o backup.", "A equipe demonstrou que não existe risco residual.", "O custo inicial caiu e o tempo de recuperação aumentou."]),
    (EN, "Cognatos, falsos cognatos e vocabulário técnico",
     """Cognatos ajudam a reconhecer palavras parecidas com o português, como information, system e process. Falsos cognatos exigem contexto: actually = na verdade; eventually = finalmente, depois de algum tempo; currently = atualmente; pretend = fingir; sensible = sensato; sensitive = sensível. Não existe uma tradução única válida em toda frase.
     
     Em relatórios de TI, outage significa indisponibilidade, downtime é o período indisponível, issue é problema/questão, patch é uma correção, delay é atraso, deployment é implantação, breach é violação, reliable é confiável e accurate é preciso. Use prefixos e sufixos: unreliable = não confiável; misconfiguration = configuração incorreta; availability = disponibilidade; preventable = evitável.""",
     """Texto: "The service is currently unavailable. The engineers actually found a misconfiguration, not a hardware failure. The system eventually recovered after a patch." Tradução funcional: o serviço está indisponível neste momento; na verdade encontraram configuração incorreta; o sistema acabou se recuperando após uma correção. Não se afirma que a falha foi física.""",
     "Eventually não equivale automaticamente a eventualmente; no texto, descreve um resultado ocorrido após certo tempo.",
     "Currently unavailable indica indisponibilidade no momento referido.", "Currently significa atualmente ou no momento.",
     "A expressão actually found equivale a encontraram atualmente.", "Actually introduz esclarecimento: na verdade encontraram.",
     "No contexto, o que causou a indisponibilidade?", "Uma configuração incorreta.", ["Um defeito de hardware confirmado.", "Um relatório sensível.", "Uma implantação futura não iniciada."]),
    (EN, "Pronomes, referência, conectores e relações textuais",
     """Pronomes substituem referentes para evitar repetição. It normalmente retoma algo singular/inanimado, they retoma pessoas ou plural, this/that podem retomar uma ideia inteira. Which pode introduzir explicação ou especificação; who refere-se a pessoas; whose indica posse. Encontre o antecedente por sentido e concordância, não apenas pela palavra mais próxima.
     
     Conectores orientam a relação: however, nevertheless e although sinalizam contraste; therefore, thus e consequently mostram conclusão; because explica causa; since pode ser causa ou tempo; unless introduz exceção/condição negativa; whereas contrasta. In addition acrescenta informação e for instance oferece exemplo.""",
     """Texto: "The database was replicated to a second site. However, it remained vulnerable to accidental deletion because both copies were updated immediately. Therefore, the team retained isolated backups." It retoma database. However contrasta replicação com risco residual. Because explica o risco; therefore introduz a decisão de manter backup isolado.""",
     "Replicação e backup não são equivalentes. A tradução precisa preservar a oposição marcada por however.",
     "No texto, therefore liga a identificação do risco à decisão de manter cópias isoladas.", "É um conector de consequência ou conclusão.",
     "However introduz uma justificativa causal equivalente a because.", "However marca contraste; because apresenta causa.",
     "A que se refere it em 'it remained vulnerable'?", "Ao banco de dados.", ["Ao segundo local físico necessariamente.", "À equipe de TI.", "Às cópias isoladas, que ainda não haviam sido citadas."]),
    (EN, "Tempos verbais e aspecto: presente, passado e perfect",
     """Simple present descreve rotina, estado e fatos gerais; simple past situa uma ação concluída no passado. Present continuous indica ação em andamento ou situação temporária. Present perfect (have/has + particípio) conecta evento anterior ao presente, sem exigir momento passado específico. Past perfect (had + particípio) estabelece anterioridade a outro evento passado. Since indica ponto inicial; for, duração; already e yet frequentemente relacionam uma ação a uma expectativa temporal.
     
     Em relatórios, observe marcadores de tempo e não confunda o tempo do relatório com o tempo da ocorrência.""",
     """Texto: "The team deploys patches every month. It deployed an emergency fix yesterday and has monitored the service since then. Before the fix was applied, performance had degraded." Deploys é rotina; deployed é fato ocorrido ontem; has monitored conecta ontem ao presente; had degraded antecede a correção.""",
     "Present perfect não é tradução mecânica do pretérito perfeito composto em português. O importante é a relação temporal.",
     "Has monitored since then indica monitoramento iniciado anteriormente e conectado ao presente.", "A estrutura present perfect com since estabelece essa conexão.",
     "The team deploys patches every month descreve exclusivamente uma ação terminada ontem.", "Simple present e every month indicam rotina.",
     "Qual expressão indica anterioridade a outra ação passada?", "Had degraded.", ["Deploys.", "Has monitored.", "Every month."]),
    (EN, "Voz passiva, modais, condições e negação",
     """A passiva é formada, em geral, por be + particípio: 'the data were encrypted'. O foco está no paciente da ação; o agente pode aparecer após by. Em textos técnicos, must exprime obrigação ou dedução, should sugere recomendação, can capacidade/possibilidade, may permissão ou possibilidade, might possibilidade menos assertiva. Must not proíbe; do not have to indica ausência de obrigação.
     
     Nas condicionais, if pode estabelecer requisito: 'If the link fails, the system switches routes'. Unless significa a menos que. Some, all, no e not all têm escopos diferentes: 'not all users' não significa 'no users'.""",
     """Texto: "Backups must be verified before restoration. Administrators may use the secondary site if the primary site becomes unavailable. Not all applications support automatic failover." A verificação é obrigatória, o segundo local é uma possibilidade condicionada e parte das aplicações pode não fazer failover automático.""",
     "Um verbo modal pode mudar totalmente a força da afirmação: may não é must. Not all não equivale a none.",
     "No texto, must be verified indica obrigação e está na voz passiva.", "Must indica exigência e be verified concentra o foco nos backups.",
     "Not all applications support automatic failover implica que nenhuma aplicação suporta failover automático.", "A negação afeta a universalidade, não todas as aplicações individualmente.",
     "Qual frase é compatível com o texto?", "O local secundário pode ser usado se o principal ficar indisponível.", ["O uso do local secundário é sempre proibido.", "Toda aplicação suporta failover automático.", "Verificar backups é apenas um ato opcional."]),
    (EN, "Estrutura de frases, grupos nominais e comparação",
     """Localize o núcleo do sujeito e o verbo principal antes de interpretar frases longas. Em 'the security policy review committee', o núcleo é committee; os termos anteriores qualificam o tipo de comitê. Adjetivos e substantivos em função modificadora costumam anteceder o núcleo. Relative clauses acrescentam informação: 'servers that handle requests' especifica quais servidores.
     
     Comparativos usam -er ou more: faster, more reliable. Less indica menor grau; fewer se usa geralmente com contáveis. Such as apresenta exemplos; rather than contrapõe alternativas. A presença de a/an ou the influencia especificidade. Em prova, reescritas devem preservar referentes, grau de comparação e condição.""",
     """Texto: "The revised access control policy requires administrators to use fewer privileged accounts. Servers that process confidential records must be monitored more frequently than public web servers." O núcleo de access control policy é policy. Fewer accounts significa menor quantidade de contas; more frequently compara frequência entre classes de servidores.""",
     "Não transforme comparação relativa em conclusão absoluta. More frequently than não informa a periodicidade exata.",
     "No texto, a frequência de monitoramento dos servidores com registros confidenciais é maior que a dos servidores web públicos.", "O comparativo more frequently than sustenta a comparação.",
     "Fewer privileged accounts indica a necessidade de aumentar o número de contas privilegiadas.", "Fewer indica quantidade menor de elementos contáveis.",
     "Qual o núcleo do grupo nominal access control policy?", "Policy.", ["Access.", "Control.", "Administrators."]),
    (EN, "Interpretação aplicada: segurança, disponibilidade e relatórios",
     """Leia como um analista: identifique evento, impacto, medida adotada e situação residual. Em incident reports, expressões como due to, as a result, in order to e despite distinguem causa, consequência, propósito e concessão. Declarações sobre quantidade ou frequência devem ser lidas literalmente: at least, at most, approximately, up to. Um texto pode apresentar uma recomendação e uma ressalva no mesmo parágrafo.
     
     Estratégia de item certo/errado: procure a frase que sustenta a afirmação, compare os sujeitos e as condições, verifique mudanças de intensidade (some/all) e só depois marque. Não use conhecimento técnico externo para substituir o texto quando a questão pede 'according to the passage'.""",
     """Texto: "During a scheduled maintenance window, the monitoring system reported an increase in latency. No customer data were lost, but some requests timed out. To reduce the impact of future maintenance, the team plans to stagger updates across availability zones. The change has not yet been tested under peak load." O texto distingue perda de dados de timeout e informa que a mudança ainda não foi testada em carga máxima.""",
     "Plans to não equivale a has completed. No customer data were lost não significa ausência de qualquer impacto.",
     "Algumas requisições atingiram o limite de tempo, embora não tenha ocorrido perda de dados de clientes.", "O texto afirma as duas informações explicitamente.",
     "A nova estratégia já foi validada sob carga máxima.", "Has not yet been tested under peak load nega o teste concluído.",
     "Qual ponto ainda exige comprovação?", "O comportamento da estratégia sob carga máxima.", ["A ocorrência de perda de todos os dados.", "A existência da janela de manutenção.", "A identificação de aumento de latência."]),
    (REDES, "QoS, serviços de rede e protocolos corporativos",
     """Qualidade de serviço classifica fluxos, marca pacotes, organiza filas e administra congestionamento; DSCP é uma marcação no cabeçalho IP, não garantia automática de entrega. Policing aplica limite e pode descartar/remarcar; shaping usa filas para suavizar a taxa. Em voz, latência, jitter e perda importam; transferências toleram espera maior.
     
     Compare serviços: DNS resolve nomes; DHCP entrega configuração; LDAP consulta diretórios; SMTP envia/encaminha e-mail; FTP transfere arquivos (tradicionalmente sem criptografia); SSH fornece sessão segura; Telnet tradicional não cifra; SNMP monitora e gerencia, preferindo v3 com autenticação e privacidade quando configurado; NAT traduz endereços e/ou portas; IPsec protege tráfego na camada de rede. NFS compartilha sistemas de arquivos e SMB/CIFS permite compartilhamento em ambientes Windows e interoperáveis. IPv6 usa 128 bits e Neighbor Discovery, não ARP.""",
     "Em uma unidade com voz IP e transferência de backups disputando a WAN, classifique voz conforme política, limite tráfego de backup, confira filas e monitore perda/jitter. Se usuários não localizam arquivos por nome, investigue DNS e conectividade antes de culpar QoS.",
     "QoS não cria largura de banda. LDAP não é necessariamente criptografado; configure proteção adequada. NAT não substitui firewall.",
     "Shaping pode introduzir espera para reduzir picos de taxa.", "O tráfego pode aguardar em fila e sair a uma taxa compatível com a política.",
     "Marcar DSCP garante, sem configuração nos equipamentos, a prioridade em todos os enlaces.", "Cada domínio precisa interpretar e aplicar a política; a marcação sozinha não garante prioridade.",
     "Um backup satura a WAN e prejudica voz. Qual intervenção faz sentido?", "Classificar e priorizar voz, limitar backup e medir jitter e perda.", ["Trocar LDAP por SMTP.", "Alterar apenas o endereço MAC dos telefones.", "Usar Telnet como mecanismo de prioridade."]),
    (SO, "Serviços UNIX/Linux: Apache, compartilhamento e scripts",
     """Em Linux, identifique primeiro a camada que falha: serviço, socket, firewall, rota, resolução, permissões ou autenticação. Apache usa configuração de virtual hosts para atender nomes/portas diferentes; TLS requer certificados e chave apropriados. NFS usa exportações de diretórios e regras de acesso; Samba implementa compartilhamento SMB; NIS é sistema histórico de distribuição de informações, não substituto moderno seguro de diretórios. Integração com Windows pode envolver DNS, Kerberos, LDAP e mapeamento de identidades.
     
     Serviços TCP/IP, DHCP, DNS e impressão têm unidades/configurações próprias por distribuição. Bash automatiza operações: variáveis, condicionais, códigos de saída, loops e redirecionamento. Verifique a saída com logs e evite armazenar segredos diretamente em scripts. Com systemctl e journalctl verifique serviço e eventos; ss lista sockets quando disponível.""",
     "O site responde localmente mas não de outro computador. Confira se Apache escuta no endereço/porta esperados, resolução de nome, rota e firewall; teste o host virtual e revise logs. Um compartilhamento SMB negado exige distinguir permissões do compartilhamento, do sistema de arquivos e identidade do usuário.",
     "Serviço ativo não garante acesso externo; permissões de compartilhamento não anulam as do sistema de arquivos.",
     "Um serviço ativo pode permanecer inacessível se escutar apenas no loopback.", "O loopback aceita conexões locais, não de outras máquinas pela interface de rede.",
     "NFS e SMB são necessariamente a mesma implementação de protocolo de compartilhamento.", "São protocolos distintos e podem ser implementados e integrados de modos diferentes.",
     "Qual ordem ajuda a localizar um site interno indisponível?", "Verificar processo, socket, rede/firewall e logs antes de alterar configurações.", ["Reinstalar todos os clientes imediatamente.", "Desativar toda autenticação permanentemente.", "Alterar a senha do usuário sem investigar conectividade."]),
    (SO, "Windows corporativo: AD, IIS, RDS, impressão e administração",
     """Active Directory Domain Services organiza objetos, autenticação e políticas; DNS com registros SRV localiza controladores de domínio. Kerberos depende de sincronização de relógio, identidade do serviço e resolução adequadas. IIS publica aplicações e sites com bindings de endereço, porta e host; pools de aplicações isolam processos. Remote Desktop Services (RDS) fornece sessões ou aplicações remotas, não se confunde com compartilhamento de arquivos.
     
     Acesso SMB depende de permissões de compartilhamento e NTFS; em acesso remoto aplica-se a interseção efetiva, considerando grupos e regras explícitas. Serviços de impressão usam spooler, filas, drivers e permissões. PowerShell oferece objetos, pipeline e automação administrativa. Integração UNIX usa protocolos interoperáveis e mapeamento de identidade. Windows 10 era referência histórica; examine o conceito sem assumir seu ciclo de suporte atual.""",
     "Usuário consegue logar no domínio, mas não abrir uma pasta: valide DNS, resolução do caminho UNC, conexão SMB, identidade/grupos, ACL de compartilhamento e ACL NTFS. Se ambos permitem apenas leitura, uma configuração de alteração em uma camada não assegura escrita.",
     "IIS não é controlador de domínio. RDS não é SMB. A restringência de uma ACL não desaparece porque outra é permissiva.",
     "Registros SRV no DNS são usados na localização de serviços do domínio.", "Clientes AD consultam registros de localização de serviço.",
     "Permitir escrita no compartilhamento SMB sempre supera uma negação ou restrição efetiva de escrita no NTFS.", "O acesso efetivo remoto depende das duas camadas.",
     "Um site IIS responde com host incorreto na mesma porta. O que verificar?", "Bindings e configuração do site correspondente.", ["O algoritmo de escalonamento de impressão.", "A versão de RAID do switch.", "O nome da fila de RDS somente."]),
    (GESTAO, "Projetos: EAP, rede de precedência e caminho crítico",
     """A abertura formaliza objetivo, patrocinador e autoridade; escopo define entregas e exclusões. EAP/WBS decompõe entregas em pacotes gerenciáveis; não é calendário. No cronograma, dependências e duração formam rede. Caminho crítico é o caminho de maior duração na rede sob as premissas definidas; determina a menor duração do projeto. Calcule início/término cedo no avanço, tarde no retorno e folga total = início tarde – início cedo. Controle mudanças e compare desempenho com linha de base; encerramento inclui aceite, lições aprendidas e transição.
     
     No ciclo de vida de sistemas, requisitos verificáveis orientam projeto lógico/físico, implementação e teste. A gestão planeja e monitora o projeto; não substitui análise de requisitos. Replanejamento pode alterar o caminho crítico.""",
     "A dura 3 dias. B (4) e C (2) começam depois de A. D (2) requer B e C. Caminhos A-B-D = 9 dias, A-C-D = 7 dias. O caminho crítico é A-B-D; C tem 2 dias de folga total, se as premissas permanecerem.",
     "Caminho crítico não é o caminho de menor duração. Uma atividade não crítica pode se tornar crítica após atraso.",
     "No exemplo, a menor duração do projeto é nove dias.", "A dependência de D exige aguardar B, que termina no dia 7.",
     "C é necessariamente crítica porque depende da atividade A.", "A ramificação A-C-D é dois dias menor no cenário.",
     "Qual é a folga total de C no exemplo?", "Dois dias.", ["Zero dia.", "Quatro dias.", "Nove dias."]),
    (SEG, "Operação de segurança: SIEM, EDR, DLP, CASB e WAF",
     """Firewall filtra conexões conforme regras; proxy intermedeia tráfego. IDS detecta e alerta; IPS pode bloquear quando em linha. SIEM centraliza eventos, normaliza e correlaciona sinais; EDR observa endpoints e pode apoiar contenção e investigação. DLP procura evitar vazamento segundo políticas de conteúdo/contexto; CASB intermedia ou controla uso de serviços de nuvem conforme modelo; WAF protege aplicações HTTP, não toda a infraestrutura; antivírus identifica e bloqueia códigos maliciosos conforme suas capacidades.
     
     Gestão de vulnerabilidades envolve inventário, identificação, priorização por risco/exposição, tratamento, validação e exceções. Monitoração e backup testado apoiam detecção e recuperação. Ransomware pode causar extorsão e indisponibilidade; worm se propaga autonomamente; trojan disfarça finalidade; rootkit busca ocultar atividade. Use defesa em profundidade; nenhuma ferramenta isolada resolve todos os problemas.""",
     "SIEM correlaciona autenticações incomuns com alertas EDR; a equipe investiga, aciona resposta e verifica escopo. Política DLP reduz transferência indevida de dados e WAF ajuda contra padrões maliciosos HTTP. Cada controle tem cobertura distinta.",
     "SIEM não substitui EDR, nem garante bloqueio por si só. WAF não elimina vulnerabilidades no código.",
     "EDR fornece telemetria de endpoints e pode apoiar ações de contenção.", "A ferramenta atua na camada de dispositivos e auxilia detecção/resposta.",
     "Um WAF substitui todos os mecanismos de defesa de rede e correção de código.", "Sua atuação focaliza aplicações HTTP; outros controles permanecem necessários.",
     "Que ferramenta é mais adequada para correlacionar logs de múltiplas fontes?", "SIEM.", ["DHCP.", "RAID.", "NFS."]),
    (SEG, "Segurança de aplicações: ameaças web e testes seguros",
     """SQL injection ocorre quando dados não confiáveis alteram a estrutura de uma consulta; consultas parametrizadas separam dados de código. XSS envolve execução de conteúdo não confiável no navegador; codificação de saída por contexto e controles complementares mitigam. CSRF explora requisições efetuadas com credenciais já presentes no navegador; proteções incluem tokens e políticas de cookies apropriadas. Path traversal tenta acessar arquivos fora do escopo autorizado; valide caminhos e restringa permissões. DDoS busca indisponibilidade por carga; combine mitigação de tráfego, capacidade e proteção de serviços.
     
     SAST examina código/artefatos sem executar a aplicação; DAST observa a aplicação em execução externamente; IAST usa instrumentação durante execução. São complementares, com limitações e falsos positivos. Testes de segurança e pentest precisam escopo e autorização explícitos. Corrija a causa e valide a correção, não apenas o alerta.""",
     "Durante revisão de um sistema interno, descubra que filtros são concatenados a SQL. Use parâmetros nativos, restrinja privilégios do usuário do banco e faça teste autorizado de regressão. Para XSS, trate os contextos de texto, atributos e scripts conforme o mecanismo de renderização.",
     "Escapar HTML não é proteção geral contra SQL injection. SAST não garante ausência de falhas em execução.",
     "DAST examina o comportamento de uma aplicação em execução.", "O teste dinâmico observa a aplicação em funcionamento.",
     "Consultas parametrizadas destinam-se a corrigir CSRF no navegador.", "O mecanismo separa código e dados no SQL; CSRF exige outros controles.",
     "Qual controle trata diretamente a concatenação insegura de entrada em SQL?", "Parâmetros de consulta e privilégios mínimos.", ["Aumentar o tamanho do cache de navegador.", "Instalar apenas um servidor DNS adicional.", "Usar RAID de forma exclusiva."]),
    (SEG, "Identidade corporativa: RBAC, ABAC, SSO, MFA, VPN e MDM",
     """Autenticação verifica identidade; autorização decide ações; auditoria registra evidências. RBAC concede permissões por papéis; ABAC avalia atributos de usuário, recurso, ação e ambiente. SSO permite reutilizar uma sessão/identidade federada entre serviços; MFA combina fatores distintos (conhecimento, posse, inerência). Duas senhas não constituem dois fatores. VPN estabelece túnel protegido conforme o protocolo e configuração, mas não torna todo dispositivo confiável.
     
     MDM aplica políticas a dispositivos móveis gerenciados, pode exigir configurações de segurança e lidar com perda/roubo conforme política. Gerencie ciclo de vida de acessos, segregação de funções, privilégio mínimo e revisão periódica. Não confunda autenticação com autorização.""",
     "Uma aplicação permite que médicos acessem registros somente se estiverem em papel autorizado e vinculados ao atendimento, com equipamento conforme política. Papéis podem estabelecer base RBAC, enquanto vínculo, dispositivo e contexto são atributos ABAC. MFA protege o login e logs ajudam auditoria.",
     "SSO não implica MFA. VPN não concede automaticamente privilégio administrativo. MDM não substitui controle de autorização na aplicação.",
     "ABAC pode condicionar decisão a atributos do recurso e do contexto.", "O modelo avalia atributos além de um papel isolado.",
     "SSO, por definição, exige dois fatores distintos em todo login.", "SSO descreve reutilização de autenticação; MFA é mecanismo separado.",
     "Qual política melhor representa ABAC?", "Permitir acesso quando papel, vínculo e contexto atendem aos requisitos.", ["Conceder permissão integral a toda conta autenticada.", "Usar apenas o nome de usuário como senha.", "Eliminar toda auditoria após ativar VPN."]),
    (SO, "Storage NAS/SAN, virtualização de rede e armazenamento",
     """NAS disponibiliza arquivos por protocolos como SMB/NFS; SAN oferece acesso a blocos por tecnologias como Fibre Channel ou iSCSI. O host pode aplicar seu sistema de arquivos sobre um volume em blocos. DAS conecta armazenamento diretamente. Virtualização de armazenamento abstrai volumes físicos; thin provisioning aloca capacidade sob demanda, exigindo monitoramento. Snapshot representa estado em um momento, mas não é backup independente por definição.
     
     Virtualização de computação usa hipervisores ou isolamento de processos, conforme modelo; virtualização de rede cria switches e segmentos lógicos independentes de parte da topologia física. Sistemas de arquivos distribuídos distribuem dados/metadata entre nós segundo arquitetura. Replicação, multipath, redundância e backup tratam riscos diferentes.""",
     "Um cluster de virtualização usa volumes SAN e caminhos redundantes. As estações acessam documentos por SMB em NAS. Se uma política de thin provisioning permite volumes lógicos maiores que a capacidade física, monitore uso real e planeje expansão.",
     "NAS e SAN diferem pelo modelo de acesso, não por serem obrigatoriamente locais ou remotos. Snapshot pode compartilhar a falha do storage original.",
     "Um volume SAN pode apresentar armazenamento em blocos ao host.", "O host pode gerenciar a camada de sistema de arquivos sobre o dispositivo em blocos.",
     "Um snapshot no mesmo storage sempre substitui backup isolado.", "O snapshot pode depender do mesmo domínio de falha.",
     "Qual modelo serve tipicamente arquivos diretamente por SMB?", "NAS.", ["SAN exclusivamente por Fibre Channel.", "CPU cache.", "VLAN sem serviço de armazenamento."]),
    (SO, "Concorrência, paralelismo, clusters, grids e desempenho",
     """Concorrência trata múltiplas tarefas em progresso; paralelismo implica execução simultânea. Um único núcleo pode alternar tarefas concorrentes, mas não necessariamente executá-las em paralelo. Computação distribuída usa nós comunicando-se pela rede, com latência e falhas parciais. Cluster agrupa nós frequentemente sob administração comum; grid agrega recursos distribuídos, muitas vezes heterogêneos. Balanceamento de carga distribui requisições conforme política, saúde e capacidade.
     
     Avaliação usa throughput (trabalho por tempo), latência, percentis, utilização e saturação. Lei de Amdahl: speedup = 1/((1-p)+p/n), onde p é a fração paralelizável e n a quantidade de unidades. Se parte serial dominar, adicionar unidades oferece ganho limitado. Replicação e balanceamento não garantem disponibilidade sem tratar dependências e falhas comuns.""",
     "Se 80% do trabalho é paralelizável e há 4 unidades ideais, speedup = 1/(0,2+0,8/4)=2,5. Mesmo com infinitas unidades, a parte serial limita o ganho a 5 vezes. Compare latência p95 e throughput sob carga, não apenas média de CPU.",
     "Concorrência e paralelismo não são sinônimos. Alta disponibilidade não é a mesma métrica que desempenho.",
     "No exemplo ideal, o ganho calculado com quatro unidades é 2,5 vezes.", "O denominador 0,2+0,2 é 0,4; seu inverso é 2,5.",
     "Um único núcleo nunca pode executar tarefas concorrentes.", "Escalonamento e alternância podem produzir concorrência sem simultaneidade.",
     "Qual indicador revela a latência abaixo da qual ficam aproximadamente 95% das observações?", "Percentil 95.", ["Capacidade total do disco.", "Quantidade de usuários cadastrados.", "Número de políticas de domínio."]),
    (SO, "Contêineres, microsserviços, DevOps e infraestrutura como código",
     """Contêiner combina imagem com isolamento de processos e recursos; geralmente compartilha o kernel do host. VMs usam sistemas convidados sobre hipervisor. Imagens descrevem camadas e dependências; volumes preservam dados conforme ciclo definido. Orquestração automatiza agendamento, saúde, escalabilidade e configuração de serviços, mas não resolve automaticamente falhas de projeto.
     
     Microsserviços separam capacidades com interfaces e implantação independente, impondo complexidade de rede, observabilidade, consistência e segurança. DevOps integra desenvolvimento e operação com feedback, automação, observabilidade e entrega controlada. CI integra/testa alterações; CD automatiza entrega ou implantação conforme política. IaC descreve infraestrutura em código versionado e revisável; reconciliação e plano de mudanças ajudam identificar drift.""",
     "Uma API em contêiner tem banco fora do ciclo do contêiner. A pipeline testa imagem, verifica dependências, implanta em ambiente de teste e mede saúde antes do rollout. Se a API falha, faça rollback da aplicação e avalie compatibilidade de migrações do banco.",
     "Contêiner não equivale a VM completa. IaC não significa que qualquer mudança pode ser aplicada sem revisão.",
     "Imagens de contêiner e volumes possuem funções distintas na persistência.", "Imagem descreve ambiente; volumes podem preservar estado independentemente de instâncias.",
     "Adotar microsserviços elimina latência de comunicação e necessidade de observabilidade.", "Distribuição acrescenta dependências e necessidade de medir comportamento.",
     "Qual prática reduz drift e permite revisão da configuração de infraestrutura?", "Infraestrutura como código versionada com plano revisado.", ["Configurar tudo manualmente sem documentação.", "Excluir logs de todas as implantações.", "Usar somente um arquivo local sem revisão."]),
    (SO, "Nuvem: disponibilidade, identidade e custos",
     """IaaS oferece recursos de infraestrutura; PaaS abstrai parte da operação da plataforma; SaaS fornece aplicação gerenciada. Responsabilidade compartilhada varia conforme serviço: identidade, dados e configuração do cliente continuam relevantes. Regiões são localizações geográficas; zonas são domínios de disponibilidade dentro de regiões, conforme o provedor. Alta disponibilidade reduz interrupções; recuperação de desastres define retomada após eventos graves. Escalabilidade é capacidade de crescer; elasticidade ajusta recursos à demanda.
     
     Contas/subscrições e grupos de recursos organizam cobrança, autorização e governança. Gestão de custos usa tags, orçamento, medição, alertas, dimensionamento e avaliação de egress, armazenamento e compute. Conformidade inclui localização/tratamento dos dados, acesso, evidências e contratos; valide requisitos aplicáveis, não suponha que mover para nuvem resolve tudo.""",
     "Um serviço tem duas instâncias em zonas distintas, mas usa um único banco sem réplica. A aplicação tem tolerância parcial, não disponibilidade integral. Simule falhas, calcule RTO/RPO e observe custo de replicação e transferência de dados.",
     "Autoscaling não equivale a recuperação de desastres. Recursos em mesma zona podem compartilhar falhas.",
     "Separar instâncias em zonas distintas pode reduzir exposição a falhas de uma zona.", "A arquitetura distribui componentes entre domínios de falha, se dependências também forem tratadas.",
     "Todo custo de nuvem corresponde exclusivamente ao tempo de CPU.", "Armazenamento, transferência, requisições e serviços gerenciados podem gerar cobranças.",
     "Qual ação melhora tanto governança de custos quanto identificação de responsáveis?", "Etiquetar recursos por serviço/equipe e acompanhar consumo.", ["Remover todos os limites de orçamento.", "Concentrar toda autorização em uma conta compartilhada.", "Desativar registros de faturamento."]),
    (GESTAO, "ITIL v3 e COBIT 4.1: versões históricas cobradas",
     """O edital histórico cita ITIL v3 e COBIT 4.1 especificamente; não responda automaticamente com terminologia de versões atuais. ITIL v3 estrutura o ciclo de vida em Estratégia, Desenho, Transição, Operação e Melhoria Contínua. Transição envolve mudanças, configuração, validação/testes, liberação e implantação. Operação inclui incidentes, problemas, eventos, cumprimento de requisições e acessos. A finalidade de incidente é restaurar o serviço; problema busca causa e prevenção.
     
     COBIT 4.1 organiza 34 processos em Planejamento e Organização (PO), Aquisição e Implementação (AI), Entrega e Suporte (DS) e Monitoração e Avaliação (ME). DS trata serviços, continuidade, segurança, custos, educação, suporte, configuração, problemas, dados, ambiente físico e operações. COBIT 2019 usa outra arquitetura; ITIL 4 enfatiza sistema de valor e práticas. Não misture rótulos em questões que especificam versão.""",
     "Falha recorrente no DNS: incidente restaura serviço; problemas investigam causa; mudança controlada passa por transição antes da implantação. Um requisito de continuidade em COBIT 4.1 se relaciona à Entrega e Suporte (DS).",
     "EDM/APO/BAI/DSS/MEA não são os quatro domínios do COBIT 4.1. A versão informada é parte do enunciado.",
     "No ITIL v3, Transição de Serviço inclui controle e implantação de mudanças segundo processos definidos.", "Transição prepara serviços novos ou alterados para operação.",
     "COBIT 4.1 utiliza exclusivamente os domínios EDM, APO, BAI, DSS e MEA.", "Esses rótulos pertencem a estrutura posterior, não aos quatro domínios históricos.",
     "Qual domínio do COBIT 4.1 se associa a operações e continuidade?", "Entrega e Suporte (DS).", ["EDM.", "Desenho de Serviço.", "BAI."]),
    (SEG, "Resposta a incidentes, inteligência de ameaças e modelagem STRIDE",
     """A referência histórica NIST SP 800-61 rev. 2 organiza preparação; detecção e análise; contenção, erradicação e recuperação; atividades pós-incidente. Registre evidências, impacto, escopo, responsáveis e decisões; contenção limita dano, erradicação remove causa e recuperação restaura serviços com validação. Inteligência de ameaças transforma dados em conhecimento contextualizado; threat hunting busca indícios proativamente, com hipótese e telemetria.
     
     MITRE ATT&CK organiza táticas (objetivos) e técnicas (como objetivos podem ser alcançados); serve a análise defensiva, detecção e mapeamento de cobertura. STRIDE categoriza spoofing, tampering, repudiation, information disclosure, denial of service e elevation of privilege. Modele fronteiras de confiança e ativos; derive controles e testes autorizados de mitigação. Referências históricas devem ser distinguidas de revisões atuais.""",
     "Alerta de autenticação anômala: preserve registros, verifique se há comprometimento, determine escopo e contenha acesso suspeito segundo procedimento. Em seguida elimine a causa, restaure e monitore. Avalie as fronteiras de confiança do portal; risco de acesso a registros de terceiros exige autorização no servidor.",
     "Hunting não é sinônimo de aguardar alertas. Uma tática do ATT&CK descreve objetivo, não necessariamente uma ação única.",
     "Contenção e erradicação são atividades diferentes na resposta a incidentes.", "Uma limita impacto e propagação; a outra busca remover a origem do comprometimento.",
     "STRIDE é uma linguagem de consultas SQL usada para auditoria de bancos.", "É um método de categorização de ameaças.",
     "Na etapa pós-incidente, qual ação favorece melhoria?", "Registrar lições aprendidas e atualizar controles e procedimentos.", ["Excluir os registros antes da análise.", "Ignorar a causa após o retorno do serviço.", "Assumir que qualquer incidente futuro será idêntico."]),
    (SEG, "Riscos, classificação, continuidade, ISO 27002 e SOX",
     """ISO 31000 orienta princípios, estrutura e processo de gestão de riscos: contexto, identificação, análise, avaliação, tratamento, comunicação, monitoramento e registro. Risco envolve efeito da incerteza nos objetivos. ISO 22301 trata sistema de gestão de continuidade; BIA analisa impactos ao longo do tempo; RTO é objetivo de tempo de recuperação e RPO a perda temporal aceitável de dados. Planos precisam exercícios e melhoria.
     
     ISO/IEC 27002 fornece orientação de controles de segurança; políticas traduzem diretrizes; classificação associa informação a requisitos de tratamento. Criptografia protege conteúdo conforme uso; assinatura digital auxilia integridade e autenticidade; certificados vinculam identidade/chave conforme cadeia de confiança. SOX é legislação dos EUA relacionada à prestação de contas e controles de relatórios financeiros; em TI, controles de acesso, alterações e operações podem sustentar tais objetivos. Não a confunda com lei brasileira geral de proteção de dados.""",
     "Para serviço crítico, BIA aponta impacto grave após 4h. A organização define RTO 2h e RPO 30min. Teste recupera em 3h com perda de 15min: RPO atendido, RTO não. Registre lacuna, risco residual, tratamento e responsável.",
     "RTO e RPO são objetivos, não garantias. ISO 27002 orienta controles; não confunda com certificação de sistema de gestão.",
     "No exemplo, o teste não atende ao RTO, embora alcance o RPO definido.", "3h supera 2h; perda de 15min é menor que 30min.",
     "Classificar informação como confidencial elimina automaticamente o risco de exposição.", "A classificação orienta controles, cuja implementação e eficácia precisam ser verificadas.",
     "Que alternativa representa tratamento efetivo de risco de continuidade?", "Testar restauração, medir resultados e corrigir lacunas identificadas.", ["Apenas declarar RTO sem teste.", "Classificar todos os ativos como públicos.", "Confundir a meta de recuperação com o tempo já obtido."]),
    (SEG, "Segurança em cloud e IoT: modelagem de exposição",
     """Em nuvem, planeje identidade (privilégio mínimo), segmentação, proteção de dados, chaves, logs, configuração e resposta. O provedor cobre responsabilidades conforme contrato/modelo; o cliente mantém responsabilidades por identidades, dados e políticas dentro de seu escopo. Buckets, redes e contas devem ser configurados com acesso mínimo; monitore mudanças.
     
     IoT conecta dispositivos físicos, frequentemente com recursos limitados, firmware e longos ciclos de vida. Inventarie dispositivos, altere credenciais padrão, segmente redes, mantenha atualização suportada, monitore tráfego e planeje descarte seguro. Segurança deve considerar disponibilidade, privacidade e impacto físico, sem pressupor que um aparelho isolado é totalmente invulnerável.""",
     "Sensores de ambiente comunicam com um gateway. Separe a rede de dispositivos da rede administrativa, identifique versões de firmware e use identidade única com proteção de comunicação conforme capacidade. Se um equipamento não aceita atualização, avalie controle compensatório e substituição.",
     "Responsabilidade compartilhada não transfere integralmente a segurança ao provedor. Isolamento não elimina vulnerabilidades do firmware.",
     "Segmentação pode reduzir a superfície de propagação de incidentes em IoT.", "Restringir comunicação reduz caminhos acessíveis, embora não elimine todos os riscos.",
     "Ao migrar dados para SaaS, a organização perde toda responsabilidade por permissões de usuários.", "A configuração de acessos continua sendo responsabilidade relevante do cliente.",
     "Qual medida é apropriada para dispositivos de IoT com credenciais padrão?", "Inventariar, substituir credenciais e aplicar controles de acesso e segmentação.", ["Publicar a administração diretamente na Internet.", "Compartilhar uma única credencial sem revisão.", "Desativar todos os registros de eventos."]),
    (BD, "Independência de dados, triggers, procedures e transações",
     """Independência física permite alterar armazenamento/índices sem mudar esquema lógico percebido; independência lógica busca preservar visões/aplicações diante de alterações do esquema conceitual. Modelo relacional organiza dados em relações e restrições; MER representa entidades, relações e cardinalidades. SQL consulta/manipula dados segundo privilégios e transações.
     
     Trigger executa conforme evento definido no SGBD; procedure encapsula operações invocáveis; diferenças de sintaxe variam entre bancos. Triggers podem assegurar regras/auditoria, mas não substituem constraints declarativas quando adequadas. ACID: atomicidade, consistência, isolamento, durabilidade. Bloqueios controlam concorrência; deadlock é espera circular e pode exigir abortar transação. MVCC usa versões, não elimina todos os bloqueios. Índices aceleram certos acessos e custam armazenamento/escrita. Alta disponibilidade busca continuidade, backup restauração.""",
     "Dois trabalhadores tentam reservar o mesmo equipamento. Use transação, restrição de unicidade e controle concorrente para impedir dupla reserva. Se as duas transações bloquearem recursos em ordens opostas, o banco pode detectar deadlock e abortar uma delas. A aplicação deve lidar com isso corretamente.",
     "Trigger não é a mesma coisa que procedure chamada explicitamente. Replicação não substitui backup. Não confunda índice com garantia de unicidade sem restrição adequada.",
     "Uma restrição de unicidade pode impedir duas reservas conflitantes mesmo com requisições concorrentes, se modelada corretamente.", "A regra é validada pelo banco ao executar/confirmar operações.",
     "MVCC elimina todo tipo de bloqueio e impede qualquer deadlock.", "Versões reduzem certos conflitos, mas bloqueios e deadlocks continuam possíveis.",
     "Qual artefato executa automaticamente em resposta a um evento especificado no banco?", "Trigger.", ["EAP.", "VLAN.", "Certificado TLS."]),
    (ENG, "Java, depuração, HTML/XML e aplicações corporativas JEE",
     """Java é linguagem orientada a objetos com classes, interfaces, tipos e exceções; JVM executa bytecode. Debugging usa breakpoints, inspeção de variáveis e pilha de chamadas para localizar defeitos com dados controlados. Algoritmos e estruturas de dados definem custos: lista, pilha LIFO, fila FIFO, map e árvore resolvem necessidades diferentes. Em engenharia de software, requisitos, testes e revisão reduzem regressões.
     
     HTML descreve estrutura e significado de documentos web; XML representa dados hierárquicos com elementos e atributos e exige regras de boa formação. Java EE (JEE, hoje Jakarta EE em evolução) é plataforma histórica de APIs corporativas: Servlet trata requisição/resposta no servidor; JSP facilita geração de conteúdo (historicamente traduzida/compilada em servlet); EJB oferece componentes de lógica empresarial e serviços de contêiner. Não confunda Java com JavaScript, nem HTML com linguagem de programação geral.""",
     "Uma aplicação web Java recebe /agenda em um servlet, chama serviço que valida reserva e retorna dados para uma página. Com debugger em ambiente de teste, inspecione o estado da reserva, exceções e chamadas. Um arquivo XML de integração precisa elementos corretamente fechados e aninhados.",
     "Servlet executa no servidor, não no navegador. HTML marca estrutura; XML não é automaticamente seguro nem garante modelo sem validação.",
     "Serviços de contêiner de aplicações Java EE podem apoiar transações e componentes empresariais.", "A plataforma histórica disponibiliza especificações para recursos corporativos.",
     "JSP e HTML são o mesmo mecanismo de execução de código Java no navegador.", "JSP é tecnologia de geração de conteúdo no servidor; HTML é marcação.",
     "Qual mecanismo trata requisições HTTP em uma aplicação Java EE clássica?", "Servlet.", ["Registro DNS SRV somente.", "Tabela ARP.", "Snapshot de volume."]),
    (RL, "Lógica sentencial, predicados, dedução e decidibilidade",
     """Uma proposição possui valor de verdade. ¬P nega; P∧Q é verdadeira se ambas forem; P∨Q inclusivo se ao menos uma; P→Q só é falsa quando P é verdadeira e Q falsa; P↔Q exige valores iguais. Em fórmula com n variáveis, há 2^n valorações. Tautologia é verdadeira em toda valoração, contradição falsa em todas. Argumento é válido se não existe valoração com todas as premissas verdadeiras e conclusão falsa.
     
     Predicados expressam propriedades de objetos; ∀x P(x) afirma para todos e ∃x P(x) para algum. Negação de ∀ é ∃ com predicado negado e vice-versa. Variáveis ligadas estão sob quantificador. Modus ponens: P→Q, P, logo Q; modus tollens: P→Q, ¬Q, logo ¬P. A lógica proposicional clássica é decidível por tabela-verdade; a validade em lógica de primeira ordem geral é indecidível, embora casos específicos sejam decidíveis. Diferencie semântica (valorações/modelos) de sintaxe (fórmulas e deduções).""",
     "Premissa: todo servidor monitorado registra eventos (∀x M(x)→R(x)). Uma máquina s é monitorada. Aplicando instanciação universal e modus ponens, R(s). A negação de 'todos os servidores registram eventos' é 'existe servidor que não registra eventos'.",
     "Afirmar o consequente não é válida dedução: se P→Q e Q verdadeira, P pode ser falsa. Não confunda ¬∀ com ∀¬.",
     "A implicação P→Q é falsa quando P é verdadeira e Q falsa.", "Esta é a única combinação falsificadora na lógica proposicional clássica.",
     "A negação de ∀x P(x) é ∀x ¬P(x).", "A negação correta é ∃x ¬P(x).",
     "Uma proposição tem quatro variáveis distintas. Quantas combinações possui a tabela-verdade completa?", "16.", ["4.", "8.", "32."]),
    (RL, "Equivalências, formação de fórmulas e sistemas dedutivos",
     """Uma fórmula bem formada da lógica proposicional nasce de átomos e aplicação recursiva de conectivos, respeitando parênteses e precedência convencional. Função de avaliação atribui valores aos átomos e estende a atribuição aos compostos. Equivalência P≡Q exige que P↔Q seja tautologia. Use De Morgan, dupla negação, distributividade e P→Q≡¬P∨Q. Contraposição P→Q≡¬Q→¬P; conversa Q→P não é equivalente.
     
     Sistemas dedutivos usam regras formais para derivar conclusões a partir de premissas. Correção significa que o que se demonstra é semanticamente válido; completude significa que todo resultado semanticamente válido pode ser demonstrado no sistema apropriado. Decidibilidade da lógica proposicional pode ser verificada por algoritmo finito. Na lógica de primeira ordem, prova formal e validade geral não são o mesmo que uma decisão garantida para todas as entradas.""",
     "Para negar 'se há backup, há recuperação testada', negue ¬B∨R: obtemos B∧¬R. Caso B=V, R=F, a implicação original é falsa. Uma tabela finita permite validar essa equivalência.",
     "Conclusão verdadeira em um caso não prova validade do argumento. Não confunda contrapositiva e inversa.",
     "P→Q é logicamente equivalente a ¬Q→¬P.", "A contrapositiva tem as mesmas valorações de verdade.",
     "A fórmula Q→P é sempre equivalente a P→Q.", "Se P=F e Q=V, P→Q é verdadeira e Q→P é falsa.",
     "Qual expressão equivale a ¬(P→Q)?", "P∧¬Q.", ["¬P∧Q.", "¬P∨Q.", "P↔Q."]),
]

# Questões adicionais vinculadas às aulas já existentes (sem aulas duplicadas).
# subject, título exato legado, afirmação, gabarito, explicação
SHARED_DRILLS = [
    ("Língua Portuguesa", "Regência verbal e nominal", "Na oração 'A equipe obedeceu ao procedimento', a preposição a é exigida pela regência de obedecer.", "C", "Obedecer rege a preposição a; a + o = ao."),
    ("Língua Portuguesa", "Regência verbal e nominal", "Na norma-padrão, 'A analista aspirava o cargo', no sentido de desejar, dispensa obrigatoriamente preposição.", "E", "No sentido de desejar, aspirar rege a; a redação padrão é aspirava ao cargo."),
    ("Língua Portuguesa", "Crase: fusão da preposição com artigo", "Na oração 'O arquivo foi enviado à supervisora', o acento grave marca a fusão de preposição e artigo.", "C", "Enviar a alguém + a supervisora = à supervisora."),
    ("Língua Portuguesa", "Crase: fusão da preposição com artigo", "Em 'Começaram à revisar os documentos', o acento grave está correto.", "E", "Antes do infinitivo revisar não ocorre artigo feminino; usa-se a revisar."),
    ("Língua Portuguesa", "Ortografia oficial e emprego de letras", "A grafia 'exceção' é adequada à ortografia oficial.", "C", "Exceção se escreve com ç; não se confunde com excesso."),
    ("Língua Portuguesa", "Ortografia oficial e emprego de letras", "Em 'O setor enviou o relatorio sobre a excessão', a palavra excessão está corretamente grafada.", "E", "A grafia correta para o substantivo é exceção."),
    ("Língua Portuguesa", "Acentuação: oxítonas, paroxítonas e proparoxítonas", "A palavra 'técnico' recebe acento por ser proparoxítona.", "C", "A sílaba tônica té é a antepenúltima; proparoxítonas são acentuadas."),
    ("Língua Portuguesa", "Acentuação: oxítonas, paroxítonas e proparoxítonas", "A palavra 'sistema' deveria receber acento por ser proparoxítona.", "E", "Sistema é paroxítona terminada em a, sem acento gráfico."),
    ("Língua Portuguesa", "Concordância verbal", "Em 'Existem duas formas de acesso', o verbo concorda com o sujeito plural.", "C", "Existir é pessoal nessa acepção; o sujeito duas formas determina o plural."),
    ("Língua Portuguesa", "Concordância verbal", "Na norma-padrão, 'Houveram duas falhas' é forma obrigatória do verbo haver com sentido de existir.", "E", "Haver existencial é impessoal; houve duas falhas."),
    ("Língua Portuguesa", "Concordância nominal", "Em 'As políticas foram revisadas', o particípio concorda com o sujeito feminino plural.", "C", "Na passiva analítica, revisadas concorda com políticas."),
    ("Língua Portuguesa", "Concordância nominal", "A expressão 'É proibida entrada' exige obrigatoriamente concordância feminina mesmo sem determinante.", "E", "Sem determinante, a construção geral pode ficar invariável: é proibido entrada. Com artigo: é proibida a entrada."),
    ("Língua Portuguesa", "Coesão e coerência textual", "Em 'O serviço falhou; porém, os arquivos continuaram disponíveis', porém expressa contraste.", "C", "O conector adversativo contrapõe a falha à disponibilidade dos arquivos."),
    ("Língua Portuguesa", "Coesão e coerência textual", "A substituição de portanto por entretanto sempre preserva a relação lógica entre orações.", "E", "Portanto introduz conclusão; entretanto contrapõe ideias."),
    ("Língua Portuguesa", "Pontuação da oração e do período", "Em 'Após o teste, a equipe publicou o relatório', a vírgula isola adjunto adverbial deslocado.", "C", "A vírgula separa a circunstância temporal antecipada."),
    ("Língua Portuguesa", "Pontuação da oração e do período", "É obrigatória a vírgula entre o sujeito simples e o verbo em 'O servidor, iniciou o processo'.", "E", "Não se separa sujeito de predicado nessa construção."),
    ("Língua Portuguesa", "Figuras de linguagem e denotação/conotação", "Em 'A rede é o coração da operação', coração é empregado figuradamente.", "C", "A metáfora transfere a ideia de centralidade vital à infraestrutura."),
    ("Língua Portuguesa", "Tipologia e gênero textual", "A sequência 'Abra o menu, selecione o arquivo e clique em salvar' tem finalidade predominantemente injuntiva.", "C", "Verbos no imperativo orientam ações."),
    ("Raciocínio Lógico", "Equações do 1º grau", "A solução de 5x−4=2x+11 é x=5.", "C", "3x=15, logo x=5."),
    ("Raciocínio Lógico", "Inequações do 1º grau", "A solução de −4x>8 é x>−2.", "E", "A divisão por −4 inverte a desigualdade: x<−2."),
    ("Raciocínio Lógico", "Análise combinatória", "Cinco pessoas podem ocupar dois cargos distintos de 20 maneiras sem repetição.", "C", "Há 5 escolhas para o primeiro cargo e 4 para o segundo; 5×4=20."),
    ("Raciocínio Lógico", "Probabilidade", "A probabilidade de dois lançamentos independentes de moeda justa resultarem ambos em cara é 1/2.", "E", "É (1/2)² = 1/4."),
    ("Raciocínio Lógico", "Lógica dedutiva, argumentativa e quantitativa", "De 'Se há chuva, a rua molha' e 'A rua não molhou' pode-se deduzir 'Não houve chuva', supondo as premissas verdadeiras.", "C", "É modus tollens, (P→Q), ¬Q ⊢ ¬P."),
    ("Raciocínio Lógico", "Lógica matemática qualitativa", "A negação de 'Algum técnico tem acesso' é 'Nenhum técnico tem acesso'.", "C", "A negação de ∃x P(x) é ∀x ¬P(x)."),
    ("Raciocínio Lógico", "Regra de três simples e composta", "Se quatro máquinas idênticas completam a mesma tarefa em 12 horas e mantêm produtividade constante, oito máquinas levam 24 horas.", "E", "Tempo e quantidade de máquinas são inversamente proporcionais no cenário: 6 horas."),
    ("Raciocínio Lógico", "Progressões aritmética e geométrica", "Na PA 4, 7, 10, ..., o sexto termo é 19.", "C", "a6=4+5×3=19."),
    ("Raciocínio Lógico", "Conjuntos: pertinência, inclusão e operações", "Se A tem 12 elementos, B tem 8 e a interseção tem 3, a união tem 23 elementos.", "E", "A união tem 12+8−3=17."),
]

SOURCE = "Exercício autoral — preparação TI; referência histórica Petrobras/Cebraspe 2021 (não oficial)."
