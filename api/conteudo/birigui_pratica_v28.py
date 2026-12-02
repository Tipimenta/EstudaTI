"""Prática V28: 60 exercícios de português e raciocínio lógico."""
from .birigui_pratica_v1 import item
SOURCE="Birigui — prática individual v28 (português e raciocínio lógico)"
CASES=[
  [
    "Coesão, coerência e conectivos",
    "Em 'O relatório estava incompleto; portanto, a análise foi adiada', o conectivo estabelece qual relação?",
    [
      [
        "Conclusão",
        "Portanto introduz a consequência inferida do relatório incompleto."
      ],
      [
        "Concessão",
        "Concessão introduziria ressalva contrária à expectativa."
      ],
      [
        "Alternância",
        "Não há escolha entre alternativas."
      ],
      [
        "Comparação",
        "Não são comparadas duas entidades."
      ]
    ]
  ],
  [
    "Coesão, coerência e conectivos",
    "Leia: 'O técnico verificou a impressora. O equipamento precisava de manutenção.' Qual mecanismo une os períodos?",
    [
      [
        "Retomada lexical por expressão de sentido mais abrangente",
        "Equipamento retoma impressora por uma expressão mais geral."
      ],
      [
        "Contradição entre as orações",
        "As informações são compatíveis."
      ],
      [
        "Repetição literal integral da primeira oração",
        "Não há repetição literal integral."
      ],
      [
        "Enumeração de fatos sem relação temática",
        "A segunda oração mantém o referente da primeira."
      ]
    ]
  ],
  [
    "Coesão, coerência e conectivos",
    "Em 'Embora o prazo fosse curto, a equipe concluiu a revisão', qual relação semântica é expressa por embora?",
    [
      [
        "Concessão",
        "A circunstância desfavorável não impediu a conclusão."
      ],
      [
        "Causa",
        "Prazo curto não é apresentado como causa da conclusão."
      ],
      [
        "Finalidade",
        "Não se indica objetivo."
      ],
      [
        "Condição necessária",
        "A conclusão não depende da condição enunciada."
      ]
    ]
  ],
  [
    "Coesão, coerência e reescrita de períodos (aprofundamento)",
    "Qual reescrita preserva o sentido de 'O sistema falhou, por isso suspendemos o atendimento'?",
    [
      [
        "Suspendemos o atendimento porque o sistema falhou.",
        "A suspensão é consequência da falha, preservada pela oração causal."
      ],
      [
        "O sistema falhou porque suspendemos o atendimento.",
        "Inverte causa e consequência."
      ],
      [
        "Suspendemos o atendimento embora o sistema funcionasse.",
        "Altera o estado do sistema e a relação lógica."
      ],
      [
        "O sistema falhou, mas o atendimento continuou.",
        "Modifica o resultado apresentado."
      ]
    ]
  ],
  [
    "Coesão, coerência e reescrita de períodos (aprofundamento)",
    "Leia: 'A gerente comunicou à analista que seu relatório precisava de revisão.' Qual alteração elimina a ambiguidade se o relatório pertence à analista?",
    [
      [
        "A gerente comunicou à analista que o relatório da analista precisava de revisão.",
        "Nomear explicitamente a possuidora resolve a dupla referência possível."
      ],
      [
        "A gerente comunicou à analista que o seu relatório precisava de revisão.",
        "O possessivo continua ambíguo."
      ],
      [
        "Ela informou que seu relatório precisava de revisão.",
        "Há pronomes sem referente suficientemente definido."
      ],
      [
        "A gerente comunicou que o relatório precisava de revisão.",
        "Não esclarece a quem pertence o relatório."
      ]
    ]
  ],
  [
    "Coesão, coerência e reescrita de períodos (aprofundamento)",
    "Qual sequência mantém a coerência causal em uma descrição de recuperação de dados?",
    [
      [
        "A equipe localizou uma cópia íntegra, restaurou os arquivos e verificou o resultado.",
        "A sequência apresenta ações compatíveis, em ordem lógica."
      ],
      [
        "A equipe verificou o resultado da restauração antes de executá-la, sem qualquer teste anterior.",
        "A verificação do resultado pressupõe a restauração correspondente."
      ],
      [
        "A equipe não localizou nenhuma cópia, mas restaurou exatamente daquela cópia inexistente.",
        "O texto contradiz a existência da cópia utilizada."
      ],
      [
        "A equipe confirmou a integridade sem realizar qualquer verificação e afirmou que a havia realizado.",
        "Há contradição explícita entre as afirmações."
      ]
    ]
  ],
  [
    "Concordância e pontuação",
    "Qual período apresenta concordância e pontuação adequadas?",
    [
      [
        "Os equipamentos do laboratório foram revisados ontem.",
        "O sujeito plural concorda com o verbo e o particípio; não há vírgula indevida."
      ],
      [
        "Os equipamentos do laboratório, foram revisados ontem.",
        "A vírgula separa sujeito e predicado."
      ],
      [
        "Os equipamentos do laboratório foi revisado ontem.",
        "Verbo e particípio não concordam com o sujeito plural."
      ],
      [
        "Os equipamento do laboratório foram revisado ontem.",
        "Substantivo e particípio apresentam discordância."
      ]
    ]
  ],
  [
    "Concordância e pontuação",
    "Qual frase isola corretamente uma expressão explicativa?",
    [
      [
        "A unidade de armazenamento, ou seja, o dispositivo responsável por guardar os dados, apresentou falha.",
        "A expressão intercalada recebe pontuação que delimita a explicação."
      ],
      [
        "A unidade de armazenamento ou seja o dispositivo responsável por guardar os dados apresentou falha.",
        "Faltam as vírgulas da intercalação explicativa."
      ],
      [
        "A unidade de armazenamento, apresentou falha.",
        "A vírgula separa sujeito e verbo."
      ],
      [
        "A unidade de armazenamento apresentou, falha.",
        "A vírgula separa verbo e complemento."
      ]
    ]
  ],
  [
    "Concordância e pontuação",
    "Qual construção apresenta concordância nominal correta?",
    [
      [
        "Seguem anexas as declarações solicitadas.",
        "Anexas e solicitadas concordam com declarações; seguem concorda com o sujeito plural."
      ],
      [
        "Seguem anexo as declarações solicitadas.",
        "Anexo deveria concordar com o substantivo feminino plural."
      ],
      [
        "Segue anexas as declarações solicitadas.",
        "Segue não concorda com o sujeito plural."
      ],
      [
        "Seguem anexos as declarações solicitada.",
        "Anexos e solicitada não concordam adequadamente."
      ]
    ]
  ],
  [
    "Concordância verbal e haver/fazer",
    "Qual frase emprega corretamente o verbo haver com sentido de existir?",
    [
      [
        "Havia várias inconsistências no cadastro.",
        "Haver existencial é impessoal e permanece na terceira pessoa do singular."
      ],
      [
        "Haviam várias inconsistências no cadastro.",
        "O plural é inadequado nesse uso impessoal."
      ],
      [
        "Houveram várias inconsistências no cadastro.",
        "Houveram é inadequado para o sentido existencial pretendido."
      ],
      [
        "Haviam ocorrido várias inconsistências, usando haver como verbo principal.",
        "Na locução haviam ocorrido, haver funciona como auxiliar, não como verbo principal existencial."
      ]
    ]
  ],
  [
    "Concordância verbal e haver/fazer",
    "Qual frase expressa corretamente tempo decorrido segundo a norma-padrão?",
    [
      [
        "Faz três meses que a aplicação foi atualizada.",
        "Fazer indicando tempo decorrido é impessoal e fica no singular."
      ],
      [
        "Fazem três meses que a aplicação foi atualizada.",
        "A expressão três meses não é sujeito do verbo fazer."
      ],
      [
        "Fizeram três meses que a aplicação foi atualizada.",
        "O plural não se justifica no uso temporal impessoal."
      ],
      [
        "Fazem já três meses que a aplicação foi atualizada.",
        "O advérbio já não altera a impessoalidade."
      ]
    ]
  ],
  [
    "Concordância verbal e haver/fazer",
    "Qual construção está correta quando existir é usado como verbo principal?",
    [
      [
        "Devem existir alternativas de recuperação.",
        "Existir é pessoal e a locução concorda com o sujeito plural."
      ],
      [
        "Deve existir alternativas de recuperação.",
        "A locução deve concordar com alternativas."
      ],
      [
        "Devem haver alternativas de recuperação.",
        "Haver existencial é impessoal; deve haver é a forma adequada."
      ],
      [
        "Existe alternativas de recuperação.",
        "Existir concorda com o sujeito: existem alternativas."
      ]
    ]
  ],
  [
    "Concordância, regência, crase e pontuação (aprofundamento)",
    "Qual frase respeita a regência de obedecer e o emprego da crase?",
    [
      [
        "A equipe obedeceu às orientações estabelecidas.",
        "Obedecer rege a preposição a, que se funde com o artigo as."
      ],
      [
        "A equipe obedeceu as orientações estabelecidas, sem preposição.",
        "Falta a preposição exigida na construção com artigo."
      ],
      [
        "A equipe obedeceu à procedimentos internos.",
        "Procedimentos é masculino plural e não admite essa fusão."
      ],
      [
        "A equipe, obedeceu às orientações estabelecidas.",
        "A vírgula separa sujeito e verbo."
      ]
    ]
  ],
  [
    "Concordância, regência, crase e pontuação (aprofundamento)",
    "Qual período é adequado à norma-padrão no sentido de presenciar?",
    [
      [
        "Os servidores assistiram à apresentação técnica.",
        "Assistir, no sentido de presenciar, rege a; apresentação admite artigo a, e o sujeito exige plural."
      ],
      [
        "Os servidores assistiu à apresentação técnica.",
        "O verbo não concorda com servidores."
      ],
      [
        "Os servidores assistiram à treinamento técnico.",
        "Treinamento é masculino; nesse caso, usa-se ao."
      ],
      [
        "Os servidores, assistiram à apresentação técnica.",
        "A vírgula separa indevidamente sujeito e verbo."
      ]
    ]
  ],
  [
    "Concordância, regência, crase e pontuação (aprofundamento)",
    "Qual construção combina corretamente concordância e regência de preferir?",
    [
      [
        "Os analistas preferem a revisão manual à liberação automática.",
        "Na norma-padrão, prefere-se algo a outra coisa; há fusão com artigo feminino na segunda expressão."
      ],
      [
        "Os analistas prefere a revisão manual à liberação automática.",
        "Preferem deve concordar com o sujeito plural."
      ],
      [
        "Os analistas preferem mais a revisão manual do que a liberação automática.",
        "A construção padrão de preferir dispensa mais e usa a na comparação."
      ],
      [
        "Os analistas preferem a revisão manual à processos automáticos.",
        "Processos é masculino e plural; a fusão indicada está errada."
      ]
    ]
  ],
  [
    "Crase e regência",
    "Qual alternativa emprega corretamente a crase em indicação de horário determinado?",
    [
      [
        "A reunião começará às 14 horas.",
        "A indicação de hora determinada admite a fusão da preposição a com o artigo as."
      ],
      [
        "A reunião começará as 14 horas.",
        "Falta o acento indicativo da fusão."
      ],
      [
        "A reunião começará à 14 horas.",
        "O artigo correspondente a horas está no plural."
      ],
      [
        "A reunião começará à partir das 14 horas.",
        "Não se usa crase antes do infinitivo partir."
      ]
    ]
  ],
  [
    "Crase e regência",
    "Qual frase segue a regência de aspirar no sentido de desejar?",
    [
      [
        "A candidata aspira ao cargo de analista.",
        "Aspirar com sentido de desejar rege a preposição a; a + o resulta em ao."
      ],
      [
        "A candidata aspira o cargo de analista, no sentido de desejar.",
        "Nessa acepção, a norma-padrão exige a preposição."
      ],
      [
        "A candidata aspira à cargo de analista.",
        "Cargo é masculino e pede ao, não à."
      ],
      [
        "A candidata aspira do cargo de analista.",
        "A preposição adequada não é de."
      ]
    ]
  ],
  [
    "Crase e regência",
    "Em qual alternativa a crase está corretamente ausente?",
    [
      [
        "O funcionário começou a revisar os relatórios.",
        "Não há artigo feminino antes do infinitivo revisar; por isso não ocorre crase."
      ],
      [
        "O funcionário entregou a documentação a diretora responsável.",
        "Entregar algo a alguém, com diretora determinada, exige à diretora."
      ],
      [
        "A equipe retornou a sala de reuniões específica.",
        "Retornar a uma sala determinada exige à sala."
      ],
      [
        "O comunicado foi encaminhado as unidades cadastradas.",
        "Encaminhar algo às unidades determinadas exige a fusão plural."
      ]
    ]
  ],
  [
    "Crase e regência: condições de ocorrência",
    "Em 'A solicitação foi encaminhada à coordenadora', o acento grave indica qual fenômeno?",
    [
      [
        "Fusão da preposição a com o artigo definido feminino a",
        "O verbo encaminhar permite destinatário introduzido por a, e coordenadora admite o artigo a."
      ],
      [
        "Pluralização do substantivo",
        "Não há marca de plural."
      ],
      [
        "Acento tônico obrigatório de coordenadora",
        "O acento grave não indica tonicidade."
      ],
      [
        "Contração de duas preposições independentes",
        "A segunda ocorrência de a é artigo."
      ]
    ]
  ],
  [
    "Crase e regência: condições de ocorrência",
    "Qual frase emprega corretamente a crase antes de um pronome demonstrativo?",
    [
      [
        "O técnico referiu-se àquela ocorrência registrada ontem.",
        "Referir-se rege a; a preposição funde-se com o a inicial de aquela."
      ],
      [
        "O técnico referiu-se aquela ocorrência registrada ontem.",
        "Falta o acento indicativo da contração."
      ],
      [
        "O técnico referiu-se à essa ocorrência registrada ontem.",
        "Essa não começa com a e não recebe artigo nessa construção."
      ],
      [
        "O técnico referiu-se à esta ocorrência registrada ontem.",
        "Esta também não admite essa fusão."
      ]
    ]
  ],
  [
    "Crase e regência: condições de ocorrência",
    "Qual frase usa corretamente uma locução adverbial feminina de tempo?",
    [
      [
        "Os resultados serão divulgados à tarde.",
        "À tarde é locução adverbial feminina com crase."
      ],
      [
        "Os resultados serão divulgados à amanhã.",
        "Amanhã não admite essa construção com artigo feminino."
      ],
      [
        "Os resultados serão divulgados à partir de segunda.",
        "Partir é verbo no infinitivo."
      ],
      [
        "Os resultados serão divulgados à qualquer momento.",
        "Qualquer não admite a fusão proposta nesse contexto."
      ]
    ]
  ],
  [
    "Interpretação, inferência e pressuposição (aprofundamento)",
    "Leia: 'O setor deixou de emitir relatórios em papel.' Qual pressuposto é ativado pela expressão deixou de?",
    [
      [
        "O setor emitia relatórios em papel anteriormente.",
        "Deixar de indica cessação de uma prática anterior."
      ],
      [
        "O setor nunca emitiu relatórios.",
        "Contradiz a pressuposição de prática anterior."
      ],
      [
        "Todos os relatórios atuais são inválidos.",
        "Nada é afirmado sobre validade."
      ],
      [
        "O setor foi extinto.",
        "Não se informa extinção do setor."
      ]
    ]
  ],
  [
    "Interpretação, inferência e pressuposição (aprofundamento)",
    "Leia: 'O prazo foi ampliado, mas três equipes entregaram o trabalho na data original.' Qual inferência é sustentada?",
    [
      [
        "Pelo menos três equipes não utilizaram o prazo adicional.",
        "Entregar na data original significa não utilizar o período extra."
      ],
      [
        "Todas as equipes atrasaram.",
        "O texto não permite generalizar atraso."
      ],
      [
        "O prazo original foi antecipado.",
        "Ampliar não significa antecipar."
      ],
      [
        "Nenhuma equipe concluiu o trabalho.",
        "Três entregas foram expressamente mencionadas."
      ]
    ]
  ],
  [
    "Interpretação, inferência e pressuposição (aprofundamento)",
    "Leia: 'Após a revisão dos procedimentos, diminuíram os erros registrados. O relatório não avaliou outras mudanças no período.' Qual conclusão respeita os limites do texto?",
    [
      [
        "Houve redução registrada, mas o texto não prova que a revisão foi a única causa.",
        "A sequência temporal é observada, mas outras causas não foram investigadas."
      ],
      [
        "A revisão foi comprovadamente a única causa da redução.",
        "A causalidade exclusiva extrapola a evidência."
      ],
      [
        "Os erros desapareceram por completo.",
        "Diminuir não equivale a desaparecer."
      ],
      [
        "Nenhuma alteração ocorreu após a revisão.",
        "O texto relata redução dos erros."
      ]
    ]
  ],
  [
    "Interpretação: inferência e pressupostos",
    "Leia: 'Mesmo com a chuva intensa, o evento ocorreu conforme o previsto.' O que se pode inferir sobre a chuva?",
    [
      [
        "Era circunstância potencialmente desfavorável à realização do evento.",
        "Mesmo com introduz uma condição que poderia dificultar o resultado."
      ],
      [
        "Foi comprovadamente a causa do sucesso do evento.",
        "O texto não atribui sucesso à chuva."
      ],
      [
        "O evento foi cancelado.",
        "O evento ocorreu."
      ],
      [
        "A chuva começou depois do encerramento.",
        "O momento exato do início da chuva não é informado."
      ]
    ]
  ],
  [
    "Interpretação: inferência e pressupostos",
    "Leia: 'O servidor voltou a responder às solicitações.' Qual pressuposição é adequada?",
    [
      [
        "Ele respondia anteriormente e houve interrupção dessa resposta.",
        "Voltar a indica retomada de comportamento anterior."
      ],
      [
        "Ele nunca respondeu a qualquer solicitação.",
        "Contradiz a ideia de retomada."
      ],
      [
        "Ele foi necessariamente substituído por equipamento novo.",
        "A recuperação não implica substituição."
      ],
      [
        "Todas as falhas futuras foram eliminadas.",
        "Não há garantia sobre falhas futuras."
      ]
    ]
  ],
  [
    "Interpretação: inferência e pressupostos",
    "Leia: 'Somente dois dos seis setores concluíram a conferência até o meio-dia.' Qual conclusão decorre diretamente?",
    [
      [
        "Quatro setores não haviam concluído a conferência até o meio-dia.",
        "Seis menos dois resulta em quatro que ainda não tinham concluído no marco indicado."
      ],
      [
        "Os quatro restantes nunca concluirão a conferência.",
        "O texto não prevê o futuro."
      ],
      [
        "Dois setores iniciaram a conferência após o meio-dia.",
        "Não informa horário de início."
      ],
      [
        "Todos os setores concluíram antes do meio-dia.",
        "Contradiz a restrição expressa por somente dois."
      ]
    ]
  ],
  [
    "Morfologia · Classes de palavras: substantivo, adjetivo e advérbio",
    "Em 'A equipe examinou cuidadosamente os registros', qual é a classe de cuidadosamente?",
    [
      [
        "Advérbio de modo",
        "Cuidadosamente modifica o verbo e indica o modo da ação."
      ],
      [
        "Substantivo próprio",
        "Não nomeia entidade como substantivo."
      ],
      [
        "Adjetivo concordando com registros",
        "Não caracteriza diretamente o substantivo registros."
      ],
      [
        "Pronome pessoal",
        "Não substitui pessoa do discurso."
      ]
    ]
  ],
  [
    "Morfologia · Classes de palavras: substantivo, adjetivo e advérbio",
    "Em 'Os sistemas críticos receberam manutenção', qual palavra caracteriza sistemas?",
    [
      [
        "Críticos, adjetivo",
        "Críticos atribui característica ao substantivo e concorda com ele."
      ],
      [
        "Sistemas, advérbio",
        "Sistemas é substantivo."
      ],
      [
        "Receberam, substantivo",
        "Receberam é forma verbal."
      ],
      [
        "Manutenção, preposição",
        "Manutenção é substantivo."
      ]
    ]
  ],
  [
    "Morfologia · Classes de palavras: substantivo, adjetivo e advérbio",
    "Em 'O responsável entregou o relatório cedo', qual palavra está substantivada pelo artigo e designa uma pessoa?",
    [
      [
        "Responsável",
        "Responsável funciona como substantivo no contexto, designando quem possui a responsabilidade."
      ],
      [
        "Entregou",
        "Entregou é verbo."
      ],
      [
        "Cedo",
        "Cedo funciona como advérbio temporal."
      ],
      [
        "O, isoladamente",
        "O é artigo que determina responsável, não designa sozinho a pessoa."
      ]
    ]
  ],
  [
    "Combinação e permutação",
    "De oito candidatos, serão escolhidos três para uma comissão sem cargos distintos. Quantas comissões diferentes podem ser formadas?",
    [
      [
        "56",
        "C(8,3)=8×7×6/(3×2×1)=56, pois ordem não importa."
      ],
      [
        "336",
        "336 considera posições distintas."
      ],
      [
        "24",
        "24 não utiliza o total de oito candidatos."
      ],
      [
        "512",
        "512 corresponde a 8³ com repetições."
      ]
    ]
  ],
  [
    "Combinação e permutação",
    "Seis arquivos distintos serão colocados em sequência, com um arquivo específico obrigatoriamente na primeira posição. Quantas ordenações existem?",
    [
      [
        "120",
        "Fixado o primeiro, os cinco restantes podem ser permutados em 5!=120 formas."
      ],
      [
        "720",
        "720 é 6!, sem restrição."
      ],
      [
        "36",
        "36 não representa permutação dos cinco restantes."
      ],
      [
        "30",
        "30 conta escolhas de apenas duas posições."
      ]
    ]
  ],
  [
    "Combinação e permutação",
    "Quatro pessoas distintas serão escolhidas de um grupo de sete para quatro cargos diferentes. Quantas distribuições existem?",
    [
      [
        "840",
        "As posições são distintas: 7×6×5×4=840."
      ],
      [
        "35",
        "35 é C(7,4), sem diferenciação dos cargos."
      ],
      [
        "28",
        "28 não contabiliza as quatro escolhas sucessivas."
      ],
      [
        "2401",
        "2401 é 7⁴, admitindo repetição."
      ]
    ]
  ],
  [
    "Conjuntos e inclusão-exclusão",
    "Em uma pesquisa de 80 pessoas, 47 usam A, 36 usam B e 19 usam ambos. Quantas usam exclusivamente B?",
    [
      [
        "17",
        "Somente B corresponde a 36−19=17."
      ],
      [
        "36",
        "36 inclui as pessoas que usam ambos."
      ],
      [
        "28",
        "28 é o número de pessoas que usam somente A."
      ],
      [
        "64",
        "64 é a cardinalidade da união."
      ]
    ]
  ],
  [
    "Conjuntos e inclusão-exclusão",
    "Em uma equipe de 65 pessoas, 39 utilizam o sistema X e 33 utilizam Y. Sabendo que todas usam pelo menos um dos sistemas, quantas usam os dois?",
    [
      [
        "7",
        "Pela inclusão-exclusão, interseção=39+33−65=7."
      ],
      [
        "6",
        "6 corresponde à diferença entre os totais."
      ],
      [
        "26",
        "26 usam exclusivamente Y."
      ],
      [
        "72",
        "72 soma os dois totais com dupla contagem."
      ]
    ]
  ],
  [
    "Conjuntos e inclusão-exclusão",
    "Um universo de 90 registros contém 30 marcados como A e 25 como B, sem interseção. Quantos não possuem nenhuma dessas marcas?",
    [
      [
        "35",
        "Como os conjuntos são disjuntos, a união possui 55; o complemento é 90−55=35."
      ],
      [
        "55",
        "55 é a união."
      ],
      [
        "5",
        "5 é a diferença entre os tamanhos."
      ],
      [
        "65",
        "65 desconsidera os registros de A."
      ]
    ]
  ],
  [
    "Conjuntos, probabilidade e combinatória (aprofundamento)",
    "Uma urna tem cinco fichas azuis e quatro verdes. Duas são sorteadas sem reposição, sem importar ordem. Qual é a probabilidade de ambas serem verdes?",
    [
      [
        "1/6",
        "C(4,2)/C(9,2)=6/36=1/6."
      ],
      [
        "4/9",
        "4/9 corresponde ao primeiro sorteio verde."
      ],
      [
        "16/81",
        "16/81 trata sorteios como se houvesse reposição."
      ],
      [
        "1/3",
        "1/3 é o valor de 3/9, não o produto correto."
      ]
    ]
  ],
  [
    "Conjuntos, probabilidade e combinatória (aprofundamento)",
    "Em um conjunto de 24 solicitações, 14 são urgentes, 10 são externas e 6 possuem as duas características. Qual a probabilidade de sortear uma solicitação urgente ou externa?",
    [
      [
        "3/4",
        "A união tem 14+10−6=18 solicitações; 18/24=3/4."
      ],
      [
        "1/4",
        "1/4 é a probabilidade da interseção."
      ],
      [
        "1",
        "Somar sem descontar interseção dá 24 indevidamente."
      ],
      [
        "5/12",
        "5/12 é apenas a proporção das externas."
      ]
    ]
  ],
  [
    "Conjuntos, probabilidade e combinatória (aprofundamento)",
    "Uma comissão de dois membros será escolhida entre seis técnicos e quatro analistas, com exatamente um de cada grupo. Quantas comissões possíveis existem?",
    [
      [
        "24",
        "Há seis escolhas de técnico e quatro de analista: 6×4=24."
      ],
      [
        "45",
        "45 escolhe quaisquer dois entre dez."
      ],
      [
        "12",
        "12 divide por dois indevidamente, pois os grupos já distinguem as escolhas."
      ],
      [
        "90",
        "90 corresponde a arranjos de dois entre dez."
      ]
    ]
  ],
  [
    "Equações, progressões e análise de problemas (aprofundamento)",
    "Uma compra contém três unidades de um produto de preço x e uma taxa fixa de R$ 18, totalizando R$ 93. Qual é o preço unitário?",
    [
      [
        "R$ 25",
        "3x+18=93; 3x=75; x=25."
      ],
      [
        "R$ 31",
        "31 divide o total por três sem descontar a taxa."
      ],
      [
        "R$ 37",
        "37 não satisfaz a equação."
      ],
      [
        "R$ 75",
        "75 é o subtotal das três unidades."
      ]
    ]
  ],
  [
    "Equações, progressões e análise de problemas (aprofundamento)",
    "Uma equipe processa 12 registros no primeiro dia e aumenta a produção diária em quatro registros a cada dia. Quantos processará no sexto dia?",
    [
      [
        "32",
        "A progressão tem a6=12+5×4=32."
      ],
      [
        "36",
        "36 usa seis aumentos, não cinco."
      ],
      [
        "24",
        "24 usa somente três aumentos."
      ],
      [
        "72",
        "72 multiplica o primeiro termo pelo índice."
      ]
    ]
  ],
  [
    "Equações, progressões e análise de problemas (aprofundamento)",
    "Um valor positivo dobra a cada etapa. Após quatro duplicações, o valor é 240. Qual era o valor inicial?",
    [
      [
        "15",
        "Quatro duplicações multiplicam por 2⁴=16; 240/16=15."
      ],
      [
        "60",
        "60 corresponde a apenas duas duplicações."
      ],
      [
        "30",
        "30 corresponde a três duplicações."
      ],
      [
        "120",
        "120 corresponde a uma duplicação."
      ]
    ]
  ],
  [
    "Implicação e contrapositiva",
    "Considere 'Se o certificado expirou, então o acesso foi recusado'. Qual é a contrapositiva logicamente equivalente?",
    [
      [
        "Se o acesso não foi recusado, então o certificado não expirou.",
        "A contrapositiva de P→Q é ¬Q→¬P."
      ],
      [
        "Se o acesso foi recusado, então o certificado expirou.",
        "A recíproca Q→P não é garantida."
      ],
      [
        "Se o certificado não expirou, então o acesso não foi recusado.",
        "A inversa ¬P→¬Q não é equivalente em geral."
      ],
      [
        "Se o acesso não foi recusado, então o certificado expirou.",
        "A conclusão deveria negar P."
      ]
    ]
  ],
  [
    "Implicação e contrapositiva",
    "Se a proposição P→Q é verdadeira e P é verdadeira, o que se conclui sobre Q?",
    [
      [
        "Q é verdadeira.",
        "Modus ponens permite concluir Q a partir da implicação e de P."
      ],
      [
        "Q é falsa.",
        "Com P verdadeira e Q falsa, a implicação seria falsa."
      ],
      [
        "Q pode assumir qualquer valor.",
        "A verdade de P restringe Q."
      ],
      [
        "Q necessariamente é uma contradição.",
        "Nada indica que Q seja sempre falsa."
      ]
    ]
  ],
  [
    "Implicação e contrapositiva",
    "Qual combinação torna a proposição 'Se P, então Q' falsa na lógica clássica?",
    [
      [
        "P verdadeira e Q falsa",
        "A implicação material é falsa somente quando antecedente verdadeiro leva a consequente falso."
      ],
      [
        "P falsa e Q falsa",
        "Antecedente falso torna a implicação verdadeira na lógica material."
      ],
      [
        "P falsa e Q verdadeira",
        "Também possui antecedente falso."
      ],
      [
        "P verdadeira e Q verdadeira",
        "Ambas verdadeiras tornam a implicação verdadeira."
      ]
    ]
  ],
  [
    "Lógica proposicional · Implicação, recíproca, inversa e contrapositiva",
    "Dada a proposição 'Se há energia, então o indicador acende', qual é sua recíproca?",
    [
      [
        "Se o indicador acende, então há energia.",
        "A recíproca troca antecedente e consequente sem negá-los."
      ],
      [
        "Se não há energia, então o indicador não acende.",
        "Essa é a inversa."
      ],
      [
        "Se o indicador não acende, então não há energia.",
        "Essa é a contrapositiva."
      ],
      [
        "Há energia e o indicador não acende.",
        "Essa conjunção corresponde ao caso de falsidade da implicação."
      ]
    ]
  ],
  [
    "Lógica proposicional · Implicação, recíproca, inversa e contrapositiva",
    "Qual é a inversa de A→B?",
    [
      [
        "¬A→¬B",
        "A inversa nega antecedente e consequente sem trocar a ordem."
      ],
      [
        "B→A",
        "Essa é a recíproca."
      ],
      [
        "¬B→¬A",
        "Essa é a contrapositiva."
      ],
      [
        "A∧¬B",
        "Essa expressão nega a implicação."
      ]
    ]
  ],
  [
    "Lógica proposicional · Implicação, recíproca, inversa e contrapositiva",
    "Se A→B é verdadeira e B também é verdadeira, qual conclusão é obrigatória sobre A?",
    [
      [
        "Nenhuma: A pode ser verdadeira ou falsa.",
        "Afirmar o consequente não permite concluir o antecedente."
      ],
      [
        "A deve ser verdadeira.",
        "Seria a falácia de afirmar o consequente."
      ],
      [
        "A deve ser falsa.",
        "A também pode ser verdadeira."
      ],
      [
        "A é necessariamente equivalente a B.",
        "A implicação isolada não estabelece equivalência."
      ]
    ]
  ],
  [
    "Oficina: Condicionais, conjuntos e seleção de candidatos",
    "Uma seleção exige curso de redes e curso de segurança. Entre 40 candidatos, 28 fizeram redes, 22 fizeram segurança e 15 fizeram ambos. Quantos atendem aos dois requisitos?",
    [
      [
        "15",
        "O conectivo e exige a interseção, explicitamente informada como 15."
      ],
      [
        "35",
        "35 é a união."
      ],
      [
        "13",
        "13 fizeram somente redes."
      ],
      [
        "7",
        "7 fizeram somente segurança."
      ]
    ]
  ],
  [
    "Oficina: Condicionais, conjuntos e seleção de candidatos",
    "Uma regra declara: se o candidato possui certificação, então recebe um ponto extra. Uma candidata recebeu ponto extra. Sem informação sobre outras regras, o que se conclui?",
    [
      [
        "Não é possível garantir que possui certificação.",
        "O ponto extra pode decorrer de outro motivo; afirmar o consequente não prova o antecedente."
      ],
      [
        "Ela necessariamente possui certificação.",
        "É a afirmação indevida da recíproca."
      ],
      [
        "Ela necessariamente não possui certificação.",
        "A certificação também é possível."
      ],
      [
        "A regra é automaticamente falsa.",
        "O cenário é compatível com a regra."
      ]
    ]
  ],
  [
    "Oficina: Condicionais, conjuntos e seleção de candidatos",
    "Em uma seleção, 48 candidatos fizeram ao menos uma das provas A e B. Desses, 31 fizeram A e 29 fizeram B. Quantos fizeram exatamente uma prova?",
    [
      [
        "36",
        "A interseção é 31+29−48=12; exatamente uma corresponde a 48−12=36."
      ],
      [
        "12",
        "12 fizeram as duas."
      ],
      [
        "48",
        "48 inclui quem fez ambas."
      ],
      [
        "60",
        "60 conta as participações, não pessoas que fizeram uma só."
      ]
    ]
  ],
  [
    "Probabilidade condicional e independência",
    "Uma caixa contém quatro cartões vermelhos e seis brancos. Um vermelho foi retirado e não reposto. Qual a probabilidade de o próximo cartão também ser vermelho?",
    [
      [
        "1/3",
        "Restam três vermelhos entre nove cartões: 3/9=1/3."
      ],
      [
        "2/5",
        "2/5 é a probabilidade inicial."
      ],
      [
        "4/9",
        "4/9 ignora a retirada de um vermelho."
      ],
      [
        "1/2",
        "Metade dos cartões restantes não é vermelha."
      ]
    ]
  ],
  [
    "Probabilidade condicional e independência",
    "Eventos A e B têm probabilidades 0,4 e 0,5, e são independentes. Qual é P(A∩B)?",
    [
      [
        "0,2",
        "Independência permite multiplicar: 0,4×0,5=0,2."
      ],
      [
        "0,9",
        "0,9 é a soma sem desconto da interseção."
      ],
      [
        "0,1",
        "0,1 é a diferença entre probabilidades."
      ],
      [
        "0,45",
        "0,45 é a média aritmética."
      ]
    ]
  ],
  [
    "Probabilidade condicional e independência",
    "Em 50 atendimentos, 20 ocorreram à tarde; desses, 8 exigiram retorno. Escolhido um atendimento entre os da tarde, qual probabilidade de exigir retorno?",
    [
      [
        "40%",
        "A condição restringe o universo a 20: 8/20=40%."
      ],
      [
        "16%",
        "16% usa o total de 50 como denominador."
      ],
      [
        "25%",
        "25% não resulta da proporção informada."
      ],
      [
        "60%",
        "60% é a proporção dos atendimentos da tarde sem retorno."
      ]
    ]
  ],
  [
    "Probabilidade simples e complementar",
    "Um dado honesto de seis faces é lançado. Qual probabilidade de obter número diferente de 1 e de 2?",
    [
      [
        "2/3",
        "Há quatro resultados favoráveis entre seis: 4/6=2/3."
      ],
      [
        "1/3",
        "1/3 é a probabilidade de obter 1 ou 2."
      ],
      [
        "1/6",
        "1/6 corresponde a uma face."
      ],
      [
        "5/6",
        "5/6 exclui apenas uma face."
      ]
    ]
  ],
  [
    "Probabilidade simples e complementar",
    "A probabilidade de um evento ocorrer é 0,18. Qual a probabilidade de ele não ocorrer?",
    [
      [
        "0,82",
        "O complemento tem probabilidade 1−0,18=0,82."
      ],
      [
        "0,18",
        "Repete a probabilidade do evento."
      ],
      [
        "1,18",
        "Probabilidade não pode exceder 1."
      ],
      [
        "0,92",
        "Não é o complemento de 0,18."
      ]
    ]
  ],
  [
    "Probabilidade simples e complementar",
    "Uma urna possui 15 fichas numeradas de 1 a 15, todas igualmente prováveis. Qual chance de retirar uma ficha com número múltiplo de 4?",
    [
      [
        "1/5",
        "Os múltiplos são 4,8,12: 3/15=1/5."
      ],
      [
        "4/15",
        "Haveria quatro múltiplos se a urna incluísse 16."
      ],
      [
        "1/4",
        "A fração não corresponde à contagem de múltiplos no intervalo."
      ],
      [
        "2/5",
        "2/5 corresponderia a seis fichas favoráveis."
      ]
    ]
  ],
  [
    "Progressões e sequências",
    "Qual é o décimo termo da sequência aritmética 11, 15, 19, 23, ...?",
    [
      [
        "47",
        "A razão é 4 e a10=11+9×4=47."
      ],
      [
        "51",
        "51 usa dez incrementos."
      ],
      [
        "40",
        "40 ignora o termo inicial."
      ],
      [
        "45",
        "45 não pertence à sequência."
      ]
    ]
  ],
  [
    "Progressões e sequências",
    "Qual é o quarto termo da progressão geométrica 81, 27, 9, ...?",
    [
      [
        "3",
        "A razão é 1/3; a4=81×(1/3)³=3."
      ],
      [
        "1",
        "1 é o quinto termo."
      ],
      [
        "6",
        "A regra não é subtrair três do termo anterior."
      ],
      [
        "0",
        "Os termos indicados não chegam a zero após três divisões."
      ]
    ]
  ],
  [
    "Progressões e sequências",
    "Qual é a soma dos seis primeiros termos da progressão aritmética 5, 8, 11, ...?",
    [
      [
        "75",
        "a6=20; S6=6×(5+20)/2=75."
      ],
      [
        "60",
        "60 não utiliza a média correta dos extremos."
      ],
      [
        "90",
        "90 também não corresponde ao produto correto."
      ],
      [
        "20",
        "20 é o sexto termo, não a soma."
      ]
    ]
  ]
]

def build():
    out=[]
    for i,(topic,statement,pairs) in enumerate(CASES):
        topic,q=item(topic,statement,pairs,47000+i)
        q["source"]=SOURCE
        out.append((topic,q))
    assert len(out)==len({q["statement"] for _,q in out})==60
    return out
