"""V63: comentários das questões antigas de Português e Raciocínio Lógico.
Preserva enunciado, alternativas, gabarito, identidade e histórico.
"""
from db import tx, now, dumps, loads, fingerprint

KEY="content_birigui_editorial_v63"
ROWS=[
  {
    "subject": "Língua Portuguesa",
    "topic": "Interpretação de textos",
    "statement": "Na frase “Embora estivesse cansado, concluiu a tarefa”, o conectivo introduz ideia de:",
    "options": [
      "Causa",
      "Concessão",
      "Finalidade",
      "Conclusão"
    ],
    "answer": "B",
    "explanation": "“Embora” expressa concessão ou contraste com a expectativa.",
    "rationales": [
      "Causa indica motivo, como porque.",
      "“Embora” expressa concessão ou contraste com a expectativa.",
      "Finalidade indica objetivo, como para que.",
      "Conclusão indica consequência lógica, como portanto."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Interpretação de textos",
    "statement": "Qual alternativa é interpretação mais cautelosa de “Alguns candidatos estudam à noite”?",
    "options": [
      "Todos estudam à noite",
      "Nenhum estuda à noite",
      "Pelo menos parte estuda à noite",
      "Somente um estuda à noite"
    ],
    "answer": "C",
    "explanation": "“Alguns” indica parte do grupo, sem afirmar a totalidade.",
    "rationales": [
      "O enunciado não permite afirmar a totalidade.",
      "Contradiz a existência de candidatos que estudam à noite.",
      "“Alguns” indica parte do grupo, sem afirmar a totalidade.",
      "Alguns não fixa o número em exatamente um."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Interpretação: inferência e pressupostos",
    "statement": "Na frase \"A equipe voltou a revisar os backups\", há pressuposto de que:",
    "options": [
      "A equipe nunca havia revisado backups",
      "A equipe já revisava os backups antes",
      "Todos os backups estavam perdidos",
      "A revisão foi proibida"
    ],
    "answer": "B",
    "explanation": "\"Voltou a\" sinaliza retomada de ação anterior.",
    "rationales": [
      "Voltou a pressupõe ocorrência anterior.",
      "\"Voltou a\" sinaliza retomada de ação anterior.",
      "A frase não informa perda de backups.",
      "Não há indicação de proibição."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Interpretação: inferência e pressupostos",
    "statement": "Qual procedimento é mais seguro em uma questão de interpretação?",
    "options": [
      "Presumir informações não mencionadas",
      "Escolher alternativa com termos absolutos sem avaliar",
      "Fundamentar resposta em evidências do texto",
      "Usar preferências pessoais para preencher lacunas"
    ],
    "answer": "C",
    "explanation": "Inferência precisa ser sustentada por elementos textuais.",
    "rationales": [
      "Informações ausentes não podem ser presumidas sem suporte.",
      "Termos absolutos devem ser confrontados com o texto.",
      "Inferência precisa ser sustentada por elementos textuais.",
      "Preferências do leitor não substituem evidências."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Interpretação, inferência e pressuposição (aprofundamento)",
    "statement": "No trecho “Algumas equipes reduziram falhas após treinamento”, qual conclusão é logicamente sustentada?",
    "options": [
      "Todas as equipes eliminaram falhas",
      "Ao menos parte das equipes apresentou redução após treinamento",
      "Nenhuma equipe manteve falhas",
      "O treinamento foi a única causa possível"
    ],
    "answer": "B",
    "explanation": "O quantificador algumas permite afirmar uma parte; não autoriza generalização para todas ou causalidade exclusiva.",
    "rationales": [
      "Algumas não significa todas; reduzir não equivale a eliminar.",
      "O quantificador algumas permite afirmar uma parte; não autoriza generalização para todas ou causalidade exclusiva.",
      "Redução não exclui falhas remanescentes.",
      "A sequência temporal não demonstra causa exclusiva."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Interpretação, inferência e pressuposição (aprofundamento)",
    "statement": "Em “Marina voltou a revisar o conteúdo”, qual pressuposição é natural?",
    "options": [
      "Marina desistiu de estudar",
      "Marina revisou somente uma vez",
      "Marina já revisava antes",
      "Marina jamais estudou"
    ],
    "answer": "C",
    "explanation": "O verbo voltar a sugere ocorrência anterior da mesma atividade.",
    "rationales": [
      "Retomar revisão não implica desistência de estudar.",
      "A expressão não limita a quantidade de revisões.",
      "O verbo voltar a sugere ocorrência anterior da mesma atividade.",
      "Voltar a contradiz a ausência de atividade anterior."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Semântica: denotação e conotação",
    "statement": "Em \"Aquele analista é uma enciclopédia\", predomina:",
    "options": [
      "Denotação estrita",
      "Linguagem numérica",
      "Citação legislativa",
      "Conotação"
    ],
    "answer": "D",
    "explanation": "\"Enciclopédia\" é metáfora para grande conhecimento.",
    "rationales": [
      "A pessoa não é literalmente uma enciclopédia.",
      "Não há expressão quantitativa.",
      "Não há reprodução de norma legal.",
      "\"Enciclopédia\" é metáfora para grande conhecimento."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Semântica: denotação e conotação",
    "statement": "Qual uso é predominantemente denotativo?",
    "options": [
      "O prazo voou.",
      "A rede está engolindo pacotes.",
      "O gestor é uma rocha.",
      "A placa possui 16 portas de rede."
    ],
    "answer": "D",
    "explanation": "Descrição física objetiva usa sentido literal.",
    "rationales": [
      "Voar é empregado figuradamente para indicar rapidez do tempo.",
      "Engolir atribui sentido figurado à perda de pacotes.",
      "Rocha representa firmeza por metáfora.",
      "Descrição física objetiva usa sentido literal."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Oficina: Reescrita de enunciados preservando sentido",
    "statement": "No texto “Alguns servidores foram atualizados”, qual reescrita conserva a informação expressa?",
    "options": [
      "Nenhum servidor recebeu atualização",
      "Todos os servidores receberam atualização",
      "A maioria absoluta dos servidores foi atualizada",
      "Parte dos servidores recebeu atualização"
    ],
    "answer": "D",
    "explanation": "Alguns permite afirmar uma parte não especificada; não autoriza totalidade nem maioria.",
    "rationales": [
      "Nenhum contradiz a informação de que houve atualização.",
      "Alguns não implica totalidade.",
      "Não há quantidade suficiente para afirmar maioria.",
      "Alguns permite afirmar uma parte não especificada; não autoriza totalidade nem maioria."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Oficina: Reescrita de enunciados preservando sentido",
    "statement": "Em “Embora houvesse redundância, o serviço caiu”, a substituição que conserva a relação concessiva é:",
    "options": [
      "Por causa da redundância, o serviço caiu",
      "Como havia redundância, o serviço caiu",
      "Apesar de existir redundância, houve indisponibilidade",
      "Assim que a redundância terminou, o serviço caiu"
    ],
    "answer": "C",
    "explanation": "Apesar de expressa concessão, enquanto as demais alternativas introduzem causa ou tempo não afirmados.",
    "rationales": [
      "Por causa de introduz causalidade.",
      "Como, nesse contexto, indica causa.",
      "Apesar de expressa concessão, enquanto as demais alternativas introduzem causa ou tempo não afirmados.",
      "Assim que indica tempo e pressupõe término não informado."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Concordância e pontuação",
    "statement": "Qual frase está de acordo com a norma-padrão?",
    "options": [
      "Houveram muitos erros",
      "Havia muitos erros",
      "Existia muitos erros",
      "Fazem dois anos"
    ],
    "answer": "B",
    "explanation": "Haver com sentido de existir é impessoal: “havia muitos erros”.",
    "rationales": [
      "Haver existencial permanece singular: houve.",
      "Haver com sentido de existir é impessoal: “havia muitos erros”.",
      "Existir concorda com erros: existiam.",
      "Fazer indicando tempo decorrido fica no singular."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Concordância e pontuação",
    "statement": "Qual pontuação é inadequada em frase simples sem intercalação?",
    "options": [
      "Os técnicos concluíram o serviço.",
      "Hoje, os técnicos concluíram o serviço.",
      "Os técnicos, concluíram o serviço.",
      "Os técnicos concluíram, hoje, o serviço."
    ],
    "answer": "C",
    "explanation": "Não se deve separar sujeito de predicado com vírgula nessa construção.",
    "rationales": [
      "A ligação entre sujeito e verbo está correta.",
      "Adjunto temporal inicial pode receber vírgula.",
      "Não se deve separar sujeito de predicado com vírgula nessa construção.",
      "Hoje está intercalado entre vírgulas, o que é admissível."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Concordância verbal e haver/fazer",
    "statement": "Qual frase respeita a norma-padrão?",
    "options": [
      "Fazem três anos que trabalho aqui.",
      "Existia muitos servidores.",
      "Havia vários servidores disponíveis.",
      "Haviam vários servidores disponíveis."
    ],
    "answer": "C",
    "explanation": "Haver existencial é impessoal: havia.",
    "rationales": [
      "Fazer indicando tempo decorrido é impessoal.",
      "Existir concorda com servidores: existiam.",
      "Haver existencial é impessoal: havia.",
      "Haver existencial não vai ao plural."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Concordância verbal e haver/fazer",
    "statement": "Qual frase apresenta concordância adequada?",
    "options": [
      "Existem diferentes alternativas.",
      "Existe diferentes alternativas.",
      "Fazem muito tempo.",
      "Houveram falhas de rede."
    ],
    "answer": "A",
    "explanation": "Existir é verbo pessoal e concorda com \"alternativas\".",
    "rationales": [
      "Existir é verbo pessoal e concorda com \"alternativas\".",
      "O sujeito alternativas está no plural: existem.",
      "Fazer em expressão temporal fica no singular.",
      "Haver existencial fica no singular: houve falhas."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Concordância verbal: sujeito composto e impessoalidade",
    "statement": "Qual forma respeita a norma-padrão?",
    "options": [
      "Existe muitas questões na prova.",
      "Haviam diversos arquivos no servidor.",
      "Fazem dois anos que estudo.",
      "Havia diversos arquivos no servidor."
    ],
    "answer": "D",
    "explanation": "Haver no sentido de existir é impessoal e permanece no singular.",
    "rationales": [
      "Existir deve concordar: existem muitas questões.",
      "Haver no sentido existencial permanece no singular.",
      "Fazer indicando tempo decorrido não vai ao plural.",
      "Haver no sentido de existir é impessoal e permanece no singular."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Crase e regência",
    "statement": "Qual construção emprega crase adequadamente?",
    "options": [
      "O relatório se refere à norma vigente.",
      "O relatório se refere à analisar os dados.",
      "Enviei o e-mail à Carlos.",
      "Começou à instalar o sistema."
    ],
    "answer": "A",
    "explanation": "Referir-se exige preposição a e \"norma\" admite artigo a.",
    "rationales": [
      "Referir-se exige preposição a e \"norma\" admite artigo a.",
      "Antes de infinitivo não há artigo feminino para a fusão.",
      "Carlos é nome masculino nesse contexto.",
      "Instalar é infinitivo e não admite artigo feminino."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Crase e regência",
    "statement": "Em qual alternativa a crase é inadequada?",
    "options": [
      "Dirigiu-se à sala.",
      "Obedeceu à regra.",
      "Encaminhou o pedido à gerente.",
      "Começou à trabalhar cedo."
    ],
    "answer": "D",
    "explanation": "Não há artigo feminino antes do verbo infinitivo \"trabalhar\".",
    "rationales": [
      "Dirigir-se a + a sala permite crase.",
      "Obedecer a + a regra permite crase.",
      "Encaminhar a + a gerente permite crase.",
      "Não há artigo feminino antes do verbo infinitivo \"trabalhar\"."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Crase e regência: condições de ocorrência",
    "statement": "Qual frase apresenta uso adequado de crase?",
    "options": [
      "Enviou o arquivo à Pedro.",
      "Começou à estudar cedo.",
      "Acessou à sistema remotamente.",
      "Referiu-se à legislação vigente."
    ],
    "answer": "D",
    "explanation": "Referir-se exige a preposição a e legislação admite artigo feminino a.",
    "rationales": [
      "Não há artigo feminino diante de Pedro.",
      "Estudar é infinitivo, sem artigo feminino.",
      "Sistema é masculino; acessar é transitivo direto nesse uso.",
      "Referir-se exige a preposição a e legislação admite artigo feminino a."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Pontuação: sujeito e predicado",
    "statement": "Qual pontuação está inadequada?",
    "options": [
      "Os logs, após a análise, foram arquivados.",
      "Senhores, iniciem a reunião.",
      "Os administradores, finalizaram a instalação.",
      "Ontem, revisamos os logs."
    ],
    "answer": "C",
    "explanation": "Não se separa sujeito de predicado por vírgula nessa estrutura.",
    "rationales": [
      "A expressão após a análise está intercalada entre duas vírgulas.",
      "Senhores é vocativo separado por vírgula.",
      "Não se separa sujeito de predicado por vírgula nessa estrutura.",
      "Ontem é adjunto adverbial deslocado."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Pontuação: sujeito e predicado",
    "statement": "Em \"Equipe, verifique os alertas\", a vírgula separa:",
    "options": [
      "Objeto indireto",
      "Predicativo",
      "Vocativo",
      "Sujeito composto"
    ],
    "answer": "C",
    "explanation": "\"Equipe\" é chamamento direto (vocativo).",
    "rationales": [
      "Equipe não completa verbo mediante preposição.",
      "Não atribui característica a sujeito ou objeto.",
      "\"Equipe\" é chamamento direto (vocativo).",
      "Equipe é chamamento, não sujeito composto."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Pontuação: orações e restrições",
    "statement": "Na frase “Os técnicos que estavam de plantão atenderam”, a oração subordinada é:",
    "options": [
      "Coordenada conclusiva",
      "Restritiva",
      "Oração principal",
      "Explicativa isolada"
    ],
    "answer": "B",
    "explanation": "Sem vírgulas, a oração relativa delimita quais técnicos atenderam.",
    "rationales": [
      "A oração introduzida por que é subordinada adjetiva, não coordenada.",
      "Sem vírgulas, a oração relativa delimita quais técnicos atenderam.",
      "A oração principal contém o verbo atenderam.",
      "Explicativa viria isolada por vírgulas."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Coesão: referência e conectivos",
    "statement": "Qual conectivo é tipicamente adversativo?",
    "options": [
      "Logo conclusivo",
      "Entretanto",
      "Portanto",
      "Porque causal"
    ],
    "answer": "B",
    "explanation": "\"Entretanto\" introduz oposição ou contraste.",
    "rationales": [
      "Logo geralmente indica conclusão.",
      "\"Entretanto\" introduz oposição ou contraste.",
      "Portanto indica conclusão.",
      "Porque introduz causa ou explicação."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Coesão: referência e conectivos",
    "statement": "Qual aspecto textual diz respeito à relação lógica global das ideias?",
    "options": [
      "Acentuação isoladamente",
      "Flexão verbal exclusivamente",
      "Tamanho da fonte",
      "Coerência"
    ],
    "answer": "D",
    "explanation": "Coerência envolve consistência de sentido e relações entre enunciados.",
    "rationales": [
      "Acentuação é convenção ortográfica.",
      "Flexão verbal é recurso gramatical, não a consistência global.",
      "Tamanho da fonte é propriedade visual.",
      "Coerência envolve consistência de sentido e relações entre enunciados."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Sintaxe: oração e funções",
    "statement": "Em \"Os técnicos instalaram o programa\", \"o programa\" exerce função de:",
    "options": [
      "Objeto direto",
      "Sujeito",
      "Vocativo",
      "Aposto"
    ],
    "answer": "A",
    "explanation": "Completa o verbo transitivo \"instalar\" sem preposição obrigatória.",
    "rationales": [
      "Completa o verbo transitivo \"instalar\" sem preposição obrigatória.",
      "O sujeito é os técnicos.",
      "Não constitui chamamento.",
      "Não explica nem renomeia outro termo nominal."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Sintaxe: oração e funções",
    "statement": "Em \"Os técnicos chegaram ontem\", \"ontem\" indica:",
    "options": [
      "Predicativo do objeto",
      "Adjunto adverbial de tempo",
      "Objeto direto",
      "Sujeito oculto"
    ],
    "answer": "B",
    "explanation": "\"Ontem\" acrescenta circunstância temporal.",
    "rationales": [
      "Ontem não atribui característica a objeto.",
      "\"Ontem\" acrescenta circunstância temporal.",
      "Chegar não exige objeto direto nesse contexto.",
      "O sujeito está explícito: os técnicos."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Ortografia e acentuação",
    "statement": "Qual palavra é proparoxítona e recebe acento por essa regra?",
    "options": [
      "Caderno",
      "Lógico",
      "Computador",
      "Servidor"
    ],
    "answer": "B",
    "explanation": "A sílaba tônica de ló-gi-co é a antepenúltima.",
    "rationales": [
      "Caderno é paroxítona.",
      "A sílaba tônica de ló-gi-co é a antepenúltima.",
      "Computador é oxítona.",
      "Servidor é oxítona."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Ortografia e acentuação",
    "statement": "Qual afirmação sobre proparoxítonas está correta?",
    "options": [
      "Todas são acentuadas na norma-padrão",
      "Nenhuma recebe acento",
      "Apenas as terminadas em a são acentuadas",
      "Todas terminam em ditongo"
    ],
    "answer": "A",
    "explanation": "A regra geral manda acentuar proparoxítonas.",
    "rationales": [
      "A regra geral manda acentuar proparoxítonas.",
      "A norma determina acento nas proparoxítonas.",
      "A regra independe de terminar em a.",
      "Não é necessário terminar em ditongo."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Concordância, regência, crase e pontuação (aprofundamento)",
    "statement": "Assinale a frase adequada à norma-padrão para o verbo haver no sentido de existir.",
    "options": [
      "Houveram três incidentes registrados",
      "Haviam existido três incidentes sem sujeito",
      "Haviam três incidentes registrados",
      "Havia três incidentes registrados"
    ],
    "answer": "D",
    "explanation": "Haver impessoal em sentido existencial permanece no singular: havia, houve, haverá.",
    "rationales": [
      "Houve, e não houveram, expressa existência impessoal.",
      "Existir é pessoal e pode ter sujeito; a alternativa não apresenta o haver existencial pedido.",
      "Haviam está indevidamente no plural.",
      "Haver impessoal em sentido existencial permanece no singular: havia, houve, haverá."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Concordância, regência, crase e pontuação (aprofundamento)",
    "statement": "Qual redação apresenta corretamente o uso de crase?",
    "options": [
      "Voltamos à revisar o sistema",
      "O relatório foi enviado à diretoria",
      "Começou à trabalhar cedo",
      "O curso é destinado à todos os candidatos"
    ],
    "answer": "B",
    "explanation": "Enviar a + a diretoria produz à; antes de verbo e do indefinido todos nas formas apresentadas não há artigo feminino.",
    "rationales": [
      "Antes de revisar, infinitivo, não ocorre fusão com artigo.",
      "Enviar a + a diretoria produz à; antes de verbo e do indefinido todos nas formas apresentadas não há artigo feminino.",
      "Trabalhar é infinitivo.",
      "Todos não admite artigo feminino nesse contexto."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Coesão, coerência e reescrita de períodos (aprofundamento)",
    "statement": "A troca de “embora” por “porque” em um período geralmente altera qual relação?",
    "options": [
      "Concessão para concessão sem mudanças",
      "Comparação para enumeração necessariamente",
      "Concessão para causa/explicação",
      "Tempo para lugar"
    ],
    "answer": "C",
    "explanation": "Embora expressa concessão; porque frequentemente introduz causa ou explicação, então a troca pode alterar sentido.",
    "rationales": [
      "Porque não mantém a relação concessiva.",
      "Nenhum desses conectivos indica necessariamente comparação ou enumeração.",
      "Embora expressa concessão; porque frequentemente introduz causa ou explicação, então a troca pode alterar sentido.",
      "Não se trata de relação espacial ou temporal."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Coesão, coerência e reescrita de períodos (aprofundamento)",
    "statement": "Qual expressão é equivalente à negação de “Todos os computadores estão atualizados”?",
    "options": [
      "Nenhum computador está atualizado",
      "Pelo menos um está atualizado",
      "Todos os computadores estão desatualizados",
      "Pelo menos um computador não está atualizado"
    ],
    "answer": "D",
    "explanation": "Negar uma afirmação universal produz a existência de um contraexemplo.",
    "rationales": [
      "Nenhum atualizado é mais forte que a negação exigida.",
      "Um atualizado não contradiz todos atualizados.",
      "Todos desatualizados é apenas um caso particular da negação.",
      "Negar uma afirmação universal produz a existência de um contraexemplo."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Coesão, coerência e conectivos",
    "statement": "Qual conectivo normalmente introduz contraste?",
    "options": [
      "Entretanto",
      "Logo",
      "Assim",
      "Portanto"
    ],
    "answer": "A",
    "explanation": "Entretanto marca oposição ou ressalva.",
    "rationales": [
      "Entretanto marca oposição ou ressalva.",
      "Logo costuma indicar conclusão.",
      "Assim normalmente indica conclusão ou modo, conforme contexto.",
      "Portanto introduz conclusão."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Oficina: Clareza, correção e precisão em parecer técnico",
    "statement": "Qual frase está adequada à norma-padrão e não faz promessa técnica sem evidência?",
    "options": [
      "Houveram falhas, mas a equipe corrigiu tudo definitivamente.",
      "Os computadores, apresentaram erro e já garante solução.",
      "Foi identificado erros, e o sistema nunca mais falhará.",
      "Foram identificados erros, e a equipe está verificando a estabilidade."
    ],
    "answer": "D",
    "explanation": "Concordância e formulação cautelosa tornam a primeira redação mais precisa; as outras têm erros ou afirmações absolutas.",
    "corrected_explanation": "A alternativa D usa concordância correta em “Foram identificados erros” e relata a verificação da estabilidade sem prometer ausência de falhas futuras.",
    "rationales": [
      "Houveram está incorreto no sentido de existir; corrigiu tudo definitivamente é afirmação absoluta.",
      "A vírgula separa sujeito e verbo, e garante não concorda com computadores.",
      "Foram identificados seria a concordância adequada; nunca mais falhará não tem suporte.",
      "A alternativa D usa concordância correta em “Foram identificados erros” e relata a verificação da estabilidade sem prometer ausência de falhas futuras."
    ]
  },
  {
    "subject": "Língua Portuguesa",
    "topic": "Oficina: Clareza, correção e precisão em parecer técnico",
    "statement": "Qual reescrita mantém a hipótese, sem apresentá-la como fato confirmado?",
    "options": [
      "Os indícios sugerem falha de DNS, sujeita a validação.",
      "A causa comprovada é o DNS, independentemente de testes.",
      "O DNS sempre provoca qualquer falha de acesso.",
      "O problema foi resolvido sem necessidade de evidência."
    ],
    "answer": "A",
    "explanation": "Indícios sugerem hipótese e preservam necessidade de verificação; as demais extrapolam a evidência.",
    "rationales": [
      "Indícios sugerem hipótese e preservam necessidade de verificação; as demais extrapolam a evidência.",
      "Transforma hipótese em certeza sem validação.",
      "Generaliza indevidamente todas as falhas de acesso.",
      "Afirma resolução sem evidência."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Proposições e implicação",
    "statement": "Quando a implicação P→Q é falsa?",
    "options": [
      "P falsa, Q falsa",
      "P verdadeira, Q falsa",
      "P falsa, Q verdadeira",
      "P verdadeira, Q verdadeira"
    ],
    "answer": "B",
    "explanation": "Implicação falha apenas se a premissa é verdadeira e a conclusão é falsa.",
    "rationales": [
      "Com antecedente falso, a implicação material é verdadeira.",
      "Implicação falha apenas se a premissa é verdadeira e a conclusão é falsa.",
      "Antecedente falso não produz a única linha falsa.",
      "Antecedente e consequente verdadeiros satisfazem a implicação."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Proposições e implicação",
    "statement": "Qual é a negação de “Todos os servidores usam VPN”?",
    "options": [
      "Nenhum usa VPN",
      "Algum servidor não usa VPN",
      "Todos usam MFA",
      "Alguns usam VPN"
    ],
    "answer": "B",
    "explanation": "A negação de universal afirmativa é a existência de contraexemplo.",
    "rationales": [
      "Nenhum é mais forte que a negação; basta um contraexemplo.",
      "A negação de universal afirmativa é a existência de contraexemplo.",
      "Uso de MFA não nega a afirmação sobre VPN.",
      "Existir usuário de VPN é compatível com todos usarem VPN."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Tabelas-verdade e conectivos",
    "statement": "Se P é verdadeiro e Q é falso, qual valor de P∨Q?",
    "options": [
      "Verdadeiro",
      "Falso",
      "Indeterminado necessariamente",
      "Não é proposição"
    ],
    "answer": "A",
    "explanation": "Disjunção inclusiva é verdadeira se pelo menos um operando é verdadeiro.",
    "rationales": [
      "Disjunção inclusiva é verdadeira se pelo menos um operando é verdadeiro.",
      "Disjunção só é falsa quando ambos os operandos são falsos.",
      "Os valores de P e Q determinam o resultado.",
      "P∨Q é uma proposição composta com valor lógico."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Tabelas-verdade e conectivos",
    "statement": "Quando P↔Q é verdadeiro?",
    "options": [
      "Somente quando P é falso e Q verdadeiro",
      "Sempre que P é verdadeiro",
      "Somente quando P verdadeiro e Q falso",
      "Quando P e Q têm o mesmo valor lógico"
    ],
    "answer": "D",
    "explanation": "Bicondicional é verdadeiro para valores iguais.",
    "rationales": [
      "Valores diferentes tornam o bicondicional falso.",
      "P verdadeiro com Q falso torna a fórmula falsa.",
      "V e F são diferentes, logo o bicondicional é falso.",
      "Bicondicional é verdadeiro para valores iguais."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Implicação e contrapositiva",
    "statement": "Qual é a contrapositiva de P→Q?",
    "options": [
      "¬Q→¬P",
      "Q→P",
      "¬P→¬Q",
      "P↔Q"
    ],
    "answer": "A",
    "explanation": "Contrapositiva nega e inverte termos.",
    "rationales": [
      "Contrapositiva nega e inverte termos.",
      "Q→P é a recíproca.",
      "¬P→¬Q é a inversa.",
      "P↔Q é bicondicional, geralmente mais forte."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Implicação e contrapositiva",
    "statement": "Qual atribuição torna P→Q falsa?",
    "options": [
      "P falsa e Q falsa",
      "P falsa e Q verdadeira",
      "P verdadeira e Q verdadeira",
      "P verdadeira e Q falsa"
    ],
    "answer": "D",
    "explanation": "Implicação falha quando antecedente ocorre e consequente não.",
    "rationales": [
      "Antecedente falso torna a condicional material verdadeira.",
      "F→V também é verdadeira.",
      "V→V é verdadeira.",
      "Implicação falha quando antecedente ocorre e consequente não."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Quantificadores e negação",
    "statement": "Negação de \"Todos os técnicos conhecem Linux\":",
    "options": [
      "Algum técnico conhece Linux",
      "Algum técnico não conhece Linux",
      "Nenhum técnico conhece Linux",
      "Todos conhecem Windows"
    ],
    "answer": "B",
    "explanation": "Negação de universal afirma um contraexemplo.",
    "rationales": [
      "Algum conhecer Linux é compatível com todos conhecerem.",
      "Negação de universal afirma um contraexemplo.",
      "Nenhum conhecer é uma situação mais restritiva que a negação.",
      "Conhecer Windows não contradiz conhecer Linux."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Quantificadores e negação",
    "statement": "Negação de \"Existe servidor indisponível\":",
    "options": [
      "Existe um servidor disponível",
      "Nenhum servidor existe",
      "Alguns servidores estão disponíveis",
      "Todos os servidores estão disponíveis"
    ],
    "answer": "D",
    "explanation": "Negar ∃ indisponível resulta ∀ disponível.",
    "rationales": [
      "Um servidor disponível não exclui a existência de outro indisponível.",
      "Negar existência de servidor indisponível não significa negar existência de servidores.",
      "Disponibilidade de alguns não garante ausência de indisponibilidade.",
      "Negar ∃ indisponível resulta ∀ disponível."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Proposições, implicação e equivalências (aprofundamento)",
    "statement": "Qual é a negação lógica de P → Q?",
    "options": [
      "Q → P",
      "P ∧ ¬Q",
      "¬P ∨ Q",
      "¬P → ¬Q"
    ],
    "answer": "B",
    "explanation": "Implicação é falsa exatamente quando antecedente é verdadeiro e consequente falso; sua negação expressa essa situação.",
    "rationales": [
      "Q→P é a recíproca, não a negação.",
      "Implicação é falsa exatamente quando antecedente é verdadeiro e consequente falso; sua negação expressa essa situação.",
      "¬P∨Q equivale à própria implicação.",
      "¬P→¬Q é a inversa, não a negação."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Proposições, implicação e equivalências (aprofundamento)",
    "statement": "Qual expressão é equivalente a P → Q?",
    "options": [
      "¬Q → ¬P",
      "¬P ∧ ¬Q",
      "P ∧ Q",
      "Q → P"
    ],
    "answer": "A",
    "explanation": "Contrapositiva é equivalente à implicação original; recíproca não é em geral.",
    "rationales": [
      "Contrapositiva é equivalente à implicação original; recíproca não é em geral.",
      "¬P∧¬Q exige ambos falsos, o que não caracteriza toda implicação verdadeira.",
      "P∧Q exige ambos verdadeiros; a implicação também vale com P falso.",
      "A recíproca pode ter valor diferente da original."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Condicional, contrapartida e contrapositiva",
    "statement": "Qual fórmula é equivalente a P→Q?",
    "options": [
      "Q→P",
      "¬P→¬Q",
      "P∧Q",
      "¬Q→¬P"
    ],
    "answer": "D",
    "explanation": "Contrapositiva preserva a tabela-verdade da condicional.",
    "rationales": [
      "Recíproca não é equivalente em geral.",
      "Inversa não é equivalente em geral.",
      "Conjunção exige ambos verdadeiros, enquanto a condicional admite outras linhas.",
      "Contrapositiva preserva a tabela-verdade da condicional."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Leis de De Morgan e negação",
    "statement": "Qual negação de P∨Q?",
    "options": [
      "¬P∧¬Q",
      "P∧Q",
      "¬P→Q",
      "¬P∨¬Q"
    ],
    "answer": "A",
    "explanation": "Lei de De Morgan: negue os termos e inverta o conectivo.",
    "rationales": [
      "Lei de De Morgan: negue os termos e inverta o conectivo.",
      "A conjunção dos termos originais não representa a negação.",
      "¬P→Q equivale a P∨Q, isto é, à disjunção original.",
      "¬P∨¬Q é a negação de P∧Q."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Conjuntos e inclusão-exclusão",
    "statement": "Se |A|=22, |B|=18 e |A∩B|=8, quanto é |A∪B|?",
    "options": [
      "30",
      "32",
      "48",
      "40"
    ],
    "answer": "B",
    "explanation": "Pelo princípio da inclusão-exclusão, somamos 22 e 18, mas subtraímos os 8 elementos presentes em ambos os conjuntos para não contá-los duas vezes: 22+18−8=32.",
    "rationales": [
      "30 exigiria descontar 10, mas a interseção tem 8.",
      "Pelo princípio da inclusão-exclusão, somamos 22 e 18, mas subtraímos os 8 elementos presentes em ambos os conjuntos para não contá-los duas vezes: 22+18−8=32.",
      "48 adiciona a interseção em vez de subtraí-la.",
      "40 soma os conjuntos contando os 8 elementos comuns duas vezes."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Conjuntos e inclusão-exclusão",
    "statement": "O conjunto A−B contém:",
    "options": [
      "Apenas elementos de B",
      "Elementos de A que não pertencem a B",
      "Todos os elementos de A e B",
      "Somente elementos comuns"
    ],
    "answer": "B",
    "explanation": "Diferença exclui elementos presentes em B.",
    "rationales": [
      "Elementos exclusivamente de B compõem B−A.",
      "Diferença exclui elementos presentes em B.",
      "A união contém todos os elementos de A ou B.",
      "A interseção contém os elementos comuns."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Combinação e permutação",
    "statement": "Quantos pares sem ordem podem ser escolhidos entre 5 pessoas?",
    "options": [
      "20",
      "5",
      "25",
      "10"
    ],
    "answer": "D",
    "explanation": "C(5,2)=5!/(2!3!)=10.",
    "rationales": [
      "20 conta pares ordenados, distinguindo AB e BA.",
      "5 é o número de pessoas, não de pares.",
      "25 permite repetições e distingue ordem.",
      "C(5,2)=5!/(2!3!)=10."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Combinação e permutação",
    "statement": "Quantas ordenações distintas existem para 4 objetos distintos?",
    "options": [
      "16",
      "8",
      "24",
      "12"
    ],
    "answer": "C",
    "explanation": "Permutação de quatro é 4!=24.",
    "rationales": [
      "16 é 4², não o produto 4×3×2×1.",
      "8 não conta as possibilidades das quatro posições.",
      "Permutação de quatro é 4!=24.",
      "12 é metade do total, sem motivo para identificar ordenações distintas."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Análise combinatória: arranjos e combinações",
    "statement": "Quantas comissões de duas pessoas podem ser formadas entre cinco, sem distinguir posições?",
    "options": [
      "5",
      "25",
      "20",
      "10"
    ],
    "answer": "D",
    "explanation": "C(5,2)=5×4/2=10.",
    "rationales": [
      "5 conta pessoas individuais.",
      "25 corresponde a duas escolhas ordenadas com repetição.",
      "20 distingue a ordem dos dois membros.",
      "C(5,2)=5×4/2=10."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Oficina: Condicionais, conjuntos e seleção de candidatos",
    "statement": "Em 100 estudantes, 60 estudam Redes, 45 Português e 20 ambos. Quantos não estudam nenhuma das duas?",
    "options": [
      "35",
      "55",
      "20",
      "15"
    ],
    "answer": "D",
    "explanation": "União = 60+45−20=85; fora da união = 100−85=15.",
    "rationales": [
      "35 não é o complemento da união: o total que estuda pelo menos uma disciplina é 85.",
      "55 é o complemento de Português isoladamente, não da união.",
      "20 é a interseção, não o complemento.",
      "União = 60+45−20=85; fora da união = 100−85=15."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Oficina: Condicionais, conjuntos e seleção de candidatos",
    "statement": "Qual é a contrapositiva de “Se N então D”?",
    "options": [
      "N e não D",
      "Se D, então N",
      "Se não D, então não N",
      "Se não N, então não D"
    ],
    "answer": "C",
    "explanation": "A contrapositiva de N→D é ¬D→¬N; a recíproca e a inversa não são equivalentes gerais.",
    "rationales": [
      "N∧¬D é a negação da condicional.",
      "D→N é a recíproca.",
      "A contrapositiva de N→D é ¬D→¬N; a recíproca e a inversa não são equivalentes gerais.",
      "¬N→¬D é a inversa."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Probabilidade simples e complementar",
    "statement": "Qual a probabilidade de NÃO sair 6 ao lançar dado honesto?",
    "options": [
      "1/3",
      "5/6",
      "1/6",
      "1/2"
    ],
    "answer": "B",
    "explanation": "Há cinco faces diferentes de 6 em seis igualmente prováveis.",
    "rationales": [
      "1/3 corresponde a duas faces favoráveis.",
      "Há cinco faces diferentes de 6 em seis igualmente prováveis.",
      "1/6 corresponde a sair exatamente 6.",
      "1/2 corresponde a três faces."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Probabilidade simples e complementar",
    "statement": "Se eventos A e B são independentes, P(A∩B) é:",
    "options": [
      "P(A)+P(B)",
      "1−P(A)",
      "Sempre zero",
      "P(A)×P(B)"
    ],
    "answer": "D",
    "explanation": "Para eventos independentes, multiplica-se as probabilidades.",
    "rationales": [
      "A soma não calcula a interseção de eventos independentes.",
      "1−P(A) é a probabilidade do complemento de A.",
      "Independência não implica exclusão mútua.",
      "Para eventos independentes, multiplica-se as probabilidades."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Conjuntos, probabilidade e combinatória (aprofundamento)",
    "statement": "Se |A|=28, |B|=21 e |A∩B|=9, quanto vale |A∪B|?",
    "options": [
      "40",
      "58",
      "19",
      "49"
    ],
    "answer": "A",
    "explanation": "Pela inclusão-exclusão: 28+21−9=40; nove pessoas estavam contadas duas vezes.",
    "rationales": [
      "Pela inclusão-exclusão: 28+21−9=40; nove pessoas estavam contadas duas vezes.",
      "58 soma também a interseção, agravando dupla contagem.",
      "19 é |A−B|, não a união.",
      "49 conta a interseção duas vezes."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Conjuntos, probabilidade e combinatória (aprofundamento)",
    "statement": "Quantos grupos distintos de 3 pessoas podemos formar entre 6, sem considerar ordem?",
    "options": [
      "18",
      "30",
      "20",
      "120"
    ],
    "answer": "C",
    "explanation": "C(6,3) = 6!/(3!3!) = 20; a ordem não cria grupo novo.",
    "rationales": [
      "18 não corresponde ao coeficiente binomial 6 sobre 3.",
      "30 corresponde a 6×5, arranjo de dois elementos.",
      "C(6,3) = 6!/(3!3!) = 20; a ordem não cria grupo novo.",
      "120 conta trios ordenados, não grupos."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Probabilidade condicional e independência",
    "statement": "Se P(A∩B)=0,12 e P(B)=0,30, quanto vale P(A|B)?",
    "options": [
      "0,30",
      "0,18",
      "0,12",
      "0,40"
    ],
    "answer": "D",
    "explanation": "0,12/0,30=0,40.",
    "rationales": [
      "0,30 é P(B), o denominador.",
      "0,18 é a diferença entre 0,30 e 0,12, não o quociente.",
      "0,12 é a probabilidade conjunta.",
      "0,12/0,30=0,40."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Oficina: Probabilidade, contagem e interpretação de risco",
    "statement": "Em 40 candidatos, 24 estudam Linux e 18 desses acertaram. Qual a probabilidade de acerto condicionada a estudar Linux?",
    "options": [
      "65%",
      "45%",
      "75%",
      "18%"
    ],
    "answer": "C",
    "explanation": "P(acerto|Linux)=18/24=0,75; 18/40 seria probabilidade conjunta no grupo inteiro.",
    "rationales": [
      "65% não corresponde à razão 18/24.",
      "45% é 18/40, a proporção conjunta no grupo inteiro.",
      "P(acerto|Linux)=18/24=0,75; 18/40 seria probabilidade conjunta no grupo inteiro.",
      "18 é contagem de acertos, não percentual condicionado."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Oficina: Probabilidade, contagem e interpretação de risco",
    "statement": "Quantas sequências de três letras distintas podem ser formadas com cinco letras disponíveis, considerando a ordem?",
    "options": [
      "125",
      "60",
      "15",
      "10"
    ],
    "answer": "B",
    "explanation": "São arranjos sem repetição: 5×4×3=60. Escolher sem ordem daria 10.",
    "rationales": [
      "125 permite repetir letras em todas as três posições.",
      "São arranjos sem repetição: 5×4×3=60. Escolher sem ordem daria 10.",
      "15 não corresponde a 5×4×3.",
      "10 seria o número de grupos sem ordem."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Progressões e sequências",
    "statement": "Qual é o 5º termo da PA 3,7,11,15,...?",
    "options": [
      "23",
      "19",
      "17",
      "21"
    ],
    "answer": "B",
    "explanation": "A razão é 4 e o quinto termo é 15+4=19.",
    "rationales": [
      "23 é o sexto termo.",
      "A razão é 4 e o quinto termo é 15+4=19.",
      "17 não resulta de somar razão 4 ao quarto termo.",
      "21 não pertence à PA indicada."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Progressões e sequências",
    "statement": "Qual é o 4º termo da PG 2,6,18,...?",
    "options": [
      "54",
      "36",
      "24",
      "20"
    ],
    "answer": "A",
    "explanation": "A razão é 3 e próximo termo é 18×3=54.",
    "rationales": [
      "A razão é 3 e próximo termo é 18×3=54.",
      "36 resulta de multiplicar 18 por 2, não pela razão 3.",
      "24 resulta de somar 6 ao terceiro termo, não multiplicar pela razão.",
      "20 resulta de somar 2 ao terceiro termo."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Regra de três e taxas",
    "statement": "Se 4 máquinas idênticas fazem uma tarefa em 6 h, 8 máquinas fazem em:",
    "options": [
      "12 h",
      "6 h",
      "2 h",
      "3 h"
    ],
    "answer": "D",
    "explanation": "O dobro de máquinas reduz tempo pela metade sob condições iguais.",
    "rationales": [
      "12 h pressupõe proporcionalidade direta, mas a relação é inversa.",
      "6 h ignora o aumento do número de máquinas.",
      "2 h exigiriam 12 máquinas sob as mesmas hipóteses.",
      "O dobro de máquinas reduz tempo pela metade sob condições iguais."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Regra de três e taxas",
    "statement": "Se velocidade aumenta e distância é fixa, tempo de trajeto é geralmente:",
    "options": [
      "Diretamente proporcional à velocidade",
      "Independente da velocidade",
      "Sempre constante",
      "Inversamente proporcional à velocidade"
    ],
    "answer": "D",
    "explanation": "Tempo=distância/velocidade.",
    "rationales": [
      "Aumentar a velocidade reduz, não aumenta, o tempo em distância fixa.",
      "Tempo depende da velocidade média.",
      "O tempo muda quando a velocidade muda, mantida a distância.",
      "Tempo=distância/velocidade."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Equações, progressões e análise de problemas (aprofundamento)",
    "statement": "Em uma PA com a1=5 e razão r=3, qual é o 8º termo?",
    "options": [
      "24",
      "21",
      "26",
      "29"
    ],
    "answer": "C",
    "explanation": "O termo geral usa n−1 intervalos: 5+(8−1)×3=26.",
    "rationales": [
      "24 não resulta de 5+7×3.",
      "21 é apenas o acréscimo após sete intervalos.",
      "O termo geral usa n−1 intervalos: 5+(8−1)×3=26.",
      "29 é o nono termo, pois usa oito intervalos."
    ]
  },
  {
    "subject": "Raciocínio Lógico",
    "topic": "Equações, progressões e análise de problemas (aprofundamento)",
    "statement": "Em uma PG com a1=2 e razão q=2, qual é o 6º termo?",
    "options": [
      "12",
      "32",
      "64",
      "128"
    ],
    "answer": "C",
    "explanation": "a6 = 2×2^5 = 64; o expoente é n−1.",
    "rationales": [
      "12 não pertence à sequência de potências de 2.",
      "32 é o quinto termo.",
      "a6 = 2×2^5 = 64; o expoente é n−1.",
      "128 é o sétimo termo."
    ]
  }
]

def repair(db):
    stats={"updated":0,"already_reviewed":0,"missing_or_changed":0}
    for q in ROWS:
        fp=fingerprint(q["statement"],q["options"])
        expected=q.get("corrected_explanation",q["explanation"])
        row=db.one("""SELECT q.id,q.statement,q.options,q.answer,q.explanation,q.rationales,q.origin,q.source,
                    t.name AS topic,s.name AS subject FROM questions q
                    JOIN topics t ON t.id=q.topic_id JOIN subjects s ON s.id=q.subject_id
                    WHERE q.fingerprint=?""",(fp,))
        if (not row or row["origin"]!="autoral" or (row["source"] or "")!="" or row["topic"]!=q["topic"]
            or row["subject"]!=q["subject"] or row["statement"]!=q["statement"] or loads(row["options"],[])!=q["options"]
            or row["answer"]!=q["answer"] or row["explanation"] not in (q["explanation"],expected)):
            stats["missing_or_changed"]+=1
            continue
        if loads(row["rationales"],[]):
            stats["already_reviewed"]+=1
            continue
        db.x("UPDATE questions SET rationales=?,explanation=? WHERE id=? AND fingerprint=? AND rationales=? AND explanation=?",
             (dumps(q["rationales"]),expected,row["id"],fp,row["rationales"],row["explanation"]))
        stats["updated"]+=1
    return stats

def seed_editorial_v63_once():
    with tx() as db:
        if db.one("SELECT version FROM schema_migrations WHERE version=?",(KEY,)):
            return {"installed":False}
        stats=repair(db)
        db.x("INSERT INTO schema_migrations(version,applied_at) VALUES (?,?)",(KEY,now()))
        return {"installed":True,**stats}
