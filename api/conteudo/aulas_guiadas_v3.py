"""Revisão dos demais tópicos de base e lacunas técnicas do edital."""
MORE_GUIDES = {
  "ACCESS 2027: Matemática · Lógica dedutiva, argumentativa e quantitativa": {
    "simple": "Um argumento válido não permite premissas verdadeiras e conclusão falsa ao mesmo tempo.",
    "association": "Pense em caixas dentro de caixas: se todos os A estão em B e B está em C, A está em C.",
    "steps": [
      "Separe premissas e conclusão.",
      "Represente inclusões ou condicionais.",
      "Procure um contraexemplo possível.",
      "Aceite apenas o que decorre necessariamente."
    ],
    "example": "Se todos os técnicos são servidores e nenhum servidor é terceirizado, algum técnico pode ser terceirizado nesse conjunto?",
    "solution": "Não. O conjunto dos técnicos está contido no dos servidores, que é disjunto dos terceirizados.",
    "trap": "Todos A são B não implica todos B são A, nem garante que A tenha elementos.",
    "recall": "Se P implica Q e Q é falsa, o que sabemos de P?",
    "answer": "P é falsa (modus tollens).",
    "depth": "Silogismos, diagramas e validade de argumentos."
  },
  "ACCESS 2027: Matemática · Lógica matemática qualitativa": {
    "simple": "Conectivos combinam proposições que podem ser verdadeiras ou falsas.",
    "association": "Uma regra de acesso exige cartão E senha; basta faltar uma condição para a conjunção falhar.",
    "steps": [
      "Identifique proposições simples.",
      "Traduza conectivos: e, ou, não, se então.",
      "Avalie os valores seguindo a estrutura da expressão.",
      "Use tabela-verdade para confirmar casos difíceis."
    ],
    "example": "P verdadeira e Q falsa. Quanto vale P→Q?",
    "solution": "Falsa: o antecedente ocorreu, mas a consequência não.",
    "trap": "O ou lógico inclusivo aceita ambos verdadeiros. Implicação não significa equivalência.",
    "recall": "Negue P e Q (P∧Q).",
    "answer": "¬P∨¬Q, pela lei de De Morgan.",
    "depth": "Tabelas-verdade, equivalências e negações."
  },
  "ACCESS 2027: Matemática · Sequências lógicas de números, letras e figuras": {
    "simple": "Uma sequência apresenta elementos em ordem. Procure uma regra que explique os termos dados.",
    "association": "Observe uma escada em que a diferença entre degraus pode crescer ou alternar.",
    "steps": [
      "Compare diferenças e razões.",
      "Teste alternância de regras ou subsequências.",
      "Para letras, examine posições no alfabeto especificado.",
      "Confirme a regra em todos os termos, não apenas nos últimos."
    ],
    "example": "2, 4, 8, 16, ... Qual próximo termo pela regra de duplicação?",
    "solution": "32.",
    "trap": "Sequências finitas admitem várias regras; escolha a que melhor se ajusta às pistas e alternativas.",
    "recall": "3, 6, 11, 18, ... com diferenças ímpares crescentes. Próximo?",
    "answer": "27: diferenças 3,5,7,9.",
    "depth": "PA, PG, alternâncias e padrões visuais."
  },
  "ACCESS 2027: Matemática · Conjuntos numéricos": {
    "simple": "Os números são classificados conforme suas propriedades, como inteiros, racionais e irracionais.",
    "association": "Imagine caixas encaixadas: inteiros estão nos racionais, que estão nos reais.",
    "steps": [
      "Verifique se o número é inteiro.",
      "Se não, veja se é fração de inteiros com denominador não nulo.",
      "Decimais finitos ou periódicos são racionais.",
      "Números reais não racionais são irracionais."
    ],
    "example": "−3, 1/2 e √2: quais são racionais?",
    "solution": "−3 e 1/2; √2 é irracional.",
    "trap": "Negativo não significa irracional; zero pertence aos inteiros e racionais.",
    "recall": "0,333... periódico é racional?",
    "answer": "Sim, equivale a 1/3.",
    "depth": "N, Z, Q, irracionais, reais e operações."
  },
  "ACCESS 2027: Matemática · Razões especiais": {
    "simple": "Uma razão compara grandezas por divisão, muitas vezes com uma unidade própria.",
    "association": "Velocidade é distância por tempo; densidade demográfica é população por área.",
    "steps": [
      "Identifique numerador e denominador.",
      "Converta unidades quando necessário.",
      "Efetue a divisão.",
      "Interprete o resultado na unidade correspondente."
    ],
    "example": "Um carro percorre 150 km em 3h. Velocidade média?",
    "solution": "150/3=50 km/h.",
    "trap": "Não confunda razão com diferença. Velocidade média não é média simples de velocidades em qualquer trajeto.",
    "recall": "100 pessoas vivem em 2 km². Densidade?",
    "answer": "50 habitantes/km².",
    "depth": "Escalas, velocidade, densidade e porcentagem."
  },
  "ACCESS 2027: Português · Concordância nominal": {
    "simple": "Adjetivos e outros termos variáveis precisam concordar com os nomes a que se referem.",
    "association": "Pense em etiquetas que acompanham gênero e número do substantivo.",
    "steps": [
      "Localize o substantivo de referência.",
      "Determine gênero e número.",
      "Identifique se o termo varia.",
      "Confira expressões invariáveis e casos especiais."
    ],
    "example": "As servidoras ficaram quite ou quites?",
    "solution": "Quites, pois quite varia em número.",
    "trap": "Menos não varia em gênero; não existe menas na norma-padrão.",
    "recall": "Complete: havia ___ pessoas (menos/menas).",
    "answer": "Menos pessoas.",
    "depth": "Adjetivos, particípios, anexo, bastante e expressões especiais."
  },
  "ACCESS 2027: Português · Figuras de linguagem e denotação/conotação": {
    "simple": "Denotação é o sentido mais literal; figuras de linguagem criam efeitos expressivos.",
    "association": "Dizer que uma ideia iluminou a equipe não significa que ela emitiu luz.",
    "steps": [
      "Leia a expressão no contexto.",
      "Teste se o sentido literal se sustenta.",
      "Identifique a relação: semelhança, associação, exagero ou contraste.",
      "Explique o efeito antes de escolher a classificação."
    ],
    "example": "A rede é a espinha dorsal da organização. Qual figura?",
    "solution": "Metáfora: atribui à rede a função de sustentação essencial.",
    "trap": "Nem toda expressão figurada é metáfora. Metonímia envolve associação, não necessariamente semelhança.",
    "recall": "Li Machado de Assis: autor no lugar da obra. Qual figura?",
    "answer": "Metonímia.",
    "depth": "Ironia, hipérbole, personificação e interpretação contextual."
  },
  "ACCESS 2027: Atualidades · Birigui: população e indicadores municipais": {
    "simple": "Indicadores municipais descrevem aspectos da população e do território em datas específicas.",
    "association": "Uma fotografia do censo e uma estimativa posterior não são o mesmo retrato estatístico.",
    "steps": [
      "Identifique o indicador.",
      "Confira data de referência e fonte.",
      "Diferencie censo e estimativa.",
      "Compare somente medidas equivalentes."
    ],
    "example": "Por que estimativa anual não é novo censo?",
    "solution": "É estimativa estatística, não nova contagem domiciliar completa.",
    "trap": "Não confunda ano da publicação e ano de referência.",
    "recall": "Qual fonte primária consultar para população municipal?",
    "answer": "IBGE, Cidades e Estados e tabelas de população.",
    "depth": "Dados de Birigui, território e revisão de indicadores com fonte oficial."
  },
  "ACCESS 2027: Atualidades · Birigui: economia regional e trabalho": {
    "simple": "O PIB mede produção econômica; emprego e renda mostram outras dimensões da realidade.",
    "association": "Uma empresa pode produzir muito sem distribuir o mesmo valor a cada funcionário.",
    "steps": [
      "Identifique o indicador: produção, renda ou ocupação.",
      "Confira o período e o recorte geográfico.",
      "Compare setores e fontes.",
      "Evite interpretar médias como distribuição individual."
    ],
    "example": "PIB per capita de R$40 mil garante salário de R$40 mil para cada morador?",
    "solution": "Não. É PIB dividido pela população, não remuneração individual.",
    "trap": "Produção municipal e renda dos moradores não são equivalentes.",
    "recall": "Qual indicador mede produção por habitante?",
    "answer": "PIB per capita.",
    "depth": "Economia regional e dados de emprego com fontes datadas."
  },
  "ACCESS 2027: Atualidades · Política: organização federativa brasileira": {
    "simple": "A Federação brasileira reúne entes autônomos, com competências constitucionais próprias.",
    "association": "Imagine níveis de administração que precisam cooperar sem serem países independentes.",
    "steps": [
      "Identifique o ente: União, estado, DF ou município.",
      "Separe autonomia e soberania.",
      "Verifique a competência envolvida.",
      "Observe responsabilidades compartilhadas."
    ],
    "example": "Qual órgão exerce o Legislativo municipal?",
    "solution": "Câmara Municipal.",
    "trap": "Autonomia municipal não é soberania internacional.",
    "recall": "Prefeitura integra qual Poder local?",
    "answer": "Executivo.",
    "depth": "Constituição e competências federativas."
  },
  "ACCESS 2027: Atualidades · Política: Executivo, Legislativo e Judiciário": {
    "simple": "Os Poderes desempenham funções típicas diferentes e mecanismos de controle recíproco.",
    "association": "Uma equipe estabelece regras, outra executa políticas e outra resolve conflitos segundo o direito; é uma analogia limitada.",
    "steps": [
      "Identifique a função descrita.",
      "Diferencie legislar, administrar e julgar.",
      "Observe o nível federativo.",
      "Considere funções atípicas quando forem relevantes."
    ],
    "example": "Uma Câmara Municipal aprova uma lei dentro de sua competência. Qual função predomina?",
    "solution": "Legislativa.",
    "trap": "Municípios não possuem Poder Judiciário municipal próprio no modelo constitucional brasileiro.",
    "recall": "Quem exerce função executiva municipal?",
    "answer": "Prefeito e administração municipal, conforme competências.",
    "depth": "Funções típicas, atípicas e fiscalização."
  },
  "ACCESS 2027: Atualidades · Política: eleições e cidadania": {
    "simple": "Eleições e direitos políticos são mecanismos de participação democrática regulados por normas.",
    "association": "Votar é uma forma de participação, mas cidadania também inclui direitos, deveres e controle social.",
    "steps": [
      "Identifique o direito ou dever em análise.",
      "Confira a esfera e o cargo em disputa.",
      "Diferencie instituições e funções.",
      "Consulte fontes oficiais para regras vigentes."
    ],
    "example": "Qual instituição disponibiliza informações oficiais sobre eleições?",
    "solution": "Justiça Eleitoral, especialmente o TSE.",
    "trap": "Não trate datas e regras de pleitos diferentes como intercambiáveis.",
    "recall": "Cidadania se limita ao voto?",
    "answer": "Não; envolve direitos e participação social mais amplos.",
    "depth": "Direitos políticos e informações oficiais atualizadas."
  },
  "ACCESS 2027: Atualidades · Economia: juros e política monetária": {
    "simple": "Juros representam custo do crédito ou remuneração do capital, conforme o contexto.",
    "association": "Tomar R$100 emprestados e devolver R$110 significa custo nominal de R$10, sem considerar outros encargos.",
    "steps": [
      "Identifique taxa, período e base.",
      "Diferencie taxa nominal e real.",
      "Observe o mecanismo de transmissão da política monetária.",
      "Confira decisão e data em fonte oficial."
    ],
    "example": "Taxa nominal de 10% e inflação de 5% no mesmo período. Ganho real?",
    "solution": "1,10/1,05−1≈4,76%.",
    "trap": "Não confunda Selic-meta com a taxa de qualquer empréstimo. Efeito sobre inflação não é imediato nem garantido.",
    "recall": "Juros reais consideram qual ajuste?",
    "answer": "Inflação no mesmo período.",
    "depth": "Banco Central, Copom, crédito e inflação."
  },
  "ACCESS 2027: Atualidades · Sociedade: educação e indicadores sociais": {
    "simple": "Indicadores de educação medem dimensões distintas, como acesso, permanência e aprendizagem.",
    "association": "Matricular-se, frequentar aulas e aprender são etapas relacionadas, mas não idênticas.",
    "steps": [
      "Identifique população e evento medidos.",
      "Confira denominador, período e método.",
      "Compare indicadores da mesma dimensão.",
      "Não infira causalidade de uma associação isolada."
    ],
    "example": "Matrículas aumentaram; desempenho ficou estável. Isso é impossível?",
    "solution": "Não. Acesso e aprendizagem podem evoluir de formas diferentes.",
    "trap": "Percentuais iguais com denominadores distintos não representam a mesma medida.",
    "recall": "Busca ativa escolar procura enfrentar qual problema?",
    "answer": "Exclusão e abandono escolar.",
    "depth": "Indicadores educacionais, IBGE e Inep."
  },
  "ACCESS 2027: Atualidades · Sociedade: SUS, atenção primária e prevenção": {
    "simple": "O SUS organiza ações e serviços de saúde. A atenção primária é um nível importante de acompanhamento, prevenção e coordenação do cuidado.",
    "association": "Uma unidade de referência acompanha necessidades ao longo do tempo e encaminha quando necessário.",
    "steps": [
      "Identifique necessidade e nível de atenção.",
      "Diferencie prevenção, promoção e tratamento.",
      "Observe coordenação e acesso à rede.",
      "Confira conceitos em fonte oficial."
    ],
    "example": "Vacinação e acompanhamento de condições comuns se relacionam com qual nível de atenção?",
    "solution": "Atenção primária, embora outras estruturas também possam participar.",
    "trap": "Atenção primária não significa atendimento de baixa importância.",
    "recall": "Universalidade significa acesso restrito a contribuintes?",
    "answer": "Não, o acesso à saúde no SUS não depende de contribuição individual.",
    "depth": "Princípios do SUS e organização da rede."
  },
  "ACCESS 2027: Atualidades · Tecnologia: transformação digital de serviços": {
    "simple": "Transformar digitalmente um serviço é melhorar o processo e a experiência, não apenas trocar papel por tela.",
    "association": "Um formulário digital que exige imprimir tudo mantém parte da burocracia anterior.",
    "steps": [
      "Identifique o problema do cidadão.",
      "Mapeie etapas e dados necessários.",
      "Simplifique antes de automatizar.",
      "Meça acessibilidade, tempo e resultado."
    ],
    "example": "Um portal elimina deslocamento desnecessário e permite acompanhar pedidos. Qual ganho?",
    "solution": "Melhoria de acesso e transparência do processo, se efetivamente disponível.",
    "trap": "Digitalização não elimina necessidade de inclusão, privacidade e alternativas de acesso.",
    "recall": "Qual cuidado é importante com cidadãos sem acesso à Internet?",
    "answer": "Acessibilidade e canais adequados de atendimento.",
    "depth": "Governo digital, interoperabilidade e inclusão."
  },
  "ACCESS 2027: Atualidades · Tecnologia: cibersegurança e cidadania": {
    "simple": "Cibersegurança protege sistemas, contas e informações contra riscos digitais.",
    "association": "Assim como uma chave da casa, credenciais precisam de proteção e mecanismos de recuperação.",
    "steps": [
      "Reconheça sinais de fraude.",
      "Verifique a origem por canal independente.",
      "Use controles adequados de autenticação.",
      "Registre e comunique incidentes pelos canais corretos."
    ],
    "example": "Uma mensagem pede senha com urgência e link desconhecido. O que fazer?",
    "solution": "Não inserir credenciais; confirmar a origem por canal oficial independente.",
    "trap": "HTTPS sozinho não comprova que um site pertence à instituição esperada.",
    "recall": "Uma senha e um PIN representam fatores diferentes?",
    "answer": "Não, ambos são conhecimento.",
    "depth": "Fraudes, resiliência e fontes oficiais datadas."
  },
  "ACCESS 2027: Atualidades · Energia: matriz elétrica e matriz energética": {
    "simple": "Matriz energética inclui fontes para todos os usos de energia; matriz elétrica trata especificamente da geração de eletricidade.",
    "association": "Combustível de transporte e eletricidade de uma tomada pertencem a recortes diferentes.",
    "steps": [
      "Identifique qual matriz o dado descreve.",
      "Confira fonte, período e unidade.",
      "Separe geração elétrica de consumo energético total.",
      "Não confunda capacidade instalada, produção e demanda."
    ],
    "example": "Gasolina usada em automóveis pertence a qual recorte mais amplo?",
    "solution": "Matriz energética.",
    "trap": "Percentual renovável na eletricidade não é automaticamente o percentual de toda a matriz energética.",
    "recall": "GW mede potência ou energia acumulada?",
    "answer": "Potência.",
    "depth": "Fontes, renovabilidade e dados do setor energético."
  },
  "ACCESS 2027: Atualidades · Energia: eficiência e consumo": {
    "simple": "Eficiência é obter resultado útil com menor uso de recursos; energia elétrica acumulada pode ser medida em kWh.",
    "association": "Duas lâmpadas com iluminação equivalente podem consumir potências diferentes.",
    "steps": [
      "Converta watts em quilowatts.",
      "Converta minutos em horas.",
      "Calcule E=P×t para potência constante.",
      "Compare consumos mantendo o resultado útil."
    ],
    "example": "Uma carga de 2 kW opera meia hora. Consumo?",
    "solution": "1 kWh.",
    "trap": "kW mede potência; kWh mede energia.",
    "recall": "Uma carga de 100 W opera 10h. Consumo?",
    "answer": "1 kWh.",
    "depth": "Eficiência, demanda e consumo."
  },
  "ACCESS 2027: Atualidades · Meio ambiente: desenvolvimento sustentável": {
    "simple": "Desenvolvimento sustentável procura compatibilizar necessidades humanas, economia e proteção ambiental.",
    "association": "Uma obra precisa atender hoje sem transferir custos ambientais desproporcionais ao futuro.",
    "steps": [
      "Identifique objetivo social, econômico e ambiental.",
      "Observe impactos e ciclo de vida.",
      "Compare alternativas e riscos.",
      "Avalie indicadores em vez de aceitar rótulos."
    ],
    "example": "Reduzir desperdício de água e manter serviço atende qual ideia?",
    "solution": "Eficiência de recursos e sustentabilidade.",
    "trap": "Sustentabilidade não é somente reciclagem nem ausência total de atividade econômica.",
    "recall": "O que significa avaliar ciclo de vida?",
    "answer": "Considerar impactos desde insumos até uso e descarte.",
    "depth": "ODS, gestão ambiental e políticas de sustentabilidade."
  },
  "ACCESS 2027: Atualidades · Meio ambiente: clima e eventos extremos": {
    "simple": "Tempo descreve condições de curto prazo; clima descreve padrões de longo prazo.",
    "association": "Um dia chuvoso é uma observação; décadas de chuvas ajudam a caracterizar o clima.",
    "steps": [
      "Separe evento isolado e tendência.",
      "Identifique ameaça, exposição e vulnerabilidade.",
      "Diferencie adaptação e mitigação.",
      "Confira fonte e período do indicador."
    ],
    "example": "Um município instala alertas e drenagem para enchentes. Qual foco?",
    "solution": "Adaptação e redução de risco de desastres.",
    "trap": "Um dia frio não invalida uma tendência climática de longo prazo.",
    "recall": "Reduzir emissões de gases de efeito estufa é principalmente o quê?",
    "answer": "Mitigação climática.",
    "depth": "Eventos extremos, adaptação e fontes meteorológicas."
  },
  "ACCESS 2027: Atualidades · Relações internacionais: ONU e organismos multilaterais": {
    "simple": "Organismos internacionais coordenam cooperação entre Estados em diferentes temas.",
    "association": "Um fórum de saúde e outro de comércio podem ter membros parecidos, mas funções distintas.",
    "steps": [
      "Identifique a organização pela finalidade.",
      "Diferencie membros, órgãos e competências.",
      "Confira mudanças de participação e datas.",
      "Não confunda fórum político com organismo especializado."
    ],
    "example": "Qual organismo das Nações Unidas atua em saúde internacional?",
    "solution": "OMS.",
    "trap": "ONU, OMS e OMC não são siglas intercambiáveis.",
    "recall": "Qual organismo é ligado à educação, ciência e cultura?",
    "answer": "UNESCO.",
    "depth": "ONU, organismos especializados e fóruns internacionais."
  },
  "ACCESS 2027: Atualidades · Segurança pública e cidadania": {
    "simple": "Segurança pública envolve prevenção, proteção de direitos e atuação institucional segundo competências legais.",
    "association": "Um risco social não se resolve apenas com uma medida; prevenção e resposta possuem papéis diferentes.",
    "steps": [
      "Identifique o problema e a instituição competente.",
      "Diferencie prevenção, investigação e resposta.",
      "Observe direitos e garantias.",
      "Compare indicadores e períodos com cuidado."
    ],
    "example": "Uma queda em registros de ocorrências prova sozinha redução de todos os crimes?",
    "solution": "Não; é preciso examinar tipo de registro, cobertura e contexto.",
    "trap": "Número registrado e número efetivamente ocorrido podem diferir.",
    "recall": "Por que comparar períodos equivalentes?",
    "answer": "Para reduzir distorções de sazonalidade e recorte.",
    "depth": "Competências constitucionais e indicadores de segurança."
  },
  "ACCESS 2027: Atualidades · Arte, literatura e patrimônio cultural": {
    "simple": "Patrimônio material inclui bens físicos; patrimônio imaterial inclui saberes e práticas culturais.",
    "association": "Um edifício histórico é um bem físico; o modo tradicional de fabricar um produto é um saber transmitido.",
    "steps": [
      "Identifique o bem ou prática.",
      "Diferencie material e imaterial.",
      "Observe contexto histórico e cultural.",
      "Confira eventual reconhecimento oficial."
    ],
    "example": "Uma celebração tradicional transmitida por gerações se aproxima de qual categoria?",
    "solution": "Patrimônio imaterial.",
    "trap": "Nem toda tradição é automaticamente registrada ou tombada.",
    "recall": "Um prédio histórico é material ou imaterial?",
    "answer": "Material.",
    "depth": "Literatura, artes e manifestações regionais com fontes."
  },
  "ACCESS 2027: Atualidades · Notícias e checagem de fontes": {
    "simple": "Uma notícia precisa ser compreendida com fato, data, contexto e evidência.",
    "association": "Uma postagem nova pode mostrar uma fotografia antiga: a data da postagem não muda o acontecimento.",
    "steps": [
      "Registre a data do acontecimento.",
      "Confira a data e fonte da publicação.",
      "Procure a fonte primária do dado.",
      "Separe fato confirmado, opinião e projeção."
    ],
    "example": "Notícia publicada hoje cita estatística de dois anos atrás. O dado virou atual?",
    "solution": "Não. Seu período de referência permanece antigo.",
    "trap": "Manchete viral não comprova veracidade.",
    "recall": "Dois índices usam universos diferentes. Podem ser comparados diretamente?",
    "answer": "Não, antes confira método e população.",
    "depth": "Rotina de atualidades com fontes oficiais."
  },
  "ACCESS 2027: TI · Arquitetura de computadores: CPU, registradores, cache e RAM": {
    "simple": "CPU executa instruções; registradores e cache mantêm dados próximos; RAM armazena dados em uso.",
    "association": "Uma bancada tem ferramentas na mão, na gaveta e no almoxarifado. Quanto mais perto, normalmente mais rápido e menor o espaço.",
    "steps": [
      "Separe processamento e armazenamento.",
      "Identifique registradores, cache e RAM.",
      "Observe latência, capacidade e volatilidade.",
      "Relacione gargalos ao trabalho executado."
    ],
    "example": "Qual memória normalmente guarda dados em uso e perde conteúdo ao desligar?",
    "solution": "RAM convencional.",
    "trap": "Cache não é sinônimo de disco; frequência de CPU isolada não determina desempenho.",
    "recall": "Registradores ficam próximos de qual componente?",
    "answer": "CPU.",
    "depth": "Hierarquia de memória, barramentos e desempenho."
  },
  "ACCESS 2027: TI · Servidores físicos e virtuais: ECC, vCPU e dimensionamento": {
    "simple": "Servidor físico fornece recursos reais; máquina virtual recebe recursos apresentados pelo hipervisor.",
    "association": "Um prédio físico pode abrigar vários apartamentos independentes, mas todos compartilham a estrutura.",
    "steps": [
      "Meça carga de CPU, RAM, armazenamento e rede.",
      "Identifique requisitos e picos.",
      "Dimensione recursos físicos e virtuais.",
      "Monitore contenção e margem de segurança."
    ],
    "example": "O que vCPU representa?",
    "solution": "Capacidade de processamento virtual apresentada à VM e escalonada sobre recursos físicos.",
    "trap": "Atribuir mais vCPUs não garante desempenho; ECC não elimina todos os erros.",
    "recall": "Para que serve memória ECC?",
    "answer": "Detectar e, conforme o mecanismo, corrigir determinados erros de memória.",
    "depth": "Virtualização, capacidade e disponibilidade."
  },
  "ACCESS 2027: TI · LAN, WLAN e WAN: alcance, acesso e segurança": {
    "simple": "LAN atende rede local; WLAN é uma rede local sem fio; WAN interliga redes a maiores distâncias.",
    "association": "Uma rede de escritório é local; ligar filiais por infraestrutura de operadoras forma uma conexão de alcance maior.",
    "steps": [
      "Identifique alcance e meio de transmissão.",
      "Separe rede lógica e meio físico.",
      "Confira equipamentos e protocolos usados.",
      "Avalie autenticação, segmentação e desempenho."
    ],
    "example": "Wi-Fi dentro de um escritório caracteriza qual tipo?",
    "solution": "WLAN.",
    "trap": "WAN não significa necessariamente Internet pública; uma WAN pode ser privada.",
    "recall": "Uma LAN precisa ser cabeada?",
    "answer": "Não; pode incluir enlaces sem fio.",
    "depth": "Topologias, Wi-Fi, enlaces e segurança."
  },
  "ACCESS 2027: TI · Switch, roteador, ponto de acesso e firewall": {
    "simple": "Switch encaminha quadros no enlace, roteador pacotes entre redes, AP conecta clientes sem fio e firewall controla tráfego conforme regras.",
    "association": "São funções diferentes, embora possam coexistir no mesmo equipamento.",
    "steps": [
      "Identifique o destino e a camada envolvida.",
      "Separe conectividade física e encaminhamento lógico.",
      "Verifique se há trânsito entre redes.",
      "Confira as regras de segurança."
    ],
    "example": "Qual equipamento tipicamente encaminha entre sub-redes IP?",
    "solution": "Roteador ou equipamento de camada 3.",
    "trap": "Um equipamento doméstico integrado não torna as quatro funções sinônimas.",
    "recall": "Qual função conecta clientes Wi-Fi à infraestrutura?",
    "answer": "Ponto de acesso.",
    "depth": "Camadas, endereços e filtragem."
  },
  "ACCESS 2027: TI · Monitoramento de redes: SNMP, Syslog e fluxos": {
    "simple": "Monitorar redes é coletar sinais sobre funcionamento, eventos e uso.",
    "association": "Um painel de carro mostra indicadores, luzes de alerta e histórico de falhas; cada informação serve a um diagnóstico.",
    "steps": [
      "Identifique se precisa de métrica, evento ou fluxo.",
      "Colete informações da fonte adequada.",
      "Compare com referência temporal e limites.",
      "Correlacione evidências antes de agir."
    ],
    "example": "Qual protocolo é associado a consulta de objetos gerenciáveis de equipamentos?",
    "solution": "SNMP.",
    "trap": "Syslog registra mensagens; SNMP não é sinônimo de captura integral de pacotes.",
    "recall": "Qual mecanismo envia mensagens de eventos para coleta central?",
    "answer": "Syslog.",
    "depth": "SNMPv3, logs, métricas e observabilidade."
  },
  "ACCESS 2027: TI · Orientação a objetos: encapsulamento, composição e contratos": {
    "simple": "Objetos reúnem estado e comportamento; contratos permitem usar implementações diferentes de forma consistente.",
    "association": "Uma interface de tomada define como conectar aparelhos sem exigir conhecer sua construção interna.",
    "steps": [
      "Identifique responsabilidades e estado.",
      "Proteja invariantes com operações válidas.",
      "Defina contratos claros.",
      "Prefira composição ou herança conforme o relacionamento real."
    ],
    "example": "Email e SMS implementam um contrato Notificador. Qual conceito permite trocar implementações?",
    "solution": "Polimorfismo.",
    "trap": "Encapsulamento não é apenas esconder dados; protege regras do objeto.",
    "recall": "Qual princípio favorece separar responsabilidades distintas?",
    "answer": "Responsabilidade única (SRP).",
    "depth": "Classes, interfaces, herança, composição e SOLID."
  },
  "ACCESS 2027: TI · Malware: vírus, worm, trojan e ransomware": {
    "simple": "Malware é software malicioso; tipos diferem por propagação e comportamento.",
    "association": "Compare um programa disfarçado, um que se espalha sozinho e um que torna arquivos inacessíveis.",
    "steps": [
      "Identifique comportamento e vetor de propagação.",
      "Separe disfarce, replicação e impacto.",
      "Relacione o risco ao controle adequado.",
      "Planeje contenção e recuperação com evidências."
    ],
    "example": "Malware que se propaga autonomamente pela rede: qual categoria típica?",
    "solution": "Worm.",
    "trap": "Um malware pode combinar características; ransomware não é necessariamente um worm.",
    "recall": "Qual tipo típico se apresenta como programa aparentemente legítimo?",
    "answer": "Trojan.",
    "depth": "Categorias, prevenção, detecção e resposta."
  },
  "ACCESS 2027: TI · Firewalls, IDS, IPS, logs e proteção de endpoints": {
    "simple": "Firewall aplica regras de tráfego; IDS detecta sinais; IPS pode atuar para bloquear; logs ajudam investigar.",
    "association": "Pense em portaria, alarme, mecanismo de bloqueio e livro de ocorrências.",
    "steps": [
      "Identifique o tráfego e o risco.",
      "Escolha prevenção, detecção ou resposta.",
      "Confira posicionamento e cobertura do controle.",
      "Use registros para validar e investigar."
    ],
    "example": "Qual sistema pode bloquear tráfego identificado como ataque em linha?",
    "solution": "IPS, conforme configuração.",
    "trap": "Firewall não substitui segurança de endpoints; IDS não bloqueia necessariamente.",
    "recall": "Qual recurso registra eventos para investigação posterior?",
    "answer": "Logs.",
    "depth": "Filtragem, sensores, EDR e correlação."
  }
}
