"""UNIPAMPA 2026 reaplicação, Tipo 1, questões 31–50."""
EXPLANATIONS = {
  "31": {
    "topic": "Criptografia e certificados digitais",
    "lesson": "Assinaturas digitais usam a chave privada para assinar e a pública para verificar. Hash resume dados para apoiar a verificação de integridade; AES é cifra simétrica, com modos de operação distintos.",
    "options": [
      "Certificados não contêm a chave privada do titular; RSA não é função hash e AES não é mecanismo de troca de chaves.",
      "Distingue corretamente assinatura assimétrica, hash de integridade e cifra simétrica com modos de operação.",
      "A verificação utiliza a chave pública; SHA não cifra reversivelmente nem fornece confidencialidade.",
      "RC4, RC5 e RC6 são simétricos; MD5 tem colisões conhecidas e DES possui chave efetiva de 56 bits."
    ],
    "notes": "CBC e CTR não autenticam dados por si sós; em novos projetos, prefira modos autenticados como GCM.",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "32": {
    "topic": "SQL Server: modelagem e administração",
    "lesson": "O modelo conceitual descreve o negócio; o lógico traduz entidades em relações. O SGBD implementa tabelas e restrições via SQL; chaves estrangeiras relacionam registros e SELECT consulta dados.",
    "options": [
      "A sequência distingue corretamente modelagem, implementação, consulta, permissões e organização física.",
      "Inverte modelos, confunde a ferramenta de administração SSMS com o SGBD e UPDATE com consulta.",
      "Sistema operacional não é o SGBD; DELETE remove registros, e backup não substitui controle de acesso.",
      "Inverte os modelos; DER não é SGBD e INSERT insere dados em vez de consultá-los."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "33": {
    "topic": "Governança de privacidade e segurança",
    "lesson": "Uma gestão madura integra privacidade, riscos e governança. Formalizar processos, identificar riscos, aplicar controles e acompanhar indicadores sustenta ciclos de melhoria contínua.",
    "options": [
      "Equipamentos e certificados são recursos específicos, não a estrutura ampla de governança descrita.",
      "Virtualização e replicação são técnicas de infraestrutura, não as etapas gerais de gestão propostas.",
      "Backups e protocolos podem apoiar a segurança, mas não substituem gestão de riscos e indicadores.",
      "Relaciona os componentes de governança aos objetivos de formalização, controle, mensuração e melhoria."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "34": {
    "topic": "Algoritmos: fluxograma, vetor e funções",
    "lesson": "Fluxogramas visualizam fluxo; pseudocódigo descreve lógica; vetores organizam elementos indexados e registros agrupam campos heterogêneos. Na distinção clássica, procedimentos não retornam valor e funções retornam.",
    "options": [
      "Métodos podem retornar valores; o diagrama Nassi-Shneiderman também representa lógica, mas a sequência não é a esperada.",
      "Relaciona cada representação, estrutura de dados e subprograma à finalidade descrita no enunciado.",
      "Operações não designam especificamente subprogramas que retornam valor; pseudocódigo é o termo esperado.",
      "Matriz é estrutura multidimensional e rotina não implica necessariamente a devolução de um valor."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "35": {
    "topic": "Hardware e conversão binária",
    "lesson": "RAM principal é temporária, armazenamento não volátil preserva dados, e informações digitais são codificadas em bits. O número 25 equivale a 16 + 8 + 1, portanto 11001 em binário.",
    "options": [
      "Inclui I a IV, distinguindo memória, codificação, conversão e gerenciamento pelo sistema operacional.",
      "Inclui V, que confunde dispositivos de entrada com armazenamento permanente, e omite II e IV.",
      "Inclui V indevidamente e exclui a conversão binária correta e a distinção de memórias.",
      "Inclui V e exclui III, embora 11001 represente exatamente o número decimal 25."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "36": {
    "topic": "Modelo relacional e integridade referencial",
    "lesson": "Tabelas representam relações com linhas e colunas. Chaves primárias identificam registros e chaves estrangeiras referenciam chaves de outras tabelas, permitindo ao SGBD preservar vínculos válidos.",
    "options": [
      "A razão também é verdadeira: as restrições de chave estrangeira sustentam integridade referencial.",
      "As duas afirmações são verdadeiras e a razão explica o mecanismo de associação entre tabelas.",
      "A afirmação sobre organização em linhas, colunas e chaves está correta, não é falsa.",
      "A razão explica diretamente o estabelecimento de relacionamentos indicado na primeira afirmação."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "37": {
    "topic": "Windows e Linux: administração de sistemas",
    "lesson": "Sequência F,V,V,V,F,V,F,V,V. Logs auxiliam diagnóstico, registro guarda configurações, usuários e grupos controlam acesso, memória atende processos, escalonamento distribui CPU e gerência de E/S coordena dispositivos.",
    "options": [
      "Classifica corretamente os nove itens, inclusive a distinção entre escalonamento e inicialização de dispositivos.",
      "Erra ao negar utilidade do Registro, aceitar o primeiro item e negar permissões baseadas em identidade.",
      "Erra ao negar o Visualizador de Eventos e aceitar a descrição restritiva da gerência de memória.",
      "Nega o papel dos grupos Linux, aceita a definição errada de escalonamento e nega privilégios elevados."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "38": {
    "topic": "Business Intelligence: ETL e Datamart",
    "lesson": "ETL extrai dados de fontes, transforma formatos e valores e carrega o destino analítico. Datamarts atendem temas específicos; Big Data não exige esquema dimensional relacional e Analytics extrai conhecimento.",
    "options": [
      "Descreve corretamente a integração e preparação dos dados antes de sua exploração analítica.",
      "Big Data não se caracteriza obrigatoriamente por bancos relacionais ou esquemas dimensionais.",
      "Datamart é repositório analítico temático, e não ferramenta destinada principalmente a realizar ETL.",
      "Analytics objetiva interpretação e apoio a decisões, não organização física de bases transacionais."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "39": {
    "topic": "Java, SOLID, acoplamento e coesão",
    "lesson": "Java normalmente compila para bytecode executado pela JVM. Responsabilidade Única limita motivos de mudança; baixo acoplamento reduz dependências e alta coesão agrupa funções relacionadas; padrões resolvem problemas recorrentes.",
    "options": [
      "Preenche todas as lacunas com conceitos adequados, inclusive a distinção entre coesão e acoplamento.",
      "Inversão de Dependência trata de dependência de abstrações, não do motivo único para alterações.",
      "Aberto/Fechado trata de extensão sem modificação e a ordem de coesão e acoplamento está invertida.",
      "Arquivos .class contêm bytecode, mas frameworks são estruturas de software e não o conceito de padrões solicitado."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "40": {
    "topic": "Processadores, virtualização e RAID",
    "lesson": "Sequência V,V,V,F,V,V,F,F,F. Núcleos ajudam cargas paralelizáveis; virtualização difere de emulação; RAID 1 espelha, RAID 0 distribui sem redundância e RAID 5 distribui paridade, normalmente com capacidade de N−1 discos.",
    "options": [
      "Equipara emulação a virtualização e nega o espelhamento do RAID 1, além de aceitar erro sobre RAID 5.",
      "Nega o benefício condicional de múltiplos núcleos e a ausência de redundância do RAID 0.",
      "Reconhece as diferenças entre os níveis RAID e a ausência de ganho universal com mais núcleos.",
      "Confunde emulação com virtualização, nega RAID 0 e aceita ganho proporcional universal e restrição de convidados."
    ],
    "notes": "RAID melhora disponibilidade conforme o nível, mas não substitui backup independente.",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "41": {
    "topic": "Tríade CIA: confidencialidade, integridade e disponibilidade",
    "lesson": "Confidencialidade limita acesso a autorizados; integridade protege contra alteração indevida; disponibilidade mantém recursos acessíveis quando necessários. Cada propriedade pode falhar independentemente das outras.",
    "options": [
      "Classifica corretamente leitura não autorizada e alteração indevida, mesmo com serviço disponível.",
      "A tríade se aplica a sistemas, documentos, redes e outras formas de informação, não apenas bancos.",
      "Funcionamento contínuo não demonstra que os dados permaneceram corretos ou protegidos contra leitura.",
      "Altera os conceitos: alteração indevida viola integridade e leitura não autorizada viola confidencialidade."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "42": {
    "topic": "Redes: HTTP, DNS, SMTP, SNMP e TCP/IP",
    "lesson": "Sequência V,V,V,F,V,F,V,F,V. HTTP é aplicação, Wi-Fi inclui enlace, DNS resolve nomes, SMTP envia correio, POP3 recupera, SNMP monitora, UDP não garante entrega e IPv6 amplia endereçamento.",
    "options": [
      "Nega DNS e SNMP e troca os papéis de SMTP e POP3; FTP também pode transferir arquivos.",
      "Nega o papel de HTTP/TCP, atribui confiabilidade nativa ao UDP e rejeita a ampliação de endereços IPv6.",
      "Reconhece os protocolos, a necessidade de proteção do FTP e a permanência de responsabilidades na nuvem.",
      "Nega as funções de enlace do Wi-Fi e aceita que a nuvem dispense planejamento de segurança."
    ],
    "notes": "FTP convencional não cifra credenciais nem dados; FTPS ou SFTP são alternativas distintas.",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "43": {
    "topic": "Orientação a objetos: encapsulamento",
    "lesson": "Encapsulamento reúne estado e comportamento e controla acesso aos detalhes internos. Herança permite reutilização; polimorfismo permite comportamentos distintos sob uma interface comum; sobrecarga diferencia assinaturas de métodos.",
    "options": [
      "Instâncias com atributos diferentes não caracterizam por si só polimorfismo de comportamento.",
      "Herança permite reutilizar membros conforme suas regras de visibilidade, não obriga reimplementar tudo.",
      "Descreve corretamente a organização de atributos e métodos e o controle da interface do objeto.",
      "Sobrecarga não substitui classes inteiras; métodos de mesmo nome podem ter assinaturas distintas."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "44": {
    "topic": "Redes: switches, diagnóstico e manutenção",
    "lesson": "II, III, IV e V são verdadeiras. Switches encaminham quadros; falhas podem ter causa física ou lógica; LAN cobre área limitada; manutenção inclui prevenção, correção, testes e documentação.",
    "options": [
      "Omite II e IV, que descrevem corretamente switches e abrangência das redes locais.",
      "Inclui I: trocar o cabo não dispensa verificar VLAN, interfaces e outras configurações de rede.",
      "Inclui I indevidamente e deixa de reconhecer diagnóstico físico e lógico e manutenção preventiva.",
      "Reúne os quatro itens corretos, reconhecendo que a solução de falhas exige análise abrangente."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "45": {
    "topic": "HTTPS e estabelecimento de TLS",
    "lesson": "Na sequência didática da questão, o cliente inicia HTTPS, recebe o certificado do servidor, valida sua cadeia e identidade, conclui a negociação criptográfica e passa a trocar dados protegidos.",
    "options": [
      "Inicia pela transmissão de dados antes de estabelecer a conexão e as chaves necessárias.",
      "Ordena os itens pelas posições 2, 4, 1, 5 e 3, correspondendo ao fluxo didático esperado.",
      "Coloca a transmissão protegida antes da apresentação do certificado e da negociação das chaves.",
      "Inicia pelo tráfego protegido e antecipa a validação em relação à apresentação do certificado."
    ],
    "notes": "Em TLS 1.3 real, etapas de negociação e derivação de chaves podem anteceder a validação do certificado; a ordem da banca é simplificada.",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "46": {
    "topic": "Banco de dados: DER, DDL, DML e normalização",
    "lesson": "A sequência é 2,1,3,5,4,6. Chaves estrangeiras asseguram referências; DER modela entidades e relações; DDL define estruturas; tabelas guardam registros; DML manipula dados; normalização reduz anomalias.",
    "options": [
      "Troca DDL por DML na definição de objetos e confunde comandos com a estrutura da tabela.",
      "Associa corretamente todos os seis conceitos às respectivas finalidades no modelo de dados.",
      "Atribui integridade referencial a DDL e confunde normalização com instruções de manipulação.",
      "Troca DER e chave estrangeira e associa normalização e manipulação a descrições inadequadas."
    ],
    "notes": "Algumas classificações separam SELECT em DQL; a questão usa DML em sentido amplo.",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "47": {
    "topic": "Arquitetura de computadores: hardware e software",
    "lesson": "A CPU executa instruções, a memória principal mantém dados em uso e o sistema operacional gerencia recursos e fornece serviços a aplicações. Textos, imagens e sons têm codificações próprias, todas representadas digitalmente.",
    "options": [
      "Descreve a interação entre CPU, memória, sistema operacional e programas aplicativos.",
      "A codificação não depende necessariamente do dispositivo de entrada; diferentes mídias são representadas em bits.",
      "Armazenamento persistente não substitui normalmente a memória principal durante a execução.",
      "O sistema operacional é software executado pelo processador e não dispensa instruções da CPU."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "48": {
    "topic": "Segurança de redes: VPN, firewall, IDS e IPS",
    "lesson": "Apenas I é verdadeira. VPNs criptográficas protegem comunicação; firewalls filtram tráfego, IDS detecta e alerta, IPS pode bloquear, e controle de acesso inclui autenticação e autorização.",
    "options": [
      "Inclui quatro erros: firewall não é scanner de vulnerabilidades e VPN não elimina controles adicionais.",
      "Reconhece que VPN cria canal protegido e rejeita as descrições inadequadas dos demais mecanismos.",
      "Inclui IV indevidamente: autorização e permissões fazem parte do controle de acesso.",
      "Inclui II, III e V, confundindo filtragem, prevenção de intrusão e necessidade de autenticação."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "49": {
    "topic": "Active Directory, LDAP e administração remota",
    "lesson": "I, II, III, VI e VII são corretas. LDAP consulta diretórios; AD organiza identidades e políticas; grupos simplificam permissões e administração remota opera pela rede conforme autorização.",
    "options": [
      "Inclui IV e V, que negam o acesso remoto e pressupõem acesso irrestrito por pertencer a um grupo.",
      "Inclui IV e V indevidamente e omite a função do LDAP e as permissões recebidas por grupos.",
      "Identifica corretamente diretório, administração centralizada, grupos e suporte remoto autorizado.",
      "Considera todos verdadeiros, embora grupos não concedam acesso automático a todo recurso e administração remota seja possível."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  },
  "50": {
    "topic": "UML: casos de uso, classes e diagramas",
    "lesson": "Casos de uso representam objetivos e interações dos atores com o sistema. Classes descrevem estrutura estática; sequência mostra mensagens ao longo do tempo; atividades representam fluxos e implantação descreve nós físicos.",
    "options": [
      "A distribuição de nós e servidores pertence ao diagrama de implantação, não ao de sequência.",
      "A ordem temporal das mensagens pertence ao diagrama de sequência, não ao diagrama de classes.",
      "Identifica o diagrama que ajuda a compreender funcionalidades pela perspectiva dos atores externos.",
      "Atividades representam fluxos de trabalho e decisões, não a estrutura física de um banco relacional."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral baseado no caderno Tipo 1 da reaplicação."
  }
}
