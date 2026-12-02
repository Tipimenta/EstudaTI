"""Sequências de pré-requisitos recomendadas, não bloqueios de acesso.
Títulos exatos da trilha; somente aulas publicadas e vinculadas são retornadas.
"""
M="ACCESS 2027: Matemática · "
P="ACCESS 2027: Português · "
CHAINS=[
 [M+"Equações do 1º grau",M+"Inequações do 1º grau"],
 [M+"Equações do 1º grau",M+"Equações do 2º grau",M+"Inequações do 2º grau"],
 [M+"Equações do 1º grau",M+"Função do 1º grau",M+"Função do 2º grau"],
 [M+"Conjuntos numéricos",M+"Razões especiais",M+"Regra de três simples e composta"],
 [M+"Conjuntos: pertinência, inclusão e operações",M+"Análise combinatória",M+"Probabilidade","Probabilidade · Eventos independentes e probabilidade condicional"],
 ["Lógica proposicional · Proposição, sentença aberta e valor lógico","Lógica proposicional · Negação de conjunção e disjunção","Lógica proposicional · Implicação, recíproca, inversa e contrapositiva","Lógica proposicional · Equivalências, tautologia e contradição"],
 ["Sintaxe · Predicação verbal e complementos",P+"Regência verbal e nominal",P+"Crase: fusão da preposição com artigo"],
 ["Compreensão textual · Tema, tese, argumentos e conclusão","Compreensão textual · Inferência, pressuposição e subentendido",P+"Coesão e coerência textual"],
 ["Modelo OSI e TCP/IP","Fundamentos Ethernet · Quadro Ethernet: MAC, EtherType, dados e FCS","IP · IPv4: máscaras binárias, CIDR e VLSM","IP · ARP, gateway padrão e comunicação entre sub-redes","Roteamento · Rota mais específica, rotas estáticas e OSPF"],
 ["Modelo OSI e TCP/IP","Protocolos · TCP: handshake, sequência, ACK e retransmissão","APIs · HTTP, REST, idempotência e erros"],
 ["IP · IPv4: máscaras binárias, CIDR e VLSM","Serviços · DNS, DHCP e sequência de diagnóstico","Windows · AD DS, DNS SRV e Kerberos"],
 ["Fundamentos SO · Kernel, espaço de usuário e chamadas de sistema","Arquivos · Sistemas de arquivos, permissões e ACL","Serviços · systemd, journalctl e diagnósticos Linux"],
 ["Armazenamento · RAID, hot spare, rebuild e backup","Continuidade · BIA, RTO, RPO e teste de recuperação","Operação · Backup lógico, WAL, PITR e replicação"],
 ["Modelagem · Modelo entidade-relacionamento e cardinalidade","Modelagem · Dependências funcionais e normalização 1FN/2FN/3FN","SQL · JOIN: INNER, LEFT e cardinalidade de relatórios","SQL · GROUP BY, HAVING e agregações"],
 ["SQL · DDL, DML, DCL e transações","Transações · ACID, isolamento e concorrência MVCC"],
 ["Requisitos · Elicitação, requisitos funcionais e não funcionais","Modelagem · UML: classes, sequência, casos de uso e atividades","Arquitetura · Coesão, acoplamento e SOLID","Testes · Testes de unidade, integração, E2E e aceitação"],
 ["Fundamentos · Confidencialidade, integridade, disponibilidade e autenticidade","Identidades · MFA, TOTP e FIDO2/WebAuthn","Aplicações · BOLA/IDOR, controle de acesso e API"],
 ["Criptografia · Cifra simétrica, AES e modos autenticados","Criptografia · Assinatura digital, PKI e certificados"],
 ["Governança · Governança versus gestão de TI","COBIT · COBIT 2019: EDM, APO, BAI, DSS e MEA","Planejamento · PDTI/PDTIC e alinhamento estratégico"],
 ["Serviços · ITIL 4: incidente, problema, mudança e requisição","Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua"],
 ["Proteção de dados · LGPD: conceitos de dado pessoal e sensível","Proteção de dados · LGPD: bases legais e dados sensíveis","Proteção de dados · LGPD: papéis de controlador, operador e encarregado","Proteção de dados · LGPD: direitos, retenção e eliminação"],
 ["Contratações públicas · Lei 14.133: fases e planejamento","Contratações públicas · ETP, termo de referência e fiscalização"],
]

# V20: novas rotas de aprendizagem; sugestões, não dependências obrigatórias.
CHAINS += [
  [
    "Fundamentos SO · Kernel, espaço de usuário e chamadas de sistema",
    "Windows · AD DS, DNS SRV e Kerberos",
    "Windows · GPO, unidades organizacionais e aplicação de políticas"
  ],
  [
    "Fundamentos Ethernet · Quadro Ethernet: MAC, EtherType, dados e FCS",
    "IP · ARP, gateway padrão e comunicação entre sub-redes",
    "Segurança de redes · VLAN, trunk e roteamento inter-VLAN"
  ],
  [
    "Modelagem · Modelo entidade-relacionamento e cardinalidade",
    "SQL · DDL, DML, DCL e transações",
    "SQL · JOIN: INNER, LEFT e cardinalidade de relatórios",
    "Desempenho · Índices B-tree, composto e EXPLAIN"
  ],
  [
    "SQL · JOIN: INNER, LEFT e cardinalidade de relatórios",
    "SQL · GROUP BY, HAVING e agregações",
    "Desempenho · Índices B-tree, composto e EXPLAIN"
  ],
  [
    "ACCESS 2027: Matemática · Equações do 1º grau",
    "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares"
  ],
  [
    "ACCESS 2027: Matemática · Equações do 2º grau",
    "ACCESS 2027: Matemática · Polinômios"
  ],
  [
    "ACCESS 2027: Matemática · Razões especiais",
    "ACCESS 2027: Matemática · Geometria plana e espacial",
    "ACCESS 2027: Matemática · Trigonometria"
  ],
  [
    "ACCESS 2027: Português · Regência verbal e nominal",
    "ACCESS 2027: Português · Concordância verbal",
    "ACCESS 2027: Português · Concordância nominal"
  ],
  [
    "Arquitetura · Coesão, acoplamento e SOLID",
    "Arquitetura · Monólitos, microsserviços e comunicação assíncrona"
  ],
  [
    "Fundamentos · Confidencialidade, integridade, disponibilidade e autenticidade",
    "Continuidade · BIA, RTO, RPO e teste de recuperação"
  ],
  [
    "Protocolos · TCP: handshake, sequência, ACK e retransmissão",
    "APIs · HTTP, REST, idempotência e erros",
    "Aplicações · BOLA/IDOR, controle de acesso e API"
  ]
]

def prerequisites_for(topic, candidates):
    by_title={r["name"]:r for r in candidates}
    out={}
    for chain in CHAINS:
        if topic["name"] not in chain:
            continue
        i=chain.index(topic["name"])
        for title in chain[max(0,i-2):i]:
            r=by_title.get(title)
            if r and r["id"]!=topic["id"]:
                out[r["id"]]={"id":r["id"],"name":title}
    return list(out.values())[:4]
