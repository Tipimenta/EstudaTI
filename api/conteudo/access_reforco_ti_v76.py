"""Reforços técnicos autorais; referências a itens de cadernos, não transcrições."""
from .access_reforco_basicas_v76 import PROM, UFJ, CRM, BIR
UNI = "UNIPAMPA 2026 — Analista de TI (reaplicação)"
R = "Redes de Computadores"
S = "Sistemas Operacionais e Virtualização"
D = "Banco de Dados e SQL"
E = "Engenharia de Software"
C = "Segurança da Informação"
V = "Governança e Gestão de TI"
L = "Legislação e Governo Digital"
TI = "ACCESS 2027: TI · "
ROWS = [
(R, TI+"LAN, WLAN e WAN: alcance, acesso e segurança", PROM+" Q31",
"""### Padrões Wi-Fi e proteção do enlace
802.11a e ac operam em 5 GHz; b/g em 2,4 GHz; n pode usar 2,4 e 5 GHz; ax (Wi-Fi 6) usa 2,4 e 5 GHz, e Wi-Fi 6E estende ax a 6 GHz onde autorizado. Frequência não é velocidade garantida: largura do canal, interferência, sinal, clientes e configuração determinam desempenho. WEP é legado inseguro. WPA2 utiliza CCMP baseado em AES nas configurações modernas; WPA3-Personal introduz SAE para autenticação mais resistente a ataques de adivinhação offline, mas ainda requer configuração e credenciais adequadas. Wi-Fi empresarial pode usar 802.1X/EAP; não confunda associação a ponto de acesso com autorização para recursos internos.

**Exemplo:** um AP tem ótimo sinal, mas o gateway WAN falhou. Os dispositivos podem acessar serviços locais se a rede permitir, embora a Internet esteja indisponível. Investigue rádio, IP, DNS, rota e controles por etapas.""",
"Qual conjunto distingue corretamente as tecnologias sem fio?",
[("WEP é legado; WPA2-CCMP utiliza AES; WPA3-Personal usa SAE.","Os três pontos descrevem a evolução e as funções corretamente."),
("WEP oferece proteção superior ao WPA3.","WEP possui fragilidades conhecidas e não é escolha moderna segura."),
("Wi-Fi 6 exige exclusivamente frequência de 6 GHz.","Wi-Fi 6 opera também em 2,4 e 5 GHz; 6E amplia para 6 GHz."),
("Boa intensidade do sinal garante acesso à Internet.","A conectividade externa depende de IP, gateway, DNS, rotas e outros fatores.")]),
(R, "Serviços · DNS, DHCP e sequência de diagnóstico", PROM+" Q36; "+UNI+" Q42",
"""### Portas e papéis de protocolos
Portas padrão usuais: HTTP 80/TCP; HTTPS 443/TCP (HTTP/3 utiliza QUIC sobre UDP); SSH 22/TCP; FTP controle 21/TCP; SMTP entre servidores 25/TCP; submissão 587/TCP; POP3 110/TCP; IMAP 143/TCP; DNS 53/UDP e TCP; DHCPv4 servidor 67/UDP, cliente 68/UDP; SNMP consultas 161/UDP e notificações 162/UDP. Portas são convenções de serviço, não regras que impeçam configuração alternativa. DNS resolve nomes e tipos de registros; DHCP fornece parâmetros de configuração de rede.

**Exemplo:** um equipamento recebe IP correto via DHCP, mas não resolve o nome interno. Confira servidor DNS entregue, zona e registros e use consulta específica; obter IP não comprova resolução. Se DNS responde, mas HTTPS falha, investigue TCP/QUIC, firewall, certificado e aplicação.""",
"Em uma rede, a configuração IPv4 foi distribuída corretamente, mas consultas DNS grandes precisam usar transporte confiável. Qual associação é correta?",
[("DHCPv4 usa UDP 67/68; DNS pode usar TCP ou UDP na porta 53.","O DHCP distribui configuração e DNS possui suporte aos dois transportes."),
("DHCP usa TCP 443; DNS usa apenas UDP 53.","Confunde HTTPS com DHCP e exclui o uso de TCP pelo DNS."),
("DNS distribui endereços por TCP 22; DHCP resolve nomes.","Inverte funções e usa porta de SSH."),
("DNS utiliza só TCP 80 e DHCP só UDP 161.","Essas portas remetem a HTTP e SNMP, não aos serviços descritos.")]),
(R, TI+"Switch, roteador, ponto de acesso e firewall", PROM+" Q33/Q34/Q37; "+CRM+" Q39",
"""### Encapsulamento, domínio de broadcast e decisão de encaminhamento
Host envia dados da aplicação por transporte, rede e enlace. Um switch de camada 2 aprende MAC por porta/VLAN e encaminha quadros; roteador consulta prefixos e encaminha pacotes entre redes; AP conecta clientes sem fio; firewall aplica políticas sobre tráfego. Em uma VLAN, broadcasts ficam no domínio lógico correspondente; roteamento inter-VLAN permite comunicação quando autorizada. Não atribua ao switch L2 funções exclusivas de roteamento nem suponha que toda VLAN é criptografada.

**Exemplo:** PC 192.168.1.10/24 acessa servidor 192.168.30.20/24. Resolve o MAC do gateway local, não do servidor distante. O roteador troca o cabeçalho de enlace para o próximo segmento; o IP de destino permanece, salvo NAT ou mecanismos específicos. O firewall pode permitir somente HTTPS, independentemente da separação lógica.""",
"Qual equipamento/função trabalha tipicamente com o domínio de broadcast segmentado por VLAN?",
[("Switch L2: comuta quadros por MAC dentro da VLAN; comunicação entre VLANs exige função de camada 3.","Distingue encaminhamento de enlace de roteamento."),
("Hub: aprende MAC e roteia pacotes entre VLANs.","Hub repete sinais; não possui tabela de comutação ou roteamento."),
("Firewall: substitui automaticamente todo serviço DNS e DHCP.","Filtragem de tráfego não implica prestar esses serviços."),
("AP: garante por si só criptografia ponta a ponta de todo o tráfego da Internet.","Proteção de enlace não substitui segurança de aplicação fim a fim.")]),
(R, "IP · IPv4: máscaras binárias, CIDR e VLSM", UFJ+" Q38; "+CRM+" Q26",
"""### Sub-rede, broadcast e intervalos com cálculo
Para /26, restam 6 bits de host: blocos de 64 endereços. Para descobrir a rede, localize o múltiplo de 64 imediatamente inferior ou igual ao último octeto; broadcast é o fim do bloco. Prefixos /31 e /32 têm usos especiais; não aplique automaticamente a regra de dois endereços reservados a eles. VLSM aloca blocos de tamanhos diferentes sem sobreposição.

**Exemplo:** 10.1.2.141/26: blocos 0–63,64–127,128–191,192–255; rede 10.1.2.128, broadcast .191, hosts usuais .129–.190. Para 50 hosts, /26 comporta 62; /27 comporta só 30. Confira limites e alinhamento antes de escolher.""",
"Qual intervalo corresponde à rede do host 172.16.4.198/27 (sub-rede convencional)?",
[("Rede .192, broadcast .223, hosts .193 a .222.","/27 tem 32 endereços; 198 pertence ao bloco 192–223."),
("Rede .198, broadcast .230, hosts .199 a .229.","O endereço de host não é necessariamente limite do bloco."),
("Rede .160, broadcast .191, hosts .161 a .190.","Esse bloco não contém o host .198."),
("Rede .128, broadcast .255, hosts .129 a .254.","Corresponde a um bloco /25, não /27.")]),
(S, "Arquivos · Sistemas de arquivos, permissões e ACL", CRM+" Q22/Q47",
"""### Linux octal, NTFS e acesso efetivo
Cada algarismo octal Linux reúne r=4, w=2 e x=1 para proprietário, grupo e outros. 750 significa rwx, r-x, ---; 640, rw-, r--, ---. Em diretórios, x permite travessia e r listagem; acesso efetivo depende inclusive dos ancestrais e ACLs. Windows NTFS permite permissões granulares em arquivos e pastas. Em compartilhamentos SMB, acesso remoto precisa atender tanto permissões de compartilhamento quanto NTFS; grupos, herança e regras específicas afetam o resultado.

**Exemplo:** um usuário atravessa uma pasta mas não lista seu conteúdo. Isso é possível com x sem r no diretório, observadas demais permissões. No Windows, permitir compartilhamento não significa conceder acesso a todos os arquivos protegidos por NTFS.""",
"Em Linux, um administrador atribui chmod 754 a um arquivo comum. Qual combinação octal está correta?",
[("Proprietário rwx, grupo r-x, outros r--.","7=4+2+1, 5=4+1 e 4=leitura."),
("Proprietário rwx, grupo rw-, outros r--.","Grupo 5 não inclui escrita; inclui execução."),
("Proprietário r-x, grupo rwx, outros r--.","Os dois primeiros níveis foram trocados."),
("Proprietário rwx, grupo r-x, outros -w-.","4 representa leitura, não escrita.")]),
(S, "Windows · AD DS, DNS SRV e Kerberos", CRM+" Q22/Q47; "+UNI+" Q49",
"""### Diretório, descoberta, autenticação e autorização
AD DS organiza usuários, computadores e grupos; DNS com SRV auxilia localização do controlador; LDAP é protocolo de acesso ao diretório; Kerberos usa tickets e depende, entre outros fatores, da sincronização de relógios. GPO distribui configurações aos objetos conforme escopo e regras. Autenticação confirma identidade; autorização determina acesso após essa confirmação. Não equipare ingresso em domínio a permissão sobre todas as pastas.

**Exemplo:** estação de domínio alcança IP do servidor, porém login falha depois de troca de DNS. Teste resolução da zona interna e descoberta de serviços, depois horário, conectividade aos serviços e eventos. Uma consulta de site público não valida os registros de domínio. Se login ocorre mas acesso a pasta falha, examine a autorização.""",
"Uma conta autentica com sucesso no domínio, mas recebe acesso negado a um compartilhamento. Qual análise é mais adequada?",
[("Verificar permissões efetivas, grupos, ACL e compartilhamento; autenticação não implica autorização.","A identidade já foi validada, mas o recurso exige acesso concedido."),
("Recriar todos os registros DNS porque a autenticação sempre concede acesso.","DNS não garante permissão e não é a primeira hipótese nesse cenário."),
("Desabilitar todo controle de acesso para resolver o problema.","Isso elimina proteção e não diagnostica a causa."),
("Substituir LDAP por RAID.","Diretório e redundância de armazenamento têm funções distintas.")]),
(S, TI+"Arquitetura de computadores: CPU, registradores, cache e RAM", UNI+" Q35/Q40/Q47; "+UFJ+" Q31/Q33",
"""### Hierarquia, núcleos e desempenho
Registradores guardam operandos e estado imediato do processador; caches reduzem parte dos acessos à RAM; memória principal mantém dados ativos; armazenamento persistente conserva dados conforme tecnologia. Cache possui maior rapidez típica e menor capacidade. Núcleos permitem paralelismo, mas ganho depende de carga, sincronização e gargalos; virtualização não garante desempenho idêntico ao bare metal. Em HDD, acesso envolve posicionamento, espera rotacional e transferência.

**Exemplo:** converter 173 decimal: 128+32+8+4+1, logo 10101101 em binário e AD em hexadecimal (1010=A;1101=D). Em diagnósticos, alta latência de disco com CPU ociosa sugere examinar I/O antes de comprar processador. Não confunda gigabytes de capacidade com velocidade de transferência.""",
"Um servidor apresenta espera intensa de I/O e CPU ociosa. Qual interpretação é tecnicamente adequada?",
[("Investigar latência e vazão do armazenamento; aumentar CPU pode não resolver o gargalo.","Os recursos têm papéis e limites diferentes, e a CPU não é o gargalo observado."),
("Dobrar núcleos garante duplicar a taxa de I/O.","Paralelismo de CPU não altera necessariamente o limite de armazenamento."),
("A cache substitui integralmente armazenamento persistente.","Cache não é solução de persistência nem backup."),
("Toda máquina virtual opera no desempenho exato do host.","Há sobrecargas e compartilhamento de recursos dependentes da carga.")]),
(S, "Armazenamento · RAID, hot spare, rebuild e backup", UNI+" Q40",
"""### Disponibilidade e recuperação: mecanismos diferentes
RAID 0 distribui dados e não tolera falha de disco. RAID 1 espelha; RAID 5 usa paridade simples; RAID 6, dupla; RAID 10 combina espelhamento e distribuição, e tolerância depende dos pares afetados. Capacidade teórica com discos iguais: RAID 5 (n−1)×capacidade; RAID 6 (n−2)×capacidade; RAID 10 n/2×capacidade. Hot spare fica reservado para reposição, não soma capacidade útil. Backup separado e testado protege contra exclusão, corrupção e incidentes que RAID não resolve.

**Exemplo:** seis discos ativos de 4 TB em RAID 6 geram 16 TB úteis teóricos. Um disco adicional de reserva não eleva esse número. Se arquivo for excluído pelo usuário, a exclusão normalmente se replica no arranjo; recupere versão de backup conforme retenção.""",
"Um RAID 5 possui cinco discos ativos de 2 TB e um hot spare adicional igual. Qual capacidade útil teórica e limitação?",
[("8 TB; não substitui backup.","(5−1)×2=8 TB. Reserva não conta; RAID não recupera necessariamente exclusões."),
("10 TB; recupera todo arquivo excluído.","Ignora a paridade e confunde RAID com backup."),
("12 TB; tolera qualquer quantidade de falhas.","Soma discos incluindo spare e ignora tolerância limitada."),
("6 TB; a paridade do RAID 5 ocupa dois discos ativos.","Dupla paridade caracteriza RAID 6, não RAID 5.")]),
(S, "Virtualização · Hipervisor, vCPU, memória e migração P2V", PROM+" Q32; "+UNI+" Q40",
"""### Hipervisor e modelos da nuvem
Hipervisor tipo 1 opera diretamente na plataforma de hardware, enquanto tipo 2 depende de um sistema hospedeiro (a classificação depende da arquitetura concreta). VMs isolam sistemas convidados; contêineres compartilham o kernel do host, com mecanismos de isolamento. Na nuvem, IaaS fornece recursos de infraestrutura virtualizados, PaaS fornece ambiente de execução gerenciado e SaaS fornece aplicação pronta. A divisão de responsabilidades depende do serviço: no IaaS, o cliente costuma administrar o sistema convidado; no SaaS, ainda precisa cuidar de contas, dados e configurações de acesso.

**Exemplo:** hospedar VM com Windows Server é IaaS; implantar código em plataforma gerenciada é PaaS; usar e-mail fornecido como serviço é SaaS. Não conclua que segurança deixa de ser responsabilidade do órgão ao migrar para SaaS.""",
"Uma prefeitura contrata VMs e continua administrando o sistema operacional convidado. A classificação típica é:",
[("IaaS, com responsabilidade do cliente sobre o SO convidado.","O provedor fornece infraestrutura virtualizada e o cliente gerencia a camada indicada."),
("SaaS, porque toda VM é aplicativo pronto.","VM não implica aplicação pronta gerenciada pelo fornecedor."),
("PaaS, porque a prefeitura gerencia o hipervisor físico do provedor.","PaaS abstrai infraestrutura e normalmente parte da plataforma, não exige gerenciar hipervisor."),
("Virtualização e backup são o mesmo recurso.","Isolamento de execução não é cópia independente dos dados.")]),
(D, "Modelagem · Modelo entidade-relacionamento e cardinalidade", UNI+" Q32/Q46",
"""### Níveis conceitual, lógico e físico
Modelo conceitual representa negócio e relações sem escolher SGBD. Modelo lógico detalha relações, atributos, chaves primárias/estrangeiras e restrições. Modelo físico implementa no SGBD tipos, índices, arquivos e detalhes de armazenamento. Uma entidade 1:N pode virar duas tabelas com FK no lado N; uma N:M usa tabela associativa. Não confunda ferramenta gráfica de administração do SQL Server com o SGBD.

**Exemplo:** servidor público pode abrir N chamados; cada chamado tem um solicitante. No lógico, Chamado contém solicitante_id referenciando Servidor. No físico, define-se tipo de coluna e índice conforme workload. Uma FK impede referência inexistente, quando habilitada e respeitada; não impede automaticamente duas linhas de chamados com mesmo solicitante.""",
"Uma equipe define a entidade Projeto e sua relação com Departamento antes de escolher o banco; depois especifica tabelas e chaves. Quais níveis descrevem essas etapas?",
[("Conceitual e lógico, respectivamente.","Primeiro descreve domínio, depois estrutura relacional e restrições."),
("Físico e conceitual.","Não se definiu armazenamento na primeira etapa."),
("Lógico e apenas físico.","Entidades independentes de tecnologia são modelo conceitual; chaves compõem o lógico."),
("Dois modelos físicos.","Ambas as etapas podem existir sem implementação concreta no SGBD.")]),
(D, "Transações · ACID, isolamento e concorrência MVCC", CRM+" Q21",
"""### Anomalias de concorrência e níveis de isolamento
Leitura suja: lê mudança ainda não confirmada de outra transação. Leitura não repetível: relê a mesma linha e encontra valor diferente após alteração confirmada. Fantasma: refaz consulta por condição e encontra conjunto de linhas diferente. No modelo SQL clássico, Read Uncommitted admite as três; Read Committed evita leitura suja; Repeatable Read também evita leitura não repetível; Serializable exige resultado equivalente a alguma execução serial. Implementações reais, como PostgreSQL e SQL Server, têm particularidades de isolamento, snapshots, bloqueios e conflitos. Não trate MVCC como ausência universal de travas.

**Exemplo:** T1 conta chamados abertos, T2 insere novo chamado e confirma, T1 conta novamente. Se aparecer um novo registro, é fantasma. Ao confirmar alterações correlatas, considere integridade e eventual retry de erro de serialização. ACID: atomicidade, consistência, isolamento e durabilidade; cada propriedade trata aspecto distinto.""",
"Qual nível de isolamento, conforme o modelo SQL clássico, exige resultado equivalente a uma sequência serial de transações?",
[("Serializable.","Impõe semântica de serialização, prevenindo as três anomalias clássicas."),
("Read Uncommitted.","Pode permitir até leitura de mudanças não confirmadas."),
("Read Committed.","Evita leituras sujas, mas não assegura execução equivalente a serial."),
("Repeatable Read.","Evita leitura não repetível no modelo clássico, mas não oferece a mesma garantia geral de serialização.")]),
(D, "Desempenho · Índices B-tree, composto e EXPLAIN", CRM+" Q21; "+UNI+" Q32",
"""### Índice, arquivos e segurança no SQL Server e outros SGBDs
Índices auxiliam buscas e ordenação, mas ocupam espaço e custam manutenção em INSERT/UPDATE/DELETE. Em índice composto (departamento_id, data), a ordem das colunas influencia uso e seletividade. B-tree é adequado a muitos filtros de igualdade e intervalo, não necessariamente a toda consulta. Analise plano, cardinalidade de resultados, estatísticas e custo. Não afirme que normalização elimina necessidade de JOIN ou que um índice garante melhoria em todo cenário.

**SQL Server:** login autentica na instância em cenários tradicionais; usuário do banco recebe autorização conforme mapeamento e papéis (existem usuários contidos). Arquivos de dados e log são nível físico, bancos/esquemas/tabelas são organização lógica. Permitir SELECT numa tabela não significa conceder acesso ao arquivo físico.

**Exemplo:** consulta filtra setor e intervalo de data; teste índice composto e confira o plano. Não crie índices em todas as colunas por reflexo.""",
"Qual afirmação sobre índices e desempenho está correta?",
[("Um índice pode acelerar leituras e aumentar custo de gravação, devendo ser avaliado por plano e carga.","É uma estrutura adicional mantida durante alterações de dados."),
("Índices sempre aumentam desempenho de toda operação.","Gravações, espaço e consultas pouco seletivas podem sofrer custo."),
("Normalização elimina toda necessidade de junção.","Separar entidades frequentemente exige JOIN para relatórios."),
("Conceder SELECT exige conceder acesso direto ao arquivo físico do banco.","Permissões lógicas de objetos não equivalem a acesso ao arquivo.")]),
(E, "Testes · Testes de unidade, integração, E2E e aceitação", CRM+" Q33/Q34/Q43",
"""### Técnicas de teste e desenvolvimento orientado por comportamento
Caixa-preta deriva casos da especificação, sem depender da estrutura interna; caixa-branca usa fluxo/estrutura do código. Partição de equivalência agrupa entradas com comportamento esperado equivalente, valores-limite testam bordas. Unidade testa componente isolável, integração verifica interação, E2E percorre fluxo completo, aceitação verifica negócio. Regressão procura efeitos indesejados de alterações. Pirâmide de testes recomenda frequentemente muitos unitários rápidos e menos testes custosos fim a fim, sem regra absoluta de quantidade.

**TDD:** escrever teste que falha, fazer passar, refatorar mantendo testes. **BDD:** formular comportamento com cenários como Dado–Quando–Então. DDD organiza modelagem em torno do domínio do negócio. Exemplo: Dado um protocolo existente, quando o usuário autorizado consulta, então recebe o status. Teste também acesso negado e protocolo inexistente.""",
"Uma equipe escreve um teste inicialmente falho, implementa o mínimo para passar e melhora o código sem alterar comportamento. Qual prática?",
[("TDD: vermelho, verde e refatoração.","O ciclo começa pelo teste, depois implementação e melhoria estrutural."),
("BDD significa obrigatoriamente escrever todo código antes do teste.","BDD enfatiza comunicação de comportamento, não essa ordem obrigatória."),
("DDD: teste de interface que substitui testes unitários.","DDD trata da modelagem do domínio, não de substituir níveis de teste."),
("Teste de regressão só pode ocorrer ao fim do projeto.","Regressão pode ser executada continuamente após alterações.")]),
(E, "Arquitetura · Coesão, acoplamento e SOLID", CRM+" Q42/Q44; "+UNI+" Q39",
"""### Projetar módulos que mudam sem quebrar outros
Coesão mede quão relacionadas as responsabilidades internas são; acoplamento mede dependência entre componentes. Prefira alta coesão e dependências controladas. SOLID inclui responsabilidade única, aberto/fechado, substituição de Liskov, segregação de interfaces e inversão de dependências. Não confunda inversão de dependência com simplesmente tornar todo objeto global. Encapsulamento protege invariantes; polimorfismo permite comportamentos distintos por contrato comum; composição representa relação todo-parte forte quando há dependência de ciclo de vida.

**Exemplo:** módulo de chamados não precisa integrar detalhe de envio SMTP; depende de interface Notificador e pode receber implementação e-mail ou SMS. Alterar transporte não deve obrigar a mudar lógica de chamado. Um teste usa notificador simulado para isolar regra de negócio.""",
"Qual mudança tende a melhorar coesão e reduzir acoplamento em um sistema de protocolos?",
[("Separar regras de protocolo do envio de mensagens e usar uma interface estável para notificação.","Mantém responsabilidades claras e reduz dependência de detalhes."),
("Colocar todas as regras, notificações e SQL em um objeto global.","Concentra responsabilidades desconexas e cria dependências amplas."),
("Exigir que todo módulo altere diretamente os atributos privados dos demais.","Quebra encapsulamento e aumenta dependência."),
("Criar herança múltipla em qualquer linguagem sem avaliar contratos.","Nem todas as linguagens oferecem herança múltipla de classes e herança não garante bom projeto.")]),
(E, "APIs · HTTP, REST, idempotência e erros", CRM+" Q27; "+BIR+" 4.3",
"""### Integração, REST, contrato e falhas
REST é estilo arquitetural, não sinônimo obrigatório de JSON; serviços HTTP usam métodos e códigos de estado com semânticas próprias. GET é seguro e idempotente segundo sua semântica; PUT e DELETE são idempotentes quanto ao efeito pretendido; POST geralmente não é inerentemente idempotente, mas uma operação pode implementar chave de idempotência. 401 indica falta de credenciais válidas; 403 indica que o servidor entendeu a solicitação mas se recusa a autorizá-la; 404 indica recurso não encontrado ou deliberadamente ocultado. SOA e microsserviços são abordagens de decomposição e integração, não formatos de arquivo.

**Exemplo:** conexão cai após pedido de pagamento ser enviado. Cliente repete o POST com a mesma chave de idempotência; servidor verifica processamento anterior para evitar duplicidade. Não confunda timeout com garantia de que operação não aconteceu.""",
"Após timeout, um cliente precisa repetir criação de protocolo sem duplicar registro. Qual mecanismo é mais adequado?",
[("Chave de idempotência validada e persistida de forma transacional pelo servidor.","Permite reconhecer repetição da mesma operação mesmo após resposta perdida."),
("Repetir POST indiscriminadamente até retornar 200.","POST pode criar múltiplos recursos quando o primeiro pedido foi processado."),
("Transformar toda escrita em GET sem outros cuidados.","GET tem semântica segura e não deve ser usado dessa forma."),
("Retornar sempre 404 após criação.","Código incorreto não evita duplicidade nem informa o resultado adequadamente.")]),
(E, TI+"Engenharia de software: ciclo de vida e manutenção", CRM+" Q24/Q35/Q48/Q50",
"""### Versionamento, integração contínua e manutenção
Git é controle de versões; GitHub/GitLab hospedam repositórios e podem executar automação. Integração contínua (CI) integra mudanças frequentemente e automatiza verificações; entrega contínua mantém versão potencialmente implantável; implantação contínua automatiza a liberação quando critérios são atendidos. Pipeline pode compilar, testar, empacotar e implantar. Build não comprova segurança; inclua testes, análise e estratégia de rollback. Infraestrutura como código versiona definições de infraestrutura; DevSecOps integra segurança ao ciclo, não apenas ao fim.

**Exemplo:** alteração em sistema municipal passa por testes automatizados na branch, revisão, ambiente de homologação e implantação controlada. O plano de rollback deve considerar migração de dados. Manutenção corretiva corrige erro, adaptativa responde a ambiente, perfectiva melhora características, preventiva reduz problemas futuros.""",
"Em um projeto, cada alteração integrada dispara build e testes automatizados; a implantação produtiva ainda exige aprovação. Qual prática está descrita?",
[("Integração contínua e possibilidade de entrega contínua sem implantação automática.","CI integra e verifica; aprovação de publicação pode permanecer no fluxo de entrega."),
("Implantação contínua obrigatória sem aprovação.","A aprovação manual contradiz essa caracterização de implantação automática."),
("Manutenção exclusivamente corretiva.","O fluxo pode servir a qualquer tipo de manutenção e evolução."),
("Controle de versão torna testes dispensáveis.","Versionar não valida comportamento do software.")]),
(C, "Criptografia · Cifra simétrica, AES e modos autenticados", UNI+" Q31",
"""### Cifra, hash, modos e assinatura
AES é cifra simétrica de bloco; RSA pertence à criptografia assimétrica; SHA-256 é função hash, não cifra reversível. Hash permite comparar integridade quando o resumo de referência é confiável. CBC e CTR são modos de cifra que não oferecem autenticação de dados por si só; GCM é modo autenticado, exigindo uso correto de chaves e nonces. MD5 tem colisões conhecidas e DES possui tamanho de chave insuficiente para novas aplicações. Não confunda criptografia, codificação e compactação.

**Exemplo:** para transmitir documento confidencial e verificar integridade, um protocolo pode usar criptografia autenticada; para assinar e comprovar autoria, use chave privada e verificação por pública confiável. Um hash público isolado não fornece autoria nem confidencialidade.""",
"Qual mecanismo produz resumo de tamanho fixo para auxiliar verificação de integridade sem ser uma cifra reversível?",
[("SHA-256.","É função hash criptográfica, não criptografia reversível."),
("AES.","AES é cifra simétrica; usa chave para transformação reversível."),
("RSA.","É família de mecanismos assimétricos, não função hash."),
("Base64.","É codificação reversível de dados, não hash criptográfico.")]),
(C, "Criptografia · Assinatura digital, PKI e certificados", UNI+" Q31/Q45",
"""### Certificados e TLS: identidade, confiança e proteção do canal
Certificado vincula chave pública a identidade/nomes sob assinatura de uma autoridade ou estrutura de confiança; não inclui a chave privada do titular. Assinatura digital é criada com chave privada e verificada pela chave pública, sustentando autenticidade e integridade quando identidade é confiável. TLS estabelece canal protegido, negociando parâmetros e chaves de sessão; versões e configurações modernas favorecem mecanismos de troca de chaves efêmeras e cifras autenticadas. Cliente valida cadeia, nome do servidor e validade conforme configuração. HTTPS é HTTP protegido por TLS; um cadeado não prova honestidade do conteúdo.

**Exemplo:** certidão eletrônica assinada pode ser verificada após recebimento; isso não significa que seu texto foi ocultado de terceiros. Assinatura e confidencialidade são objetivos distintos.""",
"Qual informação deve permanecer sob controle reservado do titular de uma assinatura digital?",
[("Chave privada de assinatura.","Sua exposição permite que terceiros produzam assinaturas indevidas."),
("Chave pública de verificação.","A chave pública pode ser distribuída para verificação."),
("Certificado público de identidade.","O certificado é destinado à verificação de vínculos com chave pública."),
("Hash publicado do documento.","O resumo pode ser distribuído; não substitui a chave privada.")]),
(C, TI+"Firewalls, IDS, IPS, logs e proteção de endpoints", UNI+" Q48; "+PROM+" Q33",
"""### Defesa em profundidade: visibilidade versus contenção
Firewall filtra tráfego segundo regras; IDS procura sinais de atividade suspeita e alerta; IPS pode agir no caminho do tráfego para prevenir padrões detectados; EDR monitora endpoints e auxilia investigação e resposta; SIEM agrega e correlaciona eventos. VPN cria túnel protegido conforme protocolos/configuração, mas não concede autorização ilimitada. Logs sem horário sincronizado e sem retenção adequada dificultam correlação. Controles se complementam; nenhum garante proteção total.

**Exemplo:** log de autenticação mostra repetidas falhas e endpoint registra processo anômalo. Correlacione identidade, máquina e horário, aplique contenção conforme plano e preserve evidências. Firewall não substitui investigação e monitoramento de endpoints.""",
"Um recurso identifica tráfego suspeito e emite alerta sem necessariamente bloqueá-lo. Qual é a classificação típica?",
[("IDS.","Sistema de detecção alerta; IPS pode atuar preventivamente sobre o tráfego."),
("RAID 1.","Espelhamento de armazenamento não monitora tráfego."),
("Servidor DHCP.","Distribui parâmetros de rede, não caracteriza detecção de intrusão."),
("IPS é obrigatoriamente passivo e só gera alertas.","IPS é capaz de prevenção ativa conforme instalação e configuração.")]),
(V, "COBIT · COBIT 2019: EDM, APO, BAI, DSS e MEA", CRM+" Q25/Q45",
"""### Governança versus gestão em cenários organizacionais
COBIT 2019 separa objetivos de governança (EDM: avaliar, direcionar, monitorar) de objetivos de gestão (APO: alinhar, planejar, organizar; BAI: construir, adquirir, implementar; DSS: entregar, atender, suportar; MEA: monitorar, avaliar, analisar desempenho/conformidade). Não classifique pelo verbo monitorar isolado: EDM monitora direção e resultados de governança; MEA examina desempenho e controle no contexto de gestão.

**Exemplo:** alta direção define tolerância ao risco e prioridades da digitalização; equipe planeja recursos (APO), implanta portal (BAI), atende incidentes (DSS) e acompanha desempenho/conformidade (MEA). A direção avalia se resultado atende objetivos institucionais (EDM).""",
"Qual domínio COBIT 2019 corresponde ao nível de governança que avalia valor, direciona e monitora resultados?",
[("EDM.","É o domínio de governança; os demais listados são objetivos de gestão."),
("DSS.","Abrange entrega, serviços e suporte operacional."),
("BAI.","Abrange construção, aquisição e implementação."),
("APO.","Abrange alinhamento, planejamento e organização da gestão.")]),
(V, "Serviços · ITIL 4: incidente, problema, mudança e requisição", CRM+" Q29",
"""### Restaurar, investigar e modificar com controle
Incidente é interrupção ou redução não planejada da qualidade; problema é causa real ou potencial de um ou mais incidentes; requisição de serviço é solicitação normalmente predefinida; mudança altera algo que pode afetar serviços. Gerenciamento de incidentes busca restaurar serviço; de problemas reduz probabilidade/impacto, investiga causas e pode registrar workaround; habilitação de mudança gerencia riscos e autorizações para alterações. Mudança emergencial não significa ausência de avaliação e registro.

**Exemplo:** portal fica indisponível, equipe restaura por reinício: incidente. Falhas recorrentes levam à investigação de causa: problema. Correção permanente requer alterar versão do componente: mudança. Pedido rotineiro aprovado de uma conta padrão: requisição. O mesmo evento pode originar registros distintos.""",
"Uma indisponibilidade recorrente foi contornada, e a equipe procura a causa subjacente para impedir novas ocorrências. Qual prática predomina agora?",
[("Gerenciamento de problemas.","A restauração imediata já ocorreu; busca-se causa e prevenção de recorrência."),
("Gerenciamento de incidentes como única atividade possível.","O foco imediato de incidentes é restabelecimento, distinto da investigação de causa."),
("Gerenciamento de requisições de serviço.","O evento é falha recorrente, não pedido predefinido."),
("Encerrar todo registro ao recuperar o serviço.","A recorrência justifica investigação e acompanhamento.")]),
(V, "Planejamento · PDTI/PDTIC e alinhamento estratégico", CRM+" Q46; "+BIR+" 1.2",
"""### Diagnosticar necessidades, priorizar e medir
PDTI deve partir de necessidades institucionais, situação atual, objetivos, riscos, prioridades, recursos e indicadores. Alinhamento estratégico traduz metas de serviço público em iniciativas de TI; direção estabelece prioridades e equipe detalha plano. Não confunda catálogo de ativos com plano nem plano diretor com lista fixa de compras. Indicadores precisam ter unidade, meta, periodicidade, responsável e fonte.

**Exemplo:** objetivo municipal é reduzir tempo de emissão de documentos. A TI mede fluxo atual, identifica gargalo de integração, planeja automatização, custos, riscos, responsável e prazo. Mede tempo de conclusão e satisfação após mudança. Comprar servidores sem demonstrar relação com o objetivo não comprova alinhamento.""",
"Qual elemento diferencia um PDTI adequado de uma lista de compras?",
[("Vincular necessidades e prioridades a objetivos, recursos, riscos e indicadores.","Permite justificar e monitorar resultados e revisar iniciativas."),
("Relacionar marcas de equipamentos sem identificar problema público.","Não fundamenta escolhas em objetivos ou necessidades."),
("Manter metas secretas e sem responsáveis.","Prejudica monitoramento e responsabilização."),
("Tratar toda demanda da mesma forma, sem capacidade ou risco.","Priorização e análise de recursos são essenciais.")]),
(V, "Ágil · Scrum, Kanban, WIP e métricas de fluxo", CRM+" Q49; "+BIR+" 1.4",
"""### Scrum e Kanban sem trocar termos
Scrum organiza trabalho em Sprints e possui papéis/responsabilidades de Product Owner, Scrum Master e Developers (Scrum Team); Product Backlog é lista emergente ordenada, Sprint Backlog é plano da Sprint e Incremento atende Definition of Done. Sprint Review inspeciona resultado e adaptação futura; Retrospective analisa como melhorar forma de trabalho. Kanban visualiza fluxo, limita trabalho em progresso (WIP), mede tempos e promove melhoria. Pode complementar Scrum, sem exigir cadência fixa de Sprints.

**Exemplo:** equipe mantém 20 itens iniciados e só conclui dois. Limitar WIP ajuda a reduzir multitarefa e tornar gargalo visível. Na Sprint Review, demonstra incremento aos interessados; na retrospectiva, propõe melhorar testes. Não confunda review com retrospectiva.""",
"Uma equipe identifica excesso de tarefas simultaneamente em andamento. Qual prática Kanban atua diretamente sobre esse problema?",
[("Limites de WIP e monitoramento do fluxo.","Restringir itens em andamento ajuda a revelar gargalos e melhorar fluxo."),
("Obrigar criação de novos itens sem concluir anteriores.","Aumentaria o trabalho em progresso."),
("Eliminar toda política explícita de trabalho.","Kanban busca tornar políticas e fluxo visíveis."),
("Transformar a retrospectiva em reunião de aprovação jurídica.","Não corresponde à finalidade de retrospectiva nem a controle de WIP.")]),
(L, "Proteção de dados · LGPD: bases legais e dados sensíveis", CRM+" Q41; "+BIR+" 7.1/7.2",
"""### Poder Público, finalidade e bases legais
LGPD não determina consentimento como única base legal. Para dados pessoais, art. 7º prevê hipóteses; dados sensíveis requerem analisar art. 11. O art. 23 trata da finalidade pública e exercício de competências legais ou atribuições do serviço público, com informação clara sobre tratamento e indicação de encarregado nos termos legais. Necessidade limita coleta ao que é pertinente; segurança exige medidas adequadas. Não confunda transparência da política de tratamento com divulgação irrestrita de dados pessoais.

**Exemplo:** prefeitura precisa administrar benefício legalmente previsto; deve identificar finalidade e base aplicável, coletar dados necessários, restringir acessos e informar práticas. Consentimento não deve ser escolhido automaticamente apenas porque há dado pessoal. Fonte: [LGPD, texto compilado](https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm), arts. 6, 7, 11 e 23. Confira vigência.""",
"Um serviço público trata dados necessários à execução de atribuição legal. Qual postura é adequada?",
[("Identificar a base legal aplicável, finalidade pública e necessidade, e implementar proteção.","A LGPD exige enquadramento e princípios; consentimento não é única hipótese."),
("Sempre publicar todos os dados pessoais em nome da transparência.","Transparência de tratamento não autoriza exposição irrestrita."),
("Obter consentimento e dispensar segurança.","Consentimento não elimina os demais deveres."),
("Tratar todo dado indiscriminadamente porque o agente é público.","Finalidade e necessidade também vinculam o Poder Público.")]),
(L, "Transparência · LAI: transparência ativa, passiva e restrições", BIR+" 7.3",
"""### Solicitação de acesso, resposta e proteção de dados
Transparência ativa é divulgação por iniciativa do órgão; passiva é resposta a pedido. A LAI art. 10 permite pedir informação de interesse público sem explicar os motivos. Art. 11 prevê acesso imediato quando disponível; quando não possível, resposta no prazo máximo de 20 dias, com eventual prorrogação de 10 mediante justificativa expressa e ciência ao requerente. Informação pessoal exige análise dos limites e hipóteses legais; acesso parcial com ocultação de trecho restrito pode permitir atendimento do interesse público.

**Exemplo:** cidadão pede despesas agregadas de serviço. O órgão verifica informações disponíveis, presta acesso imediato se possível, ou acompanha prazo e eventual justificativa. Se planilha contém dados pessoais desnecessários à finalidade, avalie divulgação parcial conforme legislação. Fonte: [Lei 12.527/2011, arts. 10–11](https://planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm).""",
"Um pedido de informação de interesse público não pode ser atendido imediatamente. Pela regra do art. 11 da LAI, qual prazo se aplica?",
[("Até 20 dias, prorrogáveis por mais 10 mediante justificativa expressa e ciência do requerente.","É a regra legal para resposta quando não é possível acesso imediato."),
("Sempre 30 dias sem justificativa.","A prorrogação depende de justificativa expressa."),
("Prazo ilimitado se o pedido não explicar a motivação.","A motivação do pedido de interesse público não pode ser exigida."),
("Exatamente 10 dias, sem possibilidade de prorrogação.","A lei prevê até 20 dias e hipótese de 10 adicionais.")]),
(L, "Contratações públicas · ETP, termo de referência e fiscalização", BIR+" 6.1–6.4",
"""### Da necessidade ao aceite do contrato de tecnologia
Na Lei 14.133/2021, a fase preparatória trata planejamento. O ETP fundamenta necessidade e análise de solução; TR ou documento pertinente especifica objeto e condições de execução, critérios de medição e aceite. A fiscalização acompanha execução contratual e registra ocorrências, conforme atribuições e art. 117. Evite indicar marca sem enquadramento e justificativa legal; prefira requisitos objetivos ligados ao interesse público, sem direcionamento indevido.

**Exemplo:** prefeitura precisa manter links de comunicação. ETP analisa alternativas e riscos; TR define capacidade, disponibilidade, método de medição, atendimento e aceite; fiscal verifica evidências do mês e comunica desconformidade conforme contrato. Um relatório de fornecedor não prova sozinho cumprimento. Fonte: [Lei 14.133/2021](https://planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm), arts. 18 e 117; consultar versão vigente.""",
"Qual sequência descreve corretamente a contratação planejada de uma solução de TI?",
[("ETP fundamenta necessidade e alternativa, TR define requisitos/aceite e fiscalização acompanha execução.","Distingue planejamento, especificação e gestão da execução."),
("ETP comprova aceite depois da entrega e substitui fiscalização.","Estudo preliminar é da fase de planejamento, não do aceite."),
("TR deve conter somente nome de fabricante, sem requisitos mensuráveis.","Objeto precisa de especificação e critérios apropriados."),
("Fiscalização termina automaticamente quando contrato é assinado.","É justamente durante a execução que o acompanhamento é necessário.")]),
]
