"""Matriz de conferência Anexo II do Edital Birigui 220/2026, consolidado I, II e III.

Esta lista deriva do PROGRAMA público, não equivale a conteúdos certificados
da banca. Os itens não foram importados de apostilas de terceiros.
"""
EDITAL_URL = "https://anexos-r2.selecao.net.br/uploads/422/concursos/191/anexos/8f20eda7-df3a-463a-a66d-803dfbcaeefa.pdf"
PUBLICATIONS_URL = "https://access.selecao.net.br/informacoes/191"
KEY = "content_birigui_access_220_2026_v1"
ROLE = "Analista de Tecnologia da Informação"
EXAM_DATE = "2027-02-14"
TIME = "14:00–18:00 (horário de Brasília)"
QUESTIONS_PER_BLOCK = 10
EXAM_MINUTES = 240
OFFICIAL_SECTIONS = {
  "Português": [
    [
      "P1",
      "Regência, crase, semântica, interpretação, figuras, coesão, gêneros, morfossintaxe, pontuação e concordância"
    ],
    [
      "P2",
      "Ortografia oficial"
    ],
    [
      "P3",
      "Acentuação gráfica"
    ]
  ],
  "Raciocínio Lógico e Matemático": [
    [
      "M1",
      "Equações do 1º e 2º graus"
    ],
    [
      "M2",
      "Inequações do 1º e 2º graus"
    ],
    [
      "M3",
      "Funções do 1º e 2º graus"
    ],
    [
      "M4",
      "Geometria analítica"
    ],
    [
      "M5",
      "Análise combinatória e probabilidade"
    ],
    [
      "M6",
      "Princípio da Regressão ou Reversão"
    ],
    [
      "M7",
      "Lógica dedutiva, argumentativa e quantitativa"
    ],
    [
      "M8",
      "Lógica matemática qualitativa"
    ],
    [
      "M9",
      "Regra de três simples e composta"
    ],
    [
      "M10",
      "Sequências lógicas de números, letras e figuras"
    ],
    [
      "M11",
      "Conjuntos numéricos"
    ],
    [
      "M12",
      "Matrizes, determinantes e sistemas lineares"
    ],
    [
      "M13",
      "Polinômios"
    ],
    [
      "M14",
      "Razões especiais"
    ],
    [
      "M15",
      "Progressões aritmética e geométrica"
    ],
    [
      "M16",
      "Conjuntos: pertinência, inclusão, igualdade e operações"
    ],
    [
      "M17",
      "Geometria plana e espacial"
    ],
    [
      "M18",
      "Trigonometria"
    ]
  ],
  "Conhecimentos Gerais": [
    [
      "G1",
      "Política, economia, sociedade, educação, tecnologia, energia, relações internacionais, sustentabilidade, segurança, artes e literatura em âmbito municipal, regional e nacional"
    ]
  ],
  "Conhecimentos Específicos - TI": [
    [
      "1.1",
      "Governança e gestão de TI; planejamento estratégico de TI"
    ],
    [
      "1.2",
      "Plano Diretor de Tecnologia da Informação (PDTI)"
    ],
    [
      "1.3",
      "Gestão de serviços de TI; incidentes, problemas, mudanças e níveis de serviço"
    ],
    [
      "1.4",
      "Gestão de projetos e métodos ágeis; Scrum e Kanban"
    ],
    [
      "2.1",
      "Arquitetura de computadores; servidores físicos e virtuais"
    ],
    [
      "2.2",
      "Virtualização e computação em nuvem"
    ],
    [
      "2.3",
      "Sistemas operacionais Windows e Linux; administração e serviços essenciais"
    ],
    [
      "2.4",
      "Armazenamento, disponibilidade, desempenho, backup e recuperação"
    ],
    [
      "3.1",
      "Modelos OSI e TCP/IP"
    ],
    [
      "3.2",
      "IPv4 e IPv6; sub-redes; roteamento"
    ],
    [
      "3.3",
      "LAN, WLAN e WAN"
    ],
    [
      "3.4",
      "DNS, DHCP, HTTP/HTTPS e serviços de rede"
    ],
    [
      "3.5",
      "Equipamentos e monitoramento de redes"
    ],
    [
      "4.1",
      "Engenharia de software, levantamento e análise de requisitos"
    ],
    [
      "4.2",
      "Ciclo de vida, modelagem, testes, implantação, manutenção e documentação"
    ],
    [
      "4.3",
      "Programação orientada a objetos, APIs e integração entre sistemas"
    ],
    [
      "4.4",
      "Bancos relacionais, modelagem, SQL, transações, integridade e índices"
    ],
    [
      "5.1",
      "Confidencialidade, integridade, disponibilidade, autenticidade e não repúdio"
    ],
    [
      "5.2",
      "Identidades e controle de acesso"
    ],
    [
      "5.3",
      "Criptografia, certificados digitais e autenticação"
    ],
    [
      "5.4",
      "Vulnerabilidades, ameaças, códigos maliciosos e incidentes de segurança"
    ],
    [
      "5.5",
      "Firewall, endpoints, logs, monitoramento, continuidade e recuperação"
    ],
    [
      "6.1",
      "Planejamento de contratações de tecnologia"
    ],
    [
      "6.2",
      "Estudo Técnico Preliminar, Termo de Referência e especificação técnica"
    ],
    [
      "6.3",
      "Gestão e fiscalização de contratos de TI"
    ],
    [
      "6.4",
      "Lei 14.133/2021 nas contratações de tecnologia"
    ],
    [
      "7.1",
      "Lei 13.709/2018 (LGPD)"
    ],
    [
      "7.2",
      "Dados pessoais pelo Poder Público; segurança e governança de dados"
    ],
    [
      "7.3",
      "Lei 12.527/2011 (LAI)"
    ],
    [
      "7.4",
      "Lei 14.129/2021 (Governo Digital)"
    ]
  ]
}
# Matérias internas que COMPÕEM os 10 itens de conhecimentos específicos.
# Distribuição interna é didática; o edital NÃO distribui 10 questões por essas subáreas.
TI_SUBJECTS = [
    ("Governança e Gestão de TI", 2),
    ("Sistemas Operacionais e Virtualização", 1),
    ("Redes de Computadores", 2),
    ("Engenharia de Software", 1),
    ("Banco de Dados e SQL", 1),
    ("Segurança da Informação", 2),
    ("Legislação e Governo Digital", 1),
]
