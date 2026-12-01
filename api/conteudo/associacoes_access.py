"""Atividades interativas originais Birigui/ACCESS, não são questões oficiais."""
ACTIVITIES = [
  {
    "id": "p-conectivos",
    "area": "Português",
    "mode": "ligar",
    "title": "Conectivos e sentido",
    "prompt": "Ligue cada palavra à relação que expressa.",
    "pairs": [
      [
        "Embora",
        "Concessão: acontece apesar de outro fato"
      ],
      [
        "Portanto",
        "Conclusão"
      ],
      [
        "Porque",
        "Causa ou explicação"
      ],
      [
        "Entretanto",
        "Contraste ou oposição"
      ]
    ],
    "why": "Considere o contexto: 'embora' introduz concessão, 'portanto' conclusão, 'entretanto' oposição. 'Porque' pode ser causal ou explicativo conforme o período."
  },
  {
    "id": "p-sintaxe",
    "area": "Português",
    "mode": "ligar",
    "title": "Gramática sem decorar",
    "prompt": "Associe estruturas a seus efeitos.",
    "pairs": [
      [
        "Oração restritiva",
        "Seleciona referentes, em regra sem vírgulas"
      ],
      [
        "Oração explicativa",
        "Acrescenta comentário sobre grupo já identificado"
      ],
      [
        "Concordância verbal",
        "Flexão adequada do verbo em relação ao sujeito"
      ],
      [
        "Regência nominal",
        "Preposição pedida por nome ou adjetivo"
      ]
    ],
    "why": "A restritiva pode mudar quem pertence ao grupo; a explicativa acrescenta informação. Regência governa complementos, concordância trata flexão."
  },
  {
    "id": "p-interpretacao",
    "area": "Português",
    "mode": "ordem",
    "title": "Interpretação textual",
    "prompt": "Coloque em ordem as atitudes antes de marcar a alternativa.",
    "steps": [
      "Localizar tema, tese e interlocutor",
      "Encontrar passagem que sustenta a resposta",
      "Conferir conectivos e palavras como todos/alguns",
      "Eliminar alternativas que extrapolam o texto"
    ],
    "why": "Não troque 'alguns' por 'todos'. Uma inferência legítima precisa de apoio textual e respeitar as relações expressas."
  },
  {
    "id": "p-crase",
    "area": "Português",
    "mode": "ordem",
    "title": "Crase passo a passo",
    "prompt": "Como analisar o trecho 'favorável à implantação'?",
    "steps": [
      "Identificar que 'favorável' exige preposição a",
      "Verificar que 'implantação' admite artigo feminino a",
      "Conferir encontro da preposição com o artigo",
      "Marcar à quando a fusão está presente"
    ],
    "why": "O nome feminino sozinho não garante crase. Verifique a preposição e o artigo exigidos pelo contexto."
  },
  {
    "id": "p-inferencia",
    "area": "Português",
    "mode": "situacao",
    "title": "Caso: lendo um comunicado",
    "prompt": "'Todos enviaram documentos, mas alguns enviaram comprovante de residência'. Qual interpretação é válida?",
    "options": [
      "Todos entregaram comprovante.",
      "Ninguém entregou comprovante.",
      "Todos entregaram documentos; apenas parte é afirmada como portadora do comprovante.",
      "Os demais foram eliminados."
    ],
    "answer": 2,
    "why": "O conectivo introduz contraste e 'alguns' limita a segunda afirmação. Não é possível inferir eliminação nem que todos enviaram comprovante."
  },
  {
    "id": "p-analogia",
    "area": "Português",
    "mode": "analogia",
    "title": "Analogia de gramática",
    "prompt": "Oração restritiva está para delimitar o referente assim como explicativa está para:",
    "options": [
      "Acrescentar informação sobre referente identificado.",
      "Suprimir a necessidade de verbo.",
      "Transformar texto em voz passiva.",
      "Criar condição hipotética."
    ],
    "answer": 0,
    "why": "Restritiva seleciona; explicativa comenta. A pontuação pode modificar o alcance da afirmação."
  },
  {
    "id": "m-operacoes",
    "area": "Raciocínio e Matemática",
    "mode": "ligar",
    "title": "Reconheça o mecanismo",
    "prompt": "Associe estrutura à operação característica.",
    "pairs": [
      [
        "Progressão aritmética",
        "Somar razão constante"
      ],
      [
        "Progressão geométrica",
        "Multiplicar por razão constante"
      ],
      [
        "Regra de três",
        "Comparar grandezas proporcionais"
      ],
      [
        "Retirada sem reposição",
        "Multiplicar probabilidades condicionais"
      ]
    ],
    "why": "Percentuais sucessivos geralmente formam multiplicação por fatores, não soma de valores absolutos. Sem reposição o universo muda."
  },
  {
    "id": "m-formulas",
    "area": "Raciocínio e Matemática",
    "mode": "ligar",
    "title": "Qual fórmula usar?",
    "prompt": "Relacione fórmulas e conceitos.",
    "pairs": [
      [
        "Δy/Δx",
        "Inclinação da reta não vertical"
      ],
      [
        "−b/(2a)",
        "Abscissa do vértice, a diferente de zero"
      ],
      [
        "√(a²+b²)",
        "Hipotenusa de triângulo retângulo"
      ],
      [
        "|A∪B|=|A|+|B|−|A∩B|",
        "Inclusão-exclusão em conjuntos finitos"
      ]
    ],
    "why": "Fórmula só vale nas hipóteses pertinentes. Evite aplicar Pitágoras em triângulo que não é retângulo."
  },
  {
    "id": "m-inequacao",
    "area": "Raciocínio e Matemática",
    "mode": "ordem",
    "title": "Resolva x²−5x+6 < 0",
    "prompt": "Qual sequência leva ao intervalo-solução?",
    "steps": [
      "Fatorar: (x−2)(x−3)",
      "Encontrar raízes 2 e 3",
      "Testar sinal entre as raízes e fora delas",
      "Concluir 2<x<3, sem incluir os zeros"
    ],
    "why": "Como a parábola abre para cima, a expressão é negativa no intervalo entre as raízes, excluídas por desigualdade estrita."
  },
  {
    "id": "m-produtividade",
    "area": "Raciocínio e Matemática",
    "mode": "ordem",
    "title": "Produtividade e regra de três",
    "prompt": "Quatro servidores produzem 240 registros em três horas. Calcule para seis servidores em duas horas.",
    "steps": [
      "Obter servidor-horas do exemplo: 4×3=12",
      "Calcular taxa: 240÷12=20 por servidor-hora",
      "Obter servidor-horas novos: 6×2=12",
      "Encontrar nova produção: 12×20=240"
    ],
    "why": "Quantidade de pessoas e horas mudaram em sentidos opostos. O produto servidor-horas continuou igual."
  },
  {
    "id": "m-conjuntos",
    "area": "Raciocínio e Matemática",
    "mode": "situacao",
    "title": "Caso: inclusão-exclusão",
    "prompt": "Em 80 candidatos, 45 estudam Português, 35 Matemática e 20 ambas. Quantos não estudam nenhuma?",
    "options": [
      "0",
      "20",
      "40",
      "60"
    ],
    "answer": 1,
    "why": "União = 45+35−20=60; complemento entre os 80 candidatos = 20. Somar sem descontar interseção duplica pessoas."
  },
  {
    "id": "m-contrapositiva",
    "area": "Raciocínio e Matemática",
    "mode": "analogia",
    "title": "Analogia de lógica",
    "prompt": "A contrapositiva equivalente de 'Se P, então Q' é:",
    "options": [
      "Se Q, então P.",
      "Se não P, então não Q.",
      "Se não Q, então não P.",
      "P e não Q."
    ],
    "answer": 2,
    "why": "A contrapositiva inverte e nega os termos: ¬Q→¬P. A recíproca e a inversa não são equivalentes em geral."
  },
  {
    "id": "g-sustentabilidade",
    "area": "Conhecimentos Gerais",
    "mode": "ligar",
    "title": "Meio ambiente e energia",
    "prompt": "Ligue o conceito ao alcance correto.",
    "pairs": [
      [
        "Matriz elétrica",
        "Fontes usadas para gerar eletricidade"
      ],
      [
        "Matriz energética",
        "Fontes de energia para diversos usos da economia"
      ],
      [
        "Mitigação",
        "Redução de emissões e aumento de remoções"
      ],
      [
        "Adaptação",
        "Preparação para impactos climáticos"
      ]
    ],
    "why": "Eletricidade é parte da energia total. Alerta de inundação é adaptação; redução de emissão é mitigação."
  },
  {
    "id": "g-politica",
    "area": "Conhecimentos Gerais",
    "mode": "ligar",
    "title": "Federação e dados públicos",
    "prompt": "Associe termo ao sentido.",
    "pairs": [
      [
        "Censo",
        "Contagem populacional em data de referência"
      ],
      [
        "Estimativa anual",
        "Projeção populacional com metodologia própria"
      ],
      [
        "Autonomia municipal",
        "Autogoverno dentro das competências constitucionais"
      ],
      [
        "Soberania",
        "Atributo do Estado brasileiro no plano externo"
      ]
    ],
    "why": "Estatísticas exigem ano e método de cálculo. Município é ente autônomo da Federação, não Estado soberano isolado."
  },
  {
    "id": "g-noticias",
    "area": "Conhecimentos Gerais",
    "mode": "ordem",
    "title": "Cheque notícia de concurso",
    "prompt": "Uma mensagem anuncia cancelamento sem comprovação. O que fazer?",
    "steps": [
      "Identificar ato, data e afirmação específica",
      "Consultar site oficial da banca e do órgão",
      "Ler comunicados e retificações correspondentes",
      "Comparar e compartilhar só após confirmação"
    ],
    "why": "Logotipo em rede social não prova autenticidade. Data do fato e da publicação ajudam a detectar recirculação de notícias antigas."
  },
  {
    "id": "g-indicador",
    "area": "Conhecimentos Gerais",
    "mode": "ordem",
    "title": "Entenda uma porcentagem",
    "prompt": "Notícia diz que atendimentos cresceram 20%. Qual método de checagem?",
    "steps": [
      "Definir indicador e período",
      "Encontrar quantidades inicial e final comparáveis",
      "Calcular (final−inicial)/inicial ×100",
      "Conferir definições e comparar períodos equivalentes"
    ],
    "why": "Taxa depende de denominador e janela de medição. Aumento em pontos percentuais não é aumento percentual relativo."
  },
  {
    "id": "g-acesso",
    "area": "Conhecimentos Gerais",
    "mode": "situacao",
    "title": "Caso: inclusão digital",
    "prompt": "A prefeitura criou portal de serviços, mas manteve guichê para cidadãos sem internet. Qual interpretação faz sentido?",
    "options": [
      "Canal presencial é sempre ilegal.",
      "Página web resolve toda desigualdade digital.",
      "Internet pode ser exigida mesmo quando não há acesso.",
      "Transformação digital pode manter alternativas acessíveis."
    ],
    "answer": 3,
    "why": "Serviços públicos precisam considerar barreiras de acesso. O canal digital não elimina a necessidade de inclusão."
  },
  {
    "id": "g-organismos",
    "area": "Conhecimentos Gerais",
    "mode": "analogia",
    "title": "Analogia institucional",
    "prompt": "A OMS está para cooperação internacional em saúde como a autoridade monetária brasileira está para:",
    "options": [
      "Gestão de todas as escolas.",
      "Competências da política monetária nacional.",
      "Contratação de servidores de cada cidade.",
      "Aplicação obrigatória de provas públicas."
    ],
    "answer": 1,
    "why": "Distinguir o papel de cada instituição evita falsas atribuições. A OMS atua em saúde; autoridades monetárias possuem competências econômicas próprias."
  },
  {
    "id": "t-camadas",
    "area": "Conhecimentos Específicos - TI",
    "mode": "ligar",
    "title": "Como a rede entrega dados?",
    "prompt": "Associe protocolo ao papel principal.",
    "pairs": [
      [
        "HTTP",
        "Requisições e respostas da aplicação"
      ],
      [
        "TCP",
        "Transporte orientado a conexão"
      ],
      [
        "IP",
        "Endereçamento e roteamento de pacotes"
      ],
      [
        "Ethernet",
        "Tráfego de quadros no enlace local"
      ]
    ],
    "why": "Na origem, dados HTTP passam por TCP, IP e Ethernet conforme a pilha. Diagnóstico depende de separar cada função."
  },
  {
    "id": "t-atendimento",
    "area": "Conhecimentos Específicos - TI",
    "mode": "ligar",
    "title": "Incidente, problema ou mudança?",
    "prompt": "Ligue situação à prática correspondente.",
    "pairs": [
      [
        "Incidente",
        "Restabelecer serviço interrompido"
      ],
      [
        "Problema",
        "Investigar causa de falhas recorrentes"
      ],
      [
        "Mudança",
        "Implantar alteração controlada"
      ],
      [
        "Backup versionado",
        "Recuperar arquivos anteriores à exclusão"
      ]
    ],
    "why": "Restaurar serviço não comprova correção da causa. RAID não substitui histórico de backup."
  },
  {
    "id": "t-subrede",
    "area": "Conhecimentos Específicos - TI",
    "mode": "ordem",
    "title": "Rede IPv4 /27",
    "prompt": "Identifique rede de 192.168.50.78/27 em quatro passos.",
    "steps": [
      "Converter /27 em máscara 255.255.255.224",
      "Calcular tamanho do bloco: 256−224=32",
      "Localizar 78 dentro da faixa 64–95",
      "Identificar rede .64 e broadcast .95"
    ],
    "why": "Um /27 convencional possui 32 endereços por bloco. O host 78 está no bloco 64–95, com rede .64."
  },
  {
    "id": "t-contingencia",
    "area": "Conhecimentos Específicos - TI",
    "mode": "ordem",
    "title": "Sistema crítico indisponível",
    "prompt": "Qual sequência de resposta profissional a uma queda do sistema?",
    "steps": [
      "Confirmar escopo e registrar o incidente",
      "Acionar contingência aprovada e comunicar setores",
      "Restaurar e validar funções críticas com usuários",
      "Documentar causa, testes e prevenção"
    ],
    "why": "Contingência permite continuidade antes da solução definitiva. Não invente evidências de testes ou acionamentos."
  },
  {
    "id": "t-raid",
    "area": "Conhecimentos Específicos - TI",
    "mode": "situacao",
    "title": "Caso: dados apagados",
    "prompt": "Um servidor com RAID 5 perdeu pasta por exclusão acidental, sem falha de disco. Como restaurar arquivos de ontem?",
    "options": [
      "Restaurar cópia histórica válida de backup.",
      "Esperar RAID refazer paridade.",
      "Trocar cabo da rede.",
      "Desativar todas as permissões."
    ],
    "answer": 0,
    "why": "RAID protege contra algumas falhas de disco, não mantém versões após exclusões lógicas. Backups testados permitem recuperar histórico."
  },
  {
    "id": "t-identidade",
    "area": "Conhecimentos Específicos - TI",
    "mode": "analogia",
    "title": "Analogia de segurança",
    "prompt": "Autenticação está para verificar quem é o usuário assim como autorização está para:",
    "options": [
      "Aumentar a memória do servidor.",
      "Resolver nomes DNS.",
      "Definir recursos e operações que a identidade pode acessar.",
      "Criar snapshots automáticos."
    ],
    "answer": 2,
    "why": "Autenticação confirma identidade; autorização verifica permissões, inclusive por objeto. Login válido não autoriza ler qualquer registro."
  }
]
