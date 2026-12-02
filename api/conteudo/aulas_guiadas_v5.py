"""Guias para as aulas-base anteriores, com ênfase em pré-requisitos e exemplos."""
MORE_GUIDES = {
  "Modelo OSI e TCP/IP": {
    "simple": "OSI divide comunicação em sete funções; TCP/IP reúne funções de forma mais próxima da Internet real.",
    "association": "Pense em enviar uma encomenda: o conteúdo é preparado, ganha endereços e passa por meios físicos até ser interpretado no destino.",
    "steps": [
      "Aplicação, apresentação e sessão descrevem funções próximas dos programas no OSI.",
      "Transporte identifica comunicação entre programas e pode oferecer confiabilidade.",
      "Rede encaminha pacotes por IP; enlace entrega quadros localmente.",
      "Física transmite sinais; no destino ocorre desencapsulamento."
    ],
    "example": "Um navegador abre uma página HTTPS em outro servidor. Onde entram IP e MAC?",
    "solution": "IP orienta o percurso entre redes. MAC permite entrega do quadro em cada enlace Ethernet. O roteador troca o cabeçalho local para o próximo salto.",
    "trap": "OSI é modelo de referência, não sete aparelhos. Portas TCP não são portas físicas. Sessão OSI não é automaticamente login.",
    "recall": "Qual camada OSI é responsável pelo roteamento IP?",
    "answer": "Rede, camada 3.",
    "depth": "Encapsulamento, funções das sete camadas, portas e diferenças do TCP/IP."
  },
  "IPv6 e SLAAC": {
    "simple": "IPv6 usa 128 bits e outra forma de descobrir vizinhos e configurar endereços.",
    "association": "Pense em um endereço muito maior que IPv4, escrito em grupos hexadecimais.",
    "steps": [
      "Conte oito grupos de 16 bits.",
      "Comprima zeros iniciais e use :: no máximo uma vez.",
      "Reconheça prefixo, link-local e endereços de documentação.",
      "Associe SLAAC a Router Advertisement e Neighbor Discovery a ICMPv6."
    ],
    "example": "Escreva 2001:db8:0:0:0:0:0:1 de forma comprimida.",
    "solution": "2001:db8::1.",
    "trap": "IPv6 não usa ARP nem broadcast como IPv4; usa mecanismos multicast e Neighbor Discovery.",
    "recall": "Qual tamanho de endereço IPv6?",
    "answer": "128 bits.",
    "depth": "SLAAC, DHCPv6, NDP e tipos de endereço."
  },
  "NAT e redes privadas": {
    "simple": "NAT altera endereços; PAT pode distinguir conexões por portas além do endereço.",
    "association": "Muitas estações saem por um mesmo endereço público, como ramais que compartilham uma central.",
    "steps": [
      "Reconheça faixas privadas IPv4.",
      "Identifique origem, destino e portas.",
      "Observe a tradução aplicada na saída.",
      "Associe resposta ao estado da tradução no retorno."
    ],
    "example": "Duas estações privadas saem pelo mesmo IP público. Como PAT diferencia conexões?",
    "solution": "Usa associações de endereços e portas, conforme protocolo e estado.",
    "trap": "NAT não cifra dados nem substitui firewall. Nem todo endereço começado por 172 é privado.",
    "recall": "192.168.5.10 está em faixa privada RFC1918?",
    "answer": "Sim, 192.168.0.0/16.",
    "depth": "NAT estático/dinâmico, PAT e faixas privadas."
  },
  "CIDR e cálculo de hosts": {
    "simple": "CIDR usa o comprimento do prefixo para indicar quantos bits pertencem à rede.",
    "association": "Um bloco de endereços é como um lote numerado que começa em limites definidos.",
    "steps": [
      "Calcule 32−prefixo.",
      "Determine 2 elevado aos bits de host.",
      "Em sub-redes convencionais, retire rede e broadcast.",
      "Confirme os limites do bloco."
    ],
    "example": "Qual capacidade de hosts convencionais em /28?",
    "solution": "4 bits de host: 16 endereços, 14 utilizáveis.",
    "trap": "O endereço .0 pode ser válido em certos prefixos; não memorize apenas o último octeto.",
    "recall": "Quantos endereços totais tem /26?",
    "answer": "64.",
    "depth": "Máscaras, prefixos e casos especiais /31 e /32."
  },
  "DNS: registros e resolução": {
    "simple": "DNS consulta registros associados a nomes, não apenas endereços IP.",
    "association": "Uma agenda pode guardar endereço, aliases e outras informações sobre um contato.",
    "steps": [
      "Identifique o nome e tipo de registro consultado.",
      "A associa IPv4 e AAAA associa IPv6.",
      "MX trata entrega de e-mail; CNAME indica alias.",
      "Considere resolvedor, autoritativo e cache."
    ],
    "example": "Qual registro aponta diretamente para IPv6?",
    "solution": "AAAA.",
    "trap": "MX não é endereço de estação e DNS não atribui IP a clientes.",
    "recall": "Qual registro associa nome a IPv4?",
    "answer": "A.",
    "depth": "Hierarquia DNS, tipos de registros e TTL."
  },
  "DNS recursivo, autoritativo e cache": {
    "simple": "Resolvedor recursivo procura a resposta; servidor autoritativo publica dados de uma zona.",
    "association": "Um atendente procura a informação em fontes responsáveis e guarda resposta por tempo limitado.",
    "steps": [
      "Cliente consulta o resolvedor configurado.",
      "Resolvedor verifica cache.",
      "Se necessário, segue referências até autoridade.",
      "Resposta pode ser reutilizada durante condições de cache e TTL."
    ],
    "example": "Um IP de site mudou, mas alguns clientes ainda usam o anterior. Qual hipótese?",
    "solution": "Cache de registro com TTL ainda válido, entre outras possibilidades.",
    "trap": "Raízes não armazenam todos os IPs de todos os sites. Autoritativo não é sinônimo de recursivo.",
    "recall": "Qual campo indica tempo de cache anunciado?",
    "answer": "TTL.",
    "depth": "Delegação, NS, NXDOMAIN e diagnóstico."
  },
  "DHCP e DORA": {
    "simple": "DHCP oferece parâmetros de configuração IP por concessões, normalmente de forma automática.",
    "association": "Uma recepção oferece um quarto temporário, confirma sua escolha e registra o período de uso.",
    "steps": [
      "Discover: cliente procura servidores.",
      "Offer: servidor oferece configuração.",
      "Request: cliente solicita a oferta.",
      "ACK: servidor confirma a concessão."
    ],
    "example": "Qual etapa confirma a concessão DHCP típica inicial?",
    "solution": "ACK.",
    "trap": "DORA descreve fluxo típico inicial, não toda renovação. DHCP pode informar DNS, mas não é o resolvedor DNS.",
    "recall": "Qual etapa vem após Discover?",
    "answer": "Offer.",
    "depth": "Concessões, renovação, relay e opções DHCP."
  },
  "TCP: congestionamento vs fluxo": {
    "simple": "Controle de fluxo protege a capacidade do receptor; controle de congestionamento considera condições da rede.",
    "association": "Uma pessoa pode receber poucos pacotes de cada vez; a estrada também pode ficar congestionada independentemente dela.",
    "steps": [
      "Identifique se o limite vem do receptor ou da rede.",
      "Observe a janela anunciada pelo receptor.",
      "Relacione perdas ou sinais a mecanismos de congestionamento.",
      "Não confunda taxa de envio e ordem de bytes."
    ],
    "example": "Receptor anuncia pequena janela porque seu buffer está cheio. Qual controle predomina?",
    "solution": "Controle de fluxo.",
    "trap": "Controle de congestionamento e de fluxo podem limitar o envio simultaneamente.",
    "recall": "Qual controle busca evitar sobrecarga da rede?",
    "answer": "Controle de congestionamento.",
    "depth": "Janelas, ACK, retransmissões e limites de envio."
  },
  "HTTP, HTTPS e códigos de resposta": {
    "simple": "HTTP define pedidos e respostas de aplicações web; HTTPS usa proteção TLS.",
    "association": "O navegador envia uma solicitação e recebe um código que ajuda a entender o resultado.",
    "steps": [
      "Identifique método e recurso.",
      "Separe transporte e aplicação.",
      "Leia a classe do status: 2xx, 3xx, 4xx ou 5xx.",
      "Verifique autenticação, autorização ou erro conforme o código."
    ],
    "example": "Usuário autenticado sem permissão recebe 403. O que significa?",
    "solution": "Acesso recusado pelo servidor.",
    "trap": "HTTPS não garante que a aplicação é livre de falhas. 404 não significa automaticamente ausência de conexão.",
    "recall": "Qual código indica recurso criado com sucesso?",
    "answer": "201.",
    "depth": "Métodos, códigos, TLS e diagnóstico web."
  },
  "Linux: permissões e umask": {
    "simple": "umask remove permissões do modo solicitado na criação de arquivos e diretórios.",
    "association": "Uma máscara funciona como uma lista de bits que não devem ser concedidos inicialmente.",
    "steps": [
      "Separe dono, grupo e outros.",
      "Reconheça modo solicitado pela aplicação.",
      "Remova os bits definidos na umask.",
      "Confira o resultado em octal e símbolos."
    ],
    "example": "Arquivo criado com modo solicitado 666 e umask 022. Modo final típico?",
    "solution": "644: retira escrita de grupo e outros.",
    "trap": "Não subtraia aritmeticamente em todos os casos; umask remove bits. Diretórios podem solicitar 777.",
    "recall": "Diretório solicitado 777 com umask 027. Resultado?",
    "answer": "750.",
    "depth": "Bits rwx, criação de arquivos, ACL e diretórios."
  },
  "Active Directory, LDAP e Kerberos": {
    "simple": "AD é serviço de diretório; LDAP é protocolo de acesso a diretórios; Kerberos autentica com tickets.",
    "association": "Um catálogo organiza identidades, um protocolo consulta o catálogo e um sistema de tickets comprova identidade.",
    "steps": [
      "Separe diretório, protocolo de consulta e autenticação.",
      "Confira DNS e descoberta de serviços.",
      "Identifique emissão e uso de tickets.",
      "Verifique sincronização de relógios e autorização."
    ],
    "example": "Qual mecanismo usa tickets em ambiente de domínio Windows?",
    "solution": "Kerberos, em condições compatíveis.",
    "trap": "LDAP não é sinônimo de AD DS; autenticação não garante autorização.",
    "recall": "Qual protocolo é comumente usado para consultar diretórios?",
    "answer": "LDAP.",
    "depth": "AD DS, LDAP, Kerberos, DNS e diagnóstico."
  },
  "Virtualização e hipervisores": {
    "simple": "Hipervisor cria e executa máquinas virtuais, mediando acesso a recursos físicos.",
    "association": "Um computador físico pode executar sistemas convidados separados, como ambientes independentes numa infraestrutura comum.",
    "steps": [
      "Identifique host e máquinas convidadas.",
      "Diferencie hipervisor tipo 1 e tipo 2 de forma conceitual.",
      "Dimensione CPU, memória e armazenamento.",
      "Planeje isolamento, backup e migração."
    ],
    "example": "Qual tipo de hipervisor executa diretamente sobre hardware, na classificação tradicional?",
    "solution": "Tipo 1.",
    "trap": "VM não é o mesmo que contêiner; virtualização não elimina falha do host.",
    "recall": "Qual termo designa sistema operacional dentro da VM?",
    "answer": "Guest ou convidado.",
    "depth": "Hipervisores, recursos e isolamento."
  },
  "Contêineres e Docker": {
    "simple": "Contêineres executam aplicações com isolamento, geralmente compartilhando o kernel do ambiente hospedeiro.",
    "association": "Imagem é um molde; contêiner é a instância em execução criada a partir dele.",
    "steps": [
      "Separe Dockerfile, imagem e contêiner.",
      "Identifique dependências da aplicação.",
      "Use volumes para dados que precisam persistir.",
      "Configure rede e privilégios conforme necessidade."
    ],
    "example": "Apaguei um contêiner cujo banco gravava só na camada gravável dele. Qual risco?",
    "solution": "Perder os dados ao remover o contêiner, se não houver persistência externa ou backup.",
    "trap": "Imagem não é contêiner; contêiner não oferece automaticamente o mesmo isolamento de uma VM.",
    "recall": "O que normalmente define instruções para construir uma imagem?",
    "answer": "Dockerfile.",
    "depth": "Imagens, volumes, rede e isolamento."
  },
  "RAID e disponibilidade": {
    "simple": "RAID distribui ou replica dados entre discos; o nível escolhido determina capacidade e tolerância.",
    "association": "Espelhar um disco protege contra certas falhas físicas, mas reproduz a exclusão de um arquivo.",
    "steps": [
      "Conte discos ativos e capacidades.",
      "Identifique nível de RAID.",
      "Calcule capacidade nominal e tolerância.",
      "Planeje reconstrução, monitoramento e backup."
    ],
    "example": "Quatro discos de 2 TB em RAID 5. Capacidade nominal?",
    "solution": "(4−1)×2=6 TB.",
    "trap": "RAID 0 não oferece redundância; RAID 1 não preserva versões antigas por si só.",
    "recall": "RAID 6 usa paridade equivalente a quantos discos?",
    "answer": "Dois, na capacidade nominal usual.",
    "depth": "RAID 0/1/5/6/10 e disponibilidade."
  },
  "Criptografia simétrica, assimétrica e hash": {
    "simple": "Simétrica usa segredo compartilhado; assimétrica usa par de chaves; hash produz resumo.",
    "association": "Uma chave compartilhada fecha uma caixa; duas chaves relacionadas permitem operações diferentes; uma impressão digital representa um conteúdo.",
    "steps": [
      "Identifique se precisa esconder, assinar ou verificar.",
      "Escolha o mecanismo correspondente.",
      "Proteja chaves e referências de verificação.",
      "Considere autenticação e integridade adicionais."
    ],
    "example": "Qual mecanismo não é feito para devolver o texto original a partir do resumo?",
    "solution": "Hash criptográfico.",
    "trap": "Hash não é criptografia reversível. Assinatura não garante sigilo sozinha.",
    "recall": "AES é simétrico ou assimétrico?",
    "answer": "Simétrico.",
    "depth": "AES, RSA/ECC, hashes e assinaturas."
  },
  "PKI, certificados e TLS": {
    "simple": "PKI organiza confiança em chaves públicas; certificados vinculam identidade e chave; TLS protege comunicação.",
    "association": "O navegador verifica um certificado como credencial emitida por uma cadeia de confiança, não como selo de qualidade do site.",
    "steps": [
      "Confira identidade e nome esperado.",
      "Valide período e cadeia de confiança.",
      "Observe negociação e proteção TLS.",
      "Trate falhas de validação sem ignorar alertas."
    ],
    "example": "Certificado válido para a.example não inclui b.example. Pode validar identidade de b.example?",
    "solution": "Não, há incompatibilidade de nome.",
    "trap": "TLS não elimina vulnerabilidades da aplicação; certificado não prova que todo conteúdo é verdadeiro.",
    "recall": "O que HTTPS combina?",
    "answer": "HTTP protegido por TLS.",
    "depth": "Certificados, autoridades certificadoras e verificação."
  },
  "Resposta a incidentes e evidências": {
    "simple": "Responder a incidentes envolve identificar, conter, recuperar e registrar evidências segundo procedimentos.",
    "association": "Assim como uma investigação de falha, preserve informações antes de alterar o ambiente desnecessariamente.",
    "steps": [
      "Classifique evento e impacto.",
      "Acione responsáveis e contenha o risco.",
      "Preserve evidências e registre horários.",
      "Recupere, valide e avalie melhorias."
    ],
    "example": "Um alerta indica acesso indevido. Apagar logs para liberar espaço é boa primeira ação?",
    "solution": "Não; preserve registros pertinentes e siga procedimento de resposta.",
    "trap": "Contenção não equivale a recuperação completa; preserve cadeia de custódia quando aplicável.",
    "recall": "Qual etapa confirma que o serviço retomou a função esperada?",
    "answer": "Validação da recuperação.",
    "depth": "Resposta, evidências, comunicação e lições aprendidas."
  },
  "SELECT, filtros e ordenação": {
    "simple": "SELECT escolhe o que mostrar, WHERE filtra linhas e ORDER BY organiza o resultado.",
    "association": "Uma planilha pode filtrar registros e exibir só determinadas colunas em ordem.",
    "steps": [
      "Identifique tabela e colunas.",
      "Escreva condições de filtro.",
      "Escolha projeção.",
      "Defina ordenação explícita se necessária."
    ],
    "example": "Qual consulta lista nomes de chamados abertos por data?",
    "solution": "SELECT nome FROM chamados WHERE status='aberto' ORDER BY data; supondo essas colunas.",
    "trap": "Sem ORDER BY, não há garantia de ordem de apresentação.",
    "recall": "Qual cláusula filtra linhas antes de agrupamento?",
    "answer": "WHERE.",
    "depth": "SELECT, operadores, NULL e ordenação."
  },
  "Normalização e integridade": {
    "simple": "Normalização reduz redundância baseada em dependências; restrições garantem regras de integridade.",
    "association": "Guarde dados do cliente em uma ficha e use o identificador em pedidos.",
    "steps": [
      "Identifique entidades e chaves.",
      "Observe dependências e redundâncias.",
      "Separe fatos em relações coerentes.",
      "Aplique constraints para regras necessárias."
    ],
    "example": "Telefone do cliente repetido em dez pedidos. O que ajuda evitar inconsistência?",
    "solution": "Guardar telefone em Cliente e referenciar Cliente pelos pedidos.",
    "trap": "Normalização não significa dividir indiscriminadamente tabelas nem substituir constraints.",
    "recall": "Qual restrição garante referência válida a outra chave?",
    "answer": "FOREIGN KEY.",
    "depth": "Formas normais e integridade."
  },
  "Transações ACID e isolamento": {
    "simple": "ACID descreve garantias de transações; isolamento trata interferência entre operações concorrentes.",
    "association": "Uma reserva de último lugar deve impedir que duas pessoas consumam a mesma vaga.",
    "steps": [
      "Defina operações da transação.",
      "Verifique invariantes e restrições.",
      "Considere concorrência e isolamento.",
      "Confirme ou reverta e trate conflitos."
    ],
    "example": "Duas transações leem vaga disponível ao mesmo tempo. BEGIN/COMMIT sozinho garante regra correta?",
    "solution": "Não; depende do isolamento, constraints e lógica de atualização.",
    "trap": "Durabilidade não garante ausência de erro de negócio.",
    "recall": "Qual propriedade exige tudo ou nada?",
    "answer": "Atomicidade.",
    "depth": "Isolamento, locks, MVCC e transações."
  },
  "Git: commits, branches e merges": {
    "simple": "Git registra versões de arquivos; branch permite desenvolver em uma linha de histórico; merge integra mudanças.",
    "association": "Pense em rascunhos de uma apostila: cada versão registrada pode ser comparada e mudanças podem ser reunidas.",
    "steps": [
      "Identifique alterações locais.",
      "Registre um commit com mensagem.",
      "Use branch para trabalho separado.",
      "Integre após revisão e trate conflitos."
    ],
    "example": "Duas branches alteraram a mesma região incompatível. O que pode ocorrer no merge?",
    "solution": "Conflito que precisa de resolução.",
    "trap": "Commit local não equivale a publicar ou fazer deploy.",
    "recall": "Qual comando conceitualmente integra históricos?",
    "answer": "Merge.",
    "depth": "Controle de versão, revisão e integração."
  },
  "CI/CD e análise de código": {
    "simple": "CI integra mudanças com validações frequentes; entrega e implantação contínuas automatizam etapas de disponibilização.",
    "association": "Uma esteira confere cada peça antes de liberar o produto.",
    "steps": [
      "Registre a alteração no controle de versão.",
      "Execute testes e verificações automáticas.",
      "Gere artefato rastreável.",
      "Controle a implantação, monitoramento e reversão."
    ],
    "example": "Pipeline falha em teste antes de deploy. Deve liberar automaticamente o código como aprovado?",
    "solution": "Não; a falha precisa ser tratada conforme critérios do pipeline.",
    "trap": "Build aprovado não comprova todos os comportamentos em produção.",
    "recall": "Qual etapa valida estilo e problemas detectáveis sem executar o programa?",
    "answer": "Análise estática, como lint.",
    "depth": "Pipelines, artefatos, rollback e monitoramento."
  },
  "Requisitos funcionais e não funcionais": {
    "simple": "Requisito funcional descreve uma capacidade; não funcional descreve qualidade ou restrição.",
    "association": "Um sistema pode permitir cadastro e precisar responder rapidamente: são necessidades distintas.",
    "steps": [
      "Identifique o que o usuário precisa fazer.",
      "Identifique condições de qualidade e limites.",
      "Defina critério mensurável.",
      "Valide com responsáveis e planeje testes."
    ],
    "example": "Sistema deve permitir gerar relatório e concluir em até 2s sob carga definida. Classifique.",
    "solution": "Gerar relatório é funcional; tempo de resposta é não funcional de desempenho.",
    "trap": "'Ser fácil' sem critério observável é difícil de verificar.",
    "recall": "Autenticar usuário é funcional ou não funcional?",
    "answer": "Funcional como capacidade; requisitos de segurança podem detalhar qualidades e restrições.",
    "depth": "Critérios de aceite, elicitação e testes."
  },
  "UML e modelagem": {
    "simple": "UML descreve sistemas por diagramas de estrutura e comportamento.",
    "association": "O projeto de uma casa pode mostrar planta, fluxo de pessoas ou sequência de construção; cada visão responde uma pergunta.",
    "steps": [
      "Defina a pergunta de modelagem.",
      "Escolha diagrama de estrutura ou comportamento.",
      "Identifique elementos e relacionamentos.",
      "Confira consistência com requisitos."
    ],
    "example": "Qual diagrama representa atores e objetivos de uso?",
    "solution": "Casos de uso.",
    "trap": "Diagrama de sequência não é diagrama de classes.",
    "recall": "Qual diagrama mostra classes e associações?",
    "answer": "Classes.",
    "depth": "UML, casos de uso, atividades e sequência."
  },
  "Proposições e implicação": {
    "simple": "Uma proposição pode ser verdadeira ou falsa. A implicação P→Q só falha quando P é verdadeira e Q é falsa.",
    "association": "Uma regra 'se apresentar o cartão, poderá entrar' é violada se o cartão for apresentado e a entrada for negada.",
    "steps": [
      "Identifique frases declarativas.",
      "Associe P e Q às condições.",
      "Aplique a tabela da implicação.",
      "Evite concluir a recíproca automaticamente."
    ],
    "example": "P verdadeira e Q falsa. A implicação é verdadeira?",
    "solution": "Não.",
    "trap": "Perguntas e ordens não são proposições clássicas. P→Q não equivale a Q→P.",
    "recall": "Se P é falsa, quanto vale P→Q na lógica clássica?",
    "answer": "Verdadeira.",
    "depth": "Conectivos, tabela-verdade e contrapositiva."
  },
  "Quantificadores e negação": {
    "simple": "Todos afirma universalidade; existe afirma pelo menos um caso. Negar todos exige um contraexemplo.",
    "association": "Se alguém afirma que todas as máquinas funcionam, uma máquina parada refuta a afirmação.",
    "steps": [
      "Identifique universo e predicado.",
      "Reconheça todos ou existe.",
      "Troque universal por existencial ou vice-versa na negação.",
      "Negue o predicado, mantendo o universo."
    ],
    "example": "Negue: todos os servidores estão ativos.",
    "solution": "Existe pelo menos um servidor que não está ativo.",
    "trap": "Negar todos não significa nenhum.",
    "recall": "Negue: existe um técnico aprovado.",
    "answer": "Nenhum técnico foi aprovado, no universo definido.",
    "depth": "Quantificadores, universo e condicionais."
  },
  "Leis de De Morgan e negação": {
    "simple": "De Morgan permite negar expressões com e/ou, trocando o conectivo e negando as partes.",
    "association": "Se não é verdade que duas condições ocorrem juntas, pelo menos uma delas falhou.",
    "steps": [
      "Localize o conectivo principal.",
      "Negue a expressão externa.",
      "Troque e por ou, ou por e.",
      "Negue cada parte e confira com tabela-verdade."
    ],
    "example": "Negue P∨Q.",
    "solution": "¬P∧¬Q.",
    "trap": "Não basta negar somente uma das partes.",
    "recall": "Negue P∧Q.",
    "answer": "¬P∨¬Q.",
    "depth": "Leis de De Morgan e equivalências."
  },
  "Interpretação de textos": {
    "simple": "Interpretar é fundamentar respostas nas informações e relações de sentido do texto.",
    "association": "Um investigador precisa mostrar a pista que sustenta cada conclusão.",
    "steps": [
      "Leia o comando e o texto.",
      "Separe assunto, ideia central e fatos explícitos.",
      "Identifique inferências sustentadas.",
      "Elimine alternativas que exageram ou contradizem a passagem."
    ],
    "example": "Texto diz que o sistema reduziu o tempo, mas ainda depende de treinamento. Pode afirmar que eliminou toda dificuldade?",
    "solution": "Não. Redução de tempo e eliminação total são afirmações diferentes.",
    "trap": "Uma conclusão plausível fora do texto não é necessariamente autorizada por ele.",
    "recall": "'Alguns' permite concluir 'todos'?",
    "answer": "Não.",
    "depth": "Tema, tese, conectivos, inferência e pressupostos."
  },
  "Pontuação: sujeito e predicado": {
    "simple": "A vírgula não separa normalmente o sujeito de seu predicado, mas pode delimitar elementos intercalados.",
    "association": "Primeiro encontre o esqueleto da frase; depois observe as informações inseridas nele.",
    "steps": [
      "Localize verbo e sujeito.",
      "Reconheça complementos essenciais.",
      "Identifique elementos intercalados.",
      "Use vírgula segundo função e sentido."
    ],
    "example": "Os técnicos, concluíram o trabalho. A vírgula é adequada?",
    "solution": "Não; separa sujeito e predicado sem elemento intercalado.",
    "trap": "Não use pausas de respiração como única regra.",
    "recall": "Em 'Os técnicos, após o teste, reiniciaram o servidor', por que há duas vírgulas?",
    "answer": "Delimitam o adjunto intercalado.",
    "depth": "Aposto, vocativo, adjuntos e orações."
  },
  "Licitações: modalidades e julgamento": {
    "simple": "Modalidade define a forma de seleção; critério de julgamento define como comparar propostas.",
    "association": "Escolher o procedimento e escolher a regra de comparação são decisões diferentes.",
    "steps": [
      "Identifique o objeto da contratação.",
      "Verifique modalidades cabíveis na lei vigente.",
      "Separe critérios de julgamento das modalidades.",
      "Observe requisitos, exceções e contexto."
    ],
    "example": "Menor preço é modalidade ou critério de julgamento?",
    "solution": "Critério de julgamento.",
    "trap": "Não confunda modalidade com critério. A escolha depende do objeto e da hipótese legal.",
    "recall": "Qual documento deve ser consultado para confirmar modalidades e critérios?",
    "answer": "Lei 14.133/2021, em sua redação aplicável.",
    "depth": "Modalidades, critérios de julgamento e planejamento."
  }
}
