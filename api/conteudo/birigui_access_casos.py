"""Questões ORIGINAIS com casos e assertivas — treino mais exigente para Birigui/ACCESS.
Não são provas ou questões oficiais da banca.
"""
QUESTIONS = [
  [
    "Língua Portuguesa",
    "Interpretação de textos",
    "Leia o texto autoral: \"Uma prefeitura implantou um portal para agendamento de serviços. No primeiro mês, aumentou o número de solicitações concluídas sem deslocamento, embora parte dos usuários ainda necessite de atendimento presencial. A equipe decidiu manter os dois canais enquanto analisa acessibilidade e segurança.\" Considerando apenas as informações fornecidas, qual conclusão é autorizada?",
    [
      "A administração eliminou definitivamente todo atendimento presencial.",
      "O portal melhorou um indicador de conclusão remota, mas não dispensou alternativa presencial.",
      "A totalidade dos cidadãos já possui acesso digital.",
      "O texto prova que os custos totais do serviço foram reduzidos."
    ],
    "B",
    "O texto afirma aumento de solicitações concluídas sem deslocamento e manutenção do canal presencial; não traz acesso universal nem custos.",
    [
      "O enunciado informa justamente a permanência do canal presencial.",
      "Correta: combina o dado de ampliação remota com o limite explícito de inclusão.",
      "Não há dado afirmando universalização do acesso à internet.",
      "Aumento de conclusão remota não permite inferir economia líquida sem custos comparados."
    ]
  ],
  [
    "Língua Portuguesa",
    "ACCESS 2027: Português · Período composto: coordenação e subordinação",
    "Leia o trecho autoral: \"Embora o sistema estivesse disponível, a recepção não conseguiu autenticar os atendentes; por isso, utilizou o procedimento de contingência.\" A respeito das relações semânticas, julgue: I. \"Embora\" estabelece concessão. II. \"Por isso\" introduz conclusão/consequência do problema descrito. III. O trecho afirma que o sistema de fato estava completamente desligado. Assinale a alternativa correta.",
    [
      "Apenas I.",
      "Apenas II e III.",
      "Apenas I e II.",
      "I, II e III."
    ],
    "C",
    "I é verdadeira: embora expressa concessão. II é verdadeira: por isso relaciona problema à contingência. III é falsa: disponibilidade do sistema é afirmada, e a falha foi de autenticação.",
    [
      "II também é verdadeira, portanto I isolada é incompleta.",
      "III é falsa e invalida a alternativa.",
      "Correta: I e II, mas não III.",
      "III contradiz a afirmação de disponibilidade do sistema."
    ]
  ],
  [
    "Língua Portuguesa",
    "ACCESS 2027: Português · Crase: fusão da preposição com artigo",
    "Um comunicado institucional apresenta as frases: I. \"A equipe se dirigiu à unidade de saúde.\" II. \"O técnico começou à verificar os logs.\" III. \"Entregamos o relatório às supervisoras.\" Considere as regras gerais de regência e crase na norma-padrão. Em quais frases o acento grave está empregado adequadamente?",
    [
      "Somente I.",
      "Somente I e III.",
      "Somente II e III.",
      "Em I, II e III."
    ],
    "B",
    "I: dirigir-se a + a unidade -> à. II: antes de infinitivo 'verificar', não há artigo feminino -> começar a verificar. III: entregar algo a + as supervisoras -> às.",
    [
      "III também possui crase correta.",
      "Correta: I e III; II está inadequada.",
      "II tem crase indevida antes de verbo.",
      "A frase II é o erro que inviabiliza as três."
    ]
  ],
  [
    "Língua Portuguesa",
    "ACCESS 2027: Português · Concordância verbal",
    "Uma nota técnica contém: \"Havia vários serviços indisponíveis, mas existiam dois servidores de contingência. Faz dois meses que a solução foi implantada.\" Considere as três formas verbais destacadas (\"havia\", \"existiam\", \"faz\"). A sequência de julgamentos é: I. \"Havia\" está adequado no sentido de existir. II. \"Existiam\" concorda com sujeito plural. III. \"Faz\" deveria obrigatoriamente estar no plural.",
    [
      "V, V, F.",
      "V, F, V.",
      "F, V, F.",
      "V, V, V."
    ],
    "A",
    "Haver impessoal no sentido de existir permanece singular; existir concorda com 'dois servidores'; fazer impessoal para tempo decorrido também permanece singular.",
    [
      "Correta: I e II verdadeiras; III falsa.",
      "II é verdadeira, e III não.",
      "I é verdadeira.",
      "III é falsa: 'faz dois meses' está correto."
    ]
  ],
  [
    "Raciocínio Lógico",
    "ACCESS 2027: Matemática · Equações do 2º grau",
    "O custo de determinada manutenção é representado, em unidades convencionais, por P(x)=x²−6x+8. Quais valores de x anulam a expressão? Considere as afirmações: I. x=2 é raiz. II. x=4 é raiz. III. O discriminante é negativo. Qual alternativa é correta?",
    [
      "Apenas I.",
      "Apenas II.",
      "I e II, somente.",
      "I, II e III."
    ],
    "C",
    "Fatore x²−6x+8=(x−2)(x−4): raízes 2 e 4. Δ=36−32=4>0, logo III é falsa.",
    [
      "II também é raiz.",
      "I também é raiz.",
      "Correta, pois ambas raízes zeram P e Δ é positivo.",
      "III é falsa: discriminante vale 4."
    ]
  ],
  [
    "Raciocínio Lógico",
    "ACCESS 2027: Matemática · Probabilidade",
    "Em uma caixa há 5 etiquetas azuis e 3 verdes, todas com a mesma chance de sorteio. Retiram-se duas, SEM reposição. Qual a probabilidade de ambas serem azuis?",
    [
      "25/64.",
      "5/14.",
      "10/64.",
      "3/8."
    ],
    "B",
    "P(1ª azul)=5/8. Restam 4 azuis em 7 etiquetas. Produto (5/8)(4/7)=20/56=5/14.",
    [
      "Assume indevidamente reposição após o primeiro sorteio.",
      "Correta: a segunda probabilidade é condicionada à primeira retirada azul.",
      "Confunde contagem de pares com probabilidade total; não corresponde a 20/56.",
      "Não representa as duas retiradas azuis sob dependência da amostragem."
    ]
  ],
  [
    "Raciocínio Lógico",
    "ACCESS 2027: Matemática · Regra de três simples e composta",
    "Para revisar 120 computadores, seis técnicos iguais trabalhando cinco horas cada foram suficientes. Mantidas a produtividade e todas as demais condições, quantas horas seriam necessárias para oito técnicos revisarem 192 computadores?",
    [
      "5 horas.",
      "6 horas.",
      "8 horas.",
      "12 horas."
    ],
    "B",
    "O trabalho total inicial=6×5=30 técnico-horas para 120 PCs, ou 4 PCs por técnico-hora. Para 192 PCs são necessárias 48 técnico-horas; 48/8=6 horas.",
    [
      "5h com 8 técnicos resultaria em 160 PCs, não 192.",
      "Correta: 48 técnico-horas divididas por oito técnicos = 6 horas.",
      "8h permitiria 256 PCs sob as hipóteses.",
      "12h permitiria 384 PCs."
    ]
  ],
  [
    "Raciocínio Lógico",
    "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares",
    "Uma equipe precisa solucionar o sistema linear x+y=9 e 2x−y=3. Considere: I. A solução é x=4, y=5. II. O determinante da matriz dos coeficientes [[1,1],[2,−1]] é −3. III. Há infinitas soluções. Qual alternativa está correta?",
    [
      "I e II, somente.",
      "Somente III.",
      "II e III, somente.",
      "I, II e III."
    ],
    "A",
    "Somando equações obtém-se 3x=12, x=4 e y=5. Determinante=1×(−1)−1×2=−3≠0: solução única, então III falsa.",
    [
      "Correta: I e II confirmadas por substituição e determinante.",
      "Determinante não nulo afasta infinitas soluções.",
      "III é falsa, I é verdadeira.",
      "III é falsa, logo não são todas."
    ]
  ],
  [
    "Conhecimentos Gerais",
    "ACCESS 2027: Atualidades · Birigui: população e indicadores municipais",
    "Uma reportagem cita dois dados do IBGE para Birigui: população no Censo 2022 de 118.979 e população estimada para 2026 de 123.655. Julgue: I. Os dois números possuem períodos e métodos de obtenção distintos. II. É incorreto apresentar a estimativa de 2026 como contagem censitária de 2022. III. A diferença dos números prova que foram exatamente 4.676 novos nascimentos no período.",
    [
      "I e II, somente.",
      "I e III, somente.",
      "II e III, somente.",
      "I, II e III."
    ],
    "A",
    "I e II são verdadeiras: um valor é censitário e o outro uma estimativa. A diferença 123655−118979=4676 não identifica nascimentos, pois incorpora migração, óbitos e metodologia.",
    [
      "Correta: distingue métodos e rejeita atribuir diferença a nascimentos.",
      "III confunde saldo populacional com nascimentos.",
      "III é falsa; o valor não é contagem de nascimentos.",
      "III extrapola o que os indicadores permitem afirmar."
    ]
  ],
  [
    "Conhecimentos Gerais",
    "ACCESS 2027: Atualidades · Energia: eficiência e consumo",
    "Um prédio público utiliza simultaneamente, durante 4 horas, dez lâmpadas de 20 W e um equipamento de 800 W, em potência constante. Desconsiderando perdas, qual energia total é consumida no período?",
    [
      "0,8 kWh.",
      "1,0 kWh.",
      "4,0 kWh.",
      "8,0 kWh."
    ],
    "C",
    "Potência das lâmpadas=10×20=200 W. Total=200+800=1000 W=1 kW. Energia=1 kW×4h=4 kWh.",
    [
      "0,8 kWh não considera nem o tempo total.",
      "1,0 corresponde à potência em kW, não energia em 4h.",
      "Correta: total de 1 kW por quatro horas.",
      "8,0 kWh duplicaria o consumo sem base."
    ]
  ],
  [
    "Conhecimentos Gerais",
    "ACCESS 2027: Atualidades · Política: eleições e cidadania",
    "Uma notícia eleitoral informa 80 mil eleitores aptos, 64 mil presentes e 4 mil votos brancos ou nulos. A partir desses dados, avalie: I. Comparecimento foi 80%. II. Abstenção foi 20%. III. O total de votos válidos foi 64 mil. Qual alternativa está correta?",
    [
      "I e II, somente.",
      "II e III, somente.",
      "Somente III.",
      "I, II e III."
    ],
    "A",
    "Comparecimento=64000/80000=80%, abstenção=16000/80000=20%. Votos válidos=64000−4000=60000, não 64000.",
    [
      "Correta: I e II, e a terceira confunde comparecimento com votos válidos.",
      "III é falsa.",
      "III é falsa e I e II verdadeiras.",
      "III é falsa, então não são todas."
    ]
  ],
  [
    "Redes de Computadores",
    "Roteamento estático e dinâmico",
    "Um roteador tem as rotas 10.20.0.0/16 via A, 10.20.5.0/24 via B e a rota padrão 0.0.0.0/0 via C. Um pacote para 10.20.5.150 chega ao equipamento. Qual próximo salto será escolhido, considerando somente a seleção por prefixo mais longo?",
    [
      "A, pois /16 abrange mais endereços.",
      "B, pois /24 é o prefixo correspondente mais específico.",
      "C, pois rota padrão possui prioridade absoluta.",
      "Nenhum, pois duas rotas de rede privada são inválidas."
    ],
    "B",
    "O destino coincide com /16 e /24, mas /24 tem prefixo maior e é mais específico. A rota padrão só seria usada se não houvesse correspondência mais específica.",
    [
      "A rota /16 coincide, mas não é a mais específica.",
      "Correta: longest prefix match seleciona /24.",
      "Rota /0 perde para correspondências mais específicas.",
      "Rotas privadas são válidas em tabelas internas."
    ]
  ],
  [
    "Redes de Computadores",
    "DNS, DHCP, TCP/UDP e diagnóstico (aprofundamento)",
    "Após troca do DNS de um computador do domínio, o usuário consegue abrir a API pelo endereço 192.168.1.20:443, mas o nome app.interno.local deixou de ser resolvido. Outras estações continuam funcionando. Assinale a investigação inicial mais adequada.",
    [
      "Formatar o servidor PostgreSQL.",
      "Checar servidor DNS configurado, sufixo e resolução do nome no cliente.",
      "Alterar permissões NTFS da pasta de documentos.",
      "Desabilitar permanentemente o firewall de toda a rede."
    ],
    "B",
    "A conexão pelo IP demonstra que endereço e porta podem estar alcançáveis; falha específica por nome sugere resolver DNS e sufixo antes de alterações intrusivas.",
    [
      "Formatar o banco não trata a resolução DNS do cliente.",
      "Correta: isola o componente que difere entre URL por nome e endereço.",
      "Permissão NTFS não explica consulta DNS falhar.",
      "Desativar firewall geral compromete segurança e não é passo proporcional."
    ]
  ],
  [
    "Redes de Computadores",
    "TCP: conexão e controle de fluxo",
    "Um serviço recebe SYN de um cliente e responde SYN+ACK; depois aguarda ACK. Em diagnóstico, o que esse processo indica?",
    [
      "Uma negociação inicial de conexão TCP, não autenticação do aplicativo.",
      "Uma transferência de arquivo já concluída.",
      "A confirmação de credenciais HTTP.",
      "Um procedimento exclusivo do protocolo DNS sobre UDP."
    ],
    "A",
    "Três mensagens SYN, SYN+ACK, ACK são o estabelecimento típico do TCP. O handshake não garante autenticação, TLS nem resposta funcional da aplicação.",
    [
      "Correta: handshake TCP inicia a conexão de transporte.",
      "Os três segmentos não provam que aplicação transferiu arquivo.",
      "Credenciais HTTP/TLS são de camadas e etapas distintas.",
      "UDP não executa handshake TCP."
    ]
  ],
  [
    "Banco de Dados e SQL",
    "JOIN e cardinalidade",
    "Tabelas: Cliente contém Ana(id=1) e Bruno(id=2); Pedido contém dois registros pertencentes a Ana e nenhum a Bruno. O SQL SELECT c.nome, COUNT(p.id) FROM Cliente c LEFT JOIN Pedido p ON p.cliente_id=c.id GROUP BY c.nome retorna quais contagens?",
    [
      "Ana=2 e Bruno=0.",
      "Ana=2 e Bruno=1.",
      "Somente Ana=2.",
      "Ana=1 e Bruno=0."
    ],
    "A",
    "LEFT JOIN preserva Bruno mesmo sem pedido. COUNT(p.id) ignora NULL e retorna 0 para Bruno; para Ana há duas correspondências.",
    [
      "Correta: Ana tem dois pedidos e Bruno zero.",
      "COUNT(*) contaria uma linha preservada para Bruno, mas COUNT(p.id) não.",
      "INNER JOIN removeria Bruno, porém a consulta é LEFT JOIN.",
      "A contagem das correspondências de Ana é 2."
    ]
  ],
  [
    "Governança e Gestão de TI",
    "ITIL: incidente, problema e mudança",
    "O sistema de resultados fica indisponível na segunda, quarta e sexta-feira. TI restaura serviço reiniciando componente; posteriormente identifica vazamento de conexões e propõe correção controlada no software. Classifique respectivamente a restauração imediata, a investigação de causa recorrente e a implantação avaliada.",
    [
      "Mudança, incidente e problema.",
      "Incidente, problema e mudança.",
      "Problema, requisição e incidente.",
      "SLA, backup e servidor."
    ],
    "B",
    "Gestão de incidentes restaura serviço; gestão de problemas investiga/gerencia causas reais ou potenciais; habilitação de mudança avalia modificações ao serviço.",
    [
      "Reinicialização de recuperação não é, por si, a mudança permanente descrita.",
      "Correta: incidentes, problema e mudança correspondem aos três objetivos.",
      "Requisição rotineira não explica indisponibilidade não planejada.",
      "São termos soltos, não a classificação ITIL solicitada."
    ]
  ],
  [
    "Segurança da Informação",
    "RTO, RPO e continuidade",
    "Um banco para às 10h00. O último ponto de recuperação consistente é 09h35. O sistema volta a atender de forma validada às 11h40. O plano fixava RTO=2 horas e RPO=15 minutos. Qual avaliação está correta?",
    [
      "Ambos objetivos foram cumpridos.",
      "RTO foi cumprido; RPO não foi cumprido.",
      "RPO foi cumprido; RTO não foi cumprido.",
      "Nenhum foi cumprido."
    ],
    "B",
    "Tempo de retorno=1h40, dentro de RTO 2h. Dados potencialmente perdidos=25 minutos, acima do RPO 15 minutos.",
    [
      "RPO foi excedido em dez minutos.",
      "Correta: restauração dentro de 2h, perda potencial além de 15min.",
      "Troca os critérios: RTO é tempo de retorno, RPO janela de perda.",
      "RTO foi atendido."
    ]
  ],
  [
    "Segurança da Informação",
    "OWASP Top 10 e aplicações",
    "Um usuário autenticado acessa GET /laudos/502. Ele altera apenas o identificador para /laudos/503 e a API retorna dados clínicos de outra pessoa, embora o frontend esconda esse link. Qual é a principal falha?",
    [
      "Criptografia TLS sem certificado.",
      "Controle de acesso em nível de objeto (BOLA/IDOR) ausente ou incorreto.",
      "Ausência de CSS responsivo.",
      "Falta de registro CNAME no DNS."
    ],
    "B",
    "O backend precisa autorizar acesso por objeto/usuário e escopo. Autenticação válida e link oculto no frontend não protegem contra requisição direta a outro ID.",
    [
      "Nada indica problema TLS; e TLS não corrige autorização.",
      "Correta: falha de autorização por objeto.",
      "Estilo visual não confere permissão a recursos.",
      "DNS não explica retorno indevido de dados por ID."
    ]
  ],
  [
    "Sistemas Operacionais e Virtualização",
    "Contêineres e Docker",
    "Uma API Flask é implantada em contêiner. Um funcionário grava relatórios apenas na camada gravável do contêiner e recria a instância após atualizar a imagem. Os relatórios desaparecem. Qual medida estrutural é indicada?",
    [
      "Guardar relatórios em volume persistente ou armazenamento externo adequado.",
      "Colocar todos os relatórios dentro do CMD do Dockerfile.",
      "Trocar HTTP 200 por HTTP 201.",
      "Aumentar vCPU para manter a camada efêmera."
    ],
    "A",
    "Camada gravável de contêiner não é mecanismo de retenção de dados após recriação. Dados persistentes precisam de volume/serviço externo com backup e permissões.",
    [
      "Correta: persistência deve estar fora da camada efêmera.",
      "CMD define execução padrão, não persistência.",
      "Código HTTP não guarda arquivos.",
      "Mais CPU não altera ciclo de vida da camada escrita."
    ]
  ],
  [
    "Legislação e Governo Digital",
    "LGPD: bases legais e setor público",
    "Um órgão público precisa tratar dados estritamente necessários para exercer competência legal na prestação de serviço. Um servidor afirma: \"Sem consentimento expresso, a LGPD proíbe qualquer tratamento pelo poder público.\" Considerando a LGPD, a afirmação é:",
    [
      "Correta, pois consentimento é a única base da LGPD.",
      "Incorreta, pois há outras hipóteses legais para tratamentos específicos, com princípios e requisitos aplicáveis.",
      "Correta para dados comuns e sensíveis sem exceção.",
      "Incorreta porque dados tratados por órgãos públicos não precisam de segurança."
    ],
    "B",
    "A LGPD oferece hipóteses legais diferentes de consentimento para dados comuns e sensíveis, e o poder público deve observar finalidade, necessidade, segurança e dispositivos próprios.",
    [
      "Consentimento não é hipótese única de tratamento.",
      "Correta: base e categoria de dado devem ser analisadas por operação.",
      "Tratamento sensível também possui hipóteses próprias previstas no art. 11.",
      "Poder público também deve proteger dados."
    ]
  ]
]
