"""Guias específicos dos temas-base restantes e da matriz complementar de Birigui."""
MORE_GUIDES = {
  "Ética, impessoalidade e princípios administrativos": {
    "simple": "A administração pública deve agir conforme normas, interesse público e critérios objetivos, com transparência e bons resultados.",
    "association": "Pense em uma seleção pública: o critério deve valer para todos, não depender de amizade com o gestor.",
    "steps": [
      "Identifique competência e norma aplicável.",
      "Verifique critérios objetivos e integridade da decisão.",
      "Observe transparência e restrições legais.",
      "Avalie eficiência sem dispensar as demais obrigações."
    ],
    "example": "Gestor escolhe empresa de amigo apenas por amizade. Qual princípio é diretamente afetado?",
    "solution": "Impessoalidade, além de possíveis questões de moralidade e legalidade.",
    "trap": "Eficiência não autoriza descumprir a lei; publicidade não é exposição irrestrita de dados.",
    "recall": "O que significa LIMPE?",
    "answer": "Legalidade, impessoalidade, moralidade, publicidade e eficiência.",
    "depth": "Princípios do art. 37 da Constituição e situações administrativas."
  },
  "Segurança por design e gestão de terceiros": {
    "simple": "Segurança por design inclui controles desde o projeto; gestão de terceiros acompanha riscos dos fornecedores durante toda a relação.",
    "association": "Antes de entregar uma chave a um prestador, defina quais salas ele precisa acessar, quando e como devolverá a chave.",
    "steps": [
      "Identifique serviço, dados e riscos envolvidos.",
      "Defina acesso mínimo, autenticação e prazo.",
      "Registre obrigações, monitoramento e evidências.",
      "Revogue acessos e trate dados no encerramento."
    ],
    "example": "Fornecedor pede acesso administrativo permanente para suporte ocasional. Qual alternativa é mais prudente?",
    "solution": "Acesso limitado à necessidade, autorizado, monitorado e revogável, conforme riscos e contrato.",
    "trap": "Terceirizar não transfere automaticamente toda responsabilidade de segurança.",
    "recall": "O que fazer com credenciais do fornecedor ao fim do contrato?",
    "answer": "Revogar acessos não mais necessários e verificar encerramento.",
    "depth": "Cadeia de fornecimento, menor privilégio e privacidade por projeto."
  },
  "Redes locais, VPN e firewall": {
    "simple": "Switch encaminha quadros locais; roteador liga redes; VPN cria um túnel lógico e firewall controla tráfego.",
    "association": "Uma portaria controla passagem, um mapa orienta o caminho e um túnel protegido conecta dois locais.",
    "steps": [
      "Identifique rede de origem e destino.",
      "Confira encaminhamento local e roteamento.",
      "Determine proteção e alcance da VPN.",
      "Verifique as regras de firewall e a aplicação."
    ],
    "example": "Filial estabelece VPN, mas porta do servidor está bloqueada. O túnel garante acesso?",
    "solution": "Não. Rotas, regras de segurança e serviço precisam permitir a comunicação.",
    "trap": "VPN não substitui autorização nem elimina falhas de roteamento.",
    "recall": "Qual equipamento normalmente encaminha quadros usando MAC?",
    "answer": "Switch de camada 2.",
    "depth": "Segmentação, túneis, regras e diagnóstico."
  },
  "Administração Windows e Linux": {
    "simple": "Sistema operacional organiza hardware e programas. Administração envolve serviços, processos, contas, permissões e logs.",
    "association": "Um gerente coordena recursos de vários funcionários sem deixar que todos usem tudo sem controle.",
    "steps": [
      "Identifique o processo ou serviço afetado.",
      "Confira estado e registros do sistema.",
      "Verifique usuário, permissões e dependências.",
      "Teste o serviço após a correção."
    ],
    "example": "Um programa não consegue ler um arquivo, mas outros conseguem. O que verificar?",
    "solution": "Identidade do processo e permissões efetivas, além de logs e caminho.",
    "trap": "Reiniciar não comprova causa raiz; administrador não deve conceder acesso indiscriminado.",
    "recall": "O que é um processo?",
    "answer": "Uma instância de programa em execução, com recursos e contexto associados.",
    "depth": "Serviços, usuários, recursos e diagnóstico nos dois sistemas."
  },
  "Segurança SQL e permissões": {
    "simple": "Privilégios limitam operações no banco. Consultas parametrizadas separam dados de instruções SQL.",
    "association": "Entregue uma chave apenas para a gaveta que a pessoa precisa usar e não aceite que o texto de um formulário vire instrução.",
    "steps": [
      "Identifique operações necessárias à conta.",
      "Conceda privilégios mínimos por papel.",
      "Use parâmetros vinculados em consultas.",
      "Revise permissões e teste acesso negado."
    ],
    "example": "Conta de relatório precisa apenas ler uma visão. Deve receber DROP?",
    "solution": "Não. Conceda SELECT na visão necessária conforme o SGBD e a política.",
    "trap": "GRANT não corrige injeção; consultas parametrizadas não substituem privilégios mínimos.",
    "recall": "Qual comando retira um privilégio concedido?",
    "answer": "REVOKE, observando outras concessões e papéis.",
    "depth": "Papéis, GRANT/REVOKE, views e parametrização."
  },
  "Auditoria · Evidências de auditoria, controle e plano de ação": {
    "simple": "Auditar significa comparar evidências com critérios. Política, procedimento e registro têm funções distintas.",
    "association": "Uma regra diz o que fazer, um roteiro explica como, um registro demonstra o que ocorreu.",
    "steps": [
      "Identifique o critério.",
      "Solicite evidência pertinente e confiável.",
      "Compare prática e requisito.",
      "Registre lacuna, responsável, prazo e verificação de eficácia."
    ],
    "example": "Existe procedimento de backup, mas nenhuma evidência de restauração. Recuperação foi comprovada?",
    "solution": "Não. O documento descreve a intenção ou processo, mas a execução precisa de evidência adequada.",
    "trap": "Plano de ação não prova que a ação já foi realizada.",
    "recall": "O que torna um plano de ação verificável?",
    "answer": "Responsável, prazo, entrega esperada e critério de verificação.",
    "depth": "Critérios, evidências e acompanhamento."
  },
  "Compreensão textual · Texto verbal, não verbal e multimodal": {
    "simple": "Texto verbal usa palavras; não verbal usa outros signos; multimodal combina modos de comunicação.",
    "association": "Uma placa com desenho e legenda pode usar imagem e palavras para transmitir uma só mensagem.",
    "steps": [
      "Observe palavras e elementos visuais.",
      "Leia título, legenda, fonte e unidade.",
      "Relacione os modos de comunicação.",
      "Confira o que o conjunto permite concluir."
    ],
    "example": "Gráfico com barras e rótulos numéricos tem apenas linguagem verbal?",
    "solution": "Não. Combina dados visuais e elementos escritos.",
    "trap": "Altura de barra sem eixo e escala não basta para comparar valores.",
    "recall": "Uma instrução escrita sem imagens é predominantemente de qual tipo de linguagem?",
    "answer": "Verbal.",
    "depth": "Infográficos, gráficos e interpretação contextual."
  },
  "Compreensão textual · Tema, tese, argumentos e conclusão": {
    "simple": "Tema é assunto; tese é posição defendida; argumentos justificam essa posição.",
    "association": "Em um debate, todos falam sobre um tema, mas podem defender teses diferentes.",
    "steps": [
      "Descubra o assunto geral.",
      "Verifique se há uma posição defendida.",
      "Localize razões ou exemplos.",
      "Veja como a conclusão se relaciona à tese."
    ],
    "example": "Editorial sobre transporte defende ampliar ônibus e cita redução de congestionamentos. Qual a tese?",
    "solution": "A defesa de ampliar o transporte por ônibus; a redução de congestionamentos é argumento.",
    "trap": "Uma notícia pode informar sem defender tese própria.",
    "recall": "Um dado apresentado para sustentar uma opinião exerce qual função?",
    "answer": "Argumento, quando usado como razão para a tese.",
    "depth": "Tema, propósito, tese e estrutura argumentativa."
  },
  "Morfologia · Pronomes: referência, tratamento e colocação": {
    "simple": "Pronomes podem acompanhar, substituir ou retomar termos. A forma depende da função e do contexto.",
    "association": "Um pronome funciona como indicação de quem ou de quê estamos falando, sem repetir sempre o nome.",
    "steps": [
      "Localize o pronome e seu referente.",
      "Identifique sua classe e função.",
      "Confira concordância e colocação.",
      "Verifique se a referência é clara."
    ],
    "example": "A equipe recebeu o documento e o arquivou. O segundo o retoma o quê?",
    "solution": "O documento, funcionando como pronome pessoal oblíquo.",
    "trap": "Vossa Senhoria exige concordância verbal em terceira pessoa; não confunda referência com classe.",
    "recall": "Em 'o setor que abriu o chamado', qual termo que retoma?",
    "answer": "O setor, como pronome relativo.",
    "depth": "Demonstrativos, relativos, tratamento e colocação."
  },
  "Morfologia · Tempos e modos verbais no sentido do texto": {
    "simple": "Tempos situam acontecimentos; modos ajudam expressar afirmação, hipótese, desejo ou orientação.",
    "association": "Uma mensagem pode informar que algo ocorreu, supor que ocorrerá ou pedir que ocorra.",
    "steps": [
      "Identifique o verbo.",
      "Observe modo e tempo.",
      "Relacione o verbo a outros acontecimentos.",
      "Compare o efeito da mudança de forma verbal."
    ],
    "example": "Se o sistema funcionar, concluiremos o teste. Funcionar está em qual modo e tempo?",
    "solution": "Futuro do subjuntivo.",
    "trap": "O indicativo nem sempre garante verdade real; analise a apresentação do enunciado.",
    "recall": "Em 'verifique os cabos', o verbo expressa qual função?",
    "answer": "Orientação ou ordem, no imperativo.",
    "depth": "Tempos, modos e modalização."
  },
  "Sintaxe · Pontuação em intercalações e adjuntos": {
    "simple": "Vírgulas podem delimitar elementos inseridos ou deslocados, sem separar indevidamente termos essenciais.",
    "association": "Primeiro encontre o esqueleto da frase; depois destaque o comentário que foi colocado no meio.",
    "steps": [
      "Identifique sujeito, verbo e complemento.",
      "Localize termo intercalado ou deslocado.",
      "Avalie se a pontuação é obrigatória, facultativa ou inadequada.",
      "Confira efeito de sentido."
    ],
    "example": "Em 'A equipe, após o teste, retomou o atendimento', qual função das vírgulas?",
    "solution": "Delimitam o adjunto adverbial intercalado.",
    "trap": "Uma vírgula solitária entre sujeito e verbo não é justificável só por pausa.",
    "recall": "'João, confira o cabo' usa vírgula por quê?",
    "answer": "Vocativo.",
    "depth": "Adjuntos, intercalações e orações explicativas."
  },
  "Redação oficial · Linguagem clara, impessoal e padrão ofício": {
    "simple": "Redação oficial deve comunicar informação com clareza, precisão, concisão e impessoalidade conforme as normas aplicáveis.",
    "association": "O destinatário precisa entender o que fazer, quando e por quê, sem adivinhar intenções.",
    "steps": [
      "Defina objetivo e destinatário.",
      "Organize fato, solicitação e prazo.",
      "Retire excessos e ambiguidades.",
      "Confira padrão formal e correção."
    ],
    "example": "Troque 'façam logo aquilo que falei' por orientação objetiva.",
    "solution": "Exemplo: encaminhem o relatório de disponibilidade até 10/12 pelo canal indicado. O prazo e o objeto devem corresponder ao fato real.",
    "trap": "Formalidade não significa linguagem rebuscada ou informação inventada.",
    "recall": "Qual característica evita favorecimento pessoal na comunicação administrativa?",
    "answer": "Impessoalidade.",
    "depth": "Clareza, concisão, precisão e padrão ofício."
  },
  "Lógica proposicional · Proposição, sentença aberta e valor lógico": {
    "simple": "Proposição declarativa pode receber valor verdadeiro ou falso; uma sentença com variável livre precisa de atribuição ou quantificação.",
    "association": "Uma afirmação sobre um número conhecido pode ser julgada; uma afirmação sobre x depende do valor escolhido.",
    "steps": [
      "Verifique se é afirmação declarativa.",
      "Procure variável livre.",
      "Se houver valor definido, avalie a afirmação.",
      "Classifique como verdadeira, falsa ou sentença aberta."
    ],
    "example": "5 é par é proposição?",
    "solution": "Sim, falsa.",
    "trap": "Pergunta e ordem não são proposições na lógica clássica usual.",
    "recall": "x>5 sem atribuição de x é o quê?",
    "answer": "Sentença aberta.",
    "depth": "Proposições simples e compostas."
  },
  "Lógica proposicional · Negação de conjunção e disjunção": {
    "simple": "Negar uma conjunção exige que pelo menos uma parte falhe; negar disjunção inclusiva exige que ambas falhem.",
    "association": "Para negar que a porta esteja fechada e a luz acesa, basta uma dessas condições não ocorrer.",
    "steps": [
      "Identifique o conectivo externo.",
      "Troque e por ou ou vice-versa.",
      "Negue cada proposição.",
      "Confirme com tabela-verdade."
    ],
    "example": "Negue 'o servidor está ligado e a rede funciona'.",
    "solution": "O servidor não está ligado ou a rede não funciona.",
    "trap": "Negar as duas partes mantendo o conectivo original geralmente erra.",
    "recall": "Negue P∨Q.",
    "answer": "¬P∧¬Q.",
    "depth": "De Morgan e equivalências."
  },
  "Lógica proposicional · Implicação, recíproca, inversa e contrapositiva": {
    "simple": "Contrapositiva troca e nega os dois termos da implicação; recíproca troca apenas a ordem; inversa nega apenas os termos.",
    "association": "Uma regra de entrada exige uma condição. Não conclua automaticamente que a entrada prova aquela condição.",
    "steps": [
      "Identifique P e Q.",
      "Escreva Q→P, recíproca.",
      "Escreva ¬P→¬Q, inversa.",
      "Escreva ¬Q→¬P, contrapositiva equivalente."
    ],
    "example": "Qual contrapositiva de 'se P, então Q'?",
    "solution": "Se não Q, então não P.",
    "trap": "Recíproca e inversa são equivalentes entre si, mas não necessariamente à original.",
    "recall": "Quando P→Q é falsa?",
    "answer": "P verdadeira e Q falsa.",
    "depth": "Condicionais e equivalências."
  },
  "Lógica proposicional · Equivalências, tautologia e contradição": {
    "simple": "Tautologia é sempre verdadeira; contradição é sempre falsa; contingência varia. Equivalência exige mesmos valores em todos os casos.",
    "association": "Dois circuitos lógicos podem ter estrutura diferente e responder igual para toda entrada.",
    "steps": [
      "Liste todas as combinações.",
      "Calcule cada subexpressão.",
      "Compare colunas finais.",
      "Classifique o resultado."
    ],
    "example": "P∨¬P é tautologia ou contradição?",
    "solution": "Tautologia na lógica clássica.",
    "trap": "Uma fórmula verdadeira em uma linha não é necessariamente tautologia.",
    "recall": "P∧¬P é o quê?",
    "answer": "Contradição.",
    "depth": "Tabelas, equivalências e contingência."
  },
  "Quantificadores · Negação de universal e existencial": {
    "simple": "Negar todos exige pelo menos um contraexemplo; negar existe exige que nenhum caso satisfaça.",
    "association": "Se alguém afirma que todos os equipamentos funcionam, um equipamento parado refuta isso.",
    "steps": [
      "Defina universo.",
      "Identifique quantificador.",
      "Troque ∀ por ∃ ou ∃ por ∀.",
      "Negue o predicado."
    ],
    "example": "Negue 'todos os candidatos entregaram o documento'.",
    "solution": "Existe pelo menos um candidato que não entregou o documento.",
    "trap": "Negar todos não significa que ninguém entregou.",
    "recall": "Negue 'existe equipamento quebrado'.",
    "answer": "Nenhum equipamento do universo está quebrado.",
    "depth": "Quantificadores e condições."
  },
  "Conjuntos · Operações, diagramas e inclusão-exclusão": {
    "simple": "União reúne os conjuntos, interseção mantém elementos comuns, diferença retira elementos do outro conjunto.",
    "association": "Dois grupos podem ter integrantes em comum; conte cada pessoa uma vez no total.",
    "steps": [
      "Desenhe ou liste conjuntos.",
      "Identifique elementos comuns.",
      "Calcule união subtraindo duplicidades.",
      "Separe exclusivos e complemento."
    ],
    "example": "A tem 12 elementos, B tem 9 e interseção 4. União?",
    "solution": "12+9−4=17.",
    "trap": "Interseção não é diferença.",
    "recall": "Quantos elementos somente de A?",
    "answer": "8.",
    "depth": "Venn, pertinência, diferença e inclusão-exclusão."
  },
  "Combinatória · Princípio multiplicativo e permutações": {
    "simple": "Conte possibilidades por etapas. Permutação ordena todos os elementos distintos.",
    "association": "Para escolher roupa, combine opções de camisa e calça; para montar fila, a ordem muda o resultado.",
    "steps": [
      "Identifique etapas.",
      "Conte opções disponíveis em cada etapa.",
      "Multiplique opções quando cabível.",
      "Observe ordem, repetição e restrições."
    ],
    "example": "3 camisas e 4 calças: quantos conjuntos com uma de cada?",
    "solution": "3×4=12.",
    "trap": "Não some opções de etapas que precisam ocorrer juntas.",
    "recall": "Quantas filas com 5 pessoas distintas?",
    "answer": "5!=120.",
    "depth": "Contagem, permutação, arranjo e combinação."
  },
  "Probabilidade · Eventos independentes e probabilidade condicional": {
    "simple": "Probabilidade condicional considera informação conhecida; independência exige que essa informação não mude a chance.",
    "association": "Depois de saber que uma ficha é de um grupo, o universo para contar pode ser menor.",
    "steps": [
      "Defina A e B.",
      "Identifique a condição.",
      "Use interseção dividida por P(B), se positiva.",
      "Compare com P(A) para avaliar independência."
    ],
    "example": "P(A)=0,4 e P(B)=0,5, independentes. Interseção?",
    "solution": "0,4×0,5=0,2.",
    "trap": "Eventos incompatíveis de probabilidades positivas não são independentes.",
    "recall": "Dado justo, sabendo que saiu par, chance de sair 2?",
    "answer": "1/3.",
    "depth": "Condicional, união e independência."
  },
  "Porcentagem · Razões, taxas e percentuais sucessivos": {
    "simple": "Percentual compara parte a uma base. Quando a base muda, combine fatores multiplicativos.",
    "association": "Desconto de 20% sobre preço já aumentado incide sobre um valor diferente do original.",
    "steps": [
      "Identifique a base.",
      "Converta taxa em fator.",
      "Multiplique fatores sucessivos.",
      "Interprete variação total e unidade."
    ],
    "example": "R$100 aumenta 20% e cai 20%. Resultado?",
    "solution": "100×1,2×0,8=R$96.",
    "trap": "Aumentos e reduções iguais não se anulam necessariamente.",
    "recall": "De 10% para 12%, qual aumento em pontos percentuais?",
    "answer": "2 pontos percentuais.",
    "depth": "Razões, taxas e variação relativa."
  },
  "Sequências · Progressões aritmética e geométrica": {
    "simple": "PA acrescenta diferença fixa; PG multiplica por razão fixa.",
    "association": "Somar R$20 ao saldo todo mês e multiplicar saldo por 1,02 são padrões diferentes.",
    "steps": [
      "Observe diferenças entre termos.",
      "Teste razões se definidas.",
      "Identifique índice inicial.",
      "Aplique fórmula do termo ou soma."
    ],
    "example": "PA 10,14,18,... sexto termo?",
    "solution": "10+5×4=30.",
    "trap": "Não confunda diferença de PA com razão multiplicativa da PG.",
    "recall": "PG 2,4,8,... sexto termo?",
    "answer": "64.",
    "depth": "Termos, somas e aplicações."
  }
}
