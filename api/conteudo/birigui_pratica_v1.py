"""Exercícios autorais de prática individual e revisão de versões."""
from fractions import Fraction
from math import comb
from ipaddress import IPv4Network
import random
CASES=[
  [
    "ACCESS 2027: Português · Regência verbal e nominal",
    "Em relatório formal, o servidor aspirava ___ função de chefia. Qual preenchimento é adequado?",
    [
      [
        "à",
        "Preposição a exigida pelo verbo no sentido de desejar, mais artigo a."
      ],
      [
        "a",
        "Falta indicar a fusão com o artigo."
      ],
      [
        "da",
        "A preposição de não corresponde à regência nesse sentido."
      ],
      [
        "na",
        "A preposição em não corresponde à regência nesse sentido."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Crase: fusão da preposição com artigo",
    "Qual frase segue a norma-padrão quanto ao acento grave?",
    [
      [
        "O técnico voltou à unidade de origem.",
        "Voltar a mais artigo a de unidade."
      ],
      [
        "Começou à configurar o sistema.",
        "Não há artigo antes de infinitivo."
      ],
      [
        "Entregou a ficha à ele.",
        "Pronome pessoal ele não admite artigo feminino."
      ],
      [
        "Saiu à pé.",
        "A expressão a pé não recebe acento grave."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Ortografia oficial e emprego de letras",
    "Qual alternativa contém apenas grafias corretas?",
    [
      [
        "Exceção, concessão, análise.",
        "As três grafias são corretas."
      ],
      [
        "Excessão, concessão, análise.",
        "Exceção se escreve com ç."
      ],
      [
        "Exceção, conceção, análise.",
        "Concessão tem ss."
      ],
      [
        "Exceção, concessão, análize.",
        "Análise tem s."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Acentuação: oxítonas, paroxítonas e proparoxítonas",
    "Qual vocábulo recebe acento pela regra das proparoxítonas?",
    [
      [
        "Público.",
        "Pú-bli-co, tônica antepenúltima."
      ],
      [
        "Também.",
        "Oxítona terminada em em."
      ],
      [
        "Fácil.",
        "Paroxítona terminada em l."
      ],
      [
        "País.",
        "Hiato com i tônico."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Concordância verbal",
    "Qual frase segue a concordância padrão?",
    [
      [
        "Faz três meses que o serviço mudou.",
        "Fazer temporal é impessoal."
      ],
      [
        "Fazem três meses que o serviço mudou.",
        "Fazer temporal permanece singular."
      ],
      [
        "Houveram falhas na rede.",
        "Haver existencial é impessoal."
      ],
      [
        "Existe vários servidores.",
        "Existir concorda com sujeito plural."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Concordância nominal",
    "Qual frase emprega corretamente concordância nominal?",
    [
      [
        "Seguem anexas as planilhas.",
        "Anexas concorda com planilhas."
      ],
      [
        "Seguem anexo as planilhas.",
        "Anexo adjetivo deve concordar."
      ],
      [
        "As servidoras estão quite.",
        "Quite deve estar no plural."
      ],
      [
        "É proibido a entrada.",
        "Com artigo definido, proibida concorda com entrada."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Coesão e coerência textual",
    "Embora o backup tenha terminado, a restauração ainda não foi testada. Embora indica:",
    [
      [
        "Concessão.",
        "Fato que não impede o outro."
      ],
      [
        "Causa.",
        "Não introduz a causa."
      ],
      [
        "Conclusão.",
        "Não deduz conclusão."
      ],
      [
        "Finalidade.",
        "Não indica objetivo."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Pontuação da oração e do período",
    "Em qual frase a vírgula isola vocativo?",
    [
      [
        "Colegas, confiram o resultado.",
        "Colegas é chamamento."
      ],
      [
        "O relatório, após revisão, foi enviado.",
        "Expressão intercalada."
      ],
      [
        "Compramos cabos, discos e fontes.",
        "Enumeração."
      ],
      [
        "O sistema falhou, mas voltou.",
        "Coordenação adversativa."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Figuras de linguagem e denotação/conotação",
    "Em A prefeitura divulgou a nota, a prefeitura representa a instituição por seus agentes. Qual figura explica essa substituição?",
    [
      [
        "Metonímia.",
        "Entidade por quem age em seu nome."
      ],
      [
        "Hipérbole.",
        "Não há exagero."
      ],
      [
        "Antítese.",
        "Não há oposição explícita."
      ],
      [
        "Eufemismo.",
        "Não se suaviza expressão desagradável."
      ]
    ]
  ],
  [
    "Compreensão textual · Inferência, pressuposição e subentendido",
    "O atendimento voltou a funcionar na segunda-feira. Qual informação é pressuposta?",
    [
      [
        "O atendimento funcionava antes e ficou interrompido por algum período.",
        "Voltar indica retomada."
      ],
      [
        "Nunca havia funcionado.",
        "Contradiz retomada."
      ],
      [
        "A interrupção durou uma semana.",
        "Duração não informada."
      ],
      [
        "O problema foi um ataque.",
        "Causa não informada."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Economia: inflação e custo de vida",
    "Uma notícia registra inflação positiva menor que no período anterior. Qual interpretação é correta?",
    [
      [
        "O ritmo de aumento dos preços diminuiu.",
        "Desinflação não implica queda geral."
      ],
      [
        "Todos os preços caíram.",
        "Índice agregado positivo não significa isso."
      ],
      [
        "A renda real necessariamente aumentou.",
        "Depende da renda nominal e dos preços."
      ],
      [
        "Os juros necessariamente caíram.",
        "Não decorre automaticamente do índice."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Política: Executivo, Legislativo e Judiciário",
    "Em âmbito municipal, qual órgão exerce função típica de fiscalização legislativa da execução orçamentária?",
    [
      [
        "Câmara Municipal.",
        "Legislativo local fiscaliza com auxílio dos órgãos de controle competentes."
      ],
      [
        "Prefeitura.",
        "Executa orçamento e realiza controle interno."
      ],
      [
        "Senado Federal.",
        "Não é Legislativo municipal."
      ],
      [
        "Supremo Tribunal Federal.",
        "Exerce jurisdição constitucional."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Meio ambiente: desenvolvimento sustentável",
    "Qual medida é principalmente adaptação a impactos climáticos?",
    [
      [
        "Proteger instalações contra inundações.",
        "Reduz vulnerabilidade."
      ],
      [
        "Reduzir vazamentos de metano.",
        "Mitigação de emissões."
      ],
      [
        "Substituir geração fóssil por renovável para reduzir emissões.",
        "Mitigação."
      ],
      [
        "Aumentar remoção de carbono pela vegetação.",
        "Mitigação."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Energia: matriz elétrica e matriz energética",
    "Qual distinção é correta?",
    [
      [
        "Matriz elétrica trata da eletricidade e energética abrange fontes de todos os usos.",
        "Eletricidade é parte do sistema energético."
      ],
      [
        "Matriz energética mede só eletricidade doméstica.",
        "Inclui outros usos."
      ],
      [
        "São necessariamente idênticas.",
        "Recortes distintos."
      ],
      [
        "Matriz elétrica mede só combustível veicular.",
        "Recorte incorreto."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Notícias e checagem de fontes",
    "Ao comparar indicadores de notícias diferentes, qual procedimento é adequado?",
    [
      [
        "Conferir unidade, período e metodologia.",
        "Permite comparação válida."
      ],
      [
        "Usar sempre o maior valor.",
        "Magnitude não define correção."
      ],
      [
        "Comparar percentuais com absolutos diretamente.",
        "Grandezas distintas."
      ],
      [
        "Aceitar o mais compartilhado.",
        "Popularidade não comprova precisão."
      ]
    ]
  ],
  [
    "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "Após restabelecer um serviço com solução temporária, a equipe investiga causas de falhas recorrentes. Qual prática?",
    [
      [
        "Gerenciamento de problemas.",
        "Investiga causas reais ou potenciais de incidentes."
      ],
      [
        "Gerenciamento de incidentes.",
        "Prioriza restabelecimento."
      ],
      [
        "Gerenciamento de nível de serviço.",
        "Trata metas de serviço."
      ],
      [
        "Gerenciamento de requisições.",
        "Trata pedidos predefinidos."
      ]
    ]
  ],
  [
    "COBIT · COBIT 2019: EDM, APO, BAI, DSS e MEA",
    "Qual domínio COBIT 2019 é de governança?",
    [
      [
        "EDM.",
        "Evaluate, Direct and Monitor."
      ],
      [
        "APO.",
        "Domínio de gestão."
      ],
      [
        "BAI.",
        "Domínio de gestão."
      ],
      [
        "DSS.",
        "Domínio de gestão."
      ]
    ]
  ],
  [
    "Planejamento · PDTI/PDTIC e alinhamento estratégico",
    "Qual elemento caracteriza um PDTI adequado?",
    [
      [
        "Objetivos, necessidades, prioridades, recursos e monitoramento.",
        "Planejamento alinha iniciativas à estratégia."
      ],
      [
        "Lista de compras sem objetivos.",
        "Não evidencia alinhamento."
      ],
      [
        "Catálogo de senhas.",
        "Não integra plano diretor."
      ],
      [
        "Documento imutável.",
        "Planejamento exige revisão."
      ]
    ]
  ],
  [
    "Windows · AD DS, DNS SRV e Kerberos",
    "Cliente alcança IP do controlador, mas não localiza serviços do domínio. O que investigar inicialmente?",
    [
      [
        "DNS e registros SRV do domínio.",
        "Clientes localizam serviços AD DS por DNS."
      ],
      [
        "Capacidade RAID do cliente.",
        "Não explica descoberta de serviços."
      ],
      [
        "Arquivo de paginação.",
        "Não é mecanismo de localização de DC."
      ],
      [
        "Editor de texto.",
        "Irrelevante à descoberta."
      ]
    ]
  ],
  [
    "Arquivos · Sistemas de arquivos, permissões e ACL",
    "No Linux, o bit x em diretório permite principalmente:",
    [
      [
        "Atravessar o diretório para acessar nomes conhecidos, observadas outras permissões.",
        "x autoriza busca/travessia."
      ],
      [
        "Listar nomes sem leitura.",
        "Listagem requer leitura."
      ],
      [
        "Alterar qualquer arquivo dentro dele.",
        "Outras permissões são necessárias."
      ],
      [
        "Executar automaticamente todos os arquivos.",
        "Não implica execução."
      ]
    ]
  ],
  [
    "Serviços · systemd, journalctl e diagnósticos Linux",
    "Qual comando consulta registros da unidade app.service?",
    [
      [
        "journalctl -u app.service",
        "Filtra journal pela unidade."
      ],
      [
        "chmod app.service",
        "Altera permissões quando corretamente usado."
      ],
      [
        "ip route",
        "Trata rotas."
      ],
      [
        "df -h",
        "Mostra uso de sistemas de arquivos."
      ]
    ]
  ],
  [
    "Protocolos · TCP: handshake, sequência, ACK e retransmissão",
    "Qual afirmação sobre TCP e UDP é correta?",
    [
      [
        "TCP fornece fluxo de bytes confiável e ordenado, UDP não garante entrega por si só.",
        "TCP implementa confiabilidade."
      ],
      [
        "UDP garante retransmissão automática.",
        "Não tem essa garantia intrínseca."
      ],
      [
        "TCP preserva fronteiras de mensagens.",
        "É fluxo de bytes."
      ],
      [
        "UDP é incompatível com criptografia.",
        "Protocolos superiores podem protegê-lo."
      ]
    ]
  ],
  [
    "IP · ARP, gateway padrão e comunicação entre sub-redes",
    "Estação envia pacote IPv4 a rede remota via gateway. Qual MAC de destino no primeiro quadro?",
    [
      [
        "MAC da interface local do gateway.",
        "Próximo salto está no enlace local."
      ],
      [
        "MAC remoto necessariamente.",
        "ARP não atravessa roteadores."
      ],
      [
        "Broadcast para todo pacote.",
        "Broadcast não é regra para dados."
      ],
      [
        "MAC do DNS sempre.",
        "DNS não determina próximo salto."
      ]
    ]
  ],
  [
    "Segurança de redes · VLAN, trunk e roteamento inter-VLAN",
    "Qual afirmação sobre VLANs é correta?",
    [
      [
        "Segmentam domínios de broadcast na camada de enlace.",
        "Comunicação IP entre VLANs requer roteamento."
      ],
      [
        "Substituem todos os firewalls.",
        "Segmentação não garante toda política."
      ],
      [
        "São endereços IPv6.",
        "VLAN não é endereço IP."
      ],
      [
        "Impedem por definição comunicação inter-VLAN.",
        "Roteamento pode permitir."
      ]
    ]
  ],
  [
    "Identidades · MFA, TOTP e FIDO2/WebAuthn",
    "Qual combinação usa fatores distintos?",
    [
      [
        "Senha e chave física de segurança.",
        "Conhecimento e posse."
      ],
      [
        "Senha e PIN memorizado.",
        "Ambos conhecimento."
      ],
      [
        "Duas perguntas secretas.",
        "Mesmo fator."
      ],
      [
        "Duas senhas diferentes.",
        "Mesmo fator."
      ]
    ]
  ],
  [
    "Aplicações · BOLA/IDOR, controle de acesso e API",
    "API autenticada permite consultar registro de outro cidadão alterando seu ID na URL. Qual controle falta?",
    [
      [
        "Autorização por objeto no servidor.",
        "Valide acesso ao objeto em cada operação."
      ],
      [
        "Somente TLS.",
        "Não resolve autorização."
      ],
      [
        "Compressão HTTP.",
        "Não controla acesso."
      ],
      [
        "Formato XML.",
        "Formato não resolve autorização."
      ]
    ]
  ],
  [
    "Criptografia · Assinatura digital, PKI e certificados",
    "Qual propriedade uma assinatura verificada pode sustentar no modelo de confiança?",
    [
      [
        "Integridade e autenticidade associada à chave.",
        "Depende da confiança na chave e do algoritmo."
      ],
      [
        "Confidencialidade automática.",
        "Assinatura não cifra necessariamente."
      ],
      [
        "Anonimato garantido.",
        "Pode vincular identidade."
      ],
      [
        "Disponibilidade do serviço.",
        "Não garante disponibilidade."
      ]
    ]
  ],
  [
    "Aplicações · SQL Injection, XSS e validação contextual",
    "Aplicação concatena diretamente entrada do usuário numa consulta SQL. Qual defesa contra injeção em valores?",
    [
      [
        "Consultas parametrizadas.",
        "Separam dados da estrutura SQL."
      ],
      [
        "Escape HTML apenas.",
        "Trata outro contexto."
      ],
      [
        "HTTPS como única medida.",
        "Protege transporte."
      ],
      [
        "Ocultar erros apenas.",
        "Não elimina injeção."
      ]
    ]
  ],
  [
    "Transações · ACID, isolamento e concorrência MVCC",
    "Débito e crédito precisam confirmar juntos ou ser desfeitos. Qual propriedade?",
    [
      [
        "Atomicidade.",
        "Tudo ou nada."
      ],
      [
        "Durabilidade.",
        "Persistência após confirmação."
      ],
      [
        "Isolamento.",
        "Efeitos da concorrência."
      ],
      [
        "Consistência.",
        "Preservação de invariantes."
      ]
    ]
  ],
  [
    "SQL · GROUP BY, HAVING e agregações",
    "Qual cláusula filtra grupos cujo COUNT(*) excede 5?",
    [
      [
        "HAVING COUNT(*) > 5",
        "Filtra grupos."
      ],
      [
        "WHERE COUNT(*) > 5",
        "WHERE filtra antes da agregação."
      ],
      [
        "ORDER BY COUNT(*) > 5",
        "Ordenação não filtra."
      ],
      [
        "LIMIT 5",
        "Limita número de linhas."
      ]
    ]
  ],
  [
    "APIs · HTTP, REST, idempotência e erros",
    "Qual afirmação sobre idempotência HTTP é correta?",
    [
      [
        "Repetir tem o mesmo efeito pretendido no servidor que fazer uma vez.",
        "Resposta pode variar."
      ],
      [
        "Nunca falha.",
        "Não garante sucesso."
      ],
      [
        "Corpo da resposta sempre idêntico.",
        "Pode variar."
      ],
      [
        "POST é sempre idempotente por definição.",
        "Não é definido assim."
      ]
    ]
  ],
  [
    "Testes · Testes de unidade, integração, E2E e aceitação",
    "Qual teste verifica mais diretamente interação entre API e banco?",
    [
      [
        "Integração.",
        "Verifica colaboração de componentes."
      ],
      [
        "Unidade isolada.",
        "Foco em unidade isolada."
      ],
      [
        "Aceitação exclusivamente visual.",
        "Aceitação verifica critérios de negócio."
      ],
      [
        "Ortografia.",
        "Não verifica integração."
      ]
    ]
  ],
  [
    "Processos · Scrum: papéis, eventos, incremento e DoD",
    "Qual evento inspeciona resultado da Sprint com interessados e determina adaptações futuras?",
    [
      [
        "Sprint Review.",
        "Inspeção do resultado."
      ],
      [
        "Daily Scrum.",
        "Inspeção rumo ao objetivo."
      ],
      [
        "Retrospective.",
        "Melhorias de qualidade e eficácia."
      ],
      [
        "Planning.",
        "Planejamento da Sprint."
      ]
    ]
  ],
  [
    "Proteção de dados · LGPD: papéis de controlador, operador e encarregado",
    "Qual agente toma decisões referentes ao tratamento?",
    [
      [
        "Controlador.",
        "Decide sobre tratamento."
      ],
      [
        "Operador.",
        "Trata em nome do controlador."
      ],
      [
        "Titular.",
        "Pessoa a quem dados se referem."
      ],
      [
        "Encarregado.",
        "Exerce comunicação e orientação conforme normas."
      ]
    ]
  ],
  [
    "Contratações públicas · ETP, termo de referência e fiscalização",
    "Qual instrumento avalia necessidade e alternativas de solução no planejamento, quando aplicável?",
    [
      [
        "Estudo Técnico Preliminar.",
        "Fundamenta viabilidade e escolha."
      ],
      [
        "Nota fiscal.",
        "Documento de execução e cobrança."
      ],
      [
        "Recebimento definitivo.",
        "Posterior à execução."
      ],
      [
        "Aditivo contratual.",
        "Modifica contrato nos casos admitidos."
      ]
    ]
  ],
  [
    "Transparência · LAI: transparência ativa, passiva e restrições",
    "Publicar informação de interesse coletivo sem pedido individual caracteriza:",
    [
      [
        "Transparência ativa.",
        "Iniciativa do órgão."
      ],
      [
        "Transparência passiva.",
        "Resposta a solicitação."
      ],
      [
        "Sigilo automático.",
        "Publicação não é sigilo."
      ],
      [
        "Eliminação de dados.",
        "Não é descarte."
      ]
    ]
  ],
  [
    "Transparência · Governo Digital: simplificação e acesso",
    "Como a Lei 14.129/2021 abrange estados e municípios?",
    [
      [
        "Nos termos do art. 2º, III, quando adotarem suas disposições por atos normativos próprios.",
        "Adoção pelos entes é prevista."
      ],
      [
        "Obriga automaticamente todo serviço municipal exclusivamente digital.",
        "Não é o alcance da regra."
      ],
      [
        "Proíbe serviço digital municipal.",
        "Contraria finalidade."
      ],
      [
        "Extingue LGPD no setor público.",
        "Normas coexistem."
      ]
    ]
  ]
]
NOTES=[
  [
    "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "1.3",
    "https://www.peoplecert.org/itil-version-5-explained",
    "ITIL 4 permanece disponível durante a introdução gradual da versão 5. Responda segundo a edição citada no enunciado. Priorize incidente (restabelecimento), problema (causa real ou potencial), requisição e mudança. Versão 5: complemento, não substituição automática das questões de ITIL 4."
  ],
  [
    "Windows · AD DS, DNS SRV e Kerberos",
    "2.3",
    "https://learn.microsoft.com/pt-br/windows-server/get-started/whats-new-windows-server-2025",
    "Windows Server 2025 traz alterações de segurança e de AD DS. Estude DNS SRV, Kerberos, GPO e delegação primeiro. Novas implantações têm requisitos e padrões diferentes de ambientes legados; atualizar um servidor não equivale a elevar automaticamente todos os níveis funcionais."
  ],
  [
    "Governança · NIST CSF 2.0: Govern, Identify, Protect, Detect, Respond, Recover",
    "5.1/5.5",
    "https://www.nist.gov/cyberframework/faqs",
    "CSF 1.1 tinha cinco funções. A versão 2.0 explicita Govern, relacionada a papéis, políticas e tolerância a risco. Govern se articula com Identify, Protect, Detect, Respond e Recover. Não são seis etapas rígidas de uma sequência. Complemento aos fundamentos de segurança."
  ],
  [
    "Governança · Inventário de ativos, classificação e riscos",
    "5.1/5.5",
    "https://www.iso.org/standard/88435.html",
    "ISO/IEC 27001:2022 possui Emenda 1:2024 relativa à ação climática. Diferencie requisitos do sistema de gestão, avaliação e tratamento de riscos, controles e declaração de aplicabilidade. Não confunda o sistema de gestão com uma lista obrigatória indistinta de ferramentas."
  ],
  [
    "Proteção de dados · LGPD: papéis de controlador, operador e encarregado",
    "7.1/7.2",
    "https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/",
    "A Resolução CD/ANPD 18/2024 trata da atuação do encarregado. Sua designação não transfere automaticamente a responsabilidade pelas decisões do controlador. Relacione os arts. 5º, 23, 39 e 41 da LGPD aos casos apresentados."
  ],
  [
    "Proteção de dados · LGPD: conceitos de dado pessoal e sensível",
    "7.1/7.2",
    "https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis",
    "Resolução CD/ANPD 15/2024: quando incidente puder acarretar risco ou dano relevante aos titulares, o controlador deve comunicar à ANPD e aos titulares em três dias úteis, ressalvada legislação específica. Avalie dados, risco, contenção e registro; nem todo evento de TI é comunicável."
  ],
  [
    "Transparência · Governo Digital: simplificação e acesso",
    "7.4",
    "https://planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14129.htm",
    "Art. 2º, III: estados, DF e municípios adotam as disposições por atos normativos próprios. Digitalização não dispensa acessibilidade ou proteção de dados. Integração legítima não é compartilhamento irrestrito."
  ]
]
M="ACCESS 2027: Matemática · "
SOURCE="Birigui — prática individual v1 (autoral, não oficial)"
def item(topic,statement,pairs,index):
    assert len(pairs)==4 and len({str(x[0]) for x in pairs})==4,statement
    order=list(range(4))
    random.Random(index+202701).shuffle(order)
    return topic,{"kind":"multipla","statement":statement,"options":[str(pairs[j][0]) for j in order],"answer":"ABCD"[order.index(0)],"explanation":pairs[0][1],"rationales":[pairs[j][1] for j in order],"origin":"autoral","source":SOURCE}
def build():
    result=[item(t,s,p,i) for i,(t,s,p) in enumerate(CASES)]
    def add(t,s,c,r,e):
        result.append(item(t,s,[(str(c),"Correta: "+r)]+[(str(v),why) for v,why in e],len(result)))
    for k in range(3,15):
        x=k+4
        add(M+"Equações do 1º grau",f"Resolva 3(x − {k}) = x + ({2*x-3*k}).",x,f"2x={2*x}, x={x}.",[(2*x,"Faltou dividir por 2."),(x+k,"Deslocamento indevido."),(k,"Não satisfaz a equação.")])
        a,b=k,k+3
        add(M+"Equações do 2º grau",f"Quais as raízes de x² − {a+b}x + {a*b}=0?",f"{a} e {b}",f"(x−{a})(x−{b})=0.",[(f"−{a} e −{b}","Sinais invertidos."),(f"{a+1} e {b-1}","Soma correta, produto incorreto."),(f"0 e {a*b}","Produto das raízes não é zero.")])
        add(M+"Inequações do 1º grau",f"Resolva −3x + 5 > {5-3*k}.",f"x < {k}",f"Divida −3x>−{3*k} por −3 e inverta o sinal.",[(f"x > {k}","Faltou inverter o sinal."),(f"x ≤ {k}","Desigualdade estrita."),(f"x < −{k}","Sinal do quociente incorreto.")])
        add(M+"Inequações do 2º grau",f"Resolva (x−{a})(x−{b}) < 0.",f"{a} < x < {b}","Produto negativo entre raízes, extremos excluídos.",[(f"x < {a} ou x > {b}","Fora das raízes produto positivo."),(f"{a} ≤ x ≤ {b}","Nos extremos vale zero."),(f"x = {a} ou x = {b}","Raízes não satisfazem desigualdade estrita.")])
        add(M+"Função do 1º grau",f"Se f(x)=3x−{k}, calcule f({k+2}).",2*k+6,f"3×{k+2}−{k}={2*k+6}.",[(3*k+6,"Omitiu constante."),(2*k,"Usou x=k."),(4*k+6,"Somou constante.")])
        add(M+"Função do 2º grau",f"Qual o mínimo real de f(x)=(x−{k})²+{k+2}?",k+2,f"Quadrado zera em x={k}; mínimo {k+2}.",[(k,"Abscissa do vértice."),(0,"Constante impede mínimo zero."),(-k-2,"Mínimo positivo.")])
        add(M+"Geometria analítica",f"Distância entre A(1, 2) e B({1+3*k}, {2+4*k})?",5*k,f"√(({3*k})²+({4*k})²)={5*k}.",[(7*k,"Somou diferenças."),(25*k*k,"Quadrado da distância."),(k,"Fator de escala.")])
        n=k+5
        add(M+"Análise combinatória",f"Comissão de 2 integrantes sem cargos entre {n} pessoas: quantas comissões?",comb(n,2),f"C({n},2)={n}×{n-1}/2.",[(n*(n-1),"Conta as duas ordens."),(n*n,"Admite repetição e ordem."),(n,"Conta só uma escolha.")])
        add(M+"Probabilidade",f"Urna com {k} azuis e {k+2} vermelhas. Chance de retirar uma azul em sorteio uniforme?",str(Fraction(k,2*k+2)),f"Favoráveis/total={k}/{2*k+2}.",[(str(Fraction(k+2,2*k+2)),"Probabilidade de vermelha."),(str(Fraction(k,k+2)),"Dividiu pelo número de vermelhas."),("1","Não é certeza.")])
        add(M+"Princípio da Regressão ou Reversão",f"Multiplicou-se um número por 4 e somou-se 7, obtendo {4*k+7}. Número inicial?",k,f"({4*k+7}−7)/4={k}.",[(4*k,"Desfez soma, não multiplicação."),(k+7,"Não desfez ambas."),(4*k+7,"Resultado final.")])
        add(M+"Regra de três simples e composta",f"6 máquinas iguais fazem lote em {2*k} horas. 12 máquinas nas mesmas condições levam quanto?",f"{k} h",f"6×{2*k}/12={k}.",[(f"{4*k} h","Usou proporção direta."),(f"{2*k} h","Ignorou duplicação."),(f"{k+1} h","Não preserva máquina-horas.")])
        add(M+"Sequências lógicas de números, letras e figuras",f"Sequência {k}, {k+2}, {k+6}, {k+12}, {k+20}: próximo termo com diferenças crescentes de 2 em 2?",k+30,"Diferenças 2,4,6,8; próxima 10.",[(k+28,"Repetiu 8."),(k+22,"Voltou à diferença 2."),(k+40,"Somou 20.")])
        add(M+"Matrizes, determinantes e sistemas lineares",f"Determinante da matriz com linhas ({k},2) e (3,5)?",5*k-6,f"ad−bc=5×{k}−6.",[(5*k+6,"Somou diagonais."),(5*k,"Ignorou diagonal secundária."),(6-5*k,"Inverteu subtração.")])
        add(M+"Polinômios",f"Resto de P(x)=x²+2x+{k} dividido por x−2?",k+8,f"P(2)=4+4+{k}.",[(k,"Avaliou em zero."),(k+3,"Avaliou em um."),(k+4,"Omitiu termo.")])
        add(M+"Progressões aritmética e geométrica",f"PA com primeiro termo {k} e razão 3. Qual o 8º termo?",k+21,"a₈=a₁+7r.",[(k+24,"Usou oito intervalos."),(k+3,"Segundo termo."),(k+18,"Seis intervalos.")])
        add(M+"Conjuntos: pertinência, inclusão e operações",f"{k+20} pessoas usam A, {k+15} usam B e {k} ambos. Quantas usam ao menos um?",k+35,f"|A∪B|={k+20}+{k+15}−{k}.",[(2*k+35,"Contou interseção duas vezes."),(35,"Subtraiu interseção duas vezes."),(k,"Só interseção.")])
        add(M+"Geometria plana e espacial",f"Reservatório retangular mede {k} m × 3 m × 2 m. Volume?",f"{6*k} m³",f"{k}×3×2.",[(f"{3*k} m³","Ignorou altura."),(f"{2*k} m³","Ignorou largura."),(f"{6*(k+1)} m³","Usou comprimento uma unidade maior que o informado.")])
        # razões trigonométricas com triângulos não semelhantes entre variantes
        a,b=k,k+1
        add(M+"Trigonometria",f"Triângulo retângulo: cateto oposto a θ = {a} cm e adjacente = {b} cm. Qual tg θ?",str(Fraction(a,b)),"Tangente = oposto/adjacente.",[(str(Fraction(b,a)),"Razão inversa."),("1","Catetos não são iguais."),(str(Fraction(a,a+b)),"Soma dos catetos não é denominador da tangente.")])
        prefix=25+(k%5)
        host=(k*17)%256
        net=IPv4Network(f"192.168.10.{host}/{prefix}",strict=False)
        add("IP · IPv4: máscaras binárias, CIDR e VLSM",f"Qual endereço de rede de 192.168.10.{host}/{prefix}?",str(net.network_address),f"Bloco de {net.num_addresses} endereços; aplique máscara ao IP.",[(str(net.broadcast_address),"Broadcast da sub-rede."),(str(net.network_address+1),"Primeiro host."),(str(net.network_address+2),"Endereço de host.")])
        disks=4+k%5
        cap=k+1
        add("Armazenamento · RAID, hot spare, rebuild e backup",f"RAID 6 com {disks} discos iguais de {cap} TB, sem hot spare: capacidade útil teórica?",f"{(disks-2)*cap} TB",f"({disks}−2)×{cap}.",[(f"{disks*cap} TB","Capacidade bruta."),(f"{(disks-1)*cap} TB","Fórmula de RAID 5."),(f"{cap} TB","Capacidade de um disco.")])
        add("Continuidade · BIA, RTO, RPO e teste de recuperação",f"Serviço caiu às 10h e voltou às {10+k//4:02d}h{(k%4)*15:02d}. Tempo efetivo de recuperação?",f"{k*15} min",f"{k} intervalos de 15 minutos; não é necessariamente o RTO.",[(f"{k*15+15} min","Acrescentou intervalo."),(f"{k*15-15} min","Omitiu intervalo."),(f"{k*60} min","Tratou intervalo como hora.")])
    assert len({q["statement"] for _,q in result})==len(result)
    return result
