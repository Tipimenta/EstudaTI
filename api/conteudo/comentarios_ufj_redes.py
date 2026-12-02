"""UFJ Redes 2023: comentários autorais de 31 a 55, conferidos no caderno."""
EXPLANATIONS = {
  "31": {
    "topic": "Codificação Manchester",
    "lesson": "Cada bit é representado por dois símbolos segundo a convenção expressa na prova. Separe os oito bits em pares, aplique a regra de cada um e concatene os pares sem alterar sua ordem.",
    "options": [
      "O primeiro par está correto, mas o segundo representa zero, não um.",
      "O primeiro par representa zero pela convenção apresentada na prova.",
      "Aplicando 10 aos uns e 01 aos zeros, obtém-se 10 10 01 01 10 10 01 10.",
      "O primeiro par já representa zero, contrariando o primeiro bit original.",
      "Os quatro primeiros pares representam uns, mas o terceiro bit é zero."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=8"
  },
  "32": {
    "topic": "Arquitetura peer-to-peer",
    "lesson": "Em uma arquitetura P2P, os participantes podem fornecer e consumir serviços, sem depender de um servidor central dedicado para toda interação. A simetria é de papéis lógicos, não necessariamente de capacidade física.",
    "options": [
      "Cliente-servidor separa os papéis e concentra serviços em servidores.",
      "P2P permite que os participantes atuem como consumidores e fornecedores.",
      "Metronet descreve usualmente uma rede de abrangência metropolitana, não os papéis.",
      "Usenet é um sistema distribuído de grupos de discussão, não o nome geral do modelo.",
      "Mesh descreve conectividade em malha e não implica igualdade de papéis de aplicação."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=8"
  },
  "33": {
    "topic": "Fast Ethernet e conector 8P8C",
    "lesson": "Fast Ethernet oferece taxa nominal de 100 Mbit/s. A variante 100BASE-TX utiliza cabo de pares trançados e conector modular de oito contatos, frequentemente chamado RJ45 no uso corrente.",
    "options": [
      "A taxa está adequada, mas a imagem não é a do conector modular de oito contatos.",
      "Um gigabit corresponde a Gigabit Ethernet e a figura não é o conector requerido.",
      "A figura está adequada, mas dez megabits corresponde à Ethernet clássica.",
      "A figura está adequada, mas um gigabit não é a taxa nominal de Fast Ethernet.",
      "A figura modular de oito contatos e a taxa de cem megabits satisfazem ambos os critérios."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=8"
  },
  "34": {
    "topic": "ATM e células",
    "lesson": "ATM transporta informações por unidades de comprimento fixo. São 53 octetos por célula, dos quais 48 são carga útil e cinco compõem o cabeçalho, permitindo tratamento uniforme das unidades.",
    "options": [
      "A divisão soma dezesseis octetos, não o comprimento de célula ATM.",
      "Trinta e dois octetos não correspondem ao formato padronizado de célula ATM.",
      "A distribuição de 48 octetos úteis e cinco de controle perfaz 53 octetos.",
      "Sessenta e quatro octetos não são o comprimento padronizado neste caso.",
      "Noventa e seis octetos superam o tamanho fixo adotado pelo ATM."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=8"
  },
  "35": {
    "topic": "Cabeamento T568B",
    "lesson": "A terminação T568B começa pelo par laranja nos pinos 1 e 2, usa verde nos pinos 3 e 6, azul nos pinos 4 e 5 e marrom nos pinos 7 e 8. A posição do condutor branco correspondente importa.",
    "options": [
      "Começa pelo par verde e se aproxima da sequência T568A, não da T568B.",
      "Começa pelo par verde e posiciona marrom e azul incorretamente.",
      "Começa pelo par azul, que deve ocupar as posições centrais quatro e cinco.",
      "Posiciona corretamente laranja, verde, azul e marrom com seus condutores brancos.",
      "O início laranja está correto, mas os condutores centrais e finais estão trocados."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=9"
  },
  "36": {
    "topic": "Gigabit Ethernet óptica",
    "lesson": "Na família 1000BASE-X, SX utiliza comprimento de onda curto, tipicamente 850 nm em multimodo; LX usa comprimento de onda longo, tipicamente 1310 nm, com opções de fibra conforme a especificação.",
    "options": [
      "BX emprega transmissão bidirecional e CX refere-se a cobre, não à dupla descrita.",
      "CX não é a variante óptica de comprimento de onda curto apresentada.",
      "HX e ZX não correspondem à combinação SX e LX caracterizada.",
      "Inverte as variantes: LX é a de maior comprimento de onda, não a primeira.",
      "SX e LX correspondem respectivamente aos comprimentos de onda curto e longo."
    ],
    "notes": "Alcances reais dependem do padrão, transceptor, categoria e orçamento óptico. Não memorize distância como universal.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=9"
  },
  "37": {
    "topic": "Portas TCP de serviços",
    "lesson": "DNS utiliza porta 53 em UDP ou TCP; IMAP com TLS implícito utiliza 993; HTTPS convencional utiliza TCP 443. A associação de serviço e porta é mais útil do que memorizar números isolados.",
    "options": [
      "As três associações correspondem às portas usuais dos serviços descritos.",
      "DNS está certo, mas 135 não é IMAPS e 465 é associado a submissão de correio com TLS.",
      "25 é SMTP, 110 é POP3 e 465 não corresponde ao HTTPS convencional.",
      "23 é Telnet, embora 993 e 443 estejam corretos para os demais serviços.",
      "23 é Telnet; 135 e 143 não representam o conjunto solicitado."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=9"
  },
  "38": {
    "topic": "Configuração IPv4 de próximo salto",
    "lesson": "Na interface externa do segundo roteador, escolha um endereço livre da rede do roteador principal e use o endereço deste como próximo salto. A interface interna do segundo roteador pode permanecer em outra sub-rede.",
    "options": [
      "Reutiliza o endereço do roteador principal, provocando conflito no segmento externo.",
      "Um endereço livre 192.168.0.7/24 pode usar 192.168.0.1 como gateway.",
      "O gateway proposto fica fora da sub-rede da interface externa indicada.",
      "O IP pertence à rede interna do segundo roteador e o gateway fica em outra rede.",
      "Os dois endereços estão na rede interna, sem representar o próximo salto externo."
    ],
    "notes": "A configuração depende de endereço livre, modo de operação e distinção entre interfaces WAN e LAN.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=9"
  },
  "39": {
    "topic": "VLSM e dimensionamento de sub-redes",
    "lesson": "Para uma rede IPv4 convencional, calcule hosts utilizáveis por 2^(32−prefixo)−2. São necessários /17 para 32 mil hosts, /21 para 2 mil e /24 para 249. Reserve primeiro os blocos maiores e respeite alinhamento.",
    "options": [
      "Os três prefixos oferecem respectivamente 32766, 2046 e 254 hosts utilizáveis.",
      "O prefixo /22 admite 1022 hosts e /25 admite apenas 126, insuficientes.",
      "O /19 oferece 8190 hosts, insuficiente para a maior necessidade indicada.",
      "O /18 oferece 16382 hosts e o /22 oferece 1022, ambos insuficientes.",
      "O /18 é pequeno para 32 mil hosts e o /26 é pequeno para 249."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=9"
  },
  "40": {
    "topic": "Vazão de rede e volume de dados",
    "lesson": "Mbit/s é medida de taxa de transmissão; GB mede volume de dados. Em uma oferta com franquia de tráfego, a velocidade nominal e a quantidade de dados permitida são grandezas distintas, não equivalentes.",
    "options": [
      "A taxa de conexão não caracteriza necessariamente transferência de backup.",
      "O enunciado não estabelece que a quantidade de dados seja armazenamento remoto.",
      "Inverte as dimensões: megabits por segundo são taxa e gigabytes são volume.",
      "A opção associa corretamente a taxa nominal à quantidade disponível para download no contexto.",
      "A primeira grandeza não é específica de backup e a segunda não é taxa."
    ],
    "notes": "GB, sozinho, é unidade de volume; não permite distinguir franquia de armazenamento sem o contexto do contrato.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=10"
  },
  "41": {
    "topic": "Roteador e switch de camada 2",
    "lesson": "Um roteador toma decisões de encaminhamento por endereços de rede; um switch Ethernet de camada 2 aprende endereços de enlace e encaminha quadros dentro dos segmentos lógicos configurados.",
    "options": [
      "O roteador é adequado, mas o hub não realiza comutação seletiva por MAC.",
      "Gateway é termo amplo e o hub não oferece o encaminhamento seletivo pedido.",
      "A combinação roteador e switch de camada 2 corresponde às duas funções.",
      "Uma bridge convencional trabalha em camada 2, não no roteamento IP descrito.",
      "Gateway é um termo genérico; roteador é a identificação específica da primeira função."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=10"
  },
  "42": {
    "topic": "Gerência FCAPS: falhas",
    "lesson": "O modelo FCAPS distingue falhas, configuração, contabilização, desempenho e segurança. A gerência de falhas detecta anormalidades, ajuda a localizar suas causas e orienta ações de recuperação e acompanhamento.",
    "options": [
      "Contabilização mede e atribui uso de recursos, não a recuperação de falhas.",
      "Configuração administra parâmetros e alterações de componentes da rede.",
      "Desempenho acompanha indicadores como vazão, latência e utilização.",
      "Segurança controla riscos, acessos e proteção, não é a categoria específica descrita.",
      "Falhas trata detecção, diagnóstico e restabelecimento de elementos anormais."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=10"
  },
  "43": {
    "topic": "Virtualização",
    "lesson": "Máquinas virtuais apresentam recursos computacionais abstraídos para sistemas convidados. Um hipervisor administra a execução e o compartilhamento de recursos físicos, permitindo múltiplos sistemas operacionais no mesmo host.",
    "options": [
      "Paginação administra memória em páginas e não cria por si só máquinas virtuais.",
      "Replicação mantém cópias de dados ou serviços, sem implicar virtualização.",
      "Otimização é uma atividade geral de melhoria de eficiência do sistema.",
      "Virtualização permite executar ambientes convidados sobre recursos compartilhados.",
      "Segmentação é uma técnica de organização de memória ou redes, conforme contexto."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=10"
  },
  "44": {
    "topic": "Sistemas de arquivos Linux",
    "lesson": "Ext4 é um sistema de arquivos local com journaling muito utilizado em distribuições Linux. Limites dependem de tamanho de bloco, ferramentas e implementação; não existe um único sistema obrigatório em todo Linux.",
    "options": [
      "NFS fornece acesso remoto a arquivos, não o formato local descrito.",
      "NTFS é associado especialmente ao ecossistema Windows, embora Linux possa acessá-lo.",
      "Ext4 é o sistema local pretendido pela questão, com suporte a grandes volumes.",
      "FAT32 tem limitações diferentes, incluindo tamanho de arquivo próximo de 4 GiB.",
      "Android é uma plataforma de sistema operacional e não o nome desse formato."
    ],
    "notes": "A questão simplifica os limites máximos e chama ext4 de padrão geral; distribuições podem escolher outros sistemas.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=10"
  },
  "45": {
    "topic": "Shell e privilégios",
    "lesson": "Em muitos shells Unix, o prompt convencional termina com cifrão para usuário comum e cerquilha para root. O texto do prompt é configurável, portanto o caractere não é prova suficiente de privilégios efetivos.",
    "options": [
      "Cifrão e cerquilha representam a convenção usual de usuário comum e root.",
      "A ordem está incorreta e o percentual não é a convenção de root pedida.",
      "Percentual e arroba não constituem o par convencional solicitado.",
      "Arroba e e comercial não representam a distinção convencional indicada.",
      "O cifrão aparece na segunda posição, invertendo a identificação usual."
    ],
    "notes": "Confira privilégios reais com identidade efetiva, por exemplo id -u, e não apenas aparência do prompt.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=10"
  },
  "46": {
    "topic": "Comandos Linux: arquivos e discos",
    "lesson": "tar cria e extrai arquivos agregados; ls lista entradas de diretórios; df informa uso e disponibilidade dos sistemas de arquivos montados. A compressão de tar depende da opção ou do compressor empregado.",
    "options": [
      "pwd mostra diretório atual; cp copia e mv move ou renomeia entradas.",
      "chown altera proprietário, tail lê o final de arquivos; não é a combinação pedida.",
      "kill envia sinais e file identifica tipos, não correspondendo ao conjunto solicitado.",
      "cat lê ou concatena, rm remove e top monitora processos em execução.",
      "tar, ls e df correspondem respectivamente a arquivo agregado, listagem e espaço."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=10"
  },
  "47": {
    "topic": "Kernel e espaço de usuário",
    "lesson": "O kernel gerencia recursos como CPU, memória e dispositivos, oferecendo serviços básicos aos processos. O shell é uma interface de comandos em espaço de usuário; o hipervisor possui outra função de abstração.",
    "options": [
      "Telix é associado a software de comunicação, não ao núcleo de sistemas operacionais.",
      "Shell interpreta comandos e não é sinônimo de núcleo do sistema.",
      "Kernel é o componente central de gerenciamento de recursos do sistema operacional.",
      "Hipervisor gerencia máquinas virtuais; não é o termo genérico para o núcleo.",
      "Middleware intermedeia serviços e aplicações, não identifica o núcleo."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=10"
  },
  "48": {
    "topic": "Spoofing e falsificação de identidade",
    "lesson": "Spoofing consiste em simular uma identidade ou origem confiável, por exemplo por falsificação de identificadores. Pode ser empregado em fraudes e phishing, mas não é sinônimo de toda forma de engenharia social.",
    "options": [
      "Hoax é informação enganosa ou boato, sem implicar necessariamente falsificação de origem.",
      "Spooling organiza tarefas em fila para processamento por dispositivos ou serviços.",
      "Spamming é envio massivo de mensagens não solicitadas, não a falsificação em si.",
      "Spoofing é a falsificação de origem ou identidade para aparentar confiança.",
      "Flooding busca sobrecarregar recursos com volume de tráfego ou requisições."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=11"
  },
  "49": {
    "topic": "Criptografia simétrica",
    "lesson": "Criptografia simétrica usa uma chave secreta compartilhada para operações de proteção e recuperação dos dados. A distribuição e proteção da chave são essenciais; hash e codificação não são substitutos da criptografia.",
    "options": [
      "O uso de chave secreta compartilhada caracteriza criptografia simétrica.",
      "Hash produz resumo e não é um processo reversível de decifração por chave.",
      "Reverso não identifica a família criptográfica de chave compartilhada.",
      "Hamming refere-se a técnicas de detecção ou correção de erros, não ao método descrito.",
      "Criptografia assimétrica utiliza um par de chaves relacionadas matematicamente."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=11"
  },
  "50": {
    "topic": "Políticas: níveis estratégico, tático e operacional",
    "lesson": "A direção estabelece princípios e objetivos; o nível intermediário converte diretrizes em regras e procedimentos; a execução aplica instruções e gera registros. A hierarquia ajuda a vincular controle à evidência.",
    "options": [
      "Troca os níveis intermediário e de execução na sequência solicitada.",
      "Estratégico, tático e operacional correspondem à progressão da direção à execução.",
      "Inverte a direção da pirâmide, iniciando pela execução em vez da estratégia.",
      "Posiciona o tático acima da direção estratégica, contrariando a hierarquia apresentada.",
      "Inicia pelo planejamento intermediário e coloca estratégia na base, invertendo papéis."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=11"
  },
  "51": {
    "topic": "Confidencialidade e integridade",
    "lesson": "Confidencialidade limita acesso a entidades autorizadas. Integridade protege exatidão e completude dos dados e do processamento. Disponibilidade é a terceira propriedade clássica e trata acesso quando necessário.",
    "options": [
      "Integridade corresponde à segunda descrição, não à limitação de acesso.",
      "Autenticidade verifica identidade ou origem, não corresponde às duas definições.",
      "Confiabilidade e interatividade não identificam as propriedades de acesso e exatidão.",
      "Confidencialidade e integridade são precisamente as duas propriedades na ordem indicada.",
      "Interatividade não é o pilar de restrição de acesso e confidencialidade não é exatidão."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=11"
  },
  "52": {
    "topic": "Firewall: filtro de pacotes e proxy",
    "lesson": "Filtros de pacotes examinam campos de cabeçalhos e critérios como endereços e portas. Um proxy de aplicação intermedeia solicitações, podendo inspecionar conteúdo conforme protocolo e política.",
    "options": [
      "Apresenta os dois tipos em ordem inversa à descrição da questão.",
      "Filtro de pacotes corresponde ao primeiro e proxy de aplicação ao segundo.",
      "O primeiro não é proxy e a segunda descrição não é simplesmente inspeção de estado.",
      "Filtro está correto, mas gateway de circuitos não é o proxy de aplicação descrito.",
      "Inspeção de estado não é exigida na primeira descrição; circuitos não correspondem à segunda."
    ],
    "notes": "",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=11"
  },
  "53": {
    "topic": "Gestão de riscos",
    "lesson": "Gestão de riscos é o processo amplo de identificar, analisar, avaliar, tratar e acompanhar riscos. A avaliação é uma parte do processo e não inclui por si só toda a implementação e monitoramento de tratamentos.",
    "options": [
      "Gerenciamento abrange identificação e tratamento dos riscos dentro de critérios aceitos.",
      "Planejamento organiza ações futuras, mas não denomina todo o processo de gestão.",
      "Avaliação é etapa da gestão, sem abranger necessariamente controle e tratamento.",
      "Homologação é uma validação ou aprovação, não o ciclo integral de riscos.",
      "Especificação descreve requisitos ou características, sem designar a gestão completa."
    ],
    "notes": "ISO/IEC 17799 é referência histórica; a família ISO/IEC 27000 evoluiu desde então.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=11"
  },
  "54": {
    "topic": "Backup diferencial",
    "lesson": "O diferencial grava alterações acumuladas desde o último backup completo. Para restaurar, utiliza-se o completo de referência e o diferencial mais recente. O incremental tradicional grava alterações desde o último backup relevante.",
    "options": [
      "Incremental exigiria normalmente a cadeia de incrementos desde a cópia completa.",
      "Diferencial acumula mudanças desde o completo e simplifica a cadeia de restauração.",
      "Procedural não é a classificação convencional desse esquema de cópia.",
      "Exponencial não descreve um tipo padronizado de backup nesse contexto.",
      "Contingencial descreve finalidade geral de continuidade, não a técnica de acumulação."
    ],
    "notes": "A frase sobre comparação com o último evento é imprecisa. O critério decisivo é a comparação com o último completo, indicada no restante do enunciado.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=12"
  },
  "55": {
    "topic": "IDS e IPS",
    "lesson": "Um IDS identifica sinais de intrusão e alerta; um IPS tem capacidade de prevenir ou bloquear tráfego conforme mecanismos de detecção e política. Firewalls também podem aplicar regras de rejeição e operar junto de IPS.",
    "options": [
      "IAS não é a sigla convencional do mecanismo de prevenção de intrusão descrito.",
      "IDS é orientado à detecção e alerta, sem pressupor bloqueio ativo.",
      "IHS não denomina o mecanismo convencional de prevenção de intrusão solicitado.",
      "IMS não é o nome padronizado para o mecanismo de prevenção solicitado.",
      "IPS é a sigla esperada para prevenção de intrusões com intervenção sobre tráfego."
    ],
    "notes": "A política permissiva por padrão e regras de rejeição não distinguem por si só firewall de IPS. O gabarito é E, mas a distinção técnica depende de detecção e prevenção de intrusão.",
    "reference": "https://arquivos.qconcursos.com/prova/arquivo_prova/100647/instituto-access-2023-ufj-analista-de-tecnologia-da-informacao-redes-prova.pdf#page=12"
  }
}
