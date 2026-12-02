"""V13 — casos autorais de transferência de aprendizagem; não são provas oficiais."""
from .birigui_pratica_v1 import item
SOURCE = "Birigui — prática individual v13 (aplicação e transferência)"
CASES = [
  [
    "Windows · GPO, unidades organizacionais e aplicação de políticas",
    "Uma GPO define configurações de computador e está vinculada somente à OU dos usuários. Sem outros vínculos ou mecanismos especiais, por que a configuração de computador pode não alcançar a estação?",
    [
      [
        "O objeto computador não está no escopo do vínculo",
        "As configurações de computador seguem o escopo do objeto computador."
      ],
      [
        "A senha do usuário expirou",
        "Expiração não determina o escopo da GPO."
      ],
      [
        "Toda GPO exige vínculo direto ao usuário",
        "GPOs vinculam-se a sites, domínios ou OUs."
      ],
      [
        "GPO só funciona em computadores fora do domínio",
        "A política de domínio é justamente aplicada a objetos no domínio."
      ]
    ]
  ],
  [
    "Windows · AD DS, DNS SRV e Kerberos",
    "Um usuário autentica corretamente no domínio, mas recebe acesso negado a uma pasta compartilhada. Qual investigação distingue os mecanismos envolvidos?",
    [
      [
        "Verificar permissões efetivas do compartilhamento e do sistema de arquivos",
        "Autenticação bem-sucedida não garante autorização."
      ],
      [
        "Alterar o DNS público",
        "Não determina as permissões sobre a pasta."
      ],
      [
        "Substituir todos os tickets por senhas locais",
        "Não resolve a autorização e altera a arquitetura de identidade."
      ],
      [
        "Desativar o registro de eventos",
        "Elimina evidência útil de diagnóstico."
      ]
    ]
  ],
  [
    "Serviços · systemd, journalctl e diagnósticos Linux",
    "Após editar o arquivo de unidade de um serviço systemd, deseja-se recarregar as definições e reiniciar o serviço. Qual sequência atende ao objetivo?",
    [
      [
        "systemctl daemon-reload; systemctl restart nome.service",
        "Relê definições e reinicia o serviço."
      ],
      [
        "journalctl -u nome.service",
        "Consulta registros, sem recarregar nem reiniciar."
      ],
      [
        "systemctl enable nome.service",
        "Habilita ativação futura, sem garantir reinício."
      ],
      [
        "systemctl status nome.service",
        "Consulta estado, sem aplicar alterações."
      ]
    ]
  ],
  [
    "Fundamentos SO · Kernel, espaço de usuário e chamadas de sistema",
    "Um processo tenta acessar uma página virtual válida, mas ainda não residente na RAM. Qual conclusão é correta?",
    [
      [
        "Pode ocorrer page fault tratável pelo sistema operacional",
        "O sistema pode providenciar a página e retomar o processo."
      ],
      [
        "O processador necessariamente está queimado",
        "Page fault pode ocorrer durante funcionamento normal."
      ],
      [
        "A memória virtual deixa de existir",
        "É justamente um mecanismo de gestão da memória virtual."
      ],
      [
        "Todo page fault encerra obrigatoriamente o processo",
        "Falhas válidas podem ser tratadas."
      ]
    ]
  ],
  [
    "Segurança de redes · VLAN, trunk e roteamento inter-VLAN",
    "Dois switches precisam transportar três VLANs por um único enlace Ethernet, preservando sua separação lógica. Qual solução usual?",
    [
      [
        "Trunk com VLANs autorizadas e configuração compatível nas extremidades",
        "Um trunk permite transportar múltiplas VLANs no enlace."
      ],
      [
        "Uma porta access comum em cada ponta",
        "Uma porta access convencional associa tráfego a uma VLAN."
      ],
      [
        "Desativar o endereçamento IP de todos os hosts",
        "Não resolve transporte de VLANs."
      ],
      [
        "Configurar o mesmo MAC em todos os hosts",
        "Cria problemas de encaminhamento, não segmentação."
      ]
    ]
  ],
  [
    "Serviços · DNS, DHCP e sequência de diagnóstico",
    "Um cliente recebe IP e gateway válidos, resolve o nome de um servidor para o IP correto, mas a conexão HTTPS expira. Qual próximo teste é mais informativo?",
    [
      [
        "Testar conectividade TCP à porta 443 e verificar filtros e serviço",
        "A resolução foi demonstrada; resta investigar transporte e serviço."
      ],
      [
        "Recriar obrigatoriamente a zona DNS",
        "Não há evidência de falha na resolução."
      ],
      [
        "Renovar DHCP indefinidamente",
        "A configuração válida já foi observada."
      ],
      [
        "Concluir que o certificado expirou",
        "Um timeout TCP não comprova problema de certificado."
      ]
    ]
  ],
  [
    "Protocolos · TCP: handshake, sequência, ACK e retransmissão",
    "Uma aplicação envia dois blocos de 100 bytes em uma conexão TCP. O receptor lê 200 bytes de uma vez. Isso viola o protocolo?",
    [
      [
        "Não; TCP oferece fluxo de bytes sem preservar fronteiras de mensagens",
        "A aplicação deve definir seu próprio enquadramento quando necessário."
      ],
      [
        "Sim; cada envio deve resultar em uma leitura de igual tamanho",
        "TCP não promete essa correspondência."
      ],
      [
        "Sim; TCP permite somente blocos de 100 bytes",
        "Não existe esse limite geral."
      ],
      [
        "Não; porque TCP é um protocolo sem conexão",
        "TCP é orientado a conexão."
      ]
    ]
  ],
  [
    "IPv6 e SLAAC",
    "Um host IPv6 precisa descobrir o endereço de enlace de um vizinho no mesmo link. Qual mecanismo é usado normalmente?",
    [
      [
        "Neighbor Discovery, com mensagens ICMPv6",
        "A descoberta de vizinhos IPv6 utiliza NDP."
      ],
      [
        "ARP para IPv6",
        "ARP convencional é empregado para IPv4."
      ],
      [
        "SMTP",
        "É protocolo de correio eletrônico."
      ],
      [
        "Consulta MX ao DNS",
        "MX identifica servidores de correio."
      ]
    ]
  ],
  [
    "Operação · Backup lógico, WAL, PITR e replicação",
    "Uma exclusão acidental foi replicada para o servidor secundário. Há backup base e WAL contínuo anterior e posterior à exclusão. Qual estratégia avalia recuperação sem alterar inicialmente a produção?",
    [
      [
        "Restaurar em ambiente isolado até instante anterior à exclusão e validar os dados",
        "PITR permite recuperar estado anterior quando a cadeia necessária está disponível."
      ],
      [
        "Promover a réplica sem verificar seu estado",
        "Ela pode já conter a exclusão."
      ],
      [
        "Apagar a cadeia de WAL",
        "Pode inviabilizar recuperação temporal."
      ],
      [
        "Restaurar diretamente sobre produção sem validação",
        "Pode ampliar a perda e interromper serviços."
      ]
    ]
  ],
  [
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "Um RAID 5 com redundância simples sofreu falha de um disco e está reconstruindo. Qual afirmação sobre proteção dos dados é correta?",
    [
      [
        "A reconstrução não substitui backup e o conjunto está vulnerável a outra falha de disco",
        "A redundância simples foi consumida até completar a recuperação."
      ],
      [
        "O hot spare guarda versões históricas dos arquivos",
        "Reserva não equivale a histórico."
      ],
      [
        "A paridade impede exclusão lógica",
        "Exclusões são operações válidas no volume."
      ],
      [
        "RAID 5 tolera sempre duas falhas de discos ativos",
        "Sua redundância convencional é simples."
      ]
    ]
  ],
  [
    "Modelagem · Dependências funcionais e normalização 1FN/2FN/3FN",
    "Uma tabela de itens tem chave candidata (pedido, produto), e nome_produto depende somente de produto. Supondo atributos não primos e 1FN, qual problema aparece?",
    [
      [
        "Dependência parcial, violando a 2FN",
        "O atributo não primo depende de parte própria da chave candidata."
      ],
      [
        "Violação exclusiva da atomicidade ACID",
        "ACID é propriedade transacional, não forma normal."
      ],
      [
        "Ausência obrigatória de chave candidata",
        "A chave foi informada."
      ],
      [
        "Violação causada apenas pelo tamanho do nome",
        "Comprimento não define dependência funcional."
      ]
    ]
  ],
  [
    "SQL · JOIN: INNER, LEFT e cardinalidade de relatórios",
    "Há três setores; dois possuem chamados abertos e o terceiro não tem chamados. Qual padrão preserva todos os setores, contando somente chamados abertos?",
    [
      [
        "LEFT JOIN com filtro de status no ON e COUNT(chamado.id)",
        "O filtro limita correspondências sem eliminar setores; COUNT ignora NULL."
      ],
      [
        "INNER JOIN e COUNT(*)",
        "Setores sem correspondência desaparecem."
      ],
      [
        "LEFT JOIN e WHERE chamado.status='aberto'",
        "WHERE elimina a linha estendida com NULL."
      ],
      [
        "CROSS JOIN sem condição",
        "Produz combinações sem respeitar a relação de setor."
      ]
    ]
  ],
  [
    "SQL · GROUP BY, HAVING e agregações",
    "Uma consulta precisa mostrar somente setores com média de duração superior a 30 minutos, calculada sobre chamados concluídos. Onde ficam os filtros?",
    [
      [
        "WHERE para concluídos e HAVING AVG(duracao)>30",
        "WHERE filtra linhas; HAVING filtra grupos."
      ],
      [
        "HAVING para ambos sem considerar granularidade",
        "Status por linha deve ser filtrado antes da agregação neste caso."
      ],
      [
        "ORDER BY para ambos",
        "Ordenação não substitui filtragem."
      ],
      [
        "WHERE AVG(duracao)>30 diretamente",
        "Agregação do grupo não está disponível no WHERE desse mesmo nível."
      ]
    ]
  ],
  [
    "Desempenho · Índices B-tree, composto e EXPLAIN",
    "Após criar um índice para uma consulta, o PostgreSQL continua escolhendo leitura sequencial. A tabela é pequena e o filtro retorna quase todas as linhas. Qual interpretação é adequada?",
    [
      [
        "O custo estimado da leitura sequencial pode ser menor",
        "Índice não é obrigação; seletividade e custos influenciam o plano."
      ],
      [
        "O índice certamente está corrompido",
        "A escolha do plano não prova corrupção."
      ],
      [
        "O SQL perde validade sem usar índice",
        "Índice é estrutura de acesso, não requisito de validade."
      ],
      [
        "A ordem física do resultado passa a ser garantida",
        "Sem ORDER BY não há garantia geral de ordem."
      ]
    ]
  ],
  [
    "Transações · ACID, isolamento e concorrência MVCC",
    "Uma transferência bancária precisa confirmar débito e crédito juntos ou desfazer ambos em caso de falha. Qual propriedade é central?",
    [
      [
        "Atomicidade",
        "A transação deve confirmar integralmente ou ser revertida."
      ],
      [
        "Disponibilidade",
        "Disponibilidade trata acesso ao serviço."
      ],
      [
        "Confidencialidade",
        "Trata proteção contra divulgação indevida."
      ],
      [
        "Normalização",
        "Trata organização de relações e dependências."
      ]
    ]
  ],
  [
    "Aplicações · BOLA/IDOR, controle de acesso e API",
    "Uma API autentica usuários, mas aceita qualquer identificador de documento na URL sem conferir se pertence ao solicitante. Qual controle falta?",
    [
      [
        "Autorização no nível do objeto para cada acesso",
        "A identidade autenticada precisa ter direito sobre o documento solicitado."
      ],
      [
        "Somente ocultar o botão de acesso no frontend",
        "O cliente não é fronteira confiável de autorização."
      ],
      [
        "Aumentar o comprimento da senha",
        "Não corrige o controle sobre o objeto."
      ],
      [
        "Trocar JSON por XML",
        "Formato de dados não resolve autorização."
      ]
    ]
  ],
  [
    "Identidades · MFA, TOTP e FIDO2/WebAuthn",
    "Um sistema exige senha e outra senha secreta memorizada. Isso configura dois fatores distintos?",
    [
      [
        "Não; ambos são fatores de conhecimento",
        "Múltiplas credenciais da mesma categoria não constituem dois fatores distintos."
      ],
      [
        "Sim; qualquer par de segredos forma MFA",
        "A distinção de categorias é necessária."
      ],
      [
        "Sim; porque uma senha pode ter números",
        "Composição não altera a categoria."
      ],
      [
        "Não; MFA exige necessariamente biometria",
        "Outras categorias, como posse, podem ser usadas."
      ]
    ]
  ],
  [
    "Criptografia · Assinatura digital, PKI e certificados",
    "Um arquivo é distribuído com assinatura digital verificável. O destinatário quer também impedir que terceiros leiam o conteúdo. O que precisa considerar?",
    [
      [
        "Criptografia para confidencialidade, além da assinatura",
        "Assinatura não torna a mensagem necessariamente secreta."
      ],
      [
        "Somente aumentar o tamanho do hash publicado",
        "Hash não cifra o arquivo."
      ],
      [
        "Remover a chave pública do destinatário",
        "Isso não implementa confidencialidade."
      ],
      [
        "Usar apenas codificação Base64",
        "Codificação não é mecanismo de sigilo."
      ]
    ]
  ],
  [
    "APIs · HTTP, REST, idempotência e erros",
    "Uma API define PUT /config/7 como substituição completa da configuração. Repetir o mesmo PUT, sem interferência externa, deve ter qual propriedade semântica?",
    [
      [
        "Idempotência quanto ao efeito pretendido",
        "Repetições têm o mesmo efeito pretendido de uma única solicitação."
      ],
      [
        "Segurança no sentido de método somente leitura",
        "PUT pode alterar estado."
      ],
      [
        "Obrigação de devolver exatamente os mesmos cabeçalhos",
        "Idempotência não exige respostas idênticas."
      ],
      [
        "Criação de um novo recurso a cada repetição",
        "Contraria a substituição no URI definido."
      ]
    ]
  ],
  [
    "Arquitetura · Monólitos, microsserviços e comunicação assíncrona",
    "Um consumidor grava um pagamento e falha antes de confirmar a mensagem ao broker. A mensagem é entregue novamente. Qual projeto evita duplicar o efeito?",
    [
      [
        "Processamento idempotente com identificador e controle consistente de duplicatas",
        "A reentrega deve reconhecer que o efeito já foi aplicado."
      ],
      [
        "Assumir que toda mensagem chega exatamente uma vez",
        "A garantia não pode ser presumida."
      ],
      [
        "Apagar todas as mensagens pendentes",
        "Pode perder operações legítimas."
      ],
      [
        "Aumentar somente o tamanho da mensagem",
        "Não resolve duplicação de efeito."
      ]
    ]
  ],
  [
    "Testes · Testes de unidade, integração, E2E e aceitação",
    "Um teste exercita a API real com um banco de teste, verificando persistência e leitura, sem navegador. Qual classificação é mais adequada?",
    [
      [
        "Teste de integração",
        "Verifica interação entre API e banco."
      ],
      [
        "Teste unitário isolado",
        "Há múltiplos componentes reais interagindo."
      ],
      [
        "Teste de usabilidade obrigatoriamente",
        "Não avalia necessariamente interação humana."
      ],
      [
        "Teste E2E de toda a interface obrigatoriamente",
        "O fluxo de interface não está sendo exercitado."
      ]
    ]
  ],
  [
    "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "Uma falha recorrente é contornada restaurando rapidamente o serviço; uma equipe separada investiga sua causa. Quais práticas correspondem às duas ações?",
    [
      [
        "Gerenciamento de incidentes e gerenciamento de problemas",
        "Restaurar serviço e investigar causas são finalidades distintas."
      ],
      [
        "Gerenciamento de problemas e exclusivamente gestão de ativos",
        "A primeira ação é recuperação de incidente."
      ],
      [
        "Somente atendimento de requisições",
        "Falha não é pedido predefinido."
      ],
      [
        "Somente gestão financeira",
        "Não descreve essas atividades."
      ]
    ]
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "Uma organização define RTO de 60 min e RPO de 20 min. O exercício recupera o serviço em 50 min, mas perde 30 min de dados. Qual avaliação?",
    [
      [
        "Atendeu RTO e descumpriu RPO",
        "50≤60, mas 30>20."
      ],
      [
        "Descumpriu ambos",
        "O retorno ocorreu dentro do RTO."
      ],
      [
        "Atendeu ambos",
        "A perda de dados excedeu o RPO."
      ],
      [
        "Atendeu RPO e descumpriu RTO",
        "Inverte os critérios."
      ]
    ]
  ],
  [
    "Lógica proposicional · Implicação, recíproca, inversa e contrapositiva",
    "Considere: se o servidor está desligado, então não responde. Qual expressão é logicamente equivalente à condicional?",
    [
      [
        "Se o servidor responde, então não está desligado",
        "Contrapositiva de P→Q é ¬Q→¬P."
      ],
      [
        "Se o servidor não responde, então está desligado",
        "Recíproca não é equivalente em geral."
      ],
      [
        "Se o servidor não está desligado, então responde",
        "Inversa não é equivalente em geral."
      ],
      [
        "O servidor está desligado e responde",
        "É a negação da condicional."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Coesão e coerência textual",
    "No trecho 'O serviço foi restabelecido; contudo, a causa ainda é desconhecida', qual relação o conectivo estabelece?",
    [
      [
        "Oposição ou ressalva",
        "Contudo introduz contraste em relação à informação anterior."
      ],
      [
        "Causa",
        "Não apresenta a causa da restauração."
      ],
      [
        "Finalidade",
        "Não expressa propósito."
      ],
      [
        "Conclusão necessária",
        "Não deduz a segunda afirmação da primeira."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Concordância verbal",
    "Qual frase está de acordo com a norma-padrão?",
    [
      [
        "Devem existir soluções alternativas.",
        "Existir é pessoal; a locução concorda com soluções."
      ],
      [
        "Devem haver soluções alternativas.",
        "Haver existencial é impessoal, inclusive na locução."
      ],
      [
        "Fazem cinco dias que falhou.",
        "Fazer indicando tempo decorrido é impessoal."
      ],
      [
        "Houveram três interrupções.",
        "Haver existencial permanece no singular."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Crase: fusão da preposição com artigo",
    "Qual alternativa emprega corretamente o acento grave?",
    [
      [
        "A equipe referiu-se às normas internas.",
        "Referir-se a + as normas = às."
      ],
      [
        "A equipe começou à revisar.",
        "Infinitivo não admite artigo feminino nesse contexto."
      ],
      [
        "A equipe enviou o relatório à ele.",
        "Pronome pessoal ele não admite artigo feminino."
      ],
      [
        "A equipe trabalhou de segunda à sexta, sem artigos.",
        "Na construção sem artigos de segunda a sexta não há fusão."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Probabilidade",
    "Uma caixa tem 5 peças boas e 3 defeituosas. Retiram-se duas sem reposição, uniformemente. Qual a probabilidade de ambas serem defeituosas?",
    [
      [
        "3/28",
        "3/8 × 2/7 = 6/56 = 3/28."
      ],
      [
        "9/64",
        "Calculou como se houvesse reposição."
      ],
      [
        "3/8",
        "Considerou somente a primeira retirada."
      ],
      [
        "5/14",
        "Não corresponde ao produto das probabilidades condicionais."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Análise combinatória",
    "Entre oito servidores, escolhem-se três para uma comissão sem cargos diferenciados. Quantas comissões distintas?",
    [
      [
        "56",
        "C(8,3)=8×7×6/(3×2×1)=56."
      ],
      [
        "336",
        "Conta as seis ordens de cada grupo."
      ],
      [
        "512",
        "Permite repetição e considera ordem."
      ],
      [
        "24",
        "Não aplica a contagem das escolhas possíveis."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Função do 2º grau",
    "Um modelo de lucro é L(x)=−2x²+20x−18. Qual valor de x maximiza L no domínio real?",
    [
      [
        "5",
        "Abscissa do vértice: −20/(2×−2)=5."
      ],
      [
        "10",
        "Omitiu o fator 2 do denominador."
      ],
      [
        "−5",
        "Errou o sinal."
      ],
      [
        "32",
        "É o valor máximo do lucro, não o x correspondente."
      ]
    ]
  ]
]

def build():
    rows=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,32000+i)
        q["source"]=SOURCE
        rows.append((topic,q))
    assert len(rows)==len({q["statement"] for _,q in rows})==30
    return rows
