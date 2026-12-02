"""Questões autorais: aprofundamento e atualidades verificadas em 02/12/2026."""
from .birigui_pratica_v1 import item
SOURCE = "Birigui — prática individual v7 (aprofundamento e atualidades)"
CASES = [
  [
    "Planejamento · PDTI/PDTIC e alinhamento estratégico",
    "Um PDTI tem 20 projetos sem responsáveis, critérios de prioridade nem indicadores. Qual mudança torna o plano gerenciável?",
    [
      [
        "Vincular demandas a objetivos, responsáveis, recursos, prazos e indicadores",
        "Permite priorizar, executar e monitorar entregas."
      ],
      [
        "Apenas listar modelos de computadores",
        "Inventário não substitui planejamento."
      ],
      [
        "Excluir todas as demandas não iniciadas",
        "Oculta necessidades sem avaliar prioridade."
      ],
      [
        "Definir orçamento igual para todos os projetos",
        "Não considera benefícios, riscos e dependências."
      ]
    ]
  ],
  [
    "Planejamento · PDTI/PDTIC e alinhamento estratégico",
    "O órgão precisa optar entre ampliar armazenamento e corrigir risco de indisponibilidade crítica. Qual critério é mais adequado?",
    [
      [
        "Avaliar impacto, urgência, risco, dependências e alinhamento às metas",
        "Prioridade deve refletir necessidade institucional e capacidade."
      ],
      [
        "Escolher sempre a compra mais barata",
        "Menor preço isolado não mede valor."
      ],
      [
        "Executar primeiro o projeto solicitado por último",
        "Ordem de chegada não mede impacto."
      ],
      [
        "Desconsiderar riscos técnicos",
        "Riscos são relevantes à decisão."
      ]
    ]
  ],
  [
    "Serviços · systemd, journalctl e diagnósticos Linux",
    "Um serviço Linux gerenciado por systemd falha ao iniciar. Qual comando consulta os registros da unidade exemplo.service?",
    [
      [
        "journalctl -u exemplo.service",
        "O filtro -u seleciona registros da unidade."
      ],
      [
        "chmod 777 exemplo.service",
        "Altera permissões, não consulta logs."
      ],
      [
        "df -h",
        "Mostra uso de sistemas de arquivos."
      ],
      [
        "ip route",
        "Exibe rotas IP."
      ]
    ]
  ],
  [
    "Serviços · systemd, journalctl e diagnósticos Linux",
    "Um administrador executa systemctl enable exemplo.service. Qual efeito esperado?",
    [
      [
        "Configura ativação automática conforme a seção de instalação da unidade",
        "Enable configura vínculos para ativação futura; não necessariamente inicia agora."
      ],
      [
        "Inicia sempre imediatamente o serviço",
        "Isso exige start ou enable --now."
      ],
      [
        "Apaga os registros antigos",
        "Não é função de enable."
      ],
      [
        "Reinicia o computador",
        "Não implica reinicialização."
      ]
    ]
  ],
  [
    "Aplicações · SQL Injection, XSS e validação contextual",
    "Uma busca recebe texto de usuário e concatena esse texto à instrução SQL. Qual é o controle principal para separar código de dados?",
    [
      [
        "Consultas parametrizadas com parâmetros vinculados",
        "O valor não é interpretado como parte da sintaxe SQL."
      ],
      [
        "Aumentar a capacidade do banco",
        "Não elimina injeção."
      ],
      [
        "Aplicar somente CSS na página",
        "CSS não controla interpretação SQL."
      ],
      [
        "Esconder a mensagem de erro como única proteção",
        "Não impede a execução indevida."
      ]
    ]
  ],
  [
    "Aplicações · SQL Injection, XSS e validação contextual",
    "Uma aplicação exibe comentários de usuários em HTML. Qual prática reduz XSS quando a intenção é apresentar apenas texto?",
    [
      [
        "Codificação de saída adequada ao contexto HTML",
        "O navegador interpreta o conteúdo como texto, não marcação executável."
      ],
      [
        "Concatenar diretamente HTML recebido",
        "Pode interpretar conteúdo ativo."
      ],
      [
        "Apenas usar HTTPS",
        "TLS protege transporte, não neutraliza conteúdo."
      ],
      [
        "Trocar o banco relacional por arquivos",
        "O risco depende da renderização."
      ]
    ]
  ],
  [
    "Modelagem · Dependências funcionais e normalização 1FN/2FN/3FN",
    "Uma tabela de itens de pedido tem chave (pedido_id, produto_id), mas armazena nome_produto que depende apenas de produto_id. Qual problema aparece?",
    [
      [
        "Dependência parcial de atributo não-chave",
        "Viola a condição da segunda forma normal quando depende de parte da chave candidata."
      ],
      [
        "Dependência exclusivamente transitiva da chave inteira",
        "O exemplo é dependência de parte da chave."
      ],
      [
        "Ausência de qualquer dependência funcional",
        "produto_id determina nome_produto."
      ],
      [
        "Necessidade obrigatória de remover a chave",
        "A decomposição pode preservar chaves e relacionamentos."
      ]
    ]
  ],
  [
    "Modelagem · Dependências funcionais e normalização 1FN/2FN/3FN",
    "Em uma tabela com chave servidor_id, cada departamento_id determina departamento_nome. Qual decomposição reduz a anomalia de atualização?",
    [
      [
        "Separar departamento_id e departamento_nome em tabela de departamentos",
        "Mantém a descrição em relação própria e referencia o identificador."
      ],
      [
        "Repetir departamento_nome em mais colunas",
        "Amplia redundância."
      ],
      [
        "Excluir todos os identificadores",
        "Prejudica vínculos."
      ],
      [
        "Apenas ordenar a tabela pelo nome",
        "Ordenação não elimina dependências."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Energia: matriz elétrica e matriz energética",
    "Em 27/11/2026 o MME noticiou pico de demanda elétrica de 108,2 GW em 25/11. O que representa a unidade GW nesse contexto?",
    [
      [
        "Potência demandada em determinado instante",
        "GW mede potência, não energia acumulada."
      ],
      [
        "Energia consumida durante todo o mês",
        "Energia seria expressa, por exemplo, em GWh."
      ],
      [
        "Percentual de fontes renováveis",
        "GW não é porcentagem."
      ],
      [
        "Tarifa média em reais por kWh",
        "Não mede preço."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Energia: matriz elétrica e matriz energética",
    "O registro de 108,2 GW de demanda elétrica noticiado em novembro de 2026 permite concluir diretamente que:",
    [
      [
        "O sistema registrou aquele nível de demanda no momento informado",
        "É uma observação de potência no tempo."
      ],
      [
        "Toda energia foi gerada por fonte solar",
        "O pico não demonstra composição da geração."
      ],
      [
        "A demanda permaneceu constante por 24 horas",
        "Um pico não descreve a curva diária."
      ],
      [
        "Todos os estados consumiram igualmente",
        "O agregado não revela distribuição territorial."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Tecnologia: cibersegurança e cidadania",
    "O evento Brasil Ciberseguro 2026, aberto em Brasília em 25/11, foi promovido por qual órgão federal?",
    [
      [
        "Gabinete de Segurança Institucional (GSI)",
        "A notícia oficial identifica o GSI como promotor."
      ],
      [
        "IBGE",
        "É instituição de estatística."
      ],
      [
        "Inep",
        "Atua em pesquisas e avaliações educacionais."
      ],
      [
        "Banco Central como organizador exclusivo",
        "A publicação identifica o GSI."
      ]
    ]
  ],
  [
    "ACCESS 2027: Atualidades · Tecnologia: cibersegurança e cidadania",
    "O Brasil Ciberseguro 2026 discutiu resiliência e soberania digital. Qual medida institucional corresponde à ideia de resiliência?",
    [
      [
        "Preparar resposta a incidentes e testar a recuperação de serviços",
        "Resiliência envolve suportar perturbações e recuperar funções."
      ],
      [
        "Afirmar que incidentes nunca ocorrerão",
        "Não é garantia realista."
      ],
      [
        "Eliminar registros de auditoria",
        "Dificulta investigação e recuperação."
      ],
      [
        "Substituir todos os controles por uma senha compartilhada",
        "Reduz responsabilização e segurança."
      ]
    ]
  ]
]
NOTES = [
  [
    "Planejamento · PDTI/PDTIC e alinhamento estratégico",
    "",
    "### Caso resolvido: priorização sob orçamento limitado\nConsidere três demandas: renovar uma impressora, restaurar redundância de um serviço crítico e implantar um sistema novo. Comece pelos objetivos do órgão; registre impacto, probabilidade de falha, custo, dependências e prazo. Atribua responsáveis e indicadores (por exemplo, indisponibilidade mensal). A decisão precisa ser rastreável: o risco crítico pode justificar prioridade mesmo sem menor custo. Revise o plano em ciclos e acompanhe desvios. PDTI não é lista de compras; orçamento, inventário e gestão de riscos são insumos."
  ],
  [
    "Serviços · systemd, journalctl e diagnósticos Linux",
    "",
    "### Oficina: serviço não inicia\nPrimeiro consulte `systemctl status exemplo.service`; depois leia `journalctl -u exemplo.service -b` para limitar ao boot atual. Confira configuração, dependências, usuário do serviço e portas. `start` inicia agora, `stop` interrompe, `restart` reinicia, `enable` configura ativação futura, `disable` remove essa configuração, e `daemon-reload` relê definições de unidades. Não confunda daemon-reload com reinício do processo. Em produção, preserve evidências e avalie impacto antes de alterar."
  ],
  [
    "Aplicações · SQL Injection, XSS e validação contextual",
    "",
    "### Oficina: duas fronteiras de interpretação\nDados de entrada podem cruzar contextos diferentes. Para SQL use parâmetros vinculados; para HTML use codificação de saída apropriada ao contexto (texto, atributo, URL etc.). Se HTML rico for necessário, use sanitização confiável e regras de conteúdo. Validação de entrada é defesa adicional, não substitui separação código/dados nem codificação contextual. HTTPS protege transporte e não corrige injeção no servidor ou conteúdo ativo no navegador."
  ],
  [
    "Modelagem · Dependências funcionais e normalização 1FN/2FN/3FN",
    "",
    "### Caso resolvido: pedidos\nUma relação ItemPedido(pedido_id, produto_id, quantidade, nome_produto) tem chave composta (pedido_id, produto_id). Se produto_id determina nome_produto, existe dependência parcial. Separe Produto(produto_id, nome_produto) e ItemPedido(pedido_id, produto_id, quantidade). Use chave estrangeira para manter o vínculo. Se uma relação Servidor armazena departamento_id e departamento_nome e o primeiro determina o segundo, a descrição pode depender transitivamente da chave. Separe Departamento. Normalização reduz anomalias de inserção, exclusão e atualização; índices são um tema diferente."
  ],
  [
    "ACCESS 2027: Atualidades · Energia: matriz elétrica e matriz energética",
    "https://www.gov.br/mme/pt-br/assuntos/noticias/novembro-26/brasil-bate-tres-recordes-consecutivos-de-demanda-de-energia-eletrica-e-chega-a-108-2-gw",
    "Atualidades verificadas em 02/12/2026: o MME publicou em 27/11 o registro de 108,2 GW de demanda em 25/11, com dados do ONS. Potência (GW) não é energia (GWh): se hipoteticamente 100 GW fossem mantidos por duas horas, seriam 200 GWh. Um pico não identifica a composição da matriz, nem o consumo mensal. Memorize a data e interprete o indicador."
  ],
  [
    "ACCESS 2027: Atualidades · Tecnologia: cibersegurança e cidadania",
    "https://www.gov.br/gsi/pt-br/centrais-de-conteudo/noticias/2026/gsi-promove-brasil-ciberseguro-2026-e-celebra-duas-decadas-de-atuacao-em-seguranca-da-informacao-e-cibernetica",
    "Atualidades verificadas em 02/12/2026: o GSI abriu o Brasil Ciberseguro 2026 em Brasília em 25/11, com debates nos dias 25 e 26. O evento aproximou governo, empresas, academia e organismos internacionais. Resiliência digital envolve prevenção, resposta e recuperação; soberania digital envolve capacidade de governar infraestrutura e dados. Um evento de debate não equivale automaticamente à publicação de norma obrigatória."
  ]
]
def build():
    out=[]
    for title, statement, pairs in CASES:
        title,q=item(title,statement,pairs,23000+len(out))
        q["source"]=SOURCE
        out.append((title,q))
    assert len({q["statement"] for _,q in out})==len(out)
    return out
