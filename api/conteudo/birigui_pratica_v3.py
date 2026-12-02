"""Prática de múltiplas afirmativas, casos originais não oficiais."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v3 (afirmativas e aplicação autoral)"
GROUPS=[
  {
    "title": "ACCESS 2027: Português · Regência verbal e nominal",
    "facts": [
      [
        "V",
        "Em \"o servidor obedeceu ao regulamento\", ao introduz complemento exigido por obedecer.",
        "Obedecer rege preposição a na norma-padrão."
      ],
      [
        "F",
        "Em \"o analista aspirava o cargo\", aspirar no sentido de desejar é necessariamente transitivo direto.",
        "No sentido de desejar, a regência tradicional é aspirar a."
      ],
      [
        "V",
        "Em \"o servidor necessita de apoio\", de introduz complemento verbal.",
        "Necessitar pode reger de."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Português · Crase: fusão da preposição com artigo",
    "facts": [
      [
        "V",
        "Em \"dirigiu-se àquela repartição\", ocorre fusão com demonstrativo.",
        "Dirigir-se a + aquela."
      ],
      [
        "F",
        "Em \"começou à trabalhar\", o acento é exigido porque trabalhar indica ação.",
        "Não ocorre artigo feminino antes de infinitivo."
      ],
      [
        "V",
        "Em \"o serviço funciona das oito às dez\", a segunda expressão mantém paralelismo de artigos.",
        "Das oito a + as dez."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Português · Concordância verbal",
    "facts": [
      [
        "F",
        "Em \"houveram incidentes\", o plural é obrigatório por causa de incidentes.",
        "Haver existencial é impessoal."
      ],
      [
        "V",
        "Em \"faltam documentos\", documentos é sujeito plural.",
        "Faltar concorda com seu sujeito."
      ],
      [
        "F",
        "Em \"precisam-se de servidores\", o se é apassivador.",
        "Precisar de é transitivo indireto e se indetermina o sujeito: precisa-se."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Português · Concordância nominal",
    "facts": [
      [
        "V",
        "Em \"as cópias seguem inclusas\", inclusas concorda com cópias.",
        "Adjetivo flexiona em gênero e número."
      ],
      [
        "V",
        "Em \"as pessoas estavam bastante preocupadas\", bastante é invariável.",
        "Advérbio de intensidade."
      ],
      [
        "F",
        "Em \"é proibida entrada\", a concordância feminina é obrigatória em todo contexto.",
        "Sem determinante, a expressão pode ser invariável: é proibido entrada."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Português · Coesão e coerência textual",
    "facts": [
      [
        "V",
        "\"Ainda que\" pode introduzir concessão.",
        "Admite obstáculo que não impede o fato principal."
      ],
      [
        "F",
        "\"Portanto\" sempre introduz causa anterior ao fato principal.",
        "Expressa conclusão, não causa."
      ],
      [
        "F",
        "A repetição de conectivos garante coerência global de qualquer texto.",
        "Coerência depende da compatibilidade de sentidos."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Português · Pontuação da oração e do período",
    "facts": [
      [
        "V",
        "\"Maria, confira a lista\" contém vocativo separado por vírgula.",
        "Maria é chamamento."
      ],
      [
        "F",
        "A vírgula é obrigatória entre sujeito extenso e verbo, mesmo sem intercalação.",
        "Não se separa sujeito e predicado por extensão."
      ],
      [
        "V",
        "Em \"os técnicos, que estavam de plantão, atenderam\", a relativa tem valor explicativo.",
        "A pontuação delimita comentário explicativo."
      ]
    ]
  },
  {
    "title": "Morfologia · Tempos e modos verbais no sentido do texto",
    "facts": [
      [
        "V",
        "\"Se o sistema funcionasse\" contém imperfeito do subjuntivo.",
        "Marca hipótese."
      ],
      [
        "F",
        "\"Quando o sistema voltar\" apresenta infinitivo obrigatoriamente, independentemente do contexto.",
        "A construção temporal futura usa futuro do subjuntivo."
      ],
      [
        "V",
        "\"O sistema funcionará amanhã\" contém futuro do presente do indicativo.",
        "Expressa projeção futura."
      ]
    ]
  },
  {
    "title": "Sintaxe · Predicação verbal e complementos",
    "facts": [
      [
        "F",
        "Em \"o servidor entregou o relatório ao gestor\", os dois complementos são objetos diretos.",
        "Relatório é direto, ao gestor é indireto."
      ],
      [
        "V",
        "Em \"a equipe ficou satisfeita\", satisfeita é predicativo do sujeito.",
        "Atribui estado ao sujeito."
      ],
      [
        "V",
        "Em \"o servidor dormiu cedo\", cedo funciona como adjunto adverbial.",
        "Expressa circunstância temporal."
      ]
    ]
  },
  {
    "title": "Sintaxe · Período composto: coordenação e subordinação",
    "facts": [
      [
        "V",
        "\"Estudou, mas não passou\" contém coordenação adversativa.",
        "Mas contrapõe proposições."
      ],
      [
        "V",
        "\"O gestor afirmou que revisaria o documento\" tem subordinada substantiva objetiva direta.",
        "A oração completa afirmou."
      ],
      [
        "F",
        "\"Embora estivesse cansado, estudou\" exprime finalidade.",
        "Embora exprime concessão."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Português · Figuras de linguagem e denotação/conotação",
    "facts": [
      [
        "V",
        "Em \"o vento sussurrava\", atribui-se ação humana a elemento não humano.",
        "Personificação ou prosopopeia."
      ],
      [
        "F",
        "Em \"esperei uma eternidade\", com exagero intencional, predomina eufemismo.",
        "Predomina hipérbole."
      ],
      [
        "V",
        "Em \"leu Camões\", o autor pode representar a obra.",
        "Metonímia."
      ]
    ]
  },
  {
    "title": "Lógica proposicional · Implicação, recíproca, inversa e contrapositiva",
    "facts": [
      [
        "V",
        "P→Q equivale a ¬Q→¬P.",
        "Contrapositiva preserva a implicação."
      ],
      [
        "F",
        "P→Q sempre equivale a Q→P.",
        "Recíproca pode ter outro valor lógico."
      ],
      [
        "V",
        "P→Q é falsa somente quando P é verdadeira e Q é falsa.",
        "É a tabela-verdade da implicação material."
      ]
    ]
  },
  {
    "title": "Quantificadores · Negação de universal e existencial",
    "facts": [
      [
        "F",
        "A negação de \"todos estudam\" é \"ninguém estuda\".",
        "Basta existir alguém que não estude."
      ],
      [
        "V",
        "A negação de \"existe um aluno aprovado\" é \"nenhum aluno foi aprovado\".",
        "Nega a existência do caso."
      ],
      [
        "V",
        "Um contraexemplo invalida afirmação universal.",
        "A universal exige todos os casos."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Matemática · Conjuntos numéricos",
    "facts": [
      [
        "V",
        "Todo número inteiro pertence aos racionais.",
        "Pode ser escrito como n/1."
      ],
      [
        "F",
        "Todo decimal infinito é irracional.",
        "Dízimas periódicas são racionais."
      ],
      [
        "V",
        "A raiz quadrada de 2 é irracional.",
        "Não é razão de inteiros."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Matemática · Razões especiais",
    "facts": [
      [
        "V",
        "Densidade demográfica relaciona população e área.",
        "Unidade pode ser habitantes por km²."
      ],
      [
        "F",
        "Velocidade média é sempre média aritmética simples das velocidades de cada trecho.",
        "É distância total dividida por tempo total."
      ],
      [
        "V",
        "Escala 1:100 significa que uma unidade no desenho representa cem na realidade.",
        "As unidades devem ser compatíveis."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Atualidades · Política: Executivo, Legislativo e Judiciário",
    "facts": [
      [
        "V",
        "A Câmara Municipal exerce função legislativa local.",
        "Legisla sobre matérias de competência municipal."
      ],
      [
        "F",
        "O prefeito é integrante do Poder Judiciário municipal.",
        "Chefia o Executivo municipal."
      ],
      [
        "V",
        "Controle externo municipal envolve a Câmara com auxílio do tribunal de contas competente.",
        "Constituição, art. 31."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Atualidades · Economia: inflação e custo de vida",
    "facts": [
      [
        "V",
        "Inflação positiva menor pode representar desinflação.",
        "Preços agregados continuam subindo mais devagar."
      ],
      [
        "F",
        "Uma queda isolada no preço da gasolina prova deflação geral.",
        "Índice agregado depende de cesta e ponderações."
      ],
      [
        "V",
        "Renda real depende do poder de compra da renda nominal.",
        "Considera nível de preços."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Atualidades · Economia: juros e política monetária",
    "facts": [
      [
        "V",
        "O Copom decide a meta para a Selic.",
        "Comitê do Banco Central."
      ],
      [
        "F",
        "A Selic é determinada pela Câmara Municipal.",
        "Não é competência municipal."
      ],
      [
        "V",
        "A transmissão da política monetária pode envolver defasagens.",
        "Efeitos não são necessariamente imediatos."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Atualidades · Meio ambiente: desenvolvimento sustentável",
    "facts": [
      [
        "V",
        "Mitigação climática busca reduzir emissões ou ampliar remoções.",
        "Atua sobre causas do aquecimento."
      ],
      [
        "V",
        "Adaptação reduz vulnerabilidade a impactos climáticos.",
        "Atua sobre riscos e consequências."
      ],
      [
        "F",
        "Um evento meteorológico isolado permite determinar sozinho tendência climática mundial.",
        "Tendências exigem séries e análise."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Atualidades · Energia: matriz elétrica e matriz energética",
    "facts": [
      [
        "F",
        "Matriz energética limita-se à geração de eletricidade.",
        "Inclui energia de diversos usos."
      ],
      [
        "V",
        "Potência e energia possuem unidades distintas.",
        "kW e kWh, respectivamente."
      ],
      [
        "V",
        "Energia solar pode integrar a matriz elétrica.",
        "Geração fotovoltaica produz eletricidade."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Atualidades · Sociedade: educação e indicadores sociais",
    "facts": [
      [
        "V",
        "Taxas devem ser interpretadas com seu denominador.",
        "Uma proporção depende da população de referência."
      ],
      [
        "F",
        "Uma média municipal comprova igualdade entre bairros.",
        "Pode mascarar desigualdades."
      ],
      [
        "V",
        "Crescimento de 20% para 25% representa cinco pontos percentuais.",
        "Diferença absoluta entre percentuais."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Atualidades · Tecnologia: transformação digital de serviços",
    "facts": [
      [
        "V",
        "Acessibilidade digital pode envolver navegação por teclado e compatibilidade com leitores de tela.",
        "Reduz barreiras."
      ],
      [
        "F",
        "Digitalização autoriza divulgação irrestrita de dados pessoais.",
        "LGPD e regras de acesso permanecem aplicáveis."
      ],
      [
        "V",
        "Interoperabilidade exige considerar significado dos dados além de formatos.",
        "Há aspectos semânticos e técnicos."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Atualidades · Tecnologia: cibersegurança e cidadania",
    "facts": [
      [
        "V",
        "Autenticação multifator pode reduzir riscos de senha comprometida.",
        "Acrescenta fator distinto."
      ],
      [
        "F",
        "HTTPS comprova que todo site é honesto.",
        "Protege transporte e autentica domínio segundo modelo de confiança."
      ],
      [
        "V",
        "Atualizações podem corrigir vulnerabilidades conhecidas.",
        "Gerenciamento de correções reduz exposição."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: Atualidades · Arte, literatura e patrimônio cultural",
    "facts": [
      [
        "V",
        "Saberes e práticas tradicionais podem constituir patrimônio imaterial.",
        "São manifestações culturais transmitidas."
      ],
      [
        "F",
        "Patrimônio cultural limita-se a edifícios de grande porte.",
        "Inclui bens materiais e imateriais."
      ],
      [
        "V",
        "Uma obra literária pode representar aspectos históricos e culturais de uma sociedade.",
        "Literatura dialoga com seu contexto."
      ]
    ]
  },
  {
    "title": "Governança · Governança versus gestão de TI",
    "facts": [
      [
        "V",
        "Governança direciona e monitora a gestão.",
        "Atua sobre valor, risco e alinhamento."
      ],
      [
        "F",
        "Governança exige que a alta direção configure pessoalmente todo equipamento.",
        "Execução cabe à gestão e operação."
      ],
      [
        "V",
        "Indicadores ajudam a avaliar alcance de objetivos.",
        "Medições apoiam acompanhamento."
      ]
    ]
  },
  {
    "title": "COBIT · COBIT 2019: EDM, APO, BAI, DSS e MEA",
    "facts": [
      [
        "V",
        "EDM integra governança.",
        "Avaliar, direcionar e monitorar."
      ],
      [
        "F",
        "DSS é domínio de governança, em vez de gestão.",
        "DSS é gestão de entrega, serviço e suporte."
      ],
      [
        "V",
        "COBIT pode coexistir com ITIL.",
        "Referenciais têm objetivos complementares."
      ]
    ]
  },
  {
    "title": "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "facts": [
      [
        "V",
        "Restabelecer serviço após interrupção é objetivo da gestão de incidentes.",
        "Reduz impacto operacional."
      ],
      [
        "F",
        "Resolver incidente sempre implica eliminar causa raiz.",
        "Pode haver solução temporária."
      ],
      [
        "V",
        "Habilitação de mudanças avalia risco e autoriza mudanças conforme processo adotado.",
        "Busca mudanças bem-sucedidas."
      ]
    ]
  },
  {
    "title": "Ágil · Scrum, Kanban, WIP e métricas de fluxo",
    "facts": [
      [
        "F",
        "Kanban exige que todo trabalho seja organizado em Sprints fixas.",
        "Não é requisito."
      ],
      [
        "V",
        "WIP representa trabalho iniciado ainda não concluído segundo definição do fluxo.",
        "Limites ajudam a administrar gargalos."
      ],
      [
        "V",
        "Throughput mede entregas por período.",
        "É taxa de conclusão."
      ]
    ]
  },
  {
    "title": "Processos · Scrum: papéis, eventos, incremento e DoD",
    "facts": [
      [
        "V",
        "No Scrum Guide 2020, o Sprint Goal é compromisso do Sprint Backlog.",
        "É objetivo único da Sprint."
      ],
      [
        "F",
        "A Daily Scrum é reunião obrigatória de prestação de contas dos Developers ao chefe.",
        "É evento de inspeção e adaptação dos Developers."
      ],
      [
        "V",
        "Definition of Done descreve condições de qualidade do Incremento.",
        "Compromisso associado ao Incremento."
      ]
    ]
  },
  {
    "title": "Fundamentos SO · Kernel, espaço de usuário e chamadas de sistema",
    "facts": [
      [
        "V",
        "Chamadas de sistema permitem solicitar serviços privilegiados de forma controlada.",
        "Interface com kernel."
      ],
      [
        "F",
        "Todas as threads do mesmo processo possuem espaços de endereçamento completamente separados.",
        "Compartilham espaço do processo."
      ],
      [
        "V",
        "Troca de contexto pode ter custo de desempenho.",
        "Salva/restaura estado de execução."
      ]
    ]
  },
  {
    "title": "Windows · AD DS, DNS SRV e Kerberos",
    "facts": [
      [
        "V",
        "DNS SRV ajuda clientes a localizar serviços de domínio.",
        "Descoberta depende da configuração DNS."
      ],
      [
        "F",
        "Uma GPO é um protocolo de autenticação equivalente a Kerberos.",
        "GPO aplica políticas."
      ],
      [
        "V",
        "Sincronização de horário é relevante para Kerberos.",
        "Desvios podem impedir autenticação."
      ]
    ]
  },
  {
    "title": "Arquivos · Sistemas de arquivos, permissões e ACL",
    "facts": [
      [
        "V",
        "chmod 750 atribui rwx ao dono e r-x ao grupo.",
        "Octal 7,5,0."
      ],
      [
        "F",
        "A permissão x em diretório significa exclusivamente executar todos os arquivos internos.",
        "Significa busca/travessia."
      ],
      [
        "V",
        "ACLs podem acrescentar regras específicas além de dono, grupo e outros.",
        "Aumentam granularidade."
      ]
    ]
  },
  {
    "title": "Armazenamento · RAID, hot spare, rebuild e backup",
    "facts": [
      [
        "V",
        "RAID 1 usa espelhamento.",
        "Mantém cópias em discos do arranjo."
      ],
      [
        "F",
        "RAID substitui backup independente contra exclusão acidental.",
        "Exclusão pode afetar o arranjo inteiro."
      ],
      [
        "V",
        "Reconstrução pode afetar desempenho e exposição a falhas.",
        "Rebuild gera carga e exige tempo."
      ]
    ]
  },
  {
    "title": "Fundamentos Ethernet · Quadro Ethernet: MAC, EtherType, dados e FCS",
    "facts": [
      [
        "V",
        "FCS é usado para detectar erros no quadro.",
        "Não autentica criptograficamente a origem."
      ],
      [
        "F",
        "Endereço MAC de destino permanece sempre inalterado ao atravessar roteadores.",
        "Quadro é reconstruído por enlace."
      ],
      [
        "V",
        "EtherType pode indicar IPv4 ou IPv6 como carga útil.",
        "Identifica protocolo encapsulado."
      ]
    ]
  },
  {
    "title": "IP · ARP, gateway padrão e comunicação entre sub-redes",
    "facts": [
      [
        "V",
        "ARP resolve endereço IPv4 em endereço de enlace em rede local compatível.",
        "Mapeia próximo salto."
      ],
      [
        "F",
        "ARP substitui DNS para resolver nomes de sites.",
        "DNS resolve nomes."
      ],
      [
        "V",
        "Para destino remoto, host normalmente encaminha ao gateway configurado.",
        "Roteamento determina próximo salto."
      ]
    ]
  },
  {
    "title": "Roteamento · Rota mais específica, rotas estáticas e OSPF",
    "facts": [
      [
        "V",
        "Entre prefixos que casam, normalmente prevalece o mais longo.",
        "Longest prefix match."
      ],
      [
        "F",
        "A rota 0.0.0.0/0 é mais específica que 10.0.0.0/8.",
        "Prefixo /0 é menos específico."
      ],
      [
        "V",
        "OSPF é protocolo de estado de enlace.",
        "Calcula caminhos com base em custos."
      ]
    ]
  },
  {
    "title": "Serviços · DNS, DHCP e sequência de diagnóstico",
    "facts": [
      [
        "F",
        "Registro MX é destinado a mapear nome diretamente para endereço IPv6.",
        "AAAA tem esse propósito; MX indica servidor de correio."
      ],
      [
        "V",
        "DHCP pode fornecer máscara, gateway e DNS, além de endereço.",
        "Opções de configuração."
      ],
      [
        "V",
        "Resolver nome e conseguir conectar ao serviço são verificações diferentes.",
        "DNS funcional não garante porta disponível."
      ]
    ]
  },
  {
    "title": "Segurança de redes · VLAN, trunk e roteamento inter-VLAN",
    "facts": [
      [
        "V",
        "VLANs separam domínios de broadcast de camada 2.",
        "Segmentação lógica."
      ],
      [
        "F",
        "Trunk 802.1Q torna qualquer tráfego criptografado.",
        "Marcação não é criptografia."
      ],
      [
        "V",
        "Comunicação IP entre VLANs depende de roteamento e políticas.",
        "Pode usar switch multicamada ou roteador."
      ]
    ]
  },
  {
    "title": "Protocolos · TCP: handshake, sequência, ACK e retransmissão",
    "facts": [
      [
        "V",
        "TCP fornece fluxo de bytes ordenado e confiável sob condições normais do protocolo.",
        "Usa sequência, ACK e retransmissão."
      ],
      [
        "F",
        "TCP preserva necessariamente limites de mensagens da aplicação.",
        "É fluxo de bytes."
      ],
      [
        "V",
        "UDP não oferece confiabilidade intrínseca equivalente à do TCP.",
        "Aplicação pode acrescentar mecanismos."
      ]
    ]
  },
  {
    "title": "Criptografia · Cifra simétrica, AES e modos autenticados",
    "facts": [
      [
        "V",
        "Cifras simétricas usam segredo compartilhado.",
        "Gerenciamento de chave é essencial."
      ],
      [
        "F",
        "Hash criptográfico equivale a cifragem reversível por chave pública.",
        "Hash não é cifra reversível."
      ],
      [
        "V",
        "Modos autenticados podem detectar alterações sob uso correto.",
        "Integram confidencialidade e autenticação de dados."
      ]
    ]
  },
  {
    "title": "Criptografia · Assinatura digital, PKI e certificados",
    "facts": [
      [
        "V",
        "Certificados podem vincular chave pública a identidade ou domínio.",
        "Dependem de confiança e validação."
      ],
      [
        "F",
        "Assinar digitalmente garante sigilo do documento por si só.",
        "Assinatura não cifra necessariamente."
      ],
      [
        "V",
        "Verificar validade temporal e cadeia de confiança é relevante.",
        "Certificado exige validação apropriada."
      ]
    ]
  },
  {
    "title": "Identidades · MFA, TOTP e FIDO2/WebAuthn",
    "facts": [
      [
        "F",
        "Senha e PIN memorizado são necessariamente dois fatores distintos.",
        "Ambos são conhecimento."
      ],
      [
        "V",
        "Uma chave física pode representar fator de posse.",
        "É categoria de autenticação."
      ],
      [
        "V",
        "WebAuthn pode resistir a phishing por vinculação ao RP ID.",
        "A implementação precisa validar origem e credencial."
      ]
    ]
  },
  {
    "title": "Aplicações · BOLA/IDOR, controle de acesso e API",
    "facts": [
      [
        "V",
        "Autenticação e autorização são controles distintos.",
        "Identidade não implica permissão."
      ],
      [
        "F",
        "Ocultar botão no navegador garante que endpoint não será chamado.",
        "Autorização deve ocorrer no servidor."
      ],
      [
        "V",
        "Verificar acesso ao objeto em cada operação ajuda prevenir exposição indevida.",
        "Controle por objeto."
      ]
    ]
  },
  {
    "title": "ACCESS 2027: TI · Firewalls, IDS, IPS, logs e proteção de endpoints",
    "facts": [
      [
        "V",
        "Um IPS pode bloquear tráfego conforme regras.",
        "Opera preventivamente conforme arquitetura."
      ],
      [
        "F",
        "EDR torna cópias de segurança desnecessárias.",
        "Não substitui recuperação."
      ],
      [
        "V",
        "Logs centralizados podem ajudar correlação de eventos.",
        "Apoiam investigação e monitoramento."
      ]
    ]
  },
  {
    "title": "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "facts": [
      [
        "V",
        "BIA ajuda identificar impacto da interrupção de processos.",
        "Orienta prioridades de continuidade."
      ],
      [
        "F",
        "RPO mede somente o tempo para reiniciar equipamento.",
        "RPO trata ponto de recuperação de dados."
      ],
      [
        "V",
        "Teste de restauração avalia recuperabilidade real de cópias.",
        "Sucesso da cópia não comprova restauração."
      ]
    ]
  },
  {
    "title": "Requisitos · Elicitação, requisitos funcionais e não funcionais",
    "facts": [
      [
        "F",
        "Tempo máximo de resposta é necessariamente requisito funcional.",
        "É requisito de desempenho."
      ],
      [
        "V",
        "Entrevistas podem apoiar elicitação.",
        "Coletam necessidades e contexto."
      ],
      [
        "V",
        "Critérios de aceitação ajudam verificar se requisito foi atendido.",
        "Devem ser verificáveis."
      ]
    ]
  },
  {
    "title": "Arquitetura · Coesão, acoplamento e SOLID",
    "facts": [
      [
        "V",
        "Alta coesão tende a concentrar responsabilidades relacionadas.",
        "Favorece compreensão e manutenção."
      ],
      [
        "F",
        "Acoplamento elevado sempre facilita mudanças isoladas.",
        "Dependências podem propagar mudanças."
      ],
      [
        "V",
        "Interfaces explícitas podem reduzir dependência de implementações concretas.",
        "Ajuda desacoplamento."
      ]
    ]
  },
  {
    "title": "APIs · HTTP, REST, idempotência e erros",
    "facts": [
      [
        "V",
        "PUT é idempotente segundo a semântica HTTP.",
        "Efeito pretendido de requisições idênticas repetidas é o mesmo."
      ],
      [
        "F",
        "GET é definido como método destinado a apagar recursos.",
        "É método seguro quanto à semântica."
      ],
      [
        "V",
        "Respostas de requisições idempotentes podem ser diferentes.",
        "Idempotência diz respeito ao efeito pretendido, não a respostas idênticas."
      ]
    ]
  },
  {
    "title": "Testes · Testes de unidade, integração, E2E e aceitação",
    "facts": [
      [
        "V",
        "Teste de integração verifica colaboração entre componentes.",
        "Exemplo: API e banco."
      ],
      [
        "F",
        "Teste unitário garante sozinho que toda interface funciona.",
        "Escopo é limitado."
      ],
      [
        "V",
        "Testes de regressão podem detectar quebra de comportamento existente.",
        "Reexecutam verificações relevantes."
      ]
    ]
  },
  {
    "title": "Modelagem · Dependências funcionais e normalização 1FN/2FN/3FN",
    "facts": [
      [
        "V",
        "Dependência parcial de atributo não-chave em chave composta pode violar 2FN.",
        "Atributo deve depender da chave completa."
      ],
      [
        "F",
        "Normalização garante toda consulta mais rápida.",
        "Pode aumentar junções."
      ],
      [
        "V",
        "Chaves estrangeiras podem ajudar a garantir integridade referencial.",
        "Relacionam valores a chaves referenciadas."
      ]
    ]
  },
  {
    "title": "Transações · ACID, isolamento e concorrência MVCC",
    "facts": [
      [
        "V",
        "Atomicidade exige confirmação integral ou desfazimento da unidade transacional.",
        "Tudo ou nada."
      ],
      [
        "F",
        "Leitura suja é leitura exclusiva de alterações confirmadas.",
        "Lê alterações ainda não confirmadas."
      ],
      [
        "V",
        "Serializabilidade busca equivalência a alguma execução serial.",
        "Pode exigir abortar/repetir transação."
      ]
    ]
  },
  {
    "title": "SQL · GROUP BY, HAVING e agregações",
    "facts": [
      [
        "V",
        "COUNT(coluna) ignora NULL.",
        "Conta valores não nulos."
      ],
      [
        "F",
        "COUNT(*) ignora linhas com qualquer coluna NULL.",
        "Conta linhas."
      ],
      [
        "V",
        "HAVING pode filtrar grupos pelo resultado de agregação.",
        "WHERE normalmente filtra linhas antes do agrupamento."
      ]
    ]
  },
  {
    "title": "Desempenho · Índices B-tree, composto e EXPLAIN",
    "facts": [
      [
        "V",
        "Índices têm custo de armazenamento e manutenção.",
        "Escritas podem atualizar índices."
      ],
      [
        "F",
        "Criar índice garante que otimizador o use em toda consulta.",
        "Plano depende de custo e seletividade."
      ],
      [
        "V",
        "EXPLAIN auxilia examinar o plano de execução.",
        "Não garante desempenho por si só."
      ]
    ]
  },
  {
    "title": "Proteção de dados · LGPD: bases legais e dados sensíveis",
    "facts": [
      [
        "V",
        "Consentimento não é a única base legal da LGPD.",
        "Arts. 7 e 11 estabelecem hipóteses."
      ],
      [
        "F",
        "Dado sobre saúde de pessoa identificada é sempre dado comum, nunca sensível.",
        "Saúde integra categoria sensível."
      ],
      [
        "V",
        "Necessidade limita dados ao mínimo pertinente à finalidade.",
        "Princípio do art. 6."
      ]
    ]
  },
  {
    "title": "Proteção de dados · LGPD: papéis de controlador, operador e encarregado",
    "facts": [
      [
        "V",
        "A Lei 15.352/2026 alterou a denominação da ANPD para Agência Nacional de Proteção de Dados.",
        "A redação compilada passou a prever agência reguladora."
      ],
      [
        "F",
        "A alteração extinguiu a LGPD.",
        "A Lei 13.709/2018 permanece em vigor com alterações."
      ],
      [
        "V",
        "A redação atual do art. 5º, VIII, menciona indicação do encarregado pelo controlador e operador.",
        "Lei 15.352/2026 alterou a definição; obrigações específicas exigem leitura do art. 41 e regulamentos."
      ]
    ]
  },
  {
    "title": "Transparência · LAI: transparência ativa, passiva e restrições",
    "facts": [
      [
        "V",
        "Se acesso imediato for possível, a LAI prevê sua concessão imediata.",
        "Art. 11."
      ],
      [
        "F",
        "O prazo ordinário para resposta quando acesso imediato é impossível é de 90 dias.",
        "Art. 11 prevê até 20 dias, com prorrogação justificada de até 10."
      ],
      [
        "V",
        "Acesso à informação tem restrições legais, inclusive relativas a informações pessoais.",
        "Publicidade não elimina proteção."
      ]
    ]
  },
  {
    "title": "Contratações públicas · Lei 14.133: fases e planejamento",
    "facts": [
      [
        "V",
        "A fase preparatória envolve planejamento da contratação.",
        "Art. 18."
      ],
      [
        "F",
        "Fiscalização é responsabilidade exclusiva do contratado.",
        "Art. 117 prevê fiscais designados pela Administração."
      ],
      [
        "V",
        "O ETP, quando aplicável, auxilia justificar a solução escolhida.",
        "Integra o planejamento."
      ]
    ]
  },
  {
    "title": "Transparência · Governo Digital: simplificação e acesso",
    "facts": [
      [
        "V",
        "A Lei 14.129 prevê adoção por estados e municípios mediante atos próprios.",
        "Art. 2º, III."
      ],
      [
        "F",
        "Governo digital elimina automaticamente direitos previstos na LGPD.",
        "Leis coexistem."
      ],
      [
        "V",
        "Simplificação e acessibilidade são relevantes à prestação de serviço digital.",
        "A transformação deve atender cidadãos."
      ]
    ]
  }
]
NOTES=[
  [
    "Proteção de dados · LGPD: papéis de controlador, operador e encarregado",
    "https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15352.htm",
    "Atualização legal de 25/02/2026: a Lei 15.352/2026 transforma a ANPD em agência reguladora, denominada Agência Nacional de Proteção de Dados, autarquia de natureza especial. O art. 5º, VIII, da LGPD agora menciona pessoa indicada pelo controlador e operador. Estude essa redação junto do art. 41 (dever de indicação pelo controlador) e dos regulamentos pertinentes; não confunda a definição com imposição automática idêntica a todos os operadores. Em provas antigas, a denominação Autoridade Nacional de Proteção de Dados pode refletir a época do enunciado."
  ],
  [
    "Transparência · LAI: transparência ativa, passiva e restrições",
    "https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm",
    "Roteiro de prova (arts. 10, 11 e 15): identificação e especificação da informação, sem exigência de motivação do pedido de interesse público. Acesso imediato quando disponível; se não for possível, resposta em até 20 dias, prorrogáveis por mais 10 mediante justificativa expressa e ciência do requerente. Recurso contra indeferimento em 10 dias da ciência. Não misture prazos de acesso, prorrogação e recurso."
  ],
  [
    "APIs · HTTP, REST, idempotência e erros",
    "https://www.rfc-editor.org/rfc/rfc9110.html",
    "RFC 9110, seção 9.2: métodos seguros têm semântica essencialmente de leitura (GET, HEAD, OPTIONS, TRACE). PUT e DELETE são idempotentes, assim como métodos seguros. Idempotência não exige resposta idêntica: um DELETE pode retornar sucesso na primeira chamada e 404 na repetição, sem contrariar o efeito pretendido. POST não é definido como idempotente, embora aplicações possam implementar mecanismos próprios."
  ],
  [
    "SQL · GROUP BY, HAVING e agregações",
    "https://www.postgresql.org/docs/18/functions-aggregate.html",
    "Oficina SQL: COUNT(*) conta linhas; COUNT(expressão) conta valores não nulos. SUM e AVG ignoram NULL. Em um LEFT JOIN, COUNT(*) pode contar a linha preservada sem correspondência, enquanto COUNT(chave não nula da tabela direita) contará zero naquele grupo. WHERE filtra linhas antes do agrupamento; HAVING filtra grupos. Em prova, calcule a tabela intermediária antes do agregado."
  ],
  [
    "Transações · ACID, isolamento e concorrência MVCC",
    "https://www.postgresql.org/docs/18/transaction-iso.html",
    "Distinga padrões SQL de implementação de cada SGBD. Em PostgreSQL, Read Uncommitted comporta-se como Read Committed. Repeatable Read utiliza snapshot e oferece proteção adicional contra fantasmas, mas não equivale a Serializable em todos os casos. Serializable pode abortar transações concorrentes, exigindo tratamento de repetição. Responda à banca pelo SGBD e nível mencionados, não por generalização."
  ],
  [
    "Contratações públicas · Lei 14.133: fases e planejamento",
    "https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm",
    "A fase preparatória integra planejamento, necessidade, mercado, orçamento e riscos (art. 18). O ETP, quando aplicável, fundamenta a solução; o TR detalha condições e critérios de entrega. O art. 117 prevê acompanhamento e fiscalização por representantes designados; apoio de terceiros não transfere automaticamente atribuições do fiscal. Distinga execução pelo fornecedor, recebimento, gestão e fiscalização."
  ]
]
def build():
    result=[]
    for g in GROUPS:
        facts=g["facts"]
        correct="".join(f[0] for f in facts)
        patterns=[correct]+[correct[:i]+("F" if correct[i]=="V" else "V")+correct[i+1:] for i in range(3)]
        pairs=[]
        for pattern in patterns:
            explanation=" ".join(f"{i+1}. {'Correta' if f[0]=='V' else 'Falsa'}: {f[2]}" for i,f in enumerate(facts))
            if pattern!=correct:
                wrong=[str(i+1) for i in range(3) if pattern[i]!=correct[i]]
                explanation="Classificação incorreta na afirmativa "+", ".join(wrong)+". "+explanation
            pairs.append((" – ".join(pattern),explanation))
        statement="Classifique as afirmativas como verdadeiras (V) ou falsas (F), na ordem.\n\n"+"\n".join(f"{i+1}. {f[1]}" for i,f in enumerate(facts))
        title,q=item(g["title"],statement,pairs,9000+len(result))
        q["source"]=SOURCE
        result.append((title,q))
    return result
