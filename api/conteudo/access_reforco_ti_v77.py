"""Casos técnicos novos, com evidência do edital ou questão de referência."""
from .access_reforco_basicas_v76 import CRM, BIR
from .access_reforco_ti_v76 import R, S, D, E, C, V, L, TI, UNI
ROWS = [
(R,"Modelo OSI e TCP/IP",CRM+" Q26/Q39",
"""### Qual camada resolve o problema?
Na divisão OSI, aplicação (7) oferece funções aos programas, apresentação (6) trata representação dos dados e sessão (5) de sessões; transporte (4) cuida de comunicação entre processos, rede (3) de endereçamento lógico e roteamento, enlace (2) de quadros no enlace local, física (1) de sinais. No TCP/IP de quatro camadas, as três superiores do OSI se agrupam conceitualmente como aplicação; a interface de rede cobre enlace e física.

**Caso:** uma estação resolve o endereço MAC do gateway e transmite quadro local. No roteador, a decisão de caminho usa IP de destino; no servidor, TCP direciona os dados à porta da aplicação. MAC e IP têm escopos diferentes. Em HTTP, o servidor da aplicação interpreta a requisição; um roteador comum não precisa compreender a página.""",
"Analise I. Roteamento por IP corresponde à camada 3 do OSI. II. TCP pertence ao transporte. III. Switch L2 decide pelo MAC na apresentação. Quais estão corretas?",
[("I e II, apenas.","IP/roteamento são rede e TCP é transporte. Switch L2 trabalha em enlace, não apresentação."),
("I e III, apenas.","III é falsa, pois MAC pertence ao enlace; II é verdadeira."),
("II e III, apenas.","I é verdadeira e III confunde camada 2 com camada 6."),
("I, II e III.","A terceira assertiva erra a camada de comutação por MAC.")]),
(R,"TCP: conexão e controle de fluxo",CRM+" Q26",
"""### TCP, UDP, janela e retransmissão
TCP oferece fluxo de bytes confiável e ordenado entre processos, confirmando recepção, retransmitindo perdas e controlando fluxo/congestionamento. UDP entrega datagramas sem estabelecer conexão TCP e não garante entrega, ordenação ou ausência de duplicatas. Aplicações podem implementar suas próprias garantias sobre UDP; QUIC é um exemplo de protocolo construído sobre UDP.

**Diagnóstico:** a janela de recepção informa quanto o destino pode aceitar; o controle de congestionamento considera a capacidade da rede. Se a aplicação no destino lê lentamente, a janela pode diminuir. Não confunda janela de recepção com tamanho de pacote, e não afirme que UDP é sempre mais rápido em qualquer aplicação.""",
"Uma aplicação utiliza UDP e precisa detectar mensagens perdidas e recuperar somente as necessárias. Qual alternativa descreve o cenário?",
[("A aplicação ou um protocolo superior deve implementar detecção/recuperação, pois UDP não fornece essas garantias.","UDP não faz retransmissão e ordenação confiáveis automaticamente."),
("UDP confirma e retransmite todo datagrama por padrão.","Essas garantias não fazem parte do UDP."),
("O IP de destino indica a posição do datagrama na sequência.","Endereço IP identifica destino, não ordem de mensagem da aplicação."),
("A camada física fornece, sozinha, entrega fim a fim ordenada.","A camada física transporta sinais; não fornece tal semântica.")]),
(S,"Contêineres e Docker", BIR,
"""### Imagem, contêiner e volume
Imagem é artefato usado para criar contêineres; contêiner é uma instância em execução ou parada. Contêineres normalmente compartilham kernel compatível do host e têm isolamento de processos e recursos; VMs executam sistemas convidados com seus próprios kernels. Volumes conservam dados independentemente do ciclo normal do contêiner; a camada gravável do contêiner não é estratégia robusta de persistência.

**Caso:** uma aplicação é reconstruída com nova imagem, e o contêiner antigo é removido. Dados armazenados em volume persistente previamente montado podem permanecer; gravar apenas na camada descartável arrisca perda ao substituir a instância. Consulte [Docker — conceitos de contêiner](https://docs.docker.com/learn/content/what-is-a-container/). Volume não é backup por si só.""",
"Uma aplicação com banco de dados executa em contêineres que são periodicamente substituídos. Qual arquitetura preserva melhor os dados entre substituições?",
[("Usar volume persistente apropriado ou banco externo, com backup testado.","Separa persistência do ciclo de vida da instância descartável."),
("Guardar tudo na camada gravável do contêiner e removê-lo ao atualizar.","A camada gravável pode ser perdida com a remoção da instância."),
("Confiar apenas na imagem original, que recebe automaticamente as gravações.","A imagem base não incorpora automaticamente dados de execução."),
("Usar mais cópias da mesma imagem, sem armazenamento persistente.","Quantidade de imagens não assegura persistência dos dados produzidos.")]),
(S,"RAID, snapshots e backups",CRM+" Q28",
"""### Cadeia de restauração e cópias
Backup completo copia todo o conjunto selecionado. Incremental copia alterações desde a referência anterior da cadeia; diferencial costuma copiar o que mudou desde o último completo. Para recuperar incremental clássico, restaure o completo e a sequência necessária de incrementais; no diferencial clássico, completo mais diferencial escolhido. Sistemas sintéticos e outras tecnologias podem adotar mecanismos diferentes.

**Exemplo:** completo domingo, incrementais segunda e terça. Para restaurar terça no modelo clássico, são necessários domingo, segunda e terça. Em diferenciais, domingo + terça basta. RAID reduz impacto de certas falhas físicas; snapshot preserva estado em determinado instante, mas pode depender do mesmo armazenamento. Faça teste periódico de restauração e cópias independentes.""",
"Um servidor usa backup completo no sábado e incrementais clássicos no domingo e segunda. Qual conjunto é normalmente necessário para recuperar o estado de segunda?",
[("Completo de sábado e incrementais de domingo e segunda.","A cadeia incremental depende das alterações desde cada referência anterior."),
("Somente o incremental de segunda.","Ele não contém necessariamente o estado completo nem as mudanças anteriores."),
("Completo de sábado mais o incremental de segunda, dispensando domingo.","Esse raciocínio corresponde mais ao diferencial clássico, não ao incremental."),
("O último snapshot no mesmo volume sempre é suficiente, mesmo se o volume for perdido.","Snapshot dependente do armazenamento pode se perder junto com ele.")]),
(D,"JOIN e cardinalidade",BIR,
"""### JOIN, NULL e filtros de correspondência
INNER JOIN conserva combinações com correspondência. LEFT JOIN conserva todas as linhas da tabela esquerda e produz NULL para atributos da direita sem correspondência. Uma relação 1:N pode repetir a entidade da esquerda uma vez por filho; não é erro por si só. COUNT(coluna) não conta NULL; COUNT(*) conta linhas.

**Exemplo:** setores A e B; A possui dois chamados, B nenhum. O LEFT JOIN retorna três linhas: duas de A e uma de B com chamado NULL. Agrupar por setor e usar COUNT(chamado.id) dá A=2, B=0; COUNT(*) daria B=1. Um filtro da tabela direita no WHERE pode eliminar a linha NULL e frustrar a preservação da esquerda.""",
"Para listar todos os departamentos e contar seus chamados abertos, inclusive departamentos sem chamados, qual estratégia é adequada?",
[("LEFT JOIN com a condição de chamado aberto no ON, agrupando por departamento e contando o ID do chamado.","Preserva departamentos sem correspondência e COUNT(id) ignora NULL."),
("INNER JOIN e COUNT(*).","Departamentos sem chamados correspondentes são excluídos."),
("LEFT JOIN com WHERE status='aberto', sem tratar NULL.","O WHERE elimina linhas sem correspondência, retirando departamentos sem chamados abertos."),
("CROSS JOIN e COUNT(*).","Produto cartesiano combina departamentos com chamados sem relação.")]),
(E,TI+"Documentação técnica e rastreabilidade", BIR,
"""### Do requisito à evidência de aceite
Requisito funcional descreve comportamento; não funcional descreve característica ou restrição mensurável. Um requisito com ID permite vincular história, teste, revisão e versão. Rastreabilidade direta mostra como a necessidade foi implementada e testada; inversa permite identificar de qual requisito veio um teste ou componente.

**Exemplo:** R17 exige exportação CSV; critério C17 determina campos e codificação, teste T17 verifica resultado. Se a exportação muda para JSON, a equipe identifica contrato, testes, documentação e integração afetados. A documentação de implantação (versão, configuração e rollback) é diferente do relatório de testes. Evite “sistema rápido” sem condição verificável.""",
"Uma mudança em R17 afeta a integração de dados. Qual prática permite identificar com maior precisão as evidências de teste que precisam ser atualizadas?",
[("Relacionar requisito, critério de aceite, caso de teste e versão em matriz de rastreabilidade.","Permite navegar entre necessidade, implementação e verificação."),
("Apenas contar linhas adicionadas no código.","Quantidade de linhas não mostra quais requisitos foram afetados."),
("Excluir toda documentação e repetir somente os testes que falharam antes.","Mudanças podem afetar cenários antes aprovados."),
("Criar uma nova cópia do sistema sem associar requisitos.","A cópia não resolve o problema de rastreabilidade.")]),
(E,TI+"Programação orientada a objetos: polimorfismo e encapsulamento",BIR,
"""### Sobrescrita, sobrecarga, interface e composição
Sobrescrita é a redefinição de comportamento herdado conforme as regras da linguagem; sobrecarga, em linguagens que a suportam, seleciona métodos pelo conjunto de parâmetros. Encapsular significa proteger invariantes e controlar operações sobre o estado. Composição permite delegar comportamento a outro objeto; herança modela especialização. Polimorfismo permite chamar a mesma operação por contrato e obter implementações diferentes.

**Exemplo:** RelatorioPDF e RelatorioCSV implementam Exportador.exportar(). Um serviço recebe um Exportador e invoca exportar sem conhecer detalhes. Trocar a implementação não exige editar o consumidor; a interface define o contrato. Não basta ter classes para haver baixo acoplamento.""",
"Um serviço recebe uma interface Armazenamento e usa a operação salvar(), que pode ser implementada por banco local ou armazenamento remoto. Qual conceito explica a possibilidade de trocar a implementação mantendo a chamada?",
[("Polimorfismo por contrato comum.","Uma mesma operação pode ser realizada de modos distintos pelo objeto escolhido."),
("Sobrecarga obrigatória de salvar() por quantidade de parâmetros.","A troca descrita mantém a mesma operação, não exige assinaturas diferentes."),
("Acesso direto a todo estado interno de cada objeto.","O consumidor depende do contrato, não dos detalhes internos."),
("Herança múltipla obrigatória de classes concretas.","Interfaces e composição podem permitir a troca sem essa técnica.")]),
(C,"OWASP Top 10 e aplicações", CRM+" Q32",
"""### Riscos de aplicação: compare causa e controle
OWASP Top 10 é referência de categorias de riscos, não certificação de ausência de vulnerabilidade. O [Top 10 de 2025](https://top10.owasp.org/2025/pt-BR/) mantém destaque para controle de acesso quebrado, além de categorias como injeção e falhas criptográficas. A numeração pode mudar entre edições; confira qual versão a questão menciona.

**Caso:** um usuário autenticado abre registro de outra pessoa alterando o identificador solicitado. O servidor precisa validar a autorização sobre aquele recurso, não apenas verificar se a sessão é válida. Consultas parametrizadas ajudam contra injeção SQL, mas não corrigem sozinhas esse controle de acesso. Aplique menor privilégio, teste casos negativos e registre eventos relevantes sem expor segredos.""",
"Uma aplicação autentica o usuário, mas entrega dados de outro usuário mediante solicitação de um registro sem validar sua autorização. Qual medida corrige diretamente a falha?",
[("Verificar no servidor a permissão do usuário sobre cada registro solicitado.","Autenticação comprova identidade, autorização define acesso ao objeto."),
("Ocultar o botão de consulta somente na interface.","O controle precisa ser aplicado no servidor, não só visualmente."),
("Ativar apenas criptografia do disco.","Protege contra determinados acessos ao armazenamento, não corrige autorização da API."),
("Eliminar todos os logs de segurança.","Não resolve controle de acesso e prejudica investigação.")]),
(C,"RTO, RPO e continuidade",BIR,
"""### Transforme os objetivos de recuperação em critérios verificáveis
RTO (objetivo de tempo de recuperação) indica o objetivo para restabelecer o serviço; RPO (objetivo de ponto de recuperação) limita a perda de dados medida no tempo. Menor RPO costuma exigir pontos de recuperação mais frequentes; menor RTO, restauração ou failover mais rápido. Nenhum deles é garantia automática de desempenho medido.

**Caso:** parada às 10:00, última cópia consistente às 09:40 e retorno às 11:15. Recuperação levou 75 minutos; janela de dados potencialmente perdida é 20 minutos. Se as metas eram RTO de 60 min e RPO de 30 min, o RTO falhou e o RPO foi atendido. Simular recuperação é essencial para demonstrar resultados.""",
"Um serviço ficou indisponível às 13h. Voltou às 14h30, usando dados consistentes de 12h50. As metas são RTO 2 h e RPO 5 min. Qual conclusão?",
[("RTO atendido e RPO não atendido.","Tempo de retorno=90 min, inferior a 120; janela de dados=10 min, superior a 5."),
("Ambos atendidos.","A janela de recuperação de dados é maior que 5 minutos."),
("RTO não atendido e RPO atendido.","O retorno foi dentro de 2 horas, mas a perda possível supera a meta."),
("Ambos não atendidos.","O objetivo de tempo de 2 horas foi cumprido.")]),
(V,"ITIL: incidente, problema e mudança",CRM+" Q29",
"""### Serviço restaurado não significa causa eliminada
Incidente busca restabelecer o serviço normal com rapidez; gestão de problemas investiga causas e reduz impactos de recorrências; habilitação de mudanças avalia risco e autoriza alterações; requisição de serviço é solicitação predefinida, como acesso autorizado. Uma única falha pode gerar registros relacionados sem se tornar o mesmo tipo de atividade.

**Caso:** um sistema perde conexão várias vezes. A equipe usa um procedimento temporário para retomar o atendimento (incidente); reúne logs e identifica componente defeituoso (problema); programa substituição com avaliação de impacto e retorno (mudança). Prioridade deve considerar o impacto e urgência conforme critérios definidos; não basta a ordem de chegada.""",
"Após restaurar três vezes um serviço instável com procedimento temporário, qual ação pertence principalmente à gestão de problemas?",
[("Investigar a causa das ocorrências e propor ação que reduza a recorrência.","Busca causa e redução do impacto de incidentes repetidos."),
("Registrar apenas o horário de retorno e encerrar a investigação.","Isso documenta recuperação, não elimina ou gerencia a causa."),
("Autorizar qualquer alteração sem avaliar risco e impacto.","Mudanças precisam do controle aplicável, não autorização indiscriminada."),
("Tratar todas as interrupções como requisições de acesso.","Solicitação predefinida e falha de serviço têm naturezas diferentes.")]),
(L,TI+"Especificação técnica e critérios de aceite em TI", BIR,
"""### Requisito mensurável, ETP e termo de referência
A fase preparatória da contratação deve responder à necessidade pública e justificar a solução. O ETP caracteriza o problema e avalia alternativas quando aplicável; o termo de referência define condições e requisitos do objeto conforme o caso; critérios de aceite verificam a entrega. A [Lei 14.133/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm) traz definições e regras de planejamento; normas locais podem detalhar procedimentos.

**Exemplo:** “servidor excelente” é vago. Um critério pode estabelecer carga, cenário de teste, capacidade, disponibilidade e evidência esperada, desde que justificados pela necessidade e sem restringir indevidamente a competição. A fiscalização compara entrega e obrigações pactuadas, registra ocorrências e encaminha providências conforme atribuições.""",
"Uma prefeitura necessita contratar solução de armazenamento. Qual critério de aceite é mais verificável?",
[("Comprovar capacidade útil contratada e executar teste de restauração definido no termo de referência.","Associa requisitos objetivos a evidência operacional."),
("Entregar uma solução considerada moderna pela equipe, sem parâmetros.","Moderna é descrição subjetiva sem critério de verificação."),
("Exigir preferência comercial de um servidor sem justificativa técnica.","Preferência pessoal não fundamenta restrição competitiva."),
("Aceitar a solução apenas pela propaganda do fornecedor.","Material comercial não demonstra atendimento efetivo às obrigações.")]),
(L,TI+"Segurança de dados e governança de dados no Poder Público",CRM+" Q41; "+BIR,
"""### Finalidade pública, necessidade e segurança
A LGPD também abrange municípios. O tratamento pelo poder público tem disciplina específica (arts. 23 e seguintes), observando finalidade pública, interesse público e competências legais. Necessidade limita dados ao que for pertinente para a finalidade; transparência não equivale a divulgação irrestrita de informações pessoais. O art. 46 prevê medidas de segurança adequadas; controlador, operador e encarregado têm funções distintas.

**Caso:** sistema municipal de agendamento precisa de identificação e contato para executar o serviço. Dados alheios à finalidade não devem ser coletados por mera conveniência; acessos devem seguir atribuições e registros, sem exposição pública indiscriminada. Consulte a [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm) e normas da ANPD; não suponha que consentimento é a única base legal.""",
"Um órgão disponibiliza painel público de atendimentos. Qual abordagem concilia transparência e proteção de dados?",
[("Publicar indicadores agregados adequados e restringir acesso aos dados pessoais conforme finalidade e competência.","A divulgação de indicadores não exige expor indiscriminadamente identificação individual."),
("Publicar todos os documentos e dados pessoais por ser órgão público.","Transparência não elimina limites legais de proteção de dados."),
("Dispensar qualquer regra de segurança porque a LGPD só trata empresas privadas.","A lei alcança também entes públicos."),
("Presumir que qualquer consentimento autoriza toda finalidade futura.","Finalidade, adequação e necessidade continuam aplicáveis ao tratamento.")]),
]
