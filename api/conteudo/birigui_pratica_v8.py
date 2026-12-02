"""Questões autorais de aplicação e interpretação; revisão baseada em temas do edital."""
from .birigui_pratica_v1 import item
SOURCE = "Birigui — prática individual v8 (aplicação técnica e textual)"
CASES = [
  [
    "Governança · Inventário de ativos, classificação e riscos",
    "Um inventário registra patrimônio e marca dos computadores, mas não seus responsáveis nem criticidade. Qual complemento mais ajuda na gestão de riscos?",
    [
      [
        "Responsável, finalidade, dependências e classificação de criticidade",
        "Relaciona ativos a processos e impacto de falhas."
      ],
      [
        "Somente a cor do gabinete",
        "Não indica impacto nem responsabilidade."
      ],
      [
        "Apenas a data da compra",
        "É dado patrimonial, insuficiente para risco."
      ],
      [
        "Somente o tamanho da tela",
        "Não classifica dependências nem criticidade."
      ]
    ]
  ],
  [
    "Governança · Inventário de ativos, classificação e riscos",
    "Um risco possui impacto estimado 5 e probabilidade 2, em escalas de 1 a 5. A matriz usa o produto. Após controle, a probabilidade cai para 1 e o impacto permanece. Qual o risco residual?",
    [
      [
        "5",
        "1 × 5 = 5; o valor inicial era 10."
      ],
      [
        "10",
        "É o valor anterior ao controle."
      ],
      [
        "1",
        "É somente a probabilidade residual."
      ],
      [
        "0",
        "O controle reduziu, mas não eliminou o risco."
      ]
    ]
  ],
  [
    "Governança · NIST CSF 2.0: Govern, Identify, Protect, Detect, Respond, Recover",
    "Um órgão define responsáveis, apetite a risco e critérios de supervisão de fornecedores. Qual função do CSF 2.0 melhor representa essa decisão?",
    [
      [
        "Govern",
        "Estabelece estratégia, política e supervisão de riscos."
      ],
      [
        "Detect",
        "Identifica eventos de segurança."
      ],
      [
        "Recover",
        "Restabelece capacidades afetadas."
      ],
      [
        "Respond",
        "Trata eventos de segurança já identificados."
      ]
    ]
  ],
  [
    "Governança · NIST CSF 2.0: Govern, Identify, Protect, Detect, Respond, Recover",
    "Uma equipe valida os serviços restaurados e comunica a retomada após um incidente. Qual função predomina?",
    [
      [
        "Recover",
        "Trata recuperação de operações e comunicação associada."
      ],
      [
        "Identify",
        "Inventário e compreensão dos riscos antecedem esse caso."
      ],
      [
        "Protect",
        "Salvaguardas preventivas não são o foco da retomada."
      ],
      [
        "Detect",
        "Detecção ocorre antes da recuperação."
      ]
    ]
  ],
  [
    "Fundamentos SO · Kernel, espaço de usuário e chamadas de sistema",
    "Um aplicativo precisa abrir um arquivo protegido pelo sistema operacional. Como solicita a operação privilegiada?",
    [
      [
        "Por uma chamada de sistema, sujeita às verificações do kernel",
        "A chamada cruza a fronteira entre usuário e kernel."
      ],
      [
        "Escrevendo diretamente nos registradores do disco sem autorização",
        "Acesso direto não é a interface normal de processos comuns."
      ],
      [
        "Alterando o endereço MAC",
        "Não controla permissões de arquivos."
      ],
      [
        "Executando qualquer instrução de kernel livremente",
        "Processos comuns são isolados de operações privilegiadas."
      ]
    ]
  ],
  [
    "Fundamentos SO · Kernel, espaço de usuário e chamadas de sistema",
    "Uma aplicação de usuário acessa um endereço de memória inválido e termina, mas o sistema continua operando. Qual mecanismo contribui para esse isolamento?",
    [
      [
        "Proteção de memória e separação de privilégios",
        "O sistema restringe espaços de endereçamento e operações."
      ],
      [
        "Desativação do escalonador",
        "Não isola endereços."
      ],
      [
        "Ausência de controle de acesso",
        "Facilitaria interferência indevida."
      ],
      [
        "Compartilhamento irrestrito da memória física",
        "Prejudicaria isolamento."
      ]
    ]
  ],
  [
    "Fundamentos Ethernet · Quadro Ethernet: MAC, EtherType, dados e FCS",
    "Um switch descarta quadro cuja verificação FCS falhou. Qual função do FCS explica a decisão?",
    [
      [
        "Detecção de erros no quadro",
        "O FCS permite verificar alterações acidentais durante a transmissão."
      ],
      [
        "Criptografia do conteúdo",
        "FCS não cifra dados."
      ],
      [
        "Escolha do próximo roteador IP",
        "Isso depende de encaminhamento de camada três."
      ],
      [
        "Autenticação criptográfica do remetente",
        "FCS não oferece prova de identidade."
      ]
    ]
  ],
  [
    "Fundamentos Ethernet · Quadro Ethernet: MAC, EtherType, dados e FCS",
    "No Ethernet II, qual campo informa que a carga útil contém IPv4 ou IPv6?",
    [
      [
        "EtherType",
        "Identifica o protocolo encapsulado."
      ],
      [
        "MAC de destino",
        "Identifica destino na camada de enlace."
      ],
      [
        "FCS",
        "Verifica erros."
      ],
      [
        "Preâmbulo",
        "Auxilia sincronização."
      ]
    ]
  ],
  [
    "IP · ARP, gateway padrão e comunicação entre sub-redes",
    "O host 192.168.10.5/24 envia um pacote a 192.168.20.7 e possui gateway 192.168.10.1. Qual endereço IPv4 deve resolver por ARP para o primeiro salto?",
    [
      [
        "192.168.10.1",
        "O destino está em outra rede; resolve-se o MAC do próximo salto."
      ],
      [
        "192.168.20.7",
        "ARP local não resolve diretamente um host remoto através do roteador."
      ],
      [
        "192.168.10.5",
        "É o próprio endereço."
      ],
      [
        "255.255.255.0",
        "É a máscara, não um vizinho."
      ]
    ]
  ],
  [
    "IP · ARP, gateway padrão e comunicação entre sub-redes",
    "O roteador encaminha um pacote IPv4 para outra LAN sem NAT. O que ocorre com endereços de enlace e destino IP?",
    [
      [
        "O quadro é reconstruído para o próximo enlace; o destino IP permanece",
        "O encaminhamento IP usa novo cabeçalho de enlace por salto."
      ],
      [
        "O destino IP passa obrigatoriamente a ser o do roteador",
        "Sem NAT, o destino final não muda."
      ],
      [
        "Os endereços MAC originais permanecem por toda a Internet",
        "MAC é relevante ao enlace local."
      ],
      [
        "O pacote perde o cabeçalho IP ao atravessar o roteador",
        "O cabeçalho IP continua necessário."
      ]
    ]
  ],
  [
    "Serviços · DNS, DHCP e sequência de diagnóstico",
    "Um cliente obteve endereço, máscara e gateway via DHCP, mas resolve nomes apenas após configurar manualmente um DNS válido. Qual opção DHCP deve ser investigada?",
    [
      [
        "Opção 6, servidores DNS",
        "Distribui endereços dos resolvedores DNS."
      ],
      [
        "Opção 3, roteadores",
        "Distribui gateway padrão."
      ],
      [
        "Opção 1, máscara",
        "Distribui máscara da rede."
      ],
      [
        "Opção 51, duração da concessão",
        "Define tempo de lease."
      ]
    ]
  ],
  [
    "Serviços · DNS, DHCP e sequência de diagnóstico",
    "Um nome interno não resolve, mas o acesso ao serviço pelo IP funciona. Qual teste melhor separa problema de resolução de problema de conectividade?",
    [
      [
        "Consultar o nome explicitamente no resolvedor DNS configurado",
        "Verifica resposta e origem de resolução."
      ],
      [
        "Trocar todos os switches",
        "Não foi demonstrada falha de enlace."
      ],
      [
        "Desativar o serviço remoto",
        "Não diagnostica resolução."
      ],
      [
        "Formatar a estação",
        "É ação desproporcional e não isola a causa."
      ]
    ]
  ],
  [
    "Criptografia · Cifra simétrica, AES e modos autenticados",
    "Um sistema usa AES-GCM para mensagens e reutiliza nonce com a mesma chave. Qual preocupação é central?",
    [
      [
        "A reutilização pode comprometer confidencialidade e autenticidade",
        "GCM exige unicidade do nonce por chave, conforme sua especificação."
      ],
      [
        "A chave passa automaticamente a ser pública",
        "Não é uma transformação automática da chave."
      ],
      [
        "O modo se torna um algoritmo de compressão",
        "GCM não é compressão."
      ],
      [
        "A repetição garante mensagens mais seguras",
        "Contraria o requisito de unicidade."
      ]
    ]
  ],
  [
    "Criptografia · Cifra simétrica, AES e modos autenticados",
    "Por que um esquema de cifra autenticada é preferível a apenas cifrar dados sem verificar integridade?",
    [
      [
        "Detecta alterações não autorizadas antes de aceitar o conteúdo",
        "AEAD combina confidencialidade e autenticação dos dados."
      ],
      [
        "Dispensa o gerenciamento de chaves",
        "A segurança ainda depende das chaves."
      ],
      [
        "Garante disponibilidade de rede",
        "Não evita interrupções."
      ],
      [
        "Substitui todos os controles de identidade",
        "Não autentica automaticamente usuários do sistema."
      ]
    ]
  ],
  [
    "Identidades · MFA, TOTP e FIDO2/WebAuthn",
    "Uma senha e um PIN são solicitados para entrar em um serviço. Por que essa combinação, isoladamente, não caracteriza dois fatores distintos?",
    [
      [
        "Ambos são fatores de conhecimento",
        "MFA combina categorias diferentes de evidência."
      ],
      [
        "O PIN é inerência biométrica",
        "PIN é algo que se sabe."
      ],
      [
        "Toda senha equivale a posse de dispositivo",
        "Conhecer senha não prova posse."
      ],
      [
        "A quantidade de caracteres define os fatores",
        "O tipo de fator é relevante."
      ]
    ]
  ],
  [
    "Identidades · MFA, TOTP e FIDO2/WebAuthn",
    "Qual característica de WebAuthn ajuda a reduzir phishing em comparação com códigos digitáveis?",
    [
      [
        "Credenciais vinculadas ao identificador da parte confiável e à origem validada",
        "A autenticação criptográfica é vinculada ao serviço legítimo."
      ],
      [
        "Compartilhar a mesma chave privada com cada site",
        "A chave privada deve permanecer protegida."
      ],
      [
        "Transmitir uma senha em texto puro",
        "Não é o mecanismo WebAuthn."
      ],
      [
        "Eliminar a necessidade de validar a origem",
        "A origem é central à resistência a phishing."
      ]
    ]
  ],
  [
    "Aplicações · BOLA/IDOR, controle de acesso e API",
    "Uma API autentica o usuário e recebe o identificador de um documento. Qual controle precisa ocorrer antes de devolver o documento?",
    [
      [
        "Verificação de autorização do usuário sobre aquele objeto",
        "Autenticar não concede acesso a todos os objetos."
      ],
      [
        "Somente validar se o identificador contém dígitos",
        "Formato válido não prova direito de acesso."
      ],
      [
        "Somente ocultar o botão no frontend",
        "A API precisa fazer a verificação no servidor."
      ],
      [
        "Apenas trocar HTTP por HTTPS",
        "Protege transporte, não autorização por objeto."
      ]
    ]
  ],
  [
    "Aplicações · BOLA/IDOR, controle de acesso e API",
    "Um sistema troca IDs sequenciais por UUIDs aleatórios. Qual conclusão é adequada sobre acesso indevido a objetos?",
    [
      [
        "UUIDs dificultam adivinhação, mas não substituem autorização",
        "O identificador pode ser obtido por outros meios."
      ],
      [
        "A autenticação deixa de ser necessária",
        "UUID não prova identidade."
      ],
      [
        "Todo usuário recebe automaticamente acesso legítimo",
        "A autorização depende da política."
      ],
      [
        "UUID é uma assinatura digital do documento",
        "Identificador não equivale a assinatura."
      ]
    ]
  ],
  [
    "Arquitetura · Coesão, acoplamento e SOLID",
    "Uma classe de relatório consulta banco, calcula regras financeiras e envia e-mails. Qual princípio recomenda separar responsabilidades que mudam por razões distintas?",
    [
      [
        "Responsabilidade única",
        "Separa razões de mudança em componentes coesos."
      ],
      [
        "Substituição de Liskov",
        "Trata compatibilidade comportamental de subtipos."
      ],
      [
        "Segregação de interfaces apenas",
        "Trata dependência de operações desnecessárias."
      ],
      [
        "Aumentar acoplamento",
        "Dificulta manutenção independente."
      ]
    ]
  ],
  [
    "Arquitetura · Coesão, acoplamento e SOLID",
    "Um serviço de negócio recebe uma interface de repositório, não uma implementação concreta de PostgreSQL. Qual benefício é mais direto?",
    [
      [
        "Menor dependência da infraestrutura concreta, facilitando testes e substituição",
        "A abstração reduz acoplamento com detalhes."
      ],
      [
        "Eliminação de todas as falhas do banco",
        "A interface não impede falhas externas."
      ],
      [
        "Garantia de consultas sempre rápidas",
        "Desempenho depende da implementação."
      ],
      [
        "Proibição de qualquer implementação concreta",
        "Uma implementação continua necessária em execução."
      ]
    ]
  ],
  [
    "Requisitos · Elicitação, requisitos funcionais e não funcionais",
    "Uma especificação determina que 95% das consultas devem responder em até dois segundos sob 200 usuários simultâneos. Qual a natureza do requisito?",
    [
      [
        "Não funcional de desempenho, mensurável",
        "Especifica qualidade e condição de carga."
      ],
      [
        "Funcional de cadastro de usuário",
        "Não descreve essa capacidade."
      ],
      [
        "Modelo de dados conceitual",
        "Não define entidades ou relacionamentos."
      ],
      [
        "Requisito impossível de testar",
        "Tem critério quantitativo."
      ]
    ]
  ],
  [
    "Requisitos · Elicitação, requisitos funcionais e não funcionais",
    "Usuários de dois setores pedem comportamentos incompatíveis para a mesma etapa do processo. Qual ação de elicitação é adequada?",
    [
      [
        "Registrar o conflito, negociar prioridades e validar critérios com responsáveis",
        "Torna decisões explícitas e verificáveis."
      ],
      [
        "Escolher silenciosamente a solicitação mais recente",
        "Não resolve conflito de interesse."
      ],
      [
        "Implementar ambas sem verificar compatibilidade",
        "Pode gerar comportamento incoerente."
      ],
      [
        "Descartar toda documentação",
        "Elimina rastreabilidade."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Coesão e coerência textual",
    "Leia: O servidor concluiu a cópia; contudo, não conseguiu restaurá-la. Qual relação o conectivo estabelece?",
    [
      [
        "Oposição",
        "Contrasta conclusão da cópia com insucesso na restauração."
      ],
      [
        "Finalidade",
        "Não indica objetivo."
      ],
      [
        "Causa",
        "Não justifica a cópia."
      ],
      [
        "Condição",
        "Não expressa hipótese."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Coesão e coerência textual",
    "Leia: O setor atualizou os equipamentos. Essa medida reduziu as interrupções. A expressão Essa medida realiza qual mecanismo?",
    [
      [
        "Retomada anafórica de uma ação anterior",
        "Recupera o sentido da atualização mencionada."
      ],
      [
        "Antecipação de elemento ainda não mencionado",
        "O referente já aparece na frase anterior."
      ],
      [
        "Contradição entre as orações",
        "As informações são compatíveis."
      ],
      [
        "Elipse de sujeito sem referente",
        "A expressão aparece explicitamente."
      ]
    ]
  ],
  [
    "Sintaxe · Predicação verbal e complementos",
    "Na frase A equipe necessita de autorização, a expressão de autorização exerce qual função?",
    [
      [
        "Objeto indireto",
        "Completa o verbo necessitar mediante preposição exigida."
      ],
      [
        "Objeto direto",
        "O complemento é preposicionado por regência."
      ],
      [
        "Vocativo",
        "Não é chamamento."
      ],
      [
        "Sujeito",
        "O sujeito é a equipe."
      ]
    ]
  ],
  [
    "Sintaxe · Predicação verbal e complementos",
    "Em Os computadores permaneceram desligados, qual a função sintática de desligados?",
    [
      [
        "Predicativo do sujeito",
        "Atribui estado ao sujeito por verbo de ligação."
      ],
      [
        "Objeto direto",
        "Não completa ação transitiva direta."
      ],
      [
        "Vocativo",
        "Não é chamamento."
      ],
      [
        "Adjunto adverbial de lugar",
        "Não indica localização."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Concordância verbal",
    "Qual frase está correta na norma-padrão?",
    [
      [
        "Devem existir alternativas para o serviço.",
        "Existir é pessoal e concorda com alternativas, inclusive na locução."
      ],
      [
        "Devem haver alternativas para o serviço.",
        "Haver existencial torna a locução impessoal."
      ],
      [
        "Houveram interrupções ontem.",
        "Haver existencial fica no singular."
      ],
      [
        "Fazem dois dias desde a falha.",
        "Fazer indicando tempo decorrido fica no singular."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Concordância verbal",
    "Na frase Mais de um técnico participou da reunião, por que o verbo está no singular?",
    [
      [
        "A expressão mais de um normalmente exige singular quando não há reciprocidade nem repetição",
        "É a concordância padrão nesse contexto."
      ],
      [
        "O sujeito não existe",
        "Há sujeito expresso."
      ],
      [
        "O verbo participar é sempre impessoal",
        "Participar é pessoal."
      ],
      [
        "A palavra reunião determina a concordância",
        "Reunião não é o núcleo do sujeito."
      ]
    ]
  ],
  [
    "Compreensão textual · Inferência, pressuposição e subentendido",
    "Leia: O setor deixou de imprimir os relatórios. Qual informação é pressuposta?",
    [
      [
        "O setor imprimia os relatórios anteriormente",
        "Deixar de indica interrupção de ação prévia."
      ],
      [
        "O setor nunca imprimiu relatórios",
        "Contraria o pressuposto."
      ],
      [
        "Todos os relatórios foram destruídos",
        "Não decorre da frase."
      ],
      [
        "O motivo foi falta de papel",
        "A causa não foi informada."
      ]
    ]
  ],
  [
    "Compreensão textual · Inferência, pressuposição e subentendido",
    "Leia: Até o estagiário identificou a falha. Qual efeito de sentido a palavra até pode produzir?",
    [
      [
        "Sinaliza que esse participante era considerado menos esperado naquele contexto",
        "Até destaca elemento numa escala de expectativas."
      ],
      [
        "Afirma necessariamente que ninguém mais identificou a falha",
        "Não há exclusividade."
      ],
      [
        "Indica horário máximo para encontrar a falha",
        "Nesse contexto não tem sentido temporal."
      ],
      [
        "Elimina a ideia de identificação",
        "O evento continua afirmado."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Notícias e checagem de fontes",
    "Uma publicação de hoje republica um indicador de 2022 sem indicar o período no título. Como avaliar a atualidade?",
    [
      [
        "Distinguir a data da publicação da data de referência do dado",
        "Uma notícia nova pode usar dados antigos."
      ],
      [
        "Considerar o dado automaticamente atual",
        "Data de publicação não altera período de referência."
      ],
      [
        "Descartar toda estatística histórica",
        "Dados históricos são úteis quando contextualizados."
      ],
      [
        "Considerar o número válido apenas se estiver em vídeo",
        "Formato não assegura validade."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Notícias e checagem de fontes",
    "Duas notícias apresentam taxas de desemprego diferentes. Qual informação é essencial antes de afirmar contradição?",
    [
      [
        "Período, universo, metodologia e área geográfica de cada medida",
        "Indicadores com recortes distintos não são diretamente comparáveis."
      ],
      [
        "Somente a quantidade de compartilhamentos",
        "Popularidade não garante comparabilidade."
      ],
      [
        "Apenas a cor do gráfico",
        "Não define método estatístico."
      ],
      [
        "Somente o título mais recente",
        "O período medido pode ser outro."
      ]
    ]
  ]
]
NOTES = [
  [
    "IP · ARP, gateway padrão e comunicação entre sub-redes",
    "",
    "### Exercício de percurso\nCompare destino e rede local usando a máscara. Se estiver na mesma sub-rede, resolva o MAC do destino diretamente. Caso contrário, resolva o MAC do próximo salto escolhido pela tabela de rotas. Um roteador remove o quadro recebido e cria outro para a saída; em IPv4 reduz TTL e recalcula o checksum do cabeçalho. Sem NAT, os endereços IP de origem e destino permanecem. ARP não atravessa o roteador como broadcast."
  ],
  [
    "Governança · Inventário de ativos, classificação e riscos",
    "",
    "### Caso resolvido: risco residual\nEm uma matriz didática, impacto 5 e probabilidade 2 dão risco inicial 10. Redundância reduz a probabilidade para 1, com impacto ainda 5: risco residual 5. Compare o residual com critérios de aceitação, registre dono, tratamento e evidência de eficácia. Inventário precisa conectar ativo, serviço, responsável e criticidade; não confunda valor patrimonial com impacto operacional."
  ],
  [
    "Identidades · MFA, TOTP e FIDO2/WebAuthn",
    "",
    "### Oficina: comparar fatores\nConhecimento: senha/PIN. Posse: dispositivo com credencial protegida. Inerência: característica biométrica. TOTP gera códigos temporais baseados em segredo compartilhado; ainda pode ser capturado por phishing. WebAuthn usa desafios e credenciais de chave pública vinculadas ao serviço. Biometria local pode desbloquear a credencial sem enviar molde biométrico ao site. Segurança depende da implementação e recuperação de conta."
  ],
  [
    "Arquitetura · Coesão, acoplamento e SOLID",
    "",
    "### Caso: serviço de relatórios\nSepare busca de dados, regra de cálculo e envio para que alterações em uma responsabilidade não obriguem a alterar as demais. Use interfaces onde houver necessidade de desacoplar detalhes. Teste o cálculo sem conexão real ao banco. Coesão mede o quanto responsabilidades pertencem juntas; acoplamento mede dependências entre elementos. Separar indiscriminadamente também pode aumentar complexidade."
  ],
  [
    "ACCESS 2027: Português · Coesão e coerência textual",
    "",
    "### Oficina: ler conectivos\nIdentifique a relação de sentido antes de trocar um conectivo. Contudo introduz contraste; portanto, conclusão; porque, causa ou explicação conforme o contexto; embora, concessão. Expressões como essa medida podem retomar uma oração inteira, não apenas um substantivo. Teste a referência substituindo-a mentalmente pelo trecho retomado. Coesão é conexão formal; coerência é compatibilidade global de sentido."
  ],
  [
    "ACCESS 2027: Atualidades · Notícias e checagem de fontes",
    "",
    "### Oficina de leitura crítica\nRegistre três datas: acontecimento, publicação e período de referência do indicador. Compare unidade, população, território e método antes de comparar números. Diferencie porcentagem de ponto percentual. Uma taxa de 10% que vai a 12% sobe 2 pontos percentuais ou 20% relativamente. Dê preferência à fonte primária e não confunda projeção com observação realizada."
  ]
]
def build():
    out=[]
    for title, statement, pairs in CASES:
        title,q=item(title,statement,pairs,25000+len(out))
        q["source"]=SOURCE
        out.append((title,q))
    assert len({q["statement"] for _,q in out})==len(out)
    return out
