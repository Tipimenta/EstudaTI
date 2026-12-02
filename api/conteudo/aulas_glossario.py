"""Glossário autoral de termos recorrentes nas aulas. Sem chamadas de IA."""
import re

TERMS = [
  [
    "MAC",
    "Identificador de enlace usado em interfaces Ethernet; tipicamente 48 bits. Não equivale ao IP.",
    "Redes"
  ],
  [
    "OUI",
    "Identificador organizacional atribuído pelo IEEE em alocações aplicáveis. Não identifica universalmente o fabricante de qualquer MAC.",
    "Redes"
  ],
  [
    "EtherType",
    "Campo que indica o protocolo encapsulado no formato Ethernet II.",
    "Redes"
  ],
  [
    "FCS",
    "Verificação de erros do quadro no enlace; não é assinatura criptográfica.",
    "Redes"
  ],
  [
    "ARP",
    "Resolve endereço IPv4 para endereço de enlace no segmento local.",
    "Redes"
  ],
  [
    "CIDR",
    "Notação de prefixos IP, como /24, independente de classes tradicionais.",
    "Redes"
  ],
  [
    "VLSM",
    "Uso de máscaras de tamanhos diferentes para dimensionar sub-redes conforme necessidade.",
    "Redes"
  ],
  [
    "IPv4",
    "Protocolo IP com endereços de 32 bits.",
    "Redes"
  ],
  [
    "IPv6",
    "Protocolo IP com endereços de 128 bits.",
    "Redes"
  ],
  [
    "SLAAC",
    "Autoconfiguração de endereço IPv6 a partir de informações de prefixo anunciadas, conforme condições do protocolo.",
    "Redes"
  ],
  [
    "NDP",
    "Neighbor Discovery Protocol: descoberta de vizinhos e roteadores em IPv6, baseada em ICMPv6.",
    "Redes"
  ],
  [
    "DNS",
    "Sistema distribuído de nomes e registros, como A, AAAA, MX e CNAME.",
    "Redes"
  ],
  [
    "DHCP",
    "Protocolo de configuração automática de parâmetros de rede, incluindo concessões de endereços.",
    "Redes"
  ],
  [
    "TTL",
    "Tempo de validade de cache DNS ou, no IPv4, campo que limita a circulação do pacote; o contexto distingue.",
    "Redes"
  ],
  [
    "VLAN",
    "Domínio lógico de enlace separado na infraestrutura Ethernet.",
    "Redes"
  ],
  [
    "trunk",
    "Enlace configurado para transportar múltiplas VLANs, normalmente com marcação 802.1Q.",
    "Redes"
  ],
  [
    "TCP",
    "Transporte orientado a conexão que fornece fluxo confiável e ordenado de bytes.",
    "Redes"
  ],
  [
    "UDP",
    "Transporte de datagramas sem garantias nativas de entrega e ordenação.",
    "Redes"
  ],
  [
    "ICMP",
    "Protocolo de mensagens de controle e diagnóstico associado a IP.",
    "Redes"
  ],
  [
    "ACK",
    "Confirmação TCP que indica o próximo número de sequência esperado.",
    "Redes"
  ],
  [
    "MTU",
    "Tamanho máximo de unidade de transmissão no contexto do enlace ou caminho.",
    "Redes"
  ],
  [
    "NAT",
    "Tradução de endereços IP; variantes podem traduzir portas.",
    "Redes"
  ],
  [
    "VPN",
    "Rede privada virtual que estabelece comunicação lógica sobre outra infraestrutura; proteção depende do mecanismo.",
    "Redes"
  ],
  [
    "RAID",
    "Organização de discos para desempenho, capacidade ou redundância conforme nível. Não substitui backup.",
    "Infraestrutura"
  ],
  [
    "hot spare",
    "Disco de reserva disponível para substituir membro falho, conforme configuração.",
    "Infraestrutura"
  ],
  [
    "RTO",
    "Meta de tempo para restaurar uma função ou serviço após interrupção.",
    "Continuidade"
  ],
  [
    "RPO",
    "Meta de perda temporal tolerável de dados após interrupção.",
    "Continuidade"
  ],
  [
    "BIA",
    "Análise de impacto no negócio, que apoia definição de criticidade e requisitos de continuidade.",
    "Continuidade"
  ],
  [
    "PITR",
    "Recuperação para um ponto no tempo usando mecanismos e histórico adequados do SGBD.",
    "Banco de dados"
  ],
  [
    "WAL",
    "Registro antecipado de alterações que apoia recuperação e durabilidade em SGBDs como PostgreSQL.",
    "Banco de dados"
  ],
  [
    "ECC",
    "Mecanismo de detecção e correção de determinados erros de memória, conforme implementação.",
    "Infraestrutura"
  ],
  [
    "vCPU",
    "Recurso de processamento virtual apresentado à máquina convidada.",
    "Infraestrutura"
  ],
  [
    "hipervisor",
    "Camada que cria e administra máquinas virtuais, mediando recursos do host.",
    "Infraestrutura"
  ],
  [
    "IaaS",
    "Infraestrutura como serviço; responsabilidades do cliente dependem do serviço contratado.",
    "Nuvem"
  ],
  [
    "PaaS",
    "Plataforma como serviço, em que o fornecedor administra camadas adicionais do ambiente de execução.",
    "Nuvem"
  ],
  [
    "SaaS",
    "Software como serviço, oferecido como aplicação pronta para uso.",
    "Nuvem"
  ],
  [
    "kernel",
    "Núcleo do sistema operacional que gerencia recursos e operações privilegiadas.",
    "Sistemas"
  ],
  [
    "GPO",
    "Objeto de Política de Grupo, usado para distribuir configurações em ambientes Windows.",
    "Sistemas"
  ],
  [
    "LDAP",
    "Protocolo de acesso a serviços de diretório.",
    "Sistemas"
  ],
  [
    "Kerberos",
    "Protocolo de autenticação baseado em tickets e terceiros confiáveis.",
    "Sistemas"
  ],
  [
    "ACL",
    "Lista de controle de acesso que especifica permissões ou regras, conforme contexto.",
    "Segurança"
  ],
  [
    "umask",
    "Máscara de bits de permissões removidas na criação de arquivos e diretórios Unix/Linux.",
    "Sistemas"
  ],
  [
    "systemd",
    "Gerenciador de sistema e serviços usado em diversas distribuições Linux.",
    "Sistemas"
  ],
  [
    "MFA",
    "Autenticação com fatores de categorias distintas, como conhecimento e posse.",
    "Segurança"
  ],
  [
    "TOTP",
    "Senha de uso único calculada com segredo compartilhado e tempo.",
    "Segurança"
  ],
  [
    "FIDO2",
    "Conjunto de padrões para autenticação com credenciais criptográficas, incluindo WebAuthn e CTAP.",
    "Segurança"
  ],
  [
    "TLS",
    "Protocolo que protege comunicação em trânsito e autentica participantes conforme configuração.",
    "Segurança"
  ],
  [
    "PKI",
    "Infraestrutura de chaves públicas que organiza confiança, certificados e gestão de chaves.",
    "Segurança"
  ],
  [
    "AES",
    "Padrão de cifra simétrica por blocos.",
    "Segurança"
  ],
  [
    "AEAD",
    "Criptografia autenticada com dados associados; protege sigilo e autentica dados conforme o modo.",
    "Segurança"
  ],
  [
    "hash",
    "Função que produz um resumo a partir de dados; hash criptográfico tem propriedades específicas de resistência.",
    "Segurança"
  ],
  [
    "IDS",
    "Sistema de detecção de intrusão; alerta sobre atividade suspeita.",
    "Segurança"
  ],
  [
    "IPS",
    "Sistema de prevenção de intrusão que pode bloquear tráfego conforme configuração.",
    "Segurança"
  ],
  [
    "EDR",
    "Detecção e resposta a ameaças em endpoints.",
    "Segurança"
  ],
  [
    "BOLA",
    "Falha de autorização no nível do objeto em APIs.",
    "Segurança"
  ],
  [
    "IDOR",
    "Referência direta insegura a objeto, normalmente associada a falha de autorização.",
    "Segurança"
  ],
  [
    "XSS",
    "Injeção de conteúdo executável no contexto do navegador de outra pessoa.",
    "Segurança"
  ],
  [
    "CSRF",
    "Requisição indesejada que explora credenciais enviadas automaticamente pelo navegador da vítima.",
    "Segurança"
  ],
  [
    "SQL Injection",
    "Entrada não confiável altera interpretação de uma consulta SQL; parametrização separa dados de instruções.",
    "Segurança"
  ],
  [
    "ACID",
    "Atomicidade, consistência, isolamento e durabilidade, propriedades de transações.",
    "Banco de dados"
  ],
  [
    "MVCC",
    "Controle de concorrência por múltiplas versões dos dados, com visibilidade conforme regras do SGBD.",
    "Banco de dados"
  ],
  [
    "DDL",
    "Comandos que definem estruturas do banco, como CREATE e ALTER.",
    "Banco de dados"
  ],
  [
    "DML",
    "Comandos de manipulação de dados, como INSERT, UPDATE e DELETE.",
    "Banco de dados"
  ],
  [
    "DCL",
    "Comandos de controle de privilégios, como GRANT e REVOKE.",
    "Banco de dados"
  ],
  [
    "JOIN",
    "Operação que combina linhas segundo uma condição de relacionamento.",
    "Banco de dados"
  ],
  [
    "NULL",
    "Marcador de ausência de valor conhecido ou aplicável; não é zero nem texto vazio.",
    "Banco de dados"
  ],
  [
    "UML",
    "Linguagem de modelagem com diagramas de estrutura e comportamento.",
    "Engenharia"
  ],
  [
    "SOLID",
    "Cinco princípios de design orientado a objetos: responsabilidade única, aberto/fechado, substituição de Liskov, segregação de interfaces e inversão de dependência.",
    "Engenharia"
  ],
  [
    "API",
    "Interface de programação que estabelece um contrato de interação entre componentes.",
    "Engenharia"
  ],
  [
    "REST",
    "Estilo arquitetural com restrições como interface uniforme e comunicação sem estado de sessão no servidor por requisição.",
    "Engenharia"
  ],
  [
    "idempotência",
    "Repetir a mesma operação tem o mesmo efeito pretendido, conforme a semântica definida.",
    "Engenharia"
  ],
  [
    "CI/CD",
    "Integração contínua e entrega ou implantação contínuas; práticas relacionadas, mas distintas.",
    "Engenharia"
  ],
  [
    "E2E",
    "Teste ponta a ponta de um fluxo completo em condições definidas.",
    "Engenharia"
  ],
  [
    "COBIT",
    "Framework de governança e gestão da informação e tecnologia empresarial.",
    "Governança"
  ],
  [
    "EDM",
    "Domínio de governança do COBIT: avaliar, direcionar e monitorar.",
    "Governança"
  ],
  [
    "PDTI",
    "Plano Diretor de Tecnologia da Informação, que organiza prioridades e iniciativas alinhadas à instituição.",
    "Governança"
  ],
  [
    "ITIL",
    "Referencial de gestão de serviços de TI; ITIL 4 organiza práticas e conceitos de criação de valor.",
    "Governança"
  ],
  [
    "SLA",
    "Acordo de nível de serviço, que estabelece compromissos e condições.",
    "Governança"
  ],
  [
    "SLO",
    "Objetivo mensurável de nível de serviço.",
    "Governança"
  ],
  [
    "SLI",
    "Indicador medido de nível de serviço.",
    "Governança"
  ],
  [
    "WIP",
    "Trabalho em andamento; limite de WIP ajuda controlar o fluxo.",
    "Governança"
  ],
  [
    "DoD",
    "Definition of Done: compromisso de qualidade exigido para um incremento Scrum.",
    "Governança"
  ],
  [
    "ETP",
    "Estudo Técnico Preliminar que caracteriza a necessidade e fundamenta a solução, conforme hipótese aplicável.",
    "Legislação"
  ],
  [
    "TR",
    "Termo de Referência: documento que especifica objeto e condições da contratação, quando cabível.",
    "Legislação"
  ],
  [
    "LGPD",
    "Lei Geral de Proteção de Dados Pessoais, Lei 13.709/2018.",
    "Legislação"
  ],
  [
    "LAI",
    "Lei de Acesso à Informação, Lei 12.527/2011.",
    "Legislação"
  ],
  [
    "crase",
    "Fusão da preposição a com artigo ou determinados demonstrativos, indicada pelo acento grave nos casos aplicáveis.",
    "Português"
  ],
  [
    "regência",
    "Relação entre termo regente e complemento, incluindo preposição exigida.",
    "Português"
  ],
  [
    "inferência",
    "Conclusão sustentada por elementos do texto, sem inventar informação.",
    "Português"
  ],
  [
    "pressuposto",
    "Informação implícita introduzida por determinada construção linguística.",
    "Português"
  ],
  [
    "coesão",
    "Mecanismos de ligação entre partes do texto.",
    "Português"
  ],
  [
    "coerência",
    "Compatibilidade e organização do sentido global do texto.",
    "Português"
  ],
  [
    "contrapositiva",
    "De P→Q, a expressão equivalente ¬Q→¬P.",
    "Matemática"
  ],
  [
    "tautologia",
    "Proposição composta verdadeira em todas as atribuições, na lógica clássica.",
    "Matemática"
  ],
  [
    "PA",
    "Progressão aritmética, com diferença constante entre termos sucessivos.",
    "Matemática"
  ],
  [
    "PG",
    "Progressão geométrica, com multiplicação por razão constante.",
    "Matemática"
  ],
  [
    "PIB",
    "Valor dos bens e serviços finais produzidos em determinado território e período, conforme metodologia.",
    "Conhecimentos Gerais"
  ],
  [
    "IPCA",
    "Índice oficial de preços ao consumidor amplo calculado pelo IBGE.",
    "Conhecimentos Gerais"
  ]
]

def glossary_for(title, body, guide=None, limit=18):
    text=title+"\n"+body
    if guide:
        text+="\n"+" ".join(str(v) for k,v in guide.items() if k!="adapted_from")
    # Siglas curtas são sensíveis a maiúsculas: evita reconhecer 'pa' em texto comum.
    out=[]
    for term,meaning,area in TERMS:
        flags=0 if term.isupper() and len(term)<=4 else re.IGNORECASE
        pattern=r"(?<!\w)"+re.escape(term)+r"(?!\w)"
        title_hit=bool(re.search(pattern,title,flags))
        hits=len(re.findall(pattern,text,flags))
        if hits:
            out.append((title_hit,hits,term,meaning,area))
    out.sort(key=lambda r:(not r[0],-r[1],r[2].casefold()))
    return [{"term":t,"meaning":m,"area":a} for _,_,t,m,a in out[:limit]]
