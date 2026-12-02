"""Guias de revisão para os tópicos-base e temas de engenharia ainda sem introdução específica."""
MORE_GUIDES = {
  "Interpretação: inferência e pressupostos": {
    "simple": "Inferência é conclusão apoiada pelo texto; pressuposto é informação apresentada como já conhecida por uma construção linguística.",
    "association": "Uma pista permite concluir algo; uma expressão como 'voltou a' já traz a ideia de retomada.",
    "steps": [
      "Leia o comando da questão.",
      "Localize a expressão relevante.",
      "Separe o que foi afirmado do que está implícito.",
      "Rejeite conclusões sem apoio no texto."
    ],
    "example": "O servidor parou de emitir alertas. O que se pressupõe?",
    "solution": "Ele emitia alertas antes.",
    "trap": "Não invente motivo para a interrupção.",
    "recall": "'Ainda funciona' indica qual ideia?",
    "answer": "Continuidade de funcionamento no momento referido.",
    "depth": "Pressuposição, subentendido e inferência."
  },
  "Semântica: denotação e conotação": {
    "simple": "Uma palavra pode ser usada em seu sentido mais literal ou produzir um sentido figurado.",
    "association": "Uma rede pode ser uma estrutura física ou uma rede de relações; o contexto orienta a leitura.",
    "steps": [
      "Leia a frase completa.",
      "Teste a interpretação literal.",
      "Identifique a relação figurada se houver.",
      "Compare o efeito de sentido com as alternativas."
    ],
    "example": "O projeto nasceu ontem. Nasceu tem sentido literal?",
    "solution": "Não; indica o início do projeto.",
    "trap": "Não classifique toda expressão figurada como metáfora sem examinar sua construção.",
    "recall": "O equipamento pesa 10 kg. Pesa tem sentido predominantemente literal?",
    "answer": "Sim.",
    "depth": "Polissemia, ambiguidade e figuras."
  },
  "Concordância verbal e haver/fazer": {
    "simple": "Haver com sentido de existir e fazer indicando tempo decorrido são impessoais: permanecem no singular.",
    "association": "Não procure um sujeito plural onde o verbo está empregado sem sujeito.",
    "steps": [
      "Identifique o verbo e seu sentido.",
      "Verifique se há sujeito.",
      "Se impessoal, mantenha singular.",
      "Em locução, confira o auxiliar."
    ],
    "example": "Haviam dois computadores disponíveis ou havia?",
    "solution": "Havia dois computadores disponíveis.",
    "trap": "Existir é pessoal: existiam dois computadores. Não aplique a regra a todo uso de haver.",
    "recall": "Devem fazer três anos ou deve fazer três anos, indicando tempo decorrido?",
    "answer": "Deve fazer três anos.",
    "depth": "Impersonalidade e locuções."
  },
  "Crase e regência": {
    "simple": "Crase decorre da fusão da preposição a com artigo ou certos demonstrativos.",
    "association": "Duas letras a podem se encontrar porque a primeira vem da regência e a segunda do termo seguinte.",
    "steps": [
      "Identifique regência.",
      "Verifique artigo ou demonstrativo.",
      "Teste masculino equivalente, quando possível.",
      "Confira casos especiais e locuções."
    ],
    "example": "Dirigiu-se ___ secretaria. Complete com artigo definido.",
    "solution": "À secretaria: dirigir-se a + a secretaria.",
    "trap": "Antes de verbo não ocorre fusão com artigo. Regência pode mudar conforme o sentido.",
    "recall": "Referiu-se a + aquela proposta. Como escrever?",
    "answer": "Referiu-se àquela proposta.",
    "depth": "Regência verbal, nominal e crase."
  },
  "Coesão: referência e conectivos": {
    "simple": "Coesão conecta ideias por retomadas e relações de sentido.",
    "association": "Uma expressão como 'essa decisão' pode apontar para uma ação descrita antes.",
    "steps": [
      "Localize o referente.",
      "Identifique a relação entre orações.",
      "Teste a substituição proposta.",
      "Observe alterações de sentido."
    ],
    "example": "O sistema falhou; portanto, foi aberto chamado. Qual relação?",
    "solution": "Conclusão.",
    "trap": "Portanto não equivale a contudo.",
    "recall": "Qual relação normalmente introduz embora?",
    "answer": "Concessão.",
    "depth": "Anáfora, conectivos e reescrita."
  },
  "Sintaxe: oração e funções": {
    "simple": "Sintaxe estuda como termos se relacionam na oração, não apenas sua classe isolada.",
    "association": "Uma palavra pode ocupar papéis diferentes conforme sua posição e sentido.",
    "steps": [
      "Encontre o verbo.",
      "Identifique sujeito, se houver.",
      "Analise os complementos exigidos.",
      "Separe adjuntos e predicativos."
    ],
    "example": "A equipe entregou o relatório ao diretor. Qual o objeto direto?",
    "solution": "O relatório; ao diretor é objeto indireto nessa construção.",
    "trap": "Não confunda classe da palavra com função sintática.",
    "recall": "Em 'a sala está vazia', vazia exerce qual função?",
    "answer": "Predicativo do sujeito.",
    "depth": "Sujeito, predicação e complementos."
  },
  "Tabelas-verdade e conectivos": {
    "simple": "A tabela-verdade enumera todas as combinações possíveis de valores lógicos.",
    "association": "Dois interruptores podem estar ligados ou desligados, produzindo quatro combinações.",
    "steps": [
      "Conte proposições distintas.",
      "Monte 2^n linhas.",
      "Avalie operações internas primeiro.",
      "Confira o conectivo principal."
    ],
    "example": "P falsa, Q verdadeira: quanto vale P∨Q?",
    "solution": "Verdadeira, para o ou inclusivo.",
    "trap": "O ou exclusivo não segue a mesma tabela que o inclusivo.",
    "recall": "Três proposições independentes exigem quantas linhas?",
    "answer": "Oito.",
    "depth": "Conjunção, disjunção, condicional e bicondicional."
  },
  "Implicação e contrapositiva": {
    "simple": "A contrapositiva de P→Q é ¬Q→¬P e tem o mesmo valor lógico.",
    "association": "Se todo acesso autorizado exige credencial, ausência de credencial implica ausência daquele acesso autorizado.",
    "steps": [
      "Identifique antecedente e consequente.",
      "Inverta a ordem.",
      "Negue ambos.",
      "Confira equivalência com a tabela."
    ],
    "example": "Se há chuva, a rua fica molhada. Qual contrapositiva?",
    "solution": "Se a rua não fica molhada, não há chuva, segundo a premissa.",
    "trap": "Recíproca Q→P não é automaticamente equivalente.",
    "recall": "Se P→Q e ¬Q, o que conclui?",
    "answer": "¬P.",
    "depth": "Modus tollens e falácias."
  },
  "Conjuntos e inclusão-exclusão": {
    "simple": "Quando dois conjuntos se sobrepõem, somar suas quantidades conta a interseção duas vezes.",
    "association": "Uma pessoa pode participar de dois grupos, mas só deve ser contada uma vez no total de pessoas.",
    "steps": [
      "Desenhe os grupos.",
      "Identifique a interseção.",
      "Some quantidades e subtraia a interseção.",
      "Confira se pede união, exclusividade ou complemento."
    ],
    "example": "30 pessoas em A, 20 em B, 10 em ambos. Quantas em A ou B?",
    "solution": "30+20−10=40.",
    "trap": "Somente A significa retirar os que também estão em B.",
    "recall": "Quantas estão somente em A no exemplo?",
    "answer": "20.",
    "depth": "Diagramas, complemento e inclusão-exclusão."
  },
  "Combinação e permutação": {
    "simple": "Permutação ordena elementos; combinação escolhe grupos sem distinguir a ordem.",
    "association": "Uma fila muda quando duas pessoas trocam de lugar, mas uma dupla sem cargos continua a mesma.",
    "steps": [
      "Veja se a ordem importa.",
      "Veja se repetição é permitida.",
      "Conte posições ou grupos.",
      "Divida pelas ordens repetidas quando necessário."
    ],
    "example": "Quantas filas com 4 pessoas distintas?",
    "solution": "4!=24.",
    "trap": "Escolher duas pessoas sem cargos não é o mesmo que escolher presidente e vice.",
    "recall": "Quantas duplas sem cargos entre 4 pessoas?",
    "answer": "C(4,2)=6.",
    "depth": "Permutações, arranjos e combinações."
  },
  "Probabilidade simples e complementar": {
    "simple": "Para resultados equiprováveis, probabilidade é casos favoráveis divididos pelos possíveis; complemento é o que falta para 1.",
    "association": "Se três de dez fichas são azuis, sete não são azuis.",
    "steps": [
      "Defina evento e universo.",
      "Conte resultados favoráveis.",
      "Divida pelos possíveis quando equiprováveis.",
      "Para o complemento, calcule 1−P."
    ],
    "example": "Um dado justo: probabilidade de sair 6?",
    "solution": "1/6.",
    "trap": "Nem todo universo possui resultados equiprováveis.",
    "recall": "Probabilidade de não sair 6?",
    "answer": "5/6.",
    "depth": "Probabilidades complementares e eventos."
  },
  "Probabilidade condicional e independência": {
    "simple": "Probabilidade condicional considera um universo restrito por uma informação; independência significa que conhecer um evento não altera a probabilidade do outro.",
    "association": "Se sabemos que a ficha escolhida é de determinado grupo, conte apenas dentro desse grupo.",
    "steps": [
      "Identifique o evento condicionante.",
      "Restrinja o universo.",
      "Conte a interseção ou use P(A∩B)/P(B).",
      "Verifique independência, sem confundir com exclusão."
    ],
    "example": "Dado justo: sabendo que saiu par, qual chance de sair 6?",
    "solution": "Entre 2,4,6, apenas 6 serve: 1/3.",
    "trap": "Independência não é incompatibilidade entre eventos.",
    "recall": "Se independentes e P(A)=0,2, P(B)=0,5, qual P(A∩B)?",
    "answer": "0,1.",
    "depth": "Probabilidade condicional, independência e união."
  },
  "Progressões e sequências": {
    "simple": "PA soma uma diferença constante; PG multiplica por uma razão constante.",
    "association": "Guardar uma quantia fixa por mês difere de aplicar um percentual sobre o saldo acumulado.",
    "steps": [
      "Compare diferenças.",
      "Compare razões quando definidas.",
      "Identifique o primeiro termo e o índice.",
      "Aplique a expressão do termo geral."
    ],
    "example": "PA 5,9,13,... Qual o quinto termo?",
    "solution": "5+4×4=21.",
    "trap": "O quinto termo exige quatro avanços, não cinco.",
    "recall": "PG 3,6,12,... Qual o quinto termo?",
    "answer": "48.",
    "depth": "PA, PG e padrões."
  },
  "Regra de três e taxas": {
    "simple": "Grandezas diretamente proporcionais crescem na mesma proporção; inversamente proporcionais variam em sentidos opostos com produto constante.",
    "association": "Mais caixas iguais aumentam o total; mais máquinas iguais podem reduzir o tempo para o mesmo lote.",
    "steps": [
      "Escreva valores e unidades.",
      "Determine se a relação é direta ou inversa.",
      "Monte a proporção.",
      "Confira se o resultado faz sentido."
    ],
    "example": "Se 3 peças custam R$24, 5 custam quanto?",
    "solution": "R$40, mantendo o preço unitário de R$8.",
    "trap": "Não trate toda relação entre grandezas como proporcional.",
    "recall": "4 máquinas fazem lote em 8h; 8 máquinas iguais levam quanto, em condições ideais?",
    "answer": "4h.",
    "depth": "Proporções e taxas."
  },
  "ITIL: incidente e requisição": {
    "simple": "Incidente representa interrupção ou degradação não planejada; requisição é uma solicitação de serviço normalmente predefinida.",
    "association": "Uma impressora parada é diferente de pedir uma instalação já prevista no catálogo.",
    "steps": [
      "Identifique se houve falha.",
      "Verifique se a solicitação é padronizada.",
      "Classifique conforme a finalidade.",
      "Aplique o fluxo de atendimento correspondente."
    ],
    "example": "Usuário pede acesso previsto no catálogo. É incidente?",
    "solution": "Não necessariamente; é requisição de serviço, se atende às condições do catálogo.",
    "trap": "Urgência não transforma automaticamente uma requisição em incidente.",
    "recall": "Sistema parou de responder sem planejamento. Qual categoria?",
    "answer": "Incidente.",
    "depth": "Gestão de serviços e classificação de chamados."
  },
  "ITIL: problema, mudança e CMDB": {
    "simple": "Problema investiga causas reais ou potenciais de incidentes; mudança altera algo que afeta serviços; CMDB registra itens de configuração e relações.",
    "association": "Um histórico de falhas e um mapa de dependências ajudam entender e corrigir a causa.",
    "steps": [
      "Identifique incidentes relacionados.",
      "Investigue causas e contornos.",
      "Avalie a mudança corretiva.",
      "Consulte dependências e registros de configuração."
    ],
    "example": "Reiniciar elimina falha temporariamente; investigar recorrência pertence a qual prática?",
    "solution": "Gerenciamento de problemas.",
    "trap": "CMDB não é apenas lista de patrimônio. Mudanças precisam de controle proporcional ao risco.",
    "recall": "Qual prática avalia alteração definitiva de configuração?",
    "answer": "Habilitação de mudança.",
    "depth": "Problemas, mudanças e itens de configuração."
  },
  "COBIT: governança versus gestão": {
    "simple": "Governança avalia, direciona e monitora; gestão planeja, implementa, opera e avalia no nível gerencial.",
    "association": "A direção decide quais resultados e riscos aceitar; a gestão organiza os recursos para executar.",
    "steps": [
      "Identifique a responsabilidade.",
      "Separe decisão de execução.",
      "Associe governança a EDM.",
      "Associe gestão a APO, BAI, DSS ou MEA conforme a atividade."
    ],
    "example": "Construir e implantar uma solução se encaixa em qual domínio?",
    "solution": "BAI, no nível de gestão.",
    "trap": "EDM e MEA não são equivalentes só por conterem monitoramento.",
    "recall": "Qual domínio representa governança?",
    "answer": "EDM.",
    "depth": "COBIT e governança."
  },
  "PDTI e planejamento estratégico": {
    "simple": "PDTI transforma necessidades institucionais em prioridades, iniciativas e indicadores de TI.",
    "association": "Planejar não começa pelo orçamento de equipamentos, mas pelo problema a resolver.",
    "steps": [
      "Identifique o objetivo institucional.",
      "Avalie necessidades e alternativas.",
      "Estabeleça prioridades, responsáveis e prazos.",
      "Meça resultados e revise."
    ],
    "example": "Objetivo reduzir paradas. Comprar servidores comprova sucesso?",
    "solution": "Não; é preciso medir disponibilidade, impacto e outros resultados pertinentes.",
    "trap": "Lista de compras não substitui plano diretor.",
    "recall": "Qual métrica indica resultado de continuidade?",
    "answer": "Tempo de indisponibilidade ou de recuperação, conforme a meta.",
    "depth": "Alinhamento estratégico e indicadores."
  },
  "IPv4, sub-redes e DNS": {
    "simple": "IPv4 identifica interfaces; a máscara delimita redes; DNS consulta nomes.",
    "association": "Endereço, limite do bairro e agenda têm funções diferentes.",
    "steps": [
      "Confira IP e prefixo.",
      "Determine se o destino é local ou remoto.",
      "Identifique rota e gateway.",
      "Teste DNS separadamente."
    ],
    "example": "A estação alcança servidor pelo IP, mas o nome não resolve. Qual investigação inicial?",
    "solution": "Resolução de nomes e configuração DNS, sem descartar outros problemas se o teste não for equivalente.",
    "trap": "DNS não define a máscara da estação.",
    "recall": "Qual prefixo IPv4 corresponde à máscara 255.255.255.0?",
    "answer": "/24.",
    "depth": "Subnetting, gateway e DNS."
  },
  "VLAN, trunk e 802.1Q": {
    "simple": "VLAN separa domínios de enlace lógicos; trunk carrega múltiplas VLANs em um enlace.",
    "association": "Vários setores compartilham a infraestrutura física, mas têm tráfego lógico separado.",
    "steps": [
      "Identifique a VLAN do dispositivo.",
      "Confira porta de acesso.",
      "Verifique VLANs permitidas no trunk.",
      "Se necessário, examine roteamento entre redes e filtros."
    ],
    "example": "VLAN 10 e 20 em sub-redes diferentes precisam comunicar. Só trunk resolve?",
    "solution": "Não; é necessário roteamento inter-VLAN e políticas adequadas.",
    "trap": "VLAN não criptografa tráfego.",
    "recall": "Qual padrão está associado à marcação de VLAN em Ethernet?",
    "answer": "IEEE 802.1Q.",
    "depth": "Segmentação, access e trunk."
  },
  "ARP, tabela MAC e encaminhamento": {
    "simple": "ARP resolve IPv4 para MAC no enlace; a tabela do switch associa MAC a porta e VLAN.",
    "association": "Uma agenda encontra o endereço local, enquanto um mapa de portas indica para onde entregar o quadro.",
    "steps": [
      "Identifique se destino está na mesma rede.",
      "Determine próximo salto.",
      "Resolva MAC por ARP no IPv4.",
      "Switch encaminha conforme tabela MAC."
    ],
    "example": "PC envia a uma rede remota via gateway. Qual MAC procura?",
    "solution": "MAC do próximo salto, geralmente o gateway.",
    "trap": "ARP não descobre diretamente MAC de servidor atrás de roteador. IPv6 usa Neighbor Discovery.",
    "recall": "Switch aprende MAC normalmente pelo endereço de origem ou destino?",
    "answer": "Origem dos quadros recebidos.",
    "depth": "ARP, tabelas e encaminhamento."
  },
  "Roteamento estático e dinâmico": {
    "simple": "Rotas estáticas são configuradas explicitamente; rotas dinâmicas podem ser aprendidas por protocolos.",
    "association": "Uma rota fixa é uma instrução cadastrada; um protocolo dinâmico atualiza caminhos conforme informações trocadas.",
    "steps": [
      "Identifique prefixo de destino.",
      "Encontre a correspondência mais específica.",
      "Considere critérios entre rotas equivalentes.",
      "Verifique próximo salto e origem da rota."
    ],
    "example": "Destino 10.1.2.3 corresponde a 10.0.0.0/8 e 10.1.0.0/16. Qual prefixo vence?",
    "solution": "/16, se ambas estão instaladas e utilizáveis.",
    "trap": "Rota padrão não vence prefixo mais específico.",
    "recall": "OSPF é protocolo de roteamento dinâmico?",
    "answer": "Sim, de estado de enlace.",
    "depth": "Rotas, métricas e OSPF."
  },
  "Linux: systemd e logs": {
    "simple": "systemd administra unidades e serviços; journalctl consulta registros de eventos.",
    "association": "Um painel mostra o estado do serviço e um diário ajuda investigar por que falhou.",
    "steps": [
      "Consulte status.",
      "Leia logs da unidade.",
      "Confira dependências e configuração.",
      "Valide funcionamento real após correção."
    ],
    "example": "Qual comando consulta registros de nginx.service?",
    "solution": "journalctl -u nginx.service.",
    "trap": "Ativo não garante que o serviço esteja respondendo corretamente.",
    "recall": "Qual comando exibe estado da unidade?",
    "answer": "systemctl status nginx.service.",
    "depth": "Unidades e diagnóstico."
  },
  "Active Directory: OU, grupos e GPO": {
    "simple": "OU organiza objetos e ajuda definir escopo; grupos agregam identidades para permissões; GPO configura ambientes.",
    "association": "Uma estrutura de setores não é a mesma coisa que uma lista de pessoas autorizadas.",
    "steps": [
      "Identifique usuário ou computador.",
      "Confira OU e vínculo da política.",
      "Confira filtros e permissões.",
      "Analise resultado efetivo da política."
    ],
    "example": "Qual objeto ajuda conceder acesso a uma pasta a vários usuários?",
    "solution": "Grupo de segurança, conforme configuração de ACL.",
    "trap": "OU não é grupo de segurança.",
    "recall": "Qual mecanismo distribui configurações de domínio?",
    "answer": "GPO.",
    "depth": "Escopo, vínculos e acesso."
  },
  "Zero Trust e controle de acesso": {
    "simple": "Zero Trust evita confiar automaticamente por localização de rede: acesso deve considerar identidade, recurso e contexto.",
    "association": "Estar dentro do prédio não dá acesso a todas as salas.",
    "steps": [
      "Identifique identidade e recurso.",
      "Verifique autorização e contexto.",
      "Aplique menor privilégio.",
      "Reavalie acesso conforme risco e política."
    ],
    "example": "Usuário conectado à VPN pode acessar tudo automaticamente?",
    "solution": "Não. A VPN não substitui autorização por recurso.",
    "trap": "Zero Trust não significa bloquear todos os acessos nem usar apenas MFA.",
    "recall": "Qual princípio concede apenas permissões necessárias?",
    "answer": "Menor privilégio.",
    "depth": "Identidade, segmentação e acesso contextual."
  },
  "Cópias de segurança e ransomware": {
    "simple": "Backup oferece recuperação se cópias forem preservadas e restauráveis; ransomware pode afetar sistemas e cópias acessíveis.",
    "association": "Uma cópia guardada no mesmo local e acessível com a mesma chave pode sofrer o mesmo problema do original.",
    "steps": [
      "Identifique dados e serviços críticos.",
      "Mantenha versões e cópias independentes conforme risco.",
      "Restrinja acesso e proteja retenção.",
      "Teste recuperação e valide aplicações."
    ],
    "example": "Backup termina sem erros, mas nunca foi restaurado. Recuperabilidade está comprovada?",
    "solution": "Não; é necessário testar a restauração.",
    "trap": "Sincronização pode replicar exclusões; RAID não substitui backup.",
    "recall": "Qual teste comprova que a cópia pode restaurar o serviço?",
    "answer": "Teste de restauração com validação funcional.",
    "depth": "Retenção, proteção de cópias e recuperação."
  },
  "JOIN e cardinalidade": {
    "simple": "JOIN combina linhas relacionadas; cardinalidade determina quantas correspondências aparecem.",
    "association": "Um cliente com dois pedidos gera duas linhas ao juntar os pedidos a ele.",
    "steps": [
      "Identifique chave de relacionamento.",
      "Escolha tipo de junção.",
      "Conte correspondências por linha.",
      "Confira agregações para evitar duplicações."
    ],
    "example": "A tem 2 pedidos, B não tem. Quantas linhas LEFT JOIN de clientes para pedidos?",
    "solution": "3.",
    "trap": "LEFT JOIN pode perder linhas sem par se WHERE exigir valor da tabela direita.",
    "recall": "Qual JOIN exige correspondência nos dois lados?",
    "answer": "INNER JOIN.",
    "depth": "Junções, ON, WHERE e cardinalidade."
  },
  "GROUP BY e HAVING": {
    "simple": "GROUP BY reúne registros por valor; HAVING filtra grupos após agregação.",
    "association": "Separe fichas por setor e mantenha apenas pilhas com mais de cinco fichas.",
    "steps": [
      "Filtre linhas com WHERE.",
      "Agrupe pela coluna necessária.",
      "Calcule agregações.",
      "Filtre grupos com HAVING."
    ],
    "example": "Qual expressão seleciona grupos com mais de 5 linhas?",
    "solution": "HAVING COUNT(*) > 5.",
    "trap": "COUNT(coluna) ignora NULL, COUNT(*) conta linhas.",
    "recall": "Qual cláusula define os grupos?",
    "answer": "GROUP BY.",
    "depth": "Agregações e NULL."
  },
  "API: autenticação e autorização": {
    "simple": "Autenticação verifica identidade; autorização verifica quais operações e recursos são permitidos.",
    "association": "Um crachá identifica a pessoa, mas não garante acesso a toda sala.",
    "steps": [
      "Valide a identidade.",
      "Identifique recurso e operação.",
      "Cheque permissão no servidor.",
      "Registre resultado e teste restrições."
    ],
    "example": "Usuário autenticado tenta acessar documento alheio sem permissão. Deve acessar?",
    "solution": "Não.",
    "trap": "Ocultar botão no navegador não protege API.",
    "recall": "Qual código HTTP representa recusa de acesso, em situação típica?",
    "answer": "403.",
    "depth": "Tokens, permissões e proteção por objeto."
  },
  "Testes: unidade, integração e aceitação": {
    "simple": "Testes de unidade verificam componentes isolados; integração avalia interação; aceitação verifica necessidade do usuário.",
    "association": "Teste a peça, o encaixe entre peças e o funcionamento esperado pelo usuário.",
    "steps": [
      "Defina comportamento esperado.",
      "Escolha o nível do teste.",
      "Prepare casos normais e de falha.",
      "Compare resultado com critério observável."
    ],
    "example": "Verificar se API grava corretamente no banco real é qual nível?",
    "solution": "Integração.",
    "trap": "Teste unitário não substitui validação do fluxo completo.",
    "recall": "Usuário valida se sistema atende ao processo contratado. Qual tipo?",
    "answer": "Aceitação.",
    "depth": "Testes, regressão e critérios."
  },
  "Complexidade e estruturas de dados": {
    "simple": "Complexidade descreve crescimento de custo com tamanho da entrada; estruturas organizam dados para operações diferentes.",
    "association": "Procurar em lista página por página difere de consultar um índice ou dividir uma lista ordenada ao meio.",
    "steps": [
      "Identifique tamanho n.",
      "Conte operações dominantes.",
      "Escolha estrutura conforme acesso e atualização.",
      "Compare custo de tempo e memória."
    ],
    "example": "Dois laços aninhados de n iterações cada, com trabalho constante. Ordem?",
    "solution": "O(n²).",
    "trap": "Big-O não mede tempo exato em segundos. Dois laços sequenciais podem continuar O(n).",
    "recall": "Fila de atendimento comum segue qual ordem?",
    "answer": "FIFO.",
    "depth": "Algoritmos, listas, pilhas, filas e busca."
  },
  "NoSQL · Relacional, documentos, chave-valor, grafos e colunar": {
    "simple": "Modelos de dados se diferenciam pela forma de organizar e consultar informações.",
    "association": "Uma tabela, uma ficha flexível, um armário por chave e um mapa de relações respondem necessidades diferentes.",
    "steps": [
      "Identifique padrões de acesso.",
      "Avalie relacionamentos e consistência.",
      "Compare flexibilidade e custo de consulta.",
      "Escolha modelo conforme o caso, não por moda."
    ],
    "example": "Consulta caminhos de amizade e conexões entre pessoas. Qual modelo é naturalmente adequado?",
    "solution": "Grafo.",
    "trap": "NoSQL não significa ausência de esquema, transações ou consultas em todos os produtos.",
    "recall": "Qual modelo consulta diretamente por uma chave única?",
    "answer": "Chave-valor.",
    "depth": "Modelos, padrões de consulta e consistência."
  },
  "Arquitetura · Monólitos, microsserviços e comunicação assíncrona": {
    "simple": "Monólito reúne componentes em implantação comum; microsserviços separam serviços; mensagens assíncronas desacoplam tempo de execução.",
    "association": "Um balcão único pode atender tudo ou distribuir pedidos a setores independentes por uma fila.",
    "steps": [
      "Identifique limites de responsabilidade.",
      "Compare forma de implantação.",
      "Verifique comunicação e falhas de rede.",
      "Planeje observabilidade e idempotência."
    ],
    "example": "Consumidor recebe o mesmo evento duas vezes. Qual proteção evita efeito duplicado?",
    "solution": "Idempotência com identificação e registro apropriados.",
    "trap": "Microsserviços não garantem simplicidade nem entrega exatamente uma vez.",
    "recall": "Fila permite que produtor e consumidor não rodem simultaneamente?",
    "answer": "Sim, dependendo das garantias do sistema.",
    "depth": "Arquitetura, mensagens e consistência."
  },
  "Qualidade · ISO/IEC 25010, qualidade de produto e métricas": {
    "simple": "Qualidade de software considera características do produto e como elas são avaliadas. A edição da norma importa.",
    "association": "Um sistema pode ser rápido, mas difícil de manter ou inseguro: qualidade tem várias dimensões.",
    "steps": [
      "Identifique característica cobrada.",
      "Associe requisito a medida observável.",
      "Verifique edição da norma citada.",
      "Compare resultado e critério de qualidade."
    ],
    "example": "Medir tempo de resposta sob carga avalia qual aspecto?",
    "solution": "Eficiência de desempenho.",
    "trap": "Não misture listas de características de edições diferentes da ISO/IEC 25010.",
    "recall": "Teste de acesso indevido avalia principalmente qual aspecto?",
    "answer": "Segurança.",
    "depth": "Qualidade de produto, métricas e edição da norma."
  }
}
