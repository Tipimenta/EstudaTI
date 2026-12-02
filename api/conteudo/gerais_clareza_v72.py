"""V72: revisão didática dos 19 tópicos de Conhecimentos Gerais.
Dados populacionais de Birigui conferidos no IBGE em 02/12/2026.
Não substitui atualização de atualidades nem conferência integral de fontes.
"""
from db import tx,now
KEY="content_birigui_gerais_clareza_v72"
PATCHES=[
  {
    "title": "ACCESS 2027: Atualidades · Birigui: população e indicadores municipais",
    "old": "O IBGE registra para Birigui 118.979 habitantes no Censo 2022, estimativa de 123.655 para 2026 e código municipal 3506508. Censo mede contagem em referência definida; estimativa anual é projeção estatística e não nova contagem domiciliar.",
    "new": "Para estudar os indicadores de Birigui, comece identificando **o que foi medido, em qual ano e por qual método**.\n\n| Indicador | Dado informado pelo IBGE em 02/12/2026 |\n|---|---|\n| População do Censo 2022 | 118.979 pessoas |\n| População estimada para 2026 | 123.655 pessoas |\n| Código do município | 3506508 |\n\nCenso é recenseamento em data de referência; estimativa anual é cálculo estatístico, não nova contagem domiciliar. A diferença aritmética entre os dois valores é 4.676 pessoas, mas não trate essa diferença como uma contagem direta de migração.\n\nDensidade demográfica divide população pela área territorial. A taxa de crescimento compara populações em períodos definidos. Consulte [IBGE Cidades e Estados — Birigui](https://www.ibge.gov.br/cidades-e-estados/sp/birigui.html) antes da prova, pois indicadores podem ser atualizados."
  },
  {
    "title": "ACCESS 2027: Atualidades · Birigui: economia regional e trabalho",
    "old": "A realidade socioeconômica municipal deve ser analisada por emprego, produção, renda, serviços, infraestrutura e relações com a região. O indicador PIB per capita representa produção anual dividida pela população, não salário médio individual.",
    "new": "Para interpretar a economia de Birigui, separe o que cada indicador mede. PIB mede produção de bens e serviços finais em determinado período; PIB per capita divide essa produção pela população.\n\n| Indicador | Pergunta que ajuda a responder |\n|---|---|\n| PIB | Quanto foi produzido economicamente? |\n| PIB per capita | Qual a produção média por habitante? |\n| Renda domiciliar per capita | Qual a renda por pessoa no domicílio? |\n| Empregos formais | Quantos vínculos formais existem conforme a fonte? |\n\nEm um município fictício com PIB de R$ 4 bilhões e 100 mil moradores, PIB per capita é R$ 40 mil. Isso não significa que cada morador recebeu essa renda. Compare anos, composição dos setores e metodologia, sem confundir produção com salário ou distribuição de renda."
  },
  {
    "title": "ACCESS 2027: Atualidades · Política: organização federativa brasileira",
    "old": "No Brasil há União, estados, Distrito Federal e municípios, cada qual com autonomia constitucional nos limites de suas competências. Soberania é atributo da República Federativa do Brasil, não de cada município separadamente.",
    "new": "A Federação brasileira distribui competências entre União, estados, Distrito Federal e municípios. São entes autônomos nos limites constitucionais, não países independentes.\n\n| Esfera | Exemplos de instituições |\n|---|---|\n| União | Presidência e Congresso Nacional |\n| Estado | Governo estadual e Assembleia Legislativa |\n| Distrito Federal | Governo e Câmara Legislativa |\n| Município | Prefeitura e Câmara Municipal |\n\nA soberania pertence à República Federativa do Brasil. Município possui autonomia política, administrativa e financeira nos termos da Constituição. O município organiza serviços de interesse local e atua em cooperação federativa em áreas como saúde e educação. Não confunda a esfera do ente com a função do Poder. Consulte os arts. 18 e 30 da Constituição."
  },
  {
    "title": "ACCESS 2027: Atualidades · Política: Executivo, Legislativo e Judiciário",
    "old": "Separação de Poderes organiza funções típicas e controles recíprocos. Executivo administra e executa políticas, Legislativo legisla e fiscaliza, Judiciário exerce jurisdição. Órgãos podem exercer funções atípicas previstas na legislação.",
    "new": "Para compreender a separação de Poderes, identifique a finalidade principal de cada função, sem supor que todas as atividades de um órgão sejam idênticas.\n\n| Poder | Função típica | Exemplo |\n|---|---|---|\n| Executivo | Administrar e executar políticas públicas | Implementar serviço municipal |\n| Legislativo | Legislar e fiscalizar | Câmara vota projeto de lei |\n| Judiciário | Exercer jurisdição | Tribunal decide litígio |\n\nUm tribunal que administra seus servidores exerce atividade administrativa, não jurisdicional. O município tem Executivo e Legislativo próprios, mas não um Poder Judiciário municipal. Controle recíproco e competências constitucionais impedem que separação signifique isolamento absoluto."
  },
  {
    "title": "ACCESS 2027: Atualidades · Política: eleições e cidadania",
    "old": "As eleições no Brasil seguem normas constitucionais e eleitorais: voto é direto, secreto e com valor igual, observado o regime aplicável. Eleições municipais escolhem prefeito, vice-prefeito e vereadores; cargos federais e estaduais seguem outro calendário.",
    "new": "Leia uma notícia eleitoral identificando ano, cargo, esfera e sistema de eleição. Na eleição municipal, a população escolhe prefeito, vice-prefeito e vereadores. Para prefeito, utiliza-se sistema majoritário; para vereador, proporcional, conforme as regras eleitorais.\n\nExemplo hipotético: 50 mil eleitores aptos, 40 mil comparecimentos e 10 mil ausências. Comparecimento = 40.000/50.000 = 80%; abstenção = 20%. Votos válidos são outra medida, pois votos brancos e nulos não integram essa contagem.\n\nNão confunda percentual de comparecimento com percentual obtido por um candidato entre os votos válidos. Para resultados e regras atualizadas, consulte o [TSE](https://www.tse.jus.br/)."
  },
  {
    "title": "ACCESS 2027: Atualidades · Economia: inflação e custo de vida",
    "old": "Inflação é aumento persistente do nível de preços medido por índices de cesta e metodologia específica, como IPCA do IBGE. A variação de um único produto não é por si inflação geral.",
    "new": "Inflação mede a variação do nível geral de preços segundo a cesta e metodologia do índice. O IPCA é um índice de preços ao consumidor calculado pelo IBGE. A alta de um produto sozinho não demonstra inflação geral.\n\n| Situação | Efeito |\n|---|---|\n| Inflação de 10% sobre índice 100 | Índice vai a 110 |\n| Mais 5% no período seguinte | Índice vai a 115,5 |\n| Desinflação | Taxa positiva desacelera; preços ainda podem subir |\n| Deflação | Variação negativa do índice no período |\n\nDois aumentos sucessivos de 10% geram 21% acumulados, não 20%. Para poder de compra, compare crescimento nominal com fator de preços: salário +8% e inflação +5% implicam ganho real de aproximadamente 2,86%, antes de outros fatores."
  },
  {
    "title": "ACCESS 2027: Atualidades · Economia: juros e política monetária",
    "old": "Juros representam custo/remuneração do dinheiro; a taxa Selic tem papel central na política monetária brasileira, mas não é idêntica a todo juro cobrado por bancos e empresas.",
    "new": "Juros são remuneração pelo uso do dinheiro ao longo do tempo. A Selic é taxa de referência da política monetária brasileira; o Copom define sua meta, e o Banco Central atua para implementá-la. O juro final do crédito inclui outros componentes e não é necessariamente igual à Selic.\n\nSe uma taxa anual passa de 10% para 11%, a diferença é 1 ponto percentual; a variação relativa é (11−10)/10=10%.\n\nEm geral, juros básicos mais altos tendem a encarecer crédito e moderar demanda, mas efeitos variam e ocorrem com defasagens. Não transforme tendências econômicas em certezas automáticas. Consulte comunicados e atas do [Banco Central](https://www.bcb.gov.br/) para valores vigentes."
  },
  {
    "title": "ACCESS 2027: Atualidades · Sociedade: educação e indicadores sociais",
    "old": "Taxas de escolarização, alfabetização e conclusão escolar descrevem dimensões distintas. Indicadores devem informar faixa etária, período e fonte. A educação básica compreende etapas regidas pela Constituição e pela Lei de Diretrizes e Bases.",
    "new": "Indicadores educacionais respondem a perguntas diferentes. Escolarização informa participação escolar no universo especificado; alfabetização trata da capacidade medida de ler e escrever; conclusão escolar mede etapas concluídas conforme a definição.\n\nSe uma cidade fictícia tem mil residentes de 6 a 14 anos e 980 frequentam escola conforme a metodologia, a taxa é 98%. Isso não significa que 98% terminaram o ensino médio.\n\nAntes de comparar municípios, confira faixa etária, período, fonte e denominador. Um dado antigo exibido em uma página atualizada não se torna automaticamente recente. Matrícula, aprendizagem, abandono e conclusão são dimensões distintas."
  },
  {
    "title": "ACCESS 2027: Atualidades · Sociedade: SUS, atenção primária e prevenção",
    "old": "O Sistema Único de Saúde trabalha com diretrizes de universalidade, integralidade e equidade, apoiadas por descentralização e participação social. Saúde pública envolve promoção, prevenção, assistência e vigilância.",
    "new": "O SUS reúne ações de promoção, proteção e recuperação da saúde. Universalidade significa acesso à saúde como direito; integralidade considera necessidades de cuidado em diferentes níveis; equidade busca reduzir desigualdades conforme necessidades.\n\n| Situação | Conceito predominante |\n|---|---|\n| Oferecer acesso sem discriminação indevida | Universalidade |\n| Articular prevenção, tratamento e acompanhamento | Integralidade |\n| Priorizar quem possui maior necessidade clínica | Equidade |\n\nA atenção primária é importante porta de entrada e coordenação do cuidado; casos especializados podem exigir encaminhamento. Incidência considera casos novos em população e período definidos; prevalência considera casos existentes em referência definida. Mais testes podem aumentar detecção sem provar aumento igual de transmissão."
  },
  {
    "title": "ACCESS 2027: Atualidades · Tecnologia: transformação digital de serviços",
    "old": "Transformação digital envolve redesenho de processos, dados, atendimento e integração, não apenas substituir papel por tela. Serviços municipais demandam acessibilidade, segurança e proteção de dados pessoais.",
    "new": "Digitalizar documentos e transformar serviços são coisas diferentes. Escanear um formulário troca o suporte; redesenhar o processo pode reduzir etapas, integrar informações legalmente e melhorar o resultado para o cidadão.\n\nExemplo: um portal permite solicitar licença, acompanhar andamento e receber resposta sem repetir documentos já disponíveis quando seu uso é permitido. Avalie segurança, acessibilidade, proteção de dados e alternativas de atendimento.\n\nIndicadores úteis incluem percentual de solicitações concluídas, tempo de atendimento e abandono. Número de downloads ou telas não demonstra sozinho qualidade do serviço. Um canal digital não deve ser confundido com obrigação de excluir atendimento assistido."
  },
  {
    "title": "ACCESS 2027: Atualidades · Tecnologia: cibersegurança e cidadania",
    "old": "Golpes digitais exploram engenharia social, roubo de credenciais, falsificação de mensagens e exposição indevida de dados. Segurança exige verificar origem, minimizar permissões e ativar mecanismos adequados de autenticação.",
    "new": "Golpes digitais frequentemente tentam induzir o usuário a agir antes de verificar. Imagine uma mensagem que parece vir do banco e pede código de autenticação para cancelar uma operação.\n\n1. Não compartilhe senha, código MFA ou token.\n2. Não use o link ou número de contato da própria mensagem.\n3. Acesse o aplicativo ou canal oficial conhecido de forma independente.\n4. Se houve exposição de credencial, siga a orientação de recuperação do serviço e encerre sessões indevidas.\n\nHTTPS protege a conexão com o domínio visitado, não garante honestidade do operador. MFA reduz certos riscos, mas não elimina phishing. Consulte orientações de segurança do [CERT.br](https://www.cert.br/)."
  },
  {
    "title": "ACCESS 2027: Atualidades · Energia: matriz elétrica e matriz energética",
    "old": "Matriz elétrica considera fontes usadas na geração de eletricidade; matriz energética abrange todas as formas de energia consumidas, inclusive transporte e indústria. Fontes renováveis incluem hidrelétrica, solar, eólica e biomassa em contextos definidos.",
    "new": "Matriz energética abrange fontes usadas em todas as formas de consumo de energia; matriz elétrica é o recorte das fontes usadas para gerar eletricidade.\n\n| Exemplo | Onde se encaixa |\n|---|---|\n| Gasolina utilizada no transporte | Matriz energética |\n| Eletricidade de usina solar | Matriz elétrica e energética |\n| Hidrelétrica | Fonte de geração elétrica renovável |\n| MW | Potência |\n| MWh | Energia ao longo do tempo |\n\nUma usina de 10 MW operando nessa potência durante 2 h produz 20 MWh. Potência instalada não equivale à energia efetivamente produzida. Para percentuais brasileiros, consulte o balanço e o ano de referência da [EPE](https://www.epe.gov.br/pt)."
  },
  {
    "title": "ACCESS 2027: Atualidades · Energia: eficiência e consumo",
    "old": "Eficiência energética visa obter serviço semelhante com menos consumo de energia, considerando condições de operação e investimento. Demanda de potência e consumo acumulado diferem.",
    "new": "Eficiência energética significa obter serviço semelhante com menor uso de energia, não apenas comprar equipamento de menor potência. Consumo, quando a potência é constante, é potência × tempo.\n\n| Equipamento | Uso | Energia |\n|---|---|---|\n| 1 kW | 5 h | 5 kWh |\n| 2 kW | 3 h | 6 kWh |\n| 100 W | 10 h | 1 kWh |\n\nConverta watts para quilowatts dividindo por mil. Compare equipamentos que oferecem desempenho equivalente. Se duas lâmpadas entregam iluminação semelhante e uma consome 10 W em vez de 60 W, a economia de energia depende das horas de uso. A economia financeira depende também da tarifa e de outras parcelas da conta."
  },
  {
    "title": "ACCESS 2027: Atualidades · Meio ambiente: desenvolvimento sustentável",
    "old": "Desenvolvimento sustentável busca conciliar dimensões ambientais, sociais e econômicas ao longo do tempo; ODS da Agenda 2030 organizam metas globais com indicadores acompanháveis.",
    "new": "Desenvolvimento sustentável considera necessidades atuais e futuras em dimensões econômicas, ambientais e sociais. Os Objetivos de Desenvolvimento Sustentável (ODS) da Agenda 2030 organizam metas internacionais e indicadores.\n\nExemplo: um programa municipal de reciclagem deve considerar impacto ambiental, condições de trabalho, custos, educação e destinação efetiva dos materiais. Toneladas coletadas não equivalem necessariamente a toneladas recicladas.\n\nPergunte qual resultado é medido, quais grupos são afetados e se há evidência para a alegação ambiental. Sustentabilidade não é sinônimo de crescimento econômico isolado nem de selo publicitário. Verifique indicadores, metas e acompanhamento."
  },
  {
    "title": "ACCESS 2027: Atualidades · Meio ambiente: clima e eventos extremos",
    "old": "Mudança climática envolve alterações persistentes de padrões de clima; evento meteorológico isolado é diferente de tendência de longo prazo. Mitigação reduz emissões ou amplia remoções; adaptação reduz vulnerabilidade aos impactos.",
    "new": "Tempo meteorológico descreve condições em determinado momento; clima descreve padrões estatísticos ao longo de períodos mais extensos. Um evento extremo não é, sozinho, prova suficiente de uma tendência climática.\n\n| Ação | Classificação |\n|---|---|\n| Reduzir uso de combustíveis fósseis | Mitigação |\n| Ampliar remoção de carbono | Mitigação |\n| Melhorar drenagem contra enchentes | Adaptação |\n| Implantar alerta para ondas de calor | Adaptação |\n\nMitigação atua sobre causas da mudança climática; adaptação reduz vulnerabilidade aos impactos. Uma ação pode contribuir para ambos. Para interpretar notícias, separe ocorrência, tendência, exposição, vulnerabilidade e estudos de atribuição."
  },
  {
    "title": "ACCESS 2027: Atualidades · Relações internacionais: ONU e organismos multilaterais",
    "old": "Organismos internacionais como ONU e agências especializadas promovem cooperação em paz, saúde, desenvolvimento e outros campos, mas possuem mandatos e regras de decisão distintas.",
    "new": "Organismos internacionais possuem finalidades e competências distintas. Cooperação não implica que todos possam impor as mesmas decisões aos países.\n\n| Organização | Área de atuação principal |\n|---|---|\n| ONU | Paz, segurança e cooperação internacional |\n| OMS | Saúde internacional |\n| UNESCO | Educação, ciência e cultura |\n| OMC | Regras e cooperação sobre comércio internacional |\n\nA OMS e a UNESCO integram o sistema das Nações Unidas como agências especializadas; a OMC possui estrutura própria. Examine o mandato, o documento e o órgão responsável quando ler notícias. Uma resolução, recomendação e tratado não têm automaticamente o mesmo efeito jurídico."
  },
  {
    "title": "ACCESS 2027: Atualidades · Segurança pública e cidadania",
    "old": "Segurança envolve políticas de prevenção, policiamento, investigação, justiça, proteção social e direitos fundamentais, conforme competências de cada órgão. Estatísticas de ocorrências dependem de registros e classificações.",
    "new": "Segurança pública envolve prevenção, resposta, investigação e políticas sociais, com responsabilidades distribuídas entre órgãos conforme a Constituição e a legislação.\n\nExemplo: uma cidade registrou 200 ocorrências em um ano e 240 no seguinte. O aumento registrado é 40/200=20%. Isso não demonstra sozinho aumento idêntico da incidência real: mudanças de registro, notificação e classificação podem influenciar os dados.\n\nCompare taxas por população, períodos e categorias equivalentes. Não confunda segurança pública com autorização irrestrita de vigilância. Direitos fundamentais, controle institucional e proteção de dados continuam relevantes."
  },
  {
    "title": "ACCESS 2027: Atualidades · Arte, literatura e patrimônio cultural",
    "old": "Patrimônio cultural pode incluir bens materiais e imateriais associados a memória e identidades sociais. Literatura, artes e manifestações regionais devem ser estudadas em relação a contexto histórico e relevância social, conforme conteúdo amplo do edital.",
    "new": "Patrimônio cultural envolve referências à identidade, ação e memória de grupos sociais. Pode ser material (edificações, objetos e sítios) ou imaterial (saberes, celebrações e formas de expressão).\n\n| Exemplo ilustrativo | Categoria |\n|---|---|\n| Edificação histórica | Material |\n| Técnica artesanal transmitida entre gerações | Imaterial |\n| Festa tradicional | Imaterial |\n| Obra ou acervo físico | Material |\n\nTombamento e registro são instrumentos de proteção distintos; não presuma reconhecimento oficial de todo exemplo. Em literatura e artes, relacione autor, obra, período, contexto e características, em vez de decorar listas soltas. Confira fontes culturais oficiais para fatos locais e reconhecimentos específicos."
  },
  {
    "title": "ACCESS 2027: Atualidades · Notícias e checagem de fontes",
    "old": "Conhecimentos Gerais exige acompanhar fatos municipais, regionais e nacionais, distinguindo data do acontecimento da publicação da notícia. Fontes oficiais e veículos confiáveis ajudam confirmar números e contexto.",
    "new": "Atualidades exigem leitura crítica e regular. Use uma ficha curta para cada notícia: acontecimento, data em que ocorreu, local, atores, fonte e relevância para o edital.\n\nExemplo fictício: notícia publicada dia 10 sobre um evento ocorrido dia 8. A data do fato é 8; a data da publicação é 10. Uma atualização posterior pode corrigir dados do texto original.\n\nDiferencie fato confirmado, declaração atribuída, opinião, hipótese e informação ainda não verificada. Confira fonte primária quando disponível e compare com outra fonte independente. Não memorize números sem ano e metodologia. Priorize fatos municipais, regionais e nacionais pertinentes ao programa."
  }
]

def repair(db):
    stats={"updated":0,"already_reviewed":0,"missing_or_changed":0}
    for p in PATCHES:
        row=db.one("""SELECT l.id,l.body FROM lessons l JOIN topics t ON t.id=l.topic_id
                       JOIN subjects s ON s.id=t.subject_id
                       WHERE t.name=? AND s.name='Conhecimentos Gerais' AND l.status='publicado'""",(p["title"],))
        if not row:
            stats["missing_or_changed"]+=1
            continue
        body=row["body"] or ""
        if p["new"] in body:
            stats["already_reviewed"]+=1
            continue
        if body.count(p["old"])!=1:
            stats["missing_or_changed"]+=1
            continue
        db.x("UPDATE lessons SET body=?,updated_at=? WHERE id=? AND body=?",
             (body.replace(p["old"],p["new"],1),now(),row["id"],body))
        stats["updated"]+=1
    return stats

def seed_gerais_clareza_v72_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
