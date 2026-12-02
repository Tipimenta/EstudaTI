"""Prática V11: casos autorais e problemas calculados, não questões oficiais.
Referências para os casos normativos: RFC 9110, PostgreSQL 18 e Resolução CD/ANPD 15/2024.
"""
from .birigui_pratica_v1 import item
SOURCE = "Birigui — prática individual v11 (aplicação e precisão)"
CASES = [
  [
    "APIs · HTTP, REST, idempotência e erros",
    "Uma API usa ETag para impedir que dois operadores sobrescrevam alterações um do outro. O cliente envia PUT com If-Match e a versão já mudou. Não há confirmação de repetição de operação anterior. Qual resposta corresponde à precondição falsa?",
    [
      [
        "412 Precondition Failed",
        "A precondição da alteração não foi satisfeita."
      ],
      [
        "304 Not Modified",
        "É usado para consulta condicional, não para esta alteração."
      ],
      [
        "401 Unauthorized",
        "Não foi indicada falha de autenticação."
      ],
      [
        "201 Created",
        "A atualização não deve ser aplicada nessa condição."
      ]
    ]
  ],
  [
    "HTTP, HTTPS e códigos de resposta",
    "Uma consulta GET com If-None-Match contém a ETag da representação que ainda está atual. Qual resposta permite reaproveitar a representação armazenada?",
    [
      [
        "304 Not Modified",
        "A representação não mudou em relação ao identificador enviado."
      ],
      [
        "206 Partial Content",
        "Refere-se a conteúdo parcial solicitado."
      ],
      [
        "412 Precondition Failed",
        "Para essa consulta condicional GET, aplica-se 304."
      ],
      [
        "201 Created",
        "A consulta não criou um recurso."
      ]
    ]
  ],
  [
    "Modelagem · Modelo entidade-relacionamento e cardinalidade",
    "No PostgreSQL, uma tabela tem uma coluna email com UNIQUE, mas sem NOT NULL e sem NULLS NOT DISTINCT. Dois registros têm email NULL. Qual avaliação?",
    [
      [
        "A restrição admite ambos",
        "Por padrão, valores nulos são tratados como distintos para unicidade."
      ],
      [
        "O segundo registro é sempre recusado",
        "A regra de unicidade padrão permite múltiplos NULL."
      ],
      [
        "UNIQUE transforma NULL em texto vazio",
        "NULL não é texto vazio."
      ],
      [
        "UNIQUE implica automaticamente NOT NULL",
        "Isso é propriedade de chave primária, não de toda restrição UNIQUE."
      ]
    ]
  ],
  [
    "Desempenho · Índices B-tree, composto e EXPLAIN",
    "Uma tabela sofre muitas escritas e tem índices redundantes. Uma consulta não usa um deles. Qual decisão é tecnicamente fundamentada?",
    [
      [
        "Analisar planos, seletividade, uso e custo de manutenção antes de alterar índices",
        "Índices têm custos e benefícios dependentes da carga."
      ],
      [
        "Excluir todo índice não utilizado por uma única consulta",
        "Outras consultas e restrições podem depender dele."
      ],
      [
        "Forçar sempre a leitura por índice",
        "Varreduras sequenciais podem ser melhores."
      ],
      [
        "Criar um índice para cada coluna sem medir",
        "Aumenta manutenção e espaço sem benefício garantido."
      ]
    ]
  ],
  [
    "Proteção de dados · LGPD: bases legais e dados sensíveis",
    "Um órgão controlador toma conhecimento de incidente envolvendo dados pessoais com risco relevante aos titulares. Não existe prazo específico em outra legislação. Segundo a Resolução CD/ANPD 15/2024, qual regra geral de comunicação?",
    [
      [
        "Comunicar ANPD e titulares em três dias úteis conforme o marco legal de conhecimento do incidente",
        "O regulamento define comunicação pelo controlador no prazo de três dias úteis, nas condições aplicáveis."
      ],
      [
        "Comunicar apenas à ANPD",
        "O dever abrange também titulares afetados."
      ],
      [
        "Aguardar o fechamento da investigação para iniciar prazo",
        "A contagem legal não depende da conclusão de toda investigação."
      ],
      [
        "Informar apenas se houver pedido do titular",
        "O dever decorre do risco ou dano relevante."
      ]
    ]
  ],
  [
    "Proteção de dados · LGPD: papéis de controlador, operador e encarregado",
    "Fornecedor processa dados apenas segundo instruções do órgão em uma operação. Em outra operação, determina finalidade própria. Qual análise é adequada?",
    [
      [
        "Avaliar o papel exercido em cada operação",
        "A qualificação depende do poder decisório sobre o tratamento."
      ],
      [
        "Fornecedor é sempre operador",
        "O papel pode variar conforme o tratamento."
      ],
      [
        "O encarregado é sempre controlador",
        "A função de comunicação não implica determinar finalidade."
      ],
      [
        "O contrato elimina deveres legais",
        "As obrigações decorrem da lei e da atividade concreta."
      ]
    ]
  ],
  [
    "Contratações públicas · ETP, termo de referência e fiscalização",
    "Uma contratação exige recuperação de aplicação em até 60 minutos, mas prevê aceite apenas pela entrega de licenças. Qual ajuste reduz risco?",
    [
      [
        "Definir teste funcional de recuperação e critério objetivo de aceite",
        "A evidência deve demonstrar resultado contratado, não só entrega formal."
      ],
      [
        "Dispensar a fiscalização após instalação",
        "A execução e suas obrigações devem ser acompanhadas."
      ],
      [
        "Aceitar qualquer relatório do fornecedor como prova suficiente",
        "É preciso comparar evidência aos critérios."
      ],
      [
        "Trocar RTO por número de licenças",
        "Quantidade de licenças não mede recuperação."
      ]
    ]
  ],
  [
    "Serviços · ITIL 4: incidente, problema, mudança e requisição",
    "Após queda do sistema, a equipe redireciona usuários para instância funcional. Depois identifica causa e planeja correção definitiva. Qual sequência de práticas corresponde às ações?",
    [
      [
        "Incidente, problema e habilitação de mudança",
        "Primeiro restaura serviço, depois investiga causa e controla alteração."
      ],
      [
        "Problema, requisição e incidente",
        "O redirecionamento imediato trata impacto do incidente."
      ],
      [
        "Requisição, mudança e problema",
        "A queda não é pedido predefinido."
      ],
      [
        "Somente gerenciamento de problemas",
        "A sequência envolve objetivos diferentes."
      ]
    ]
  ],
  [
    "Arquitetura · Coesão, acoplamento e SOLID",
    "Classe Relatorio cria diretamente cliente HTTP concreto em todos os métodos. Pretende-se testar sem acesso externo e permitir trocar o transporte. Qual abordagem?",
    [
      [
        "Receber uma abstração de transporte por injeção de dependência",
        "O consumidor depende de contrato substituível."
      ],
      [
        "Duplicar chamadas HTTP dentro dos testes",
        "Duplicação não desacopla implementação."
      ],
      [
        "Transformar toda classe em singleton global",
        "Acesso global pode dificultar isolamento."
      ],
      [
        "Exigir herança do cliente HTTP para qualquer relatório",
        "Relatório e cliente não formam necessariamente relação de subtipo."
      ]
    ]
  ],
  [
    "ACCESS 2027: TI · Orientação a objetos: encapsulamento, composição e contratos",
    "Uma subclasse altera o método sacar para lançar erro em entradas que o contrato da classe-base prometia aceitar. Que princípio está diretamente ameaçado?",
    [
      [
        "Substituição de Liskov",
        "Um subtipo deve preservar o contrato esperado pelo consumidor."
      ],
      [
        "Segregação de interfaces por si só",
        "O problema descrito é substituição comportamental."
      ],
      [
        "Normalização 3FN",
        "Refere-se a dependências em banco."
      ],
      [
        "Princípio do menor privilégio",
        "Trata de permissões, não contrato de subtipo."
      ]
    ]
  ],
  [
    "Arquitetura · Monólitos, microsserviços e comunicação assíncrona",
    "Serviço A confirma criação de um pedido no banco, mas falha antes de publicar seu evento. Qual estratégia reduz a janela entre essas duas ações sem prometer entrega única universal?",
    [
      [
        "Registrar evento em uma outbox na mesma transação do pedido e publicar posteriormente",
        "Registro do evento e alteração ficam atomicamente persistidos; consumidor ainda trata reentrega."
      ],
      [
        "Enviar evento antes e ignorar falha do banco",
        "Pode publicar evento para pedido inexistente."
      ],
      [
        "Eliminar identificador da mensagem",
        "Dificulta deduplicação."
      ],
      [
        "Substituir toda persistência por logs de tela",
        "Não garante consistência dos efeitos."
      ]
    ]
  ],
  [
    "SQL · JOIN: INNER, LEFT e cardinalidade de relatórios",
    "Relatório deve mostrar todos os setores e contar apenas chamados abertos, inclusive zero. Qual consulta conceitual é correta?",
    [
      [
        "LEFT JOIN com status aberto na condição ON e COUNT do identificador não nulo do chamado",
        "Preserva setores sem correspondência e conta somente chamados correspondentes."
      ],
      [
        "INNER JOIN com COUNT(*)",
        "Elimina setores sem chamado aberto."
      ],
      [
        "LEFT JOIN com WHERE chamado.status = 'aberto'",
        "Elimina linha sem correspondência."
      ],
      [
        "CROSS JOIN com COUNT(*)",
        "Combina registros sem relação e distorce total."
      ]
    ]
  ],
  [
    "Transações · ACID, isolamento e concorrência MVCC",
    "Dois usuários leem saldo 100 e calculam atualização para 90, gravando esse mesmo valor após dois débitos de 10. Qual problema e resultado esperado?",
    [
      [
        "Atualização perdida; saldo esperado 80",
        "A escrita de um débito sobrescreve o efeito do outro."
      ],
      [
        "Leitura fantasma; saldo esperado 100",
        "Não é inserção em conjunto de consulta."
      ],
      [
        "Atomicidade garante automaticamente saldo 90 correto",
        "Atomicidade não substitui controle de concorrência."
      ],
      [
        "Duplicação de chave; saldo esperado 110",
        "Não se descreve conflito de chave nem crédito."
      ]
    ]
  ],
  [
    "Processos · Processos, threads e escalonamento",
    "Thread A detém lock X e espera Y; thread B detém Y e espera X, sem mecanismo que interrompa a espera. Qual situação?",
    [
      [
        "Deadlock por espera circular",
        "Ambas retêm recursos enquanto aguardam recursos da outra."
      ],
      [
        "Paginação por demanda",
        "Não trata dependência de locks."
      ],
      [
        "Starvation necessariamente sem ciclo",
        "O exemplo contém ciclo explícito de espera."
      ],
      [
        "Condição de corrida que sempre termina",
        "O cenário descreve espera circular persistente."
      ]
    ]
  ],
  [
    "Serviços · systemd, journalctl e diagnósticos Linux",
    "Após corrigir o arquivo de unidade de um serviço, a equipe quer que systemd releia as definições antes de reiniciar a unidade. Qual comando?",
    [
      [
        "systemctl daemon-reload",
        "Recarrega configuração das unidades do gerenciador."
      ],
      [
        "journalctl -u",
        "Consulta logs."
      ],
      [
        "systemctl enable",
        "Configura ativação futura, não recarrega definições."
      ],
      [
        "chmod 777",
        "Altera permissões sem relação com a releitura."
      ]
    ]
  ],
  [
    "Windows · AD DS, DNS SRV e Kerberos",
    "Usuário autentica no domínio e consegue abrir compartilhamento, mas política de computador não aplica. Qual evidência é mais pertinente?",
    [
      [
        "Resultado efetivo da política no computador, incluindo escopo, vínculos e filtros",
        "gpresult e logs de política ajudam diagnosticar aplicação."
      ],
      [
        "Somente ping de site público",
        "Não evidencia aplicação de políticas."
      ],
      [
        "Tamanho do monitor",
        "Não se relaciona ao escopo da GPO."
      ],
      [
        "Senha do administrador de outro domínio",
        "Não comprova configuração nem resultado."
      ]
    ]
  ],
  [
    "IP · IPv4: máscaras binárias, CIDR e VLSM",
    "Uma rede /24 precisa acomodar sub-redes de 100, 50 e 25 hosts, usando endereçamento convencional e VLSM. Qual distribuição mínima por bloco?",
    [
      [
        "/25, /26, /27",
        "Oferecem 126, 62 e 30 hosts respectivamente e cabem no /24."
      ],
      [
        "/26, /27, /28",
        "Cada bloco é insuficiente."
      ],
      [
        "/24, /25, /26",
        "Excede a rede disponível."
      ],
      [
        "/25, /27, /28",
        "O segundo e o terceiro blocos são insuficientes."
      ]
    ]
  ],
  [
    "IPv6 e SLAAC",
    "Uma interface obtém endereço IPv6 a partir de prefixo anunciado. O roteador anuncia Router Lifetime igual a zero. O que é correto concluir?",
    [
      [
        "O anúncio não habilita esse roteador como padrão por esse lifetime",
        "Configuração de endereço e descoberta de roteador padrão são funções relacionadas mas distintas."
      ],
      [
        "O prefixo sempre fica inválido imediatamente",
        "Validade do prefixo tem seus próprios campos."
      ],
      [
        "O host deve utilizar ARP para localizar o roteador",
        "IPv6 usa Neighbor Discovery."
      ],
      [
        "Todo endereço IPv6 exige DHCPv6",
        "SLAAC é outra forma de configuração."
      ]
    ]
  ],
  [
    "Armazenamento · RAID, hot spare, rebuild e backup",
    "Uma empresa mantém apenas RAID 1 e descobre exclusão acidental de arquivos. Qual medida teria protegido melhor contra esse evento?",
    [
      [
        "Cópias versionadas independentes com restauração testada",
        "RAID replica exclusões; cópias históricas permitem voltar no tempo."
      ],
      [
        "Mais memória RAM",
        "Não mantém versões dos arquivos."
      ],
      [
        "Trocar espelhamento por RAID 0",
        "Remove redundância sem resolver recuperação."
      ],
      [
        "Aumentar velocidade de rede",
        "Não preserva estado anterior."
      ]
    ]
  ],
  [
    "Continuidade · BIA, RTO, RPO e teste de recuperação",
    "Um serviço restaura banco em 20 minutos, mas só permite atendimento real após 90 minutos. RTO definido como retomada funcional em 60 minutos. Qual conclusão?",
    [
      [
        "RTO não atendido, mesmo com banco disponível cedo",
        "A meta refere-se à função completa, não à dependência isolada."
      ],
      [
        "RTO atendido em 20 minutos",
        "Confunde retorno de banco com retomada funcional."
      ],
      [
        "RPO necessariamente atendido",
        "Não há informação da perda temporal."
      ],
      [
        "BIA desnecessária",
        "Análise de impacto ajuda definir metas."
      ]
    ]
  ],
  [
    "Criptografia · Assinatura digital, PKI e certificados",
    "Uma assinatura digital é válida para determinado documento com chave pública vinculada à identidade por certificado confiável. O que ela não oferece por si só?",
    [
      [
        "Confidencialidade do conteúdo",
        "Assinatura verifica vínculo e integridade; cifragem trata sigilo."
      ],
      [
        "Verificação de integridade",
        "Alteração do conteúdo pode invalidar verificação."
      ],
      [
        "Verificação criptográfica do vínculo à chave",
        "É parte da finalidade da assinatura."
      ],
      [
        "Detecção de alteração após assinatura",
        "É uma propriedade esperada sob os pressupostos criptográficos."
      ]
    ]
  ],
  [
    "Aplicações · BOLA/IDOR, controle de acesso e API",
    "Uma API exige login, mas aceita ID de qualquer documento e devolve registros de outros usuários. Qual controle corrige a causa?",
    [
      [
        "Verificar permissão sobre cada objeto no servidor",
        "A autorização deve considerar identidade, ação e recurso."
      ],
      [
        "Usar identificadores maiores como único controle",
        "Identificador difícil de adivinhar não substitui autorização."
      ],
      [
        "Adicionar HTTPS sem mudar a lógica",
        "Protege transporte, não corrige acesso indevido."
      ],
      [
        "Ocultar botão de pesquisa no navegador",
        "Chamadas diretas ainda podem ocorrer."
      ]
    ]
  ],
  [
    "Fundamentos · Confidencialidade, integridade, disponibilidade e autenticidade",
    "Arquivo permanece acessível e não é divulgado a terceiros, mas foi modificado sem autorização. Qual propriedade é diretamente violada?",
    [
      [
        "Integridade",
        "Alteração indevida compromete correção e consistência dos dados."
      ],
      [
        "Somente disponibilidade",
        "O arquivo continua acessível."
      ],
      [
        "Somente confidencialidade",
        "Não se informou divulgação."
      ],
      [
        "Somente capacidade de armazenamento",
        "Não é propriedade de segurança afetada no cenário."
      ]
    ]
  ],
  [
    "COBIT · COBIT 2019: EDM, APO, BAI, DSS e MEA",
    "Conselho avalia alternativas estratégicas, direciona prioridades e monitora benefícios; equipe operacional administra chamados. Qual distinção?",
    [
      [
        "EDM representa governança; DSS contém objetivos gerenciais de entrega e suporte",
        "Separação entre direcionamento e gestão operacional."
      ],
      [
        "EDM corresponde exclusivamente a chamados",
        "EDM pertence à governança."
      ],
      [
        "DSS é um domínio de governança",
        "DSS integra gestão."
      ],
      [
        "COBIT elimina a necessidade de gestão de serviços",
        "Frameworks podem se complementar."
      ]
    ]
  ],
  [
    "ACCESS 2027: Português · Crase: fusão da preposição com artigo",
    "Complete: 'O parecer faz referência ___ normas publicadas e ___ uma decisão específica.' Considerando artigo definido plural na primeira expressão, qual forma?",
    [
      [
        "às; a",
        "Referência a + as normas; antes de uma não há fusão com artigo definido."
      ],
      [
        "as; à",
        "Falta crase na primeira e sobra na segunda."
      ],
      [
        "à; à",
        "O primeiro termo é plural; não ocorre crase antes de uma nesse caso."
      ],
      [
        "a; à",
        "Não representa o artigo definido plural e introduz acento indevido."
      ]
    ]
  ],
  [
    "Compreensão textual · Inferência, pressuposição e subentendido",
    "Texto autoral: 'O portal passou a aceitar assinaturas digitais. A medida reduziu a necessidade de atendimento presencial, embora determinados procedimentos ainda exijam comparecimento.' Qual inferência é sustentada?",
    [
      [
        "A mudança não eliminou todos os casos de comparecimento",
        "A ressalva final indica que existem procedimentos presenciais."
      ],
      [
        "O portal já aceitava assinaturas digitais antes",
        "Passou a indica início, não situação anterior idêntica."
      ],
      [
        "O atendimento presencial foi proibido",
        "O texto diz que permanece necessário em certos casos."
      ],
      [
        "A redução atingiu 100%",
        "Não há percentual informado."
      ]
    ]
  ],
  [
    "Coesão: referência e conectivos",
    "Texto autoral: 'Os servidores foram atualizados. Entretanto, a integração ainda não foi homologada.' Qual substituição conserva a relação semântica do conectivo?",
    [
      [
        "Contudo",
        "Mantém relação adversativa."
      ],
      [
        "Portanto",
        "Expressaria conclusão."
      ],
      [
        "Porque",
        "Introduziria causa ou explicação."
      ],
      [
        "Conforme",
        "Introduziria conformidade."
      ]
    ]
  ],
  [
    "Pontuação: orações e restrições",
    "Compare 'Os técnicos que concluíram o curso receberam certificado' e 'Os técnicos, que concluíram o curso, receberam certificado'. Qual efeito das vírgulas?",
    [
      [
        "A oração passa de restritiva a explicativa",
        "Sem vírgulas delimita o grupo; com vírgulas acrescenta explicação sobre o grupo referido."
      ],
      [
        "A concordância passa ao singular",
        "O sujeito continua plural."
      ],
      [
        "A oração se torna causal necessariamente",
        "A função continua relativa."
      ],
      [
        "As duas construções sempre têm significado idêntico",
        "O alcance da informação sobre os técnicos muda."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Princípio da Regressão ou Reversão",
    "Um preço foi reduzido em 25% e depois aumentado em 20%, chegando a R$ 180. Qual era o valor antes das duas alterações?",
    [
      [
        "R$ 200",
        "180/(0,75×1,20)=200."
      ],
      [
        "R$ 189",
        "Soma indevidamente taxas com bases diferentes."
      ],
      [
        "R$ 225",
        "Desfaz somente parte do processo de forma incorreta."
      ],
      [
        "R$ 162",
        "Aplica o fator novamente ao resultado."
      ]
    ]
  ],
  [
    "ACCESS 2027: Matemática · Lógica dedutiva, argumentativa e quantitativa",
    "Considere: todo analista aprovado estudou. Alguns servidores estudaram. Qual conclusão necessariamente decorre dessas premissas?",
    [
      [
        "Nenhuma relação de inclusão entre servidores e analistas aprovados é garantida",
        "Os conjuntos podem compartilhar ou não elementos entre os que estudaram."
      ],
      [
        "Todos os servidores são analistas aprovados",
        "A premissa não estabelece essa inclusão."
      ],
      [
        "Nenhum servidor é analista aprovado",
        "Também não estabelece disjunção."
      ],
      [
        "Todo estudante é analista aprovado",
        "Inverte indevidamente a primeira premissa."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Economia: inflação e custo de vida",
    "A inflação mensal de uma cesta passa de 0,8% para 0,3%, ambas positivas. Qual descrição é adequada?",
    [
      [
        "A cesta continua encarecendo, mas em ritmo menor",
        "As taxas positivas indicam aumento do índice; a taxa diminuiu."
      ],
      [
        "Os preços necessariamente voltaram ao patamar inicial",
        "Queda da taxa não significa queda do nível de preços."
      ],
      [
        "Houve deflação nos dois meses",
        "Deflação exige variação negativa do índice."
      ],
      [
        "Todos os produtos subiram exatamente 0,3%",
        "Índice agregado não determina preços individuais."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Notícias e checagem de fontes",
    "Um boletim é publicado hoje com estatística referente ao trimestre anterior. Outro documento contém previsão para o próximo ano. Qual procedimento é correto?",
    [
      [
        "Identificar período de referência e distinguir observação de projeção",
        "Datas de divulgação e medição podem diferir; previsão não é fato observado."
      ],
      [
        "Registrar ambas como resultados de hoje",
        "Confunde publicação com período medido."
      ],
      [
        "Tratar projeção como resultado confirmado",
        "Uma previsão pode não se concretizar."
      ],
      [
        "Descartar a estatística só por referir-se ao passado",
        "O período de referência é parte da interpretação."
      ]
    ]
  ]
]

def calculation_cases():
    from fractions import Fraction
    from math import comb
    out=[]
    def add(title,statement,correct,why,errors):
        out.append([title,statement,[[str(correct),why]]+[[str(v),r] for v,r in errors]])
    m="ACCESS 2027: Matemática · "
    for k in range(3,11):
        # Oito valores por mecanismo, com alternativas recalculadas.
        a,b=k,k+3
        add(m+"Equações do 2º grau",f"Uma área retangular tem lados x e x+3 e área {a*b} m². Qual é o comprimento positivo x?",a,f"x²+3x−{a*b}=0; raízes {a} e −{b}. Comprimento é positivo.",[(b,"É o outro lado."),(-b,"Raiz negativa sem significado físico."),(a*b,"É a área, não o comprimento.")])
        add(m+"Inequações do 2º grau",f"Qual conjunto satisfaz (x−{k})(x−{k+4})>0?",f"x<{k} ou x>{k+4}","Produto positivo quando os dois fatores têm o mesmo sinal; zeros excluídos.",[(f"{k}<x<{k+4}","Entre raízes o produto é negativo."),(f"x≤{k} ou x≥{k+4}","Inclui raízes, mas a desigualdade é estrita."),(f"x>{k}","Inclui parte do intervalo negativo.")])
        add(m+"Função do 2º grau",f"Uma função de resultado é f(x)=−x²+{2*k}x+5. Qual seu valor máximo no domínio real?",k*k+5,f"Vértice em x={k}; f({k})={k*k+5}.",[(k,"É a abscissa do vértice."),(-5,"Inverteu o sinal do intercepto."),(k*k,"Omitiu o termo constante.")])
        n=k+5
        add(m+"Análise combinatória",f"Uma equipe tem {n} servidores. Devem ser escolhidos 3 para comissão sem cargos distintos, e 2 já indicados não podem participar. Quantas comissões?",comb(n-2,3),f"C({n-2},3)={comb(n-2,3)}.",[(comb(n,3),"Inclui os dois impedidos."),(comb(n-2,3)*6,"Conta ordens como diferentes."),(comb(n-2,2),"Escolhe duas pessoas em vez de três.")])
        # Evita coincidência C(n,3) com 6*C(n-2,3) nas escolhas acima.
        first=k+2; diff=3; n=k+4; last=first+(n-1)*diff
        total=n*(first+last)//2
        add(m+"Progressões aritmética e geométrica",f"Um plano prevê {first} revisões na primeira semana e acrescenta 3 a cada semana. Quantas revisões somadas nas primeiras {n} semanas?",total,f"S={n}×({first}+{last})/2={total}.",[(last,"É a quantidade da última semana."),(first*n,"Ignora o acréscimo semanal."),(last*n,"Usa o último termo em todas as semanas.")])
        add(m+"Geometria plana e espacial",f"Um reservatório cilíndrico reto tem raio {k} m e altura 6 m. Qual volume de um cone com a mesma base e altura, em m³?",f"{2*k*k}π",f"V=π×{k}²×6/3={2*k*k}π.",[(f"{6*k*k}π","Volume do cilindro."),(f"{2*k}π","Raio não foi elevado ao quadrado."),(f"{4*k*k}π","Duplica o volume correto.")])
        # Uma transmissão sem compressão e sem overhead, usando unidades SI.
        mb=100*k; rate=20
        add("Redes locais, VPN e firewall",f"Um arquivo de {mb} MB (decimal) é transmitido a 20 Mbit/s constantes, sem overhead. Qual tempo mínimo em segundos?",mb*8//rate,f"{mb} MB × 8 / 20 = {mb*8//rate} s.",[(mb//rate,"Confundiu byte e bit."),(mb*8,"Omitiu divisão pela taxa."),(mb*8//rate*60,"Converteu indevidamente segundos em minutos.")])
        # Indicadores relativos e pontos percentuais.
        prior=10+k; end=prior+2
        add("Porcentagem · Razões, taxas e percentuais sucessivos",f"Uma taxa passa de {prior}% a {end}%. Qual aumento relativo, em percentual, expresso por fração exata?",Fraction(200,prior),f"(2/{prior})×100 = {Fraction(200,prior)}%.",[(2,"São pontos percentuais, não aumento relativo."),(Fraction(200,end),"Usa a taxa final como base."),(end,"É a taxa final.")])
    return out

def build():
    out=[]
    for title,statement,pairs in CASES+calculation_cases():
        title,q=item(title,statement,pairs,30000+len(out))
        q["source"]=SOURCE
        out.append((title,q))
    assert len(out)==96 and len({q["statement"] for _,q in out})==len(out)
    return out
