"""Adaptações de guias existentes para títulos equivalentes da trilha anterior.
Cada adaptação tem um caso resolvido próprio; a teoria original da aula não muda.
Não equivale a uma segunda revisão factual integral.
"""
ADAPTATIONS = [
  [
    "Interpretação, inferência e pressuposição (aprofundamento)",
    "Interpretação: inferência e pressupostos",
    "O sistema reduziu parte dos atrasos. Podemos afirmar que eliminou todos?",
    "Não. Parte não equivale a todos. A conclusão excede o texto."
  ],
  [
    "Oficina: Reescrita de enunciados preservando sentido",
    "Interpretação: inferência e pressupostos",
    "Trocar 'pode reduzir o risco' por 'elimina o risco' preserva sentido?",
    "Não. Transforma possibilidade em certeza e redução em eliminação."
  ],
  [
    "Oficina: Clareza, correção e precisão em parecer técnico",
    "Interpretação: inferência e pressupostos",
    "Reescreva: 'Foi detectado problemas e tudo foi resolvido', sabendo apenas que a rede voltou.",
    "Foram detectados problemas e a conectividade foi restabelecida. Não declare causa ou resolução integral sem evidência."
  ],
  [
    "Concordância e pontuação",
    "Pontuação: sujeito e predicado",
    "Corrija: 'Os servidores, apresentou falhas'.",
    "Os servidores apresentaram falhas. Retire a vírgula entre sujeito e verbo e aplique concordância plural."
  ],
  [
    "Pontuação: orações e restrições",
    "Pontuação: sujeito e predicado",
    "Compare 'os alunos que estudaram passaram' e 'os alunos, que estudaram, passaram'.",
    "Na primeira, a oração restringe o grupo; na segunda, explica uma característica atribuída ao grupo referido."
  ],
  [
    "Concordância verbal: sujeito composto e impessoalidade",
    "Concordância verbal e haver/fazer",
    "Complete: '___ o diretor e os técnicos' com chegar, usando concordância plural; e '___ três vagas' com haver existencial.",
    "Chegaram o diretor e os técnicos; há três vagas. No sujeito composto posposto, a concordância com o núcleo mais próximo também pode ser admitida conforme a construção."
  ],
  [
    "Crase e regência: condições de ocorrência",
    "Crase e regência",
    "Entreguei o documento à diretora ou a ela? Qual exige crase?",
    "À diretora: a + a. A ela: pronome pessoal, sem artigo. Ambas podem estar corretas."
  ],
  [
    "Concordância, regência, crase e pontuação (aprofundamento)",
    "Crase e regência",
    "Corrija: 'Fazem dois anos que os documentos, foi enviado a diretoria'.",
    "Faz dois anos que os documentos foram enviados à diretoria. Fazer impessoal, concordância plural e regência com artigo; sem vírgula entre sujeito e verbo."
  ],
  [
    "Ortografia e acentuação",
    "ACCESS 2027: Português · Acentuação: oxítonas, paroxítonas e proparoxítonas",
    "Qual a diferença entre análise e analise?",
    "Análise é substantivo proparoxítono acentuado; analise pode ser forma verbal paroxítona sem acento."
  ],
  [
    "Coesão, coerência e reescrita de períodos (aprofundamento)",
    "Coesão: referência e conectivos",
    "Reescreva sem ambiguidade: 'O técnico falou ao diretor que seu servidor falhou', sabendo que era o servidor do diretor.",
    "O técnico informou ao diretor que o servidor do diretor havia falhado. A referência deixa de ser ambígua."
  ],
  [
    "Coesão, coerência e conectivos",
    "Coesão: referência e conectivos",
    "'Embora tenha chovido, o evento ocorreu'. Qual relação?",
    "Concessão: apresenta uma circunstância que não impediu o evento."
  ],
  [
    "Proposições, implicação e equivalências (aprofundamento)",
    "Implicação e contrapositiva",
    "P→Q equivale a qual expressão com ou?",
    "¬P∨Q. Ambas são falsas apenas quando P é verdadeira e Q falsa."
  ],
  [
    "Condicional, contrapartida e contrapositiva",
    "Implicação e contrapositiva",
    "Qual a negação de P→Q?",
    "P∧¬Q. É o único cenário em que a implicação é falsa."
  ],
  [
    "Oficina: Condicionais, conjuntos e seleção de candidatos",
    "Implicação e contrapositiva",
    "Se certificado válido implica bônus, receber bônus prova certificado?",
    "Não. A recíproca não decorre da condição; pode existir outra regra de bônus."
  ],
  [
    "Análise combinatória: arranjos e combinações",
    "ACCESS 2027: Matemática · Análise combinatória",
    "Entre 6 candidatos, quantas equipes de três sem cargos? E três cargos distintos?",
    "C(6,3)=20 equipes; 6×5×4=120 atribuições de cargos."
  ],
  [
    "Conjuntos, probabilidade e combinatória (aprofundamento)",
    "Conjuntos e inclusão-exclusão",
    "Em 30 pessoas, 18 estudam Redes, 15 Segurança e 8 ambas. Quantas não estudam nenhuma?",
    "União=18+15−8=25. Complemento=30−25=5."
  ],
  [
    "Oficina: Probabilidade, contagem e interpretação de risco",
    "Probabilidade condicional e independência",
    "Entre 200 alertas, 4 foram confirmados. Qual frequência observada? Isso garante a chance do próximo?",
    "4/200=2%. É frequência do conjunto observado; não garante probabilidade individual futura."
  ],
  [
    "Equações, progressões e análise de problemas (aprofundamento)",
    "ACCESS 2027: Matemática · Equações do 1º grau",
    "O dobro de um número somado a 5 é 29. Qual número?",
    "2x+5=29; 2x=24; x=12. Substitua para conferir."
  ],
  [
    "LGPD e administração pública",
    "Proteção de dados · LGPD: conceitos de dado pessoal e sensível",
    "Cadastro com nome, CPF e informação de saúde. Qual dado é sensível?",
    "A informação de saúde é dado pessoal sensível; nome e CPF são dados pessoais."
  ],
  [
    "LGPD: conceitos e agentes",
    "Proteção de dados · LGPD: conceitos de dado pessoal e sensível",
    "Uma organização decide finalidade e meios essenciais; terceiro trata dados em seu nome. Quais papéis?",
    "Controlador e, conforme a operação concreta, operador."
  ],
  [
    "LGPD: bases legais e princípios",
    "Proteção de dados · LGPD: bases legais e dados sensíveis",
    "Um cadastro exige dados desnecessários para o serviço. Consentimento elimina o problema?",
    "Não. Finalidade, adequação e necessidade continuam aplicáveis."
  ],
  [
    "LGPD: princípios, bases legais e agentes (aprofundamento)",
    "Proteção de dados · LGPD: bases legais e dados sensíveis",
    "Órgão coleta dados para política pública e fornecedor executa instruções. O clique de concordância resolve tudo?",
    "Não. Examine base legal, finalidade, necessidade, papéis e segurança conforme a LGPD."
  ],
  [
    "LGPD: bases legais e setor público",
    "Proteção de dados · LGPD: bases legais e dados sensíveis",
    "Prefeitura executa política pública. Consentimento é sempre obrigatório?",
    "Não. Examine as hipóteses legais aplicáveis, inclusive as específicas para dados sensíveis e Poder Público."
  ],
  [
    "Oficina: LGPD no atendimento público: base, finalidade e transparência",
    "Proteção de dados · LGPD: bases legais e dados sensíveis",
    "Portal exige histórico médico para emitir uma certidão sem relação com saúde. Qual princípio avaliar?",
    "Necessidade e adequação, além da finalidade e base legal. Não se justifica coletar informação só porque é possível."
  ],
  [
    "LGPD: direitos dos titulares",
    "Proteção de dados · LGPD: direitos, retenção e eliminação",
    "Titular pede correção de endereço incorreto. Qual direito está em jogo?",
    "Correção de dados incompletos, inexatos ou desatualizados. Verifique a identidade e processe conforme procedimento."
  ],
  [
    "LGPD: controlador, operador e encarregado",
    "Proteção de dados · LGPD: papéis de controlador, operador e encarregado",
    "Fornecedor determina uma finalidade própria para dados que recebeu. É necessariamente só operador?",
    "Não. O papel depende de quem toma decisões naquela operação; analise a finalidade e o tratamento concreto."
  ],
  [
    "Lei 14.133 e contratações de TI",
    "Contratações públicas · Lei 14.133: fases e planejamento",
    "Órgão escolhe marca antes de analisar necessidade. Qual falha de planejamento?",
    "Inverte a sequência: deve definir necessidade e avaliar alternativas, com justificativa para requisitos e eventual indicação de marca."
  ],
  [
    "Lei 14.133: fases e planejamento",
    "Contratações públicas · Lei 14.133: fases e planejamento",
    "Planejamento de contratação e fiscalização da execução são a mesma etapa?",
    "Não. Planejamento antecede seleção; fiscalização acompanha a execução contratual."
  ],
  [
    "Lei 14.133/2021: ETP, TR e contratos de TI (aprofundamento)",
    "Contratações públicas · ETP, termo de referência e fiscalização",
    "Fornecedor promete proteção completa, sem critério de restauração. O que falta no TR?",
    "Requisitos mensuráveis, como recuperação funcional em prazo definido, critérios de teste e aceite."
  ],
  [
    "Lei 14.133: ETP, TR e fiscalização",
    "Contratações públicas · ETP, termo de referência e fiscalização",
    "Qual documento analisa alternativas antes de especificar objeto, quando aplicável?",
    "ETP. O TR detalha condições e requisitos da contratação."
  ],
  [
    "Oficina: ETP, termo de referência e fiscalização de contratação de TI",
    "Contratações públicas · ETP, termo de referência e fiscalização",
    "Solução de backup contratada conclui cópias, mas falha em teste de retorno. Qual evidência importa?",
    "Resultado da restauração funcional comparado aos critérios de aceite e às metas contratuais."
  ],
  [
    "Lei de Acesso à Informação (LAI)",
    "Transparência · LAI: transparência ativa, passiva e restrições",
    "Prefeitura publica despesas sem requerimento. Qual modalidade?",
    "Transparência ativa."
  ],
  [
    "LAI, Governo Digital e transparência com privacidade (aprofundamento)",
    "Transparência · LAI: transparência ativa, passiva e restrições",
    "Relatório de despesas contém identificadores pessoais desnecessários. Deve negar todo acesso automaticamente?",
    "Não. Examine restrições e possibilidade de fornecer parte pública com proteção adequada dos dados."
  ],
  [
    "Transparência, LAI e proteção de dados",
    "Transparência · LAI: transparência ativa, passiva e restrições",
    "LGPD proíbe automaticamente divulgar toda informação sobre contratos públicos?",
    "Não. Analise finalidade, deveres de transparência, restrições e proteção dos dados pessoais."
  ],
  [
    "Lei 14.129 e governo digital",
    "Transparência · Governo Digital: simplificação e acesso",
    "Formulário online ainda exige impressão presencial sem necessidade. Qual problema?",
    "Digitalização sem simplificação efetiva. Verifique aplicabilidade das normas ao ente e alternativas de acesso."
  ],
  [
    "ITIL, incidentes e mudanças",
    "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "Sistema indisponível voltou após reinício. A causa ainda é desconhecida. Quais práticas atuam?",
    "Incidente para restaurar; problema para investigar causa; habilitação de mudança para correção controlada."
  ],
  [
    "ITIL: incidente, problema, mudança e serviço (aprofundamento)",
    "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "Falha recorrente recebe solução temporária e correção definitiva. Classifique.",
    "Contorno restaura incidente; investigação trata problema; alteração definitiva passa por controle de mudança."
  ],
  [
    "ITIL: incidente, problema e mudança",
    "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "Restabelecer serviço prova que a causa foi eliminada?",
    "Não. O serviço pode voltar com solução temporária; investigue a causa e controle a mudança."
  ],
  [
    "PDTI e governança",
    "Planejamento · PDTI/PDTIC e alinhamento estratégico",
    "Um plano lista equipamentos sem objetivos e responsáveis. Qual lacuna?",
    "Faltam necessidades vinculadas a objetivos, prioridades, responsáveis, recursos e indicadores."
  ],
  [
    "PDTI e indicadores de gestão",
    "Planejamento · PDTI/PDTIC e alinhamento estratégico",
    "Qual indicador mede resultado de continuidade: compras efetuadas ou indisponibilidade?",
    "Indisponibilidade, quando medida de acordo com objetivo e período."
  ],
  [
    "Oficina: Priorização de TI com risco, custo e responsabilidade",
    "Planejamento · PDTI/PDTIC e alinhamento estratégico",
    "Duas demandas competem por orçamento: estética de portal e falha crítica de recuperação. O que comparar?",
    "Impacto, probabilidade, urgência, custo, dependências, objetivos e responsáveis; justifique a prioridade."
  ],
  [
    "Governança x gestão, COBIT e PDTI (aprofundamento)",
    "COBIT · COBIT 2019: EDM, APO, BAI, DSS e MEA",
    "Direção define apetite a risco; gestão implanta controle. Qual domínio se liga à governança?",
    "EDM; implantação é atividade de gestão, associada a BAI conforme o objetivo."
  ],
  [
    "COBIT: objetivos de governança e gestão",
    "COBIT · COBIT 2019: EDM, APO, BAI, DSS e MEA",
    "Qual domínio trata entrega, serviço e suporte?",
    "DSS, domínio de gestão."
  ],
  [
    "Indicadores: SLA, SLO e SLI",
    "Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua",
    "Disponibilidade medida 99,7%, meta 99,9%. Qual é SLI e SLO?",
    "99,7% é valor observado do SLI; 99,9% é SLO."
  ],
  [
    "SLA, SLO e indicadores",
    "Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua",
    "Meta 99% em 100h, sem exclusões. Quanto de parada é permitido?",
    "1h (1% de 100h)."
  ],
  [
    "Oficina: SLA, SLI e SLO em gestão de serviços",
    "Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua",
    "Em 2.000 minutos, meta 99,5%, parada 15 min. Foi atingida?",
    "Não. Limite 10 min; disponibilidade observada 1.985/2.000=99,25%."
  ],
  [
    "Agilidade: Scrum e Kanban",
    "Ágil · Scrum, Kanban, WIP e métricas de fluxo",
    "Limite WIP=3 e três itens em execução. Deve iniciar quarto sem alterar a política?",
    "Não; conclua ou desbloqueie trabalho existente conforme a política."
  ],
  [
    "Ágil, Scrum, Kanban e métricas de entrega (aprofundamento)",
    "Ágil · Scrum, Kanban, WIP e métricas de fluxo",
    "8 itens terminam em uma semana. Qual métrica isso descreve?",
    "Throughput: quantidade entregue por unidade de tempo; não é duração de um item."
  ],
  [
    "Gestão de contratos de TI",
    "Contratos · Gestão de fornecedores e contratos de TI",
    "Fornecedor entrega software, mas não atende requisito funcional. Aceite é automático?",
    "Não. Compare a entrega com os requisitos e critérios de aceite e registre desvios."
  ],
  [
    "OSI, TCP/IP e encapsulamento (aprofundamento)",
    "Modelo OSI e TCP/IP",
    "Um quadro Ethernet chega a um roteador. O cabeçalho MAC original segue por toda a rota?",
    "Não. O roteador remove o quadro de entrada e prepara outro para o enlace seguinte; IP de destino normalmente permanece sem NAT."
  ],
  [
    "Subnetting IPv4, CIDR e VLSM (aprofundamento)",
    "IP · IPv4: máscaras binárias, CIDR e VLSM",
    "Em 192.168.2.130/26, qual rede e broadcast?",
    "Blocos de 64: rede .128 e broadcast .191; hosts .129–.190."
  ],
  [
    "Oficina: Sub-redes, sumarização e escolha da rota",
    "IP · IPv4: máscaras binárias, CIDR e VLSM",
    "192.168.0.0/25 e 192.168.0.128/25 podem ser resumidas em qual prefixo?",
    "192.168.0.0/24: blocos contíguos, alinhados e de igual tamanho."
  ],
  [
    "TCP: conexão e controle de fluxo",
    "Protocolos · TCP: handshake, sequência, ACK e retransmissão",
    "Receptor recebe bytes 500 a 699 em ordem. ACK?",
    "700, próximo byte esperado. A janela anunciada é outra informação, ligada ao fluxo."
  ],
  [
    "DNS, DHCP, TCP/UDP e diagnóstico (aprofundamento)",
    "Serviços · DNS, DHCP e sequência de diagnóstico",
    "PC recebeu IP e gateway, mas DNS fornecido não responde. Qual parâmetro e serviço investigar?",
    "Configuração de resolvedor recebida via DHCP e acesso ao serviço DNS."
  ],
  [
    "Oficina: Diagnóstico de rede sem confundir DNS, rota e firewall",
    "Serviços · DNS, DHCP e sequência de diagnóstico",
    "Nome resolve para IP correto, ping funciona, mas TCP da aplicação falha. Qual próximo passo?",
    "Testar porta, serviço em escuta e filtros no caminho. Ping não prova disponibilidade da aplicação."
  ],
  [
    "Processos, threads e escalonamento",
    "Processos · Processos, threads e escalonamento",
    "Dois threads do mesmo processo compartilham dados?",
    "Podem compartilhar espaço de memória do processo; sincronização pode ser necessária."
  ],
  [
    "Linux: permissões e usuários",
    "Arquivos · Sistemas de arquivos, permissões e ACL",
    "chmod 754: quais permissões de outros?",
    "4=r--, leitura apenas."
  ],
  [
    "Linux: processos, permissões, systemd e rede (aprofundamento)",
    "Arquivos · Sistemas de arquivos, permissões e ACL",
    "Serviço falha com erro permission denied em arquivo de configuração. Qual primeira hipótese?",
    "Conta do serviço e permissões do arquivo/diretório. Confira logs e acesso efetivo antes de alterar."
  ],
  [
    "Oficina: Análise de logs Linux, permissões e serviços",
    "Arquivos · Sistemas de arquivos, permissões e ACL",
    "Serviço rodando não consegue ler arquivo. Usar chmod 777 é primeira solução adequada?",
    "Não. Verifique usuário, grupo, ACL e logs; conceda apenas a permissão necessária."
  ],
  [
    "Active Directory, DNS e políticas de acesso (aprofundamento)",
    "Windows · AD DS, DNS SRV e Kerberos",
    "Estação navega na Internet, mas falha ao ingressar no domínio. Qual verificação inicial?",
    "DNS interno e registros SRV, conectividade ao controlador e horário; navegação pública não prova descoberta do domínio."
  ],
  [
    "Oficina: Troubleshooting de domínio Windows, DNS e GPO",
    "Windows · AD DS, DNS SRV e Kerberos",
    "Usuário autentica, mas política de computador não aplica. Qual diagnóstico?",
    "Confira OU do computador, vínculo, filtros e gpresult; autenticação bem-sucedida não garante aplicação de GPO."
  ],
  [
    "Virtualização, contêineres e RAID",
    "Virtualização · Hipervisor, vCPU, memória e migração P2V",
    "VM e contêiner são iguais quanto ao kernel?",
    "Não. VM normalmente executa sistema convidado com kernel próprio; contêiner costuma compartilhar kernel do ambiente hospedeiro."
  ],
  [
    "Virtualização, contêineres, RAID e backups (aprofundamento)",
    "Virtualização · Hipervisor, vCPU, memória e migração P2V",
    "Servidor virtual em RAID perde arquivos por exclusão. RAID recupera versão antiga?",
    "Não necessariamente. A redundância acompanha alterações; é preciso cópia histórica ou mecanismo de recuperação apropriado."
  ],
  [
    "Virtualização, containers e imagens",
    "Contêineres e Docker",
    "O banco grava só na camada gravável do contêiner. O que acontece ao removê-lo?",
    "Pode perder dados; use volumes e backup apropriados para persistência."
  ],
  [
    "RAID, snapshots e backups",
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "Snapshot está no mesmo equipamento que falhou por completo. Recuperação garantida?",
    "Não. Snapshot pode depender do storage original. Backup independente reduz falhas comuns."
  ],
  [
    "CIA, controle de acesso e autenticação",
    "Fundamentos · Confidencialidade, integridade, disponibilidade e autenticidade",
    "Conta autenticada altera arquivo sem autorização. Quais controles e propriedade estão envolvidos?",
    "Autorização precisa restringir alterações; a alteração indevida compromete integridade."
  ],
  [
    "Gestão de riscos e tratamento",
    "Governança · Inventário de ativos, classificação e riscos",
    "Risco inicial 4×3=12. Controle reduz probabilidade para 2, mantendo impacto 3. Residual?",
    "6, na escala didática dada. Avalie aceitação e eficácia do controle."
  ],
  [
    "Risco, controles e NIST CSF 2.0 (aprofundamento)",
    "Governança · Inventário de ativos, classificação e riscos",
    "Definir dono e apetite a risco pertence principalmente a qual função do CSF?",
    "Govern. Inventariar ativos e compreender riscos pertence principalmente a Identify."
  ],
  [
    "NIST CSF 2.0 e governança",
    "Governança · NIST CSF 2.0: Govern, Identify, Protect, Detect, Respond, Recover",
    "Equipe recupera funções após incidente. Qual função?",
    "Recover; as funções são complementares e não uma sequência rígida."
  ],
  [
    "NIST CSF 2.0 e função Govern",
    "Governança · NIST CSF 2.0: Govern, Identify, Protect, Detect, Respond, Recover",
    "Definir política de risco de fornecedores e responsabilidades é qual função?",
    "Govern, responsável por estratégia, política e supervisão."
  ],
  [
    "Autenticação multifator e acesso",
    "Identidades · MFA, TOTP e FIDO2/WebAuthn",
    "Senha + PIN configuram dois fatores distintos?",
    "Não; ambos são conhecimento."
  ],
  [
    "Oficina: Matriz de acesso, MFA e risco residual",
    "Identidades · MFA, TOTP e FIDO2/WebAuthn",
    "Recepção necessita consultar agenda, não excluir registros. Qual controle?",
    "Permissão restrita à função, com autenticação adequada. MFA não substitui autorização."
  ],
  [
    "Criptografia, backup e incidentes",
    "Criptografia simétrica, assimétrica e hash",
    "Arquivo cifrado foi apagado. Criptografia recupera o conteúdo?",
    "Não. Sigilo e recuperação são objetivos distintos; backup recuperável pode permitir restauração."
  ],
  [
    "Criptografia, TLS, hashes e IAM (aprofundamento)",
    "Criptografia · Assinatura digital, PKI e certificados",
    "HTTPS funciona, mas usuário acessa documento de outro setor. TLS resolve?",
    "Não. TLS protege comunicação; IAM e autorização devem restringir o objeto."
  ],
  [
    "OWASP Top 10 e aplicações",
    "Aplicações · BOLA/IDOR, controle de acesso e API",
    "API devolve documento alheio ao usuário autenticado. Qual problema?",
    "Falha de controle de acesso por objeto. Valide autorização no servidor."
  ],
  [
    "Incidentes, continuidade, RTO/RPO e recuperação (aprofundamento)",
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "RTO 120 min, RPO 10 min. Retorno 80, perda 30. Resultado?",
    "RTO cumprido; RPO excedido."
  ],
  [
    "RTO, RPO e continuidade",
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "Serviço A tolera perda de 10 min; serviço B tolera 24h. Devem ter mesmo RPO?",
    "Não necessariamente; as metas refletem necessidades e riscos diferentes."
  ],
  [
    "Oficina: Resposta a incidente com evidências e continuidade",
    "Resposta a incidentes e evidências",
    "Servidor sofre alteração massiva de arquivos e usuários perdem acesso. Deve restaurar antes de conter o problema?",
    "Não sem avaliar e conter o risco. Preserve evidências, siga procedimento e valide ambiente antes de recuperar."
  ],
  [
    "Modelagem relacional e índices",
    "Modelagem · Modelo entidade-relacionamento e cardinalidade",
    "Cliente tem vários pedidos. Onde guardar chave estrangeira?",
    "Na tabela Pedido, referenciando Cliente; índice pode ajudar consultas, mas não substitui restrição."
  ],
  [
    "Modelagem relacional, chaves e normalização (aprofundamento)",
    "Modelagem · Dependências funcionais e normalização 1FN/2FN/3FN",
    "Nome de cliente repetido em várias linhas de pedido. Como reduzir anomalias?",
    "Separe Cliente com chave e guarde referência em Pedido."
  ],
  [
    "Normalização e dependências funcionais",
    "Modelagem · Dependências funcionais e normalização 1FN/2FN/3FN",
    "Chave aluno_id+curso_id, nome_aluno depende só de aluno_id. Qual dependência?",
    "Parcial, incompatível com 2FN para atributo não primo nessas condições."
  ],
  [
    "SQL e transações",
    "SQL · DDL, DML, DCL e transações",
    "Qual comando desfaz uma transação não confirmada, em condições usuais?",
    "ROLLBACK. INSERT e UPDATE alteram dados, COMMIT confirma."
  ],
  [
    "SELECT, JOIN, GROUP BY e HAVING (aprofundamento)",
    "SQL · JOIN: INNER, LEFT e cardinalidade de relatórios",
    "Relatório deve mostrar todos os médicos, inclusive sem agendamento. Qual junção e contagem?",
    "LEFT JOIN a partir de médicos; COUNT(agendamento.id), agrupado pelo médico."
  ],
  [
    "Junções e agregações SQL",
    "SQL · JOIN: INNER, LEFT e cardinalidade de relatórios",
    "Pedido de R$100 tem três itens. SUM(pedido.total) após JOIN retorna quanto para esse pedido?",
    "R$300, indevidamente. Agregue na granularidade correta."
  ],
  [
    "Oficina: JOIN, agrupamento e contagem sem duplicar dados",
    "SQL · JOIN: INNER, LEFT e cardinalidade de relatórios",
    "Dois exames com 3 e 2 procedimentos. COUNT(*) após JOIN dá 5. Quantos exames distintos?",
    "2. Conte identificadores de exame distintos ou pré-agregue na granularidade do exame."
  ],
  [
    "ACID, isolamento, concorrência e índices (aprofundamento)",
    "Transações · ACID, isolamento e concorrência MVCC",
    "Transação lê mudança ainda não confirmada de outra. Qual fenômeno?",
    "Leitura suja. Níveis de isolamento e implementação determinam se é possível."
  ],
  [
    "ACID e isolamento transacional",
    "Transações · ACID, isolamento e concorrência MVCC",
    "Débito gravado, crédito falha antes do commit. Qual propriedade exige desfazer o débito?",
    "Atomicidade."
  ],
  [
    "Oficina: Transações concorrentes, isolamento e consistência",
    "Transações · ACID, isolamento e concorrência MVCC",
    "Duas transações tentam reservar a última vaga. Qual proteção além de BEGIN/COMMIT?",
    "Restrição ou atualização atômica adequada, isolamento e tratamento de conflitos, conforme o modelo."
  ],
  [
    "Índices e planos de execução",
    "Desempenho · Índices B-tree, composto e EXPLAIN",
    "Consulta retorna grande parte da tabela. Índice sempre será mais rápido?",
    "Não. Varredura sequencial pode ser mais econômica; observe plano e custos."
  ],
  [
    "Índices, B-tree e custo de consulta",
    "Desempenho · Índices B-tree, composto e EXPLAIN",
    "EXPLAIN mostra Seq Scan apesar de índice. Isso comprova defeito?",
    "Não. Seletividade, estatísticas e custo influenciam a decisão."
  ],
  [
    "Backup e recuperação em bancos",
    "Operação · Backup lógico, WAL, PITR e replicação",
    "Réplica recebe exclusão acidental. Qual mecanismo permite voltar ao instante anterior se logs e base estiverem disponíveis?",
    "PITR, conforme o SGBD e a cadeia de recuperação."
  ],
  [
    "Requisitos, testes e versionamento",
    "Requisitos · Elicitação, requisitos funcionais e não funcionais",
    "Sistema deve permitir agendar e retornar em até 2s sob carga definida. Classifique.",
    "Agendar é funcional; tempo de resposta é requisito não funcional. Critérios permitem testar; commits registram mudanças."
  ],
  [
    "Requisitos, histórias de usuário e modelagem (aprofundamento)",
    "Requisitos · Elicitação, requisitos funcionais e não funcionais",
    "História: recepcionista quer reservar horário sem conflito. Qual critério observável?",
    "Ao reservar horário ocupado, o sistema recusa nova reserva e informa conflito."
  ],
  [
    "Oficina: Histórias de usuário, critérios de aceite e testes",
    "Requisitos · Elicitação, requisitos funcionais e não funcionais",
    "'Sistema seguro' basta como critério de aceite?",
    "Não. Especifique comportamentos verificáveis, como recusar acesso não autorizado ao objeto e registrar o evento."
  ],
  [
    "API REST e controle de versão",
    "APIs · HTTP, REST, idempotência e erros",
    "Alterar API de forma incompatível sem avisar clientes. Qual problema?",
    "Quebra do contrato de integração; gerencie compatibilidade e versões."
  ],
  [
    "REST: recursos e métodos HTTP",
    "APIs · HTTP, REST, idempotência e erros",
    "Qual método é normalmente usado para consultar representação de recurso?",
    "GET, método seguro na semântica HTTP."
  ],
  [
    "REST, HTTP, APIs e autenticação web (aprofundamento)",
    "APIs · HTTP, REST, idempotência e erros",
    "Token válido e usuário sem permissão de objeto. Qual resposta típica?",
    "403; em alguns projetos, 404 pode ocultar existência do recurso. Autenticação não basta."
  ],
  [
    "APIs REST, idempotência e HTTP",
    "APIs · HTTP, REST, idempotência e erros",
    "POST de agendamento dá timeout; cliente repete. Como reduzir duplicação?",
    "Chave de idempotência e tratamento atômico do efeito, com política definida no servidor."
  ],
  [
    "Oficina: API HTTP: contratos, idempotência e falhas",
    "APIs · HTTP, REST, idempotência e erros",
    "Timeout prova que agendamento não foi gravado?",
    "Não. Verifique resultado ou repita com chave de idempotência conforme contrato."
  ],
  [
    "Testes, Git, CI/CD e qualidade (aprofundamento)",
    "CI/CD e análise de código",
    "Build passa mas teste de integração falha. Deve considerar release validada?",
    "Não. Trate falha, preserve rastreabilidade e respeite critérios de liberação."
  ],
  [
    "Testes: unidade, integração e sistema",
    "Testes · Testes de unidade, integração, E2E e aceitação",
    "500 testes unitários passam; cadastro falha no banco real. Qual lacuna?",
    "Validação de integração/sistema com dependências representativas."
  ],
  [
    "Git: commit, branch e merge",
    "Git: commits, branches e merges",
    "Duas branches alteram a mesma região de modo incompatível. O que fazer?",
    "Resolver conflito, revisar resultado e testar antes de integrar."
  ]
]

def extend_guides(guides):
    for title, base, example, solution in ADAPTATIONS:
        assert title not in guides, title
        original = guides[base]
        guides[title] = {**original, "example": example, "solution": solution,
                         "adapted_from": base}
