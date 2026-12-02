"""Prática V30 (V65): questões autorais para 36 tópicos com baixa oferta.
Referências normativas: Lei 14.133/2021 arts. 28 e 33; LGPD art. 18, III;
Lei 14.129/2021; Constituição art. 37; NIST CSF 2.0.
Não são questões oficiais da ACCESS.
"""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v30 (reforço de tópicos prioritários)"
CASES=[
  [
    "Segurança SQL e permissões",
    "Uma conta de relatórios precisa consultar somente uma visão que oculta dados pessoais. Qual concessão segue menor privilégio?",
    [
      [
        "SELECT na visão, sem conceder acesso direto às tabelas",
        "Limita a leitura ao objeto necessário."
      ],
      [
        "ALL PRIVILEGES no banco",
        "Concede capacidades além da consulta."
      ],
      [
        "UPDATE nas tabelas de origem",
        "Permite alterar dados, não atende à necessidade de leitura."
      ],
      [
        "Permissão de superusuário",
        "Contorna diversas restrições e amplia risco."
      ]
    ]
  ],
  [
    "Transações ACID e isolamento",
    "Uma transferência debita uma conta e falha antes de creditar a outra; ambas as operações integram a mesma transação. Qual propriedade exige que o débito não permaneça isoladamente?",
    [
      [
        "Atomicidade",
        "A transação confirma todas as operações ou nenhuma."
      ],
      [
        "Durabilidade",
        "Trata permanência de alterações confirmadas."
      ],
      [
        "Isolamento",
        "Disciplina interferências entre transações concorrentes."
      ],
      [
        "Disponibilidade",
        "Trata acesso ao serviço, não indivisibilidade da transação."
      ]
    ]
  ],
  [
    "Índices e planos de execução",
    "Uma consulta retorna 95% das linhas de uma tabela grande. Por que um plano pode preferir varredura sequencial a um índice?",
    [
      [
        "A leitura de quase toda a tabela pode custar menos que muitos acessos via índice",
        "A seletividade e o custo estimado influenciam o plano."
      ],
      [
        "Índices só funcionam em tabelas vazias",
        "Índices são usados também em tabelas populadas."
      ],
      [
        "SELECT nunca usa índices",
        "Consultas SELECT frequentemente usam índices."
      ],
      [
        "A existência do índice obriga seu uso",
        "O otimizador pode escolher outro plano."
      ]
    ]
  ],
  [
    "Testes, Git, CI/CD e qualidade (aprofundamento)",
    "Uma mudança passa pelos testes locais, mas falha na integração contínua porque depende de arquivo não versionado. Qual solução previne recorrência?",
    [
      [
        "Tornar a construção reproduzível, declarar dependências e versionar arquivos necessários não secretos",
        "A CI deve poder construir o projeto em ambiente limpo."
      ],
      [
        "Desativar testes de integração",
        "Oculta o problema sem tornar a construção reproduzível."
      ],
      [
        "Versionar credenciais reais",
        "Expõe segredos e não é necessário para declarar dependências."
      ],
      [
        "Executar a CI apenas no computador original",
        "Mantém a dependência do ambiente particular."
      ]
    ]
  ],
  [
    "Testes: unidade, integração e aceitação",
    "Um teste verifica se uma API grava dados no banco real de testes e os recupera corretamente. Qual classificação é mais adequada?",
    [
      [
        "Teste de integração",
        "Exercita a interação entre componentes distintos."
      ],
      [
        "Teste unitário isolado",
        "A dependência real do banco caracteriza integração."
      ],
      [
        "Teste de aceitação necessariamente",
        "Não foi indicada validação por critérios de negócio ou usuário."
      ],
      [
        "Análise estática",
        "Há execução do sistema, não somente inspeção de código."
      ]
    ]
  ],
  [
    "UML e modelagem",
    "Para representar a troca ordenada de mensagens entre aplicação, API e banco ao cadastrar um usuário, qual diagrama UML é mais adequado?",
    [
      [
        "Diagrama de sequência",
        "Representa interações e sua ordem temporal."
      ],
      [
        "Diagrama de classes",
        "Descreve estrutura estática e relações entre classes."
      ],
      [
        "Diagrama de implantação",
        "Representa distribuição de artefatos e nós."
      ],
      [
        "Diagrama de pacotes",
        "Organiza elementos em agrupamentos."
      ]
    ]
  ],
  [
    "Oficina: Priorização de TI com risco, custo e responsabilidade",
    "Dois projetos têm custo semelhante. Um reduz risco de interrupção crítica e o outro melhora apenas a aparência de uma tela. Qual decisão melhor fundamenta a prioridade?",
    [
      [
        "Comparar impacto, probabilidade, dependências e benefício institucional documentados",
        "A priorização deve ser justificável por critérios de valor e risco."
      ],
      [
        "Escolher o projeto de nome mais curto",
        "Nome não mede resultado."
      ],
      [
        "Escolher sempre o visualmente mais atraente",
        "A aparência não determina criticidade."
      ],
      [
        "Ignorar dependências entre projetos",
        "Dependências podem alterar viabilidade e ordem de execução."
      ]
    ]
  ],
  [
    "PDTI e governança",
    "Um PDTI registra uma meta de disponibilidade, mas ninguém acompanha o indicador. Qual ação fecha a lacuna de governança?",
    [
      [
        "Definir responsáveis, periodicidade de monitoramento e revisão das metas",
        "Direcionamento precisa de acompanhamento e prestação de contas."
      ],
      [
        "Eliminar indicadores do plano",
        "Remove a capacidade de acompanhar resultado."
      ],
      [
        "Comprar equipamentos sem diagnóstico",
        "Aquisição não substitui controle de objetivos."
      ],
      [
        "Trocar o título do documento",
        "A mudança nominal não cria responsabilização."
      ]
    ]
  ],
  [
    "PDTI e planejamento estratégico",
    "Um órgão pretende digitalizar todos os serviços, mas não dispõe de recursos para executar tudo no mesmo ano. Como o PDTI deve organizar a iniciativa?",
    [
      [
        "Priorizar entregas por valor, risco, capacidade e dependências, com metas e prazos",
        "O planejamento transforma objetivos institucionais em ações factíveis."
      ],
      [
        "Registrar somente a lista de fornecedores",
        "Não estabelece objetivos ou ordem de implementação."
      ],
      [
        "Excluir a estimativa de recursos",
        "Compromete a viabilidade das metas."
      ],
      [
        "Definir todas as entregas como igualmente urgentes",
        "Não resolve a restrição de capacidade."
      ]
    ]
  ],
  [
    "Projetos · PMBOK, EAP, cronograma e risco",
    "Um gerente de projeto divide a entrega de um portal em componentes menores até pacotes de trabalho. Qual instrumento está sendo elaborado?",
    [
      [
        "Estrutura Analítica do Projeto (EAP)",
        "Decompõe hierarquicamente o escopo das entregas."
      ],
      [
        "Registro de incidentes",
        "Registra interrupções ou ocorrências de serviço."
      ],
      [
        "Matriz de permissões",
        "Define acessos, não decomposição do escopo."
      ],
      [
        "Cronograma exclusivamente",
        "O cronograma organiza atividades e datas; a EAP estrutura escopo."
      ]
    ]
  ],
  [
    "Segurança por design e gestão de terceiros",
    "Um prestador precisa acessar um servidor durante duas horas para manutenção. Qual desenho de acesso reduz exposição?",
    [
      [
        "Credencial individual com privilégio mínimo, prazo de expiração e registro de atividades",
        "Limita duração, escopo e permite responsabilização."
      ],
      [
        "Conta administrativa compartilhada permanente",
        "Aumenta exposição e dificulta atribuição."
      ],
      [
        "Acesso irrestrito à rede por conveniência",
        "Amplia alcance sem necessidade."
      ],
      [
        "Desabilitar registros durante a manutenção",
        "Prejudica auditoria e investigação."
      ]
    ]
  ],
  [
    "Ágil, Scrum, Kanban e métricas de entrega (aprofundamento)",
    "Uma equipe Kanban inicia continuamente novas tarefas, mas quase nenhuma termina. Qual intervenção atua diretamente sobre esse padrão?",
    [
      [
        "Limitar trabalho em progresso e investigar gargalos de fluxo",
        "Reduz acúmulo e favorece conclusão."
      ],
      [
        "Aumentar indefinidamente o número de tarefas abertas",
        "Amplia filas e dispersão."
      ],
      [
        "Medir apenas quantidade de tarefas iniciadas",
        "Não mede entrega ou tempo de fluxo."
      ],
      [
        "Ocultar itens bloqueados",
        "Dificulta identificar restrições."
      ]
    ]
  ],
  [
    "Licitações: modalidades e julgamento",
    "Qual opção distingue corretamente modalidade de licitação e critério de julgamento?",
    [
      [
        "Concorrência é modalidade; técnica e preço é critério",
        "A Lei 14.133 separa as categorias nos arts. 28 e 33."
      ],
      [
        "Menor preço é modalidade; leilão é critério",
        "As categorias estão invertidas."
      ],
      [
        "Pregão é critério; concurso é método de pagamento",
        "Pregão e concurso são modalidades."
      ],
      [
        "Diálogo competitivo é critério de julgamento",
        "Diálogo competitivo é modalidade."
      ]
    ]
  ],
  [
    "Proteção de dados · LGPD: direitos, retenção e eliminação",
    "Um titular pede correção de endereço incorreto em cadastro mantido pelo controlador. Qual resposta corresponde ao direito previsto na LGPD?",
    [
      [
        "Receber e tratar o pedido de correção, observando identificação e regras aplicáveis",
        "O art. 18, III, prevê correção de dados incompletos, inexatos ou desatualizados."
      ],
      [
        "Recusar porque todo cadastro é imutável",
        "A lei prevê expressamente correção."
      ],
      [
        "Publicar o endereço para comprovar a correção",
        "Divulgação desnecessária expõe dado pessoal."
      ],
      [
        "Apagar todos os dados de terceiros",
        "O pedido diz respeito aos dados do titular."
      ]
    ]
  ],
  [
    "Transparência · Governo Digital: simplificação e acesso",
    "Um serviço digital solicita repetidamente informação já disponível e utilizável legalmente em outro órgão. Qual melhoria é coerente com governo digital?",
    [
      [
        "Avaliar interoperabilidade segura e eliminar exigência redundante quando cabível",
        "Simplificação deve respeitar finalidade e proteção de dados."
      ],
      [
        "Obrigar o cidadão a imprimir novamente a informação",
        "Aumenta etapas sem benefício demonstrado."
      ],
      [
        "Liberar acesso público indiscriminado às bases",
        "Interoperabilidade não significa acesso irrestrito."
      ],
      [
        "Excluir todos os canais de atendimento sem avaliar acessibilidade",
        "Pode criar barreiras para usuários."
      ]
    ]
  ],
  [
    "Ética, impessoalidade e princípios administrativos",
    "Um servidor prioriza solicitação de conhecido sem critério previsto, deixando outras na fila. Qual princípio constitucional é diretamente afetado pelo favorecimento?",
    [
      [
        "Impessoalidade",
        "A atuação administrativa deve evitar favorecimento pessoal indevido."
      ],
      [
        "Publicidade, exclusivamente",
        "Transparência não é o núcleo do favorecimento narrado."
      ],
      [
        "Eficiência, exclusivamente",
        "Pode haver impacto de eficiência, mas o favorecimento aponta diretamente à impessoalidade."
      ],
      [
        "Autonomia privada",
        "Não é um dos princípios expressos no caput do art. 37."
      ]
    ]
  ],
  [
    "Morfologia · Pronomes: referência, tratamento e colocação",
    "Em 'A analista encontrou o relatório e o encaminhou', a segunda ocorrência de 'o' exerce que função?",
    [
      [
        "Pronome pessoal oblíquo retomando relatório",
        "Substitui o objeto direto de encaminhou."
      ],
      [
        "Artigo definido antes de substantivo",
        "Não acompanha substantivo nessa ocorrência."
      ],
      [
        "Pronome possessivo",
        "Não indica relação de posse."
      ],
      [
        "Conjunção coordenativa",
        "Não liga orações como conectivo."
      ]
    ]
  ],
  [
    "Oficina: Clareza, correção e precisão em parecer técnico",
    "Qual redação diferencia de modo claro observação e hipótese?",
    [
      [
        "Os logs registraram falhas de conexão; a origem ainda está em investigação.",
        "O fato registrado é separado da causa ainda não comprovada."
      ],
      [
        "Os logs provaram definitivamente qualquer causa possível.",
        "A formulação é contraditória e absoluta."
      ],
      [
        "Houveram falhas e tudo está perfeito para sempre.",
        "Há erro de concordância e promessa sem evidência."
      ],
      [
        "A causa é certa porque ainda não foi verificada.",
        "A conclusão não decorre da premissa."
      ]
    ]
  ],
  [
    "Oficina: Reescrita de enunciados preservando sentido",
    "Qual reescrita mantém o sentido de 'Somente os usuários autorizados podem alterar o cadastro'?",
    [
      [
        "A autorização é condição necessária para alterar o cadastro.",
        "Somente restringe a permissão ao grupo autorizado."
      ],
      [
        "Todos os autorizados necessariamente alteram o cadastro.",
        "A permissão não implica realização da ação."
      ],
      [
        "Qualquer usuário pode alterar o cadastro.",
        "Elimina a restrição original."
      ],
      [
        "A autorização é dispensável para alterar o cadastro.",
        "Contradiz a condição expressa."
      ]
    ]
  ],
  [
    "Ortografia e acentuação",
    "Em qual par as duas palavras são acentuadas pela regra geral das proparoxítonas?",
    [
      [
        "Público e técnico",
        "PÚ-bli-co e TÉC-ni-co têm tonicidade antepenúltima."
      ],
      [
        "Café e avó",
        "São oxítonas."
      ],
      [
        "Fácil e útil",
        "São paroxítonas."
      ],
      [
        "Herói e chapéu",
        "São oxítonas com ditongo aberto."
      ]
    ]
  ],
  [
    "Pontuação: orações e restrições",
    "Em 'Os arquivos que estavam corrompidos foram removidos', que efeito teria isolar 'que estavam corrompidos' por vírgulas?",
    [
      [
        "A oração passaria a ser explicativa, atribuindo a condição ao conjunto referido",
        "A pontuação altera o alcance da informação."
      ],
      [
        "A oração se tornaria uma pergunta direta",
        "Não há estrutura interrogativa."
      ],
      [
        "O verbo perderia obrigatoriamente o sujeito",
        "O sujeito continuaria presente."
      ],
      [
        "O sentido seria necessariamente idêntico",
        "Restrição e explicação não têm o mesmo alcance."
      ]
    ]
  ],
  [
    "Pontuação: sujeito e predicado",
    "Qual frase emprega vírgulas adequadamente para intercalar uma expressão explicativa?",
    [
      [
        "O sistema, segundo a equipe, voltou a funcionar.",
        "Segundo a equipe é expressão intercalada entre vírgulas."
      ],
      [
        "O sistema, voltou a funcionar.",
        "A vírgula separa sujeito do predicado sem intercalação."
      ],
      [
        "O, sistema voltou a funcionar.",
        "Separa artigo e substantivo."
      ],
      [
        "O sistema voltou, a funcionar.",
        "Interrompe indevidamente a construção verbal."
      ]
    ]
  ],
  [
    "Semântica: denotação e conotação",
    "Em 'A notícia caiu como uma bomba na reunião', que recurso expressivo é marcado por 'como'?",
    [
      [
        "Comparação",
        "A semelhança figurada é explicitada pelo conectivo."
      ],
      [
        "Denotação estrita",
        "Não se afirma queda literal de explosivo."
      ],
      [
        "Pleonasmo",
        "Não há repetição redundante de significado."
      ],
      [
        "Eufemismo necessariamente",
        "A imagem intensifica o impacto, não necessariamente suaviza."
      ]
    ]
  ],
  [
    "Sintaxe: oração e funções",
    "Na frase 'A equipe entregou o relatório ao diretor', qual função exerce 'ao diretor'?",
    [
      [
        "Objeto indireto",
        "Completa o verbo entregar com preposição, indicando destinatário."
      ],
      [
        "Sujeito",
        "O sujeito é a equipe."
      ],
      [
        "Objeto direto",
        "O objeto direto é o relatório."
      ],
      [
        "Vocativo",
        "Não há chamamento direto."
      ]
    ]
  ],
  [
    "Proposições e implicação",
    "A proposição 'Se a senha é válida, então o acesso é permitido' é falsa em qual cenário?",
    [
      [
        "Senha válida e acesso não permitido",
        "Antecedente verdadeiro e consequente falso tornam a condicional falsa."
      ],
      [
        "Senha inválida e acesso não permitido",
        "Antecedente falso torna a condicional material verdadeira."
      ],
      [
        "Senha inválida e acesso permitido",
        "Esse caso não viola a implicação material."
      ],
      [
        "Senha válida e acesso permitido",
        "Ambos verdadeiros satisfazem a condicional."
      ]
    ]
  ],
  [
    "Proposições, implicação e equivalências (aprofundamento)",
    "Qual expressão é equivalente a ¬(P ∧ Q)?",
    [
      [
        "¬P ∨ ¬Q",
        "Pela lei de De Morgan, negam-se os termos e troca-se a conjunção por disjunção."
      ],
      [
        "¬P ∧ ¬Q",
        "Exige que ambos sejam falsos, condição mais forte."
      ],
      [
        "P ∨ Q",
        "Não nega os termos."
      ],
      [
        "P ↔ Q",
        "Compara os valores lógicos e não representa a negação pedida."
      ]
    ]
  ],
  [
    "Quantificadores e negação",
    "Qual é a negação de 'Existe um candidato que acertou todas as questões'?",
    [
      [
        "Todo candidato deixou de acertar pelo menos uma questão",
        "Nega-se o existencial e a propriedade universal interna."
      ],
      [
        "Todos os candidatos acertaram todas as questões",
        "Mantém a propriedade afirmada e generaliza."
      ],
      [
        "Nenhum candidato acertou questão alguma",
        "É mais forte que a negação; basta errar ao menos uma."
      ],
      [
        "Existe um candidato que errou uma questão",
        "Não exclui que outro candidato tenha acertado todas."
      ]
    ]
  ],
  [
    "Regra de três e taxas",
    "Uma equipe de 5 técnicos conclui 120 verificações em 4 horas. Com produtividade constante, quantas verificações 10 técnicos concluem em 3 horas?",
    [
      [
        "180",
        "120×(10/5)×(3/4)=180."
      ],
      [
        "240",
        "Considera apenas o dobro de técnicos e ignora redução do tempo."
      ],
      [
        "90",
        "Considera apenas a redução do tempo."
      ],
      [
        "160",
        "Não corresponde aos dois fatores de proporcionalidade."
      ]
    ]
  ],
  [
    "Tabelas-verdade e conectivos",
    "Com P verdadeiro, Q falso e R verdadeiro, qual valor de (P ∧ Q) ∨ R?",
    [
      [
        "Verdadeiro",
        "P∧Q é falso; falso ou verdadeiro é verdadeiro."
      ],
      [
        "Falso",
        "Ignora que R satisfaz a disjunção."
      ],
      [
        "Indeterminado",
        "Todos os valores dos operandos foram fornecidos."
      ],
      [
        "Depende de P ser falso",
        "A expressão é verdadeira sempre que R é verdadeiro."
      ]
    ]
  ],
  [
    "PKI, certificados e TLS",
    "Um navegador recebe certificado válido para exemplo.net quando acessa portal.exemplo.org. Mesmo com cadeia confiável e prazo vigente, qual verificação falha?",
    [
      [
        "Correspondência da identidade do servidor com o nome solicitado",
        "A confiança na cadeia não substitui a verificação do nome."
      ],
      [
        "Disponibilidade de endereço IPv4 necessariamente",
        "O erro não estabelece falha de endereçamento."
      ],
      [
        "Comprimento de chave de todos os certificados necessariamente",
        "Não foi indicada inadequação de algoritmo ou tamanho."
      ],
      [
        "Confidencialidade dos arquivos armazenados no servidor",
        "A identidade TLS não verifica conteúdo de disco."
      ]
    ]
  ],
  [
    "Resposta a incidentes e evidências",
    "Durante investigação de incidente, um analista exporta logs e registra horário, origem, responsável e hash da cópia. Qual benefício principal?",
    [
      [
        "Rastreabilidade e verificação de integridade da evidência",
        "O registro permite conferir origem e alterações posteriores."
      ],
      [
        "Garantia de que todo conteúdo original é verdadeiro",
        "Hash não comprova veracidade do fato registrado."
      ],
      [
        "Eliminação da necessidade de análise",
        "Preservação não substitui interpretação."
      ],
      [
        "Dispensa de controle de acesso à evidência",
        "A cópia também precisa de proteção."
      ]
    ]
  ],
  [
    "Risco, controles e NIST CSF 2.0 (aprofundamento)",
    "No NIST CSF 2.0, qual função está mais diretamente ligada à estratégia de risco, responsabilidades e supervisão?",
    [
      [
        "Govern",
        "Estabelece e monitora estratégia, expectativas e políticas de risco cibernético."
      ],
      [
        "Detect",
        "Busca identificar possíveis ataques e anomalias."
      ],
      [
        "Recover",
        "Trata restauração de operações após incidentes."
      ],
      [
        "Protect",
        "Abrange salvaguardas para gerenciar riscos."
      ]
    ]
  ],
  [
    "RAID, snapshots e backups",
    "Um servidor usa RAID 1 e snapshot no mesmo armazenamento. Um incêndio destrói ambos os discos. Qual controle teria maior utilidade para recuperar dados?",
    [
      [
        "Backup independente em outro local, com restauração testada",
        "Reduz dependência do mesmo domínio de falha."
      ],
      [
        "Adicionar snapshot no mesmo conjunto de discos",
        "Continua exposto ao mesmo desastre físico."
      ],
      [
        "Aumentar a capacidade do RAID 1 local",
        "Capacidade não cria separação geográfica."
      ],
      [
        "Desativar alertas do armazenamento",
        "Prejudica monitoramento e não cria cópia."
      ]
    ]
  ],
  [
    "Virtualização e hipervisores",
    "Um host executa quatro VMs e uma delas reinicia por atualização do sistema convidado. Em condições normais, qual efeito se espera nas demais VMs?",
    [
      [
        "Continuam em execução, salvo dependências ou falhas compartilhadas",
        "O isolamento de máquinas virtuais permite reinício individual."
      ],
      [
        "Todas reiniciam obrigatoriamente",
        "Reiniciar um convidado não exige reiniciar o host."
      ],
      [
        "Perdem necessariamente os discos virtuais",
        "Reinício não implica remoção de armazenamento."
      ],
      [
        "Deixam de usar o hipervisor",
        "O hipervisor permanece gerenciando os convidados."
      ]
    ]
  ],
  [
    "Virtualização, contêineres e RAID",
    "Uma aplicação em contêiner Linux precisa executar um kernel diferente daquele disponível no host de execução. Qual abordagem fornece kernel convidado independente?",
    [
      [
        "Máquina virtual com sistema operacional convidado apropriado",
        "A VM virtualiza hardware e pode executar seu próprio kernel."
      ],
      [
        "Outro contêiner no mesmo kernel sem virtualização adicional",
        "Contêineres comuns compartilham o kernel do host de execução."
      ],
      [
        "Volume Docker adicional",
        "Volume fornece armazenamento, não kernel."
      ],
      [
        "RAID de maior capacidade",
        "RAID organiza armazenamento, não ambiente de execução."
      ]
    ]
  ],
  [
    "Virtualização, contêineres, RAID e backups (aprofundamento)",
    "Um banco em Docker guarda dados apenas na camada gravável do contêiner. Qual mudança protege os dados na recriação planejada?",
    [
      [
        "Migrar os dados para volume persistente e manter backup independente testado",
        "Volume desacopla persistência da vida do contêiner; backup cobre outras perdas."
      ],
      [
        "Trocar apenas o nome da imagem",
        "Nome não preserva a camada de dados removida."
      ],
      [
        "Usar somente EXPOSE no Dockerfile",
        "EXPOSE não define persistência."
      ],
      [
        "Executar down -v para preservar volumes",
        "A opção -v remove volumes gerenciados pelo projeto, salvo externos."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,49000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==36
    return out
