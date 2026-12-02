"""Guias autorais adicionais, revisão pedagógica por assunto."""
MORE_GUIDES = {
  "ACCESS 2027: Matemática · Equações do 2º grau": {
    "simple": "Uma equação quadrática pode ter até duas raízes reais; são os valores que zeram a expressão.",
    "association": "Pense nos pontos em que uma parábola cruza a linha horizontal y=0.",
    "steps": [
      "Organize ax²+bx+c=0, com a≠0.",
      "Procure fatores simples ou calcule Δ=b²−4ac.",
      "Use x=(−b±√Δ)/(2a), se Δ≥0.",
      "Substitua as raízes e confira restrições do problema."
    ],
    "example": "Resolva x²−5x+6=0.",
    "solution": "(x−2)(x−3)=0; logo x=2 ou x=3.",
    "trap": "Δ negativo não produz raízes reais. Não esqueça o ±.",
    "recall": "Resolva x²−9=0.",
    "answer": "x=3 ou x=−3.",
    "depth": "Bhaskara, soma e produto e problemas contextualizados."
  },
  "ACCESS 2027: Matemática · Função do 1º grau": {
    "simple": "Uma função afim varia sempre pela mesma quantidade a cada unidade de x.",
    "association": "Uma corrida com tarifa inicial e preço fixo por quilômetro é um exemplo idealizado.",
    "steps": [
      "Separe coeficiente angular a e termo inicial b.",
      "Calcule f(0)=b.",
      "Para achar o zero, resolva ax+b=0.",
      "Use dois pontos para traçar a reta."
    ],
    "example": "Se f(x)=2x+5, quanto vale f(4)?",
    "solution": "2×4+5=13.",
    "trap": "Não confunda coeficiente angular com intercepto.",
    "recall": "Qual o zero de f(x)=3x−12?",
    "answer": "x=4.",
    "depth": "Gráficos, crescimento e interpretação de taxas."
  },
  "ACCESS 2027: Matemática · Função do 2º grau": {
    "simple": "Uma função quadrática forma uma parábola com um máximo ou mínimo.",
    "association": "Pense na trajetória idealizada de uma bola: ela sobe até o ponto mais alto e depois desce.",
    "steps": [
      "Identifique a, b e c.",
      "Confira se a concavidade é para cima ou para baixo.",
      "Calcule xv=−b/(2a) e yv=f(xv).",
      "Se precisar dos zeros, resolva f(x)=0."
    ],
    "example": "Ache o máximo de f(x)=−x²+4x+1.",
    "solution": "xv=2; f(2)=−4+8+1=5.",
    "trap": "O x do vértice não é a altura máxima.",
    "recall": "Qual o mínimo de (x−3)²+2?",
    "answer": "2, atingido em x=3.",
    "depth": "Vértice, raízes e leitura de gráficos."
  },
  "ACCESS 2027: Matemática · Inequações do 2º grau": {
    "simple": "Em vez de buscar só onde a parábola vale zero, procure onde fica positiva ou negativa.",
    "association": "Imagine uma curva atravessando a linha do chão; queremos os trechos acima ou abaixo.",
    "steps": [
      "Encontre as raízes reais, se existirem.",
      "Identifique a concavidade.",
      "Teste o sinal em cada intervalo.",
      "Inclua as raízes apenas se a desigualdade permitir igualdade."
    ],
    "example": "Resolva (x−1)(x−4)<0.",
    "solution": "Entre 1 e 4 os fatores têm sinais contrários: 1<x<4.",
    "trap": "Não escolha sempre o intervalo interno: observe sinais e concavidade.",
    "recall": "Resolva (x−2)(x+1)≥0.",
    "answer": "x≤−1 ou x≥2.",
    "depth": "Raízes duplas, ausência de raízes e estudo de sinais."
  },
  "ACCESS 2027: Matemática · Geometria analítica": {
    "simple": "A geometria analítica usa números e coordenadas para descrever figuras.",
    "association": "Um mapa quadriculado permite localizar pontos e medir deslocamentos.",
    "steps": [
      "Marque as coordenadas de cada ponto.",
      "Calcule Δx e Δy.",
      "Use Pitágoras para distância; médias para ponto médio.",
      "Para inclinação, use Δy/Δx se Δx≠0."
    ],
    "example": "A=(1,2), B=(4,6). Qual a distância?",
    "solution": "Δx=3, Δy=4; √(9+16)=5.",
    "trap": "Distância não é a soma das diferenças. Reta vertical não tem inclinação finita.",
    "recall": "Qual o ponto médio de (0,2) e (6,4)?",
    "answer": "(3,3).",
    "depth": "Retas, circunferências e paralelismo."
  },
  "ACCESS 2027: Matemática · Princípio da Regressão ou Reversão": {
    "simple": "Se uma sequência de operações produz um resultado, podemos desfazê-las na ordem inversa.",
    "association": "Para desfazer um trajeto, volte pelo último trecho primeiro.",
    "steps": [
      "Anote as operações na ordem em que ocorreram.",
      "Comece pelo resultado final.",
      "Aplique a operação inversa da última etapa.",
      "Repita e confira fazendo o caminho original."
    ],
    "example": "Multiplicou-se por 3 e somou-se 5; resultado 26.",
    "solution": "26−5=21; 21/3=7.",
    "trap": "Não desfaça as operações na ordem original.",
    "recall": "Somou-se 4 e multiplicou-se por 2, obtendo 18. Número inicial?",
    "answer": "18/2−4=5.",
    "depth": "Operações inversas e problemas com várias etapas."
  },
  "ACCESS 2027: Matemática · Regra de três simples e composta": {
    "simple": "A regra de três compara grandezas proporcionais.",
    "association": "Se cada caixa tem a mesma quantidade, dobrar caixas dobra itens; dobrar trabalhadores pode reduzir tempo sob produtividade constante.",
    "steps": [
      "Organize as grandezas com unidades.",
      "Identifique proporcionalidade direta ou inversa.",
      "Mantenha as outras condições explícitas.",
      "Monte a relação e confira a unidade do resultado."
    ],
    "example": "Quatro máquinas iguais fazem um lote em 6h. Oito máquinas levam quanto?",
    "solution": "4×6=8×t; t=3h, supondo produtividade constante.",
    "trap": "Nem toda relação é proporcional; mais máquinas não garante ganho ideal no mundo real.",
    "recall": "3 caixas custam R$45. Quanto custam 5 ao mesmo preço unitário?",
    "answer": "R$75.",
    "depth": "Proporção composta, escalas e conversões."
  },
  "ACCESS 2027: Matemática · Progressões aritmética e geométrica": {
    "simple": "Na PA soma-se uma diferença constante; na PG multiplica-se por uma razão constante.",
    "association": "Economizar R$50 a cada mês é uma PA de saldos; juros percentuais sobre saldo são uma PG idealizada.",
    "steps": [
      "Calcule diferenças entre termos.",
      "Se não forem constantes, teste razões, quando definidas.",
      "Use a_n=a_1+(n−1)r ou a_n=a_1×q^(n−1).",
      "Conte n−1 avanços a partir do primeiro termo."
    ],
    "example": "PA 4,7,10,... Qual o sexto termo?",
    "solution": "4+5×3=19.",
    "trap": "Não use n avanços nem misture razão aditiva e multiplicativa.",
    "recall": "PG 2,6,18,... Qual o quarto termo?",
    "answer": "54.",
    "depth": "Somas de PA/PG e aplicações."
  },
  "ACCESS 2027: Matemática · Polinômios": {
    "simple": "Um polinômio combina termos com potências inteiras não negativas da variável.",
    "association": "Pense em uma receita em que cada potência de x contribui com uma quantidade diferente.",
    "steps": [
      "Organize termos por grau.",
      "Combine termos semelhantes.",
      "Para avaliar, substitua x pelo valor.",
      "Para dividir por x−a, use P(a) como resto."
    ],
    "example": "P(x)=x²+2x−3. P(1) vale quanto?",
    "solution": "1+2−3=0; x−1 é fator.",
    "trap": "P(a)=0 indica raiz, não que o polinômio inteiro é zero.",
    "recall": "Qual o resto de x²+1 dividido por x−2?",
    "answer": "5.",
    "depth": "Fatoração, divisão sintética e raízes."
  },
  "ACCESS 2027: Matemática · Matrizes, determinantes e sistemas lineares": {
    "simple": "Uma matriz organiza valores em linhas e colunas. Um sistema linear combina equações para achar incógnitas.",
    "association": "Uma tabela de preços e quantidades permite calcular totais por produto.",
    "steps": [
      "Identifique dimensões da matriz.",
      "Para multiplicar, use linha por coluna.",
      "Para determinante 2×2, calcule ad−bc.",
      "No sistema, elimine uma incógnita ou use método compatível."
    ],
    "example": "Resolva x+y=7 e x−y=1.",
    "solution": "Some as equações: 2x=8; x=4 e y=3.",
    "trap": "Multiplicação de matrizes não é elemento por elemento; a ordem importa.",
    "recall": "det([[3,2],[1,4]])?",
    "answer": "3×4−2×1=10.",
    "depth": "Sistemas, escalonamento e determinantes."
  },
  "ACCESS 2027: Matemática · Conjuntos: pertinência, inclusão e operações": {
    "simple": "Conjuntos agrupam elementos; união reúne, interseção mantém o que aparece nos dois.",
    "association": "Dois grupos de alunos podem compartilhar alguns integrantes.",
    "steps": [
      "Defina o universo.",
      "Liste elementos comuns e exclusivos.",
      "Para união de quantidades, subtraia a interseção uma vez.",
      "Confira se a pergunta pede elemento, subconjunto ou quantidade."
    ],
    "example": "20 usam A, 15 usam B, 5 usam ambos. Quantos usam A ou B?",
    "solution": "20+15−5=30.",
    "trap": "A união inclui quem está nos dois; 'somente A' exclui a interseção.",
    "recall": "A={1,2}, B={2,3}. Qual A∩B?",
    "answer": "{2}.",
    "depth": "Diagramas de Venn e complementos."
  },
  "ACCESS 2027: Matemática · Geometria plana e espacial": {
    "simple": "Perímetro mede contorno, área mede superfície e volume mede espaço ocupado.",
    "association": "Uma sala tem rodapé em metros, piso em metros quadrados e ar em metros cúbicos.",
    "steps": [
      "Identifique a figura e as medidas.",
      "Converta todas para a mesma unidade.",
      "Escolha a fórmula para contorno, superfície ou volume.",
      "Confira a unidade final."
    ],
    "example": "Sala 6×4 m: perímetro e área?",
    "solution": "Perímetro 2(6+4)=20 m; área 6×4=24 m².",
    "trap": "Não confunda raio com diâmetro nem m² com m³.",
    "recall": "Volume de caixa 2×3×5 m?",
    "answer": "30 m³.",
    "depth": "Círculos, triângulos, prismas e cilindros."
  },
  "ACCESS 2027: Matemática · Trigonometria": {
    "simple": "Seno, cosseno e tangente relacionam lados de um triângulo retângulo ao ângulo escolhido.",
    "association": "Uma rampa liga altura e distância horizontal; o ângulo determina a inclinação.",
    "steps": [
      "Marque o ângulo de referência.",
      "Identifique hipotenusa, cateto oposto e adjacente.",
      "Escolha sen=oposto/hipotenusa, cos=adjacente/hipotenusa ou tg=oposto/adjacente.",
      "Verifique se a resposta combina com o desenho."
    ],
    "example": "Triângulo 3–4–5 com ângulo oposto a 3. Qual o seno?",
    "solution": "3/5.",
    "trap": "Oposto e adjacente mudam quando o ângulo muda; a hipotenusa não.",
    "recall": "Para o mesmo ângulo, qual a tangente?",
    "answer": "3/4.",
    "depth": "Ângulos notáveis, identidades e aplicações."
  },
  "ACCESS 2027: Português · Regência verbal e nominal": {
    "simple": "Regência é a ligação exigida entre uma palavra e seu complemento, frequentemente por preposição.",
    "association": "Cada palavra pode pedir um encaixe diferente conforme o sentido.",
    "steps": [
      "Identifique a palavra regente.",
      "Entenda seu sentido no contexto.",
      "Confira se exige preposição.",
      "Combine a preposição com artigo ou pronome quando cabível."
    ],
    "example": "A equipe assistiu ___ palestra, no sentido de presenciar.",
    "solution": "Assistir a + a palestra = à palestra.",
    "trap": "O mesmo verbo pode ter regências diferentes conforme o sentido.",
    "recall": "Os servidores obedeceram ___ regras.",
    "answer": "Às regras, se o artigo definido as está presente; a regras também é possível em contexto sem artigo.",
    "depth": "Regência de verbos e nomes, pronomes relativos e crase."
  },
  "ACCESS 2027: Português · Ortografia oficial e emprego de letras": {
    "simple": "Ortografia define como escrever as palavras na norma-padrão.",
    "association": "Palavras parecidas podem pertencer a famílias diferentes; som igual não garante grafia igual.",
    "steps": [
      "Leia a palavra no contexto.",
      "Reconheça a família e o significado.",
      "Compare as grafias próximas.",
      "Consulte a regra ou referência normativa quando estudar."
    ],
    "example": "Qual a grafia: excessão ou exceção?",
    "solution": "Exceção, com ç.",
    "trap": "Não escreva exclusivamente pela pronúncia.",
    "recall": "Qual a grafia correta: privilégio ou previlégio?",
    "answer": "Privilégio.",
    "depth": "Hífen, porquês e palavras homófonas."
  },
  "ACCESS 2027: Português · Acentuação: oxítonas, paroxítonas e proparoxítonas": {
    "simple": "Primeiro encontre a sílaba forte; depois aplique a regra de acentuação.",
    "association": "Bata palmas para cada sílaba e destaque a que soa mais forte.",
    "steps": [
      "Divida mentalmente as sílabas.",
      "Localize a tônica.",
      "Classifique pela posição.",
      "Confira terminação e regras especiais."
    ],
    "example": "Por que médico tem acento?",
    "solution": "MÉ-di-co: antepenúltima tônica; toda proparoxítona recebe acento.",
    "trap": "A sílaba tônica pode existir sem acento gráfico.",
    "recall": "Fácil é oxítona ou paroxítona?",
    "answer": "Paroxítona terminada em l.",
    "depth": "Hiatos, ditongos e acentos diferenciais."
  },
  "ACCESS 2027: Português · Coesão e coerência textual": {
    "simple": "Coesão conecta partes do texto; coerência faz o sentido global funcionar.",
    "association": "Coesão são as peças de ligação de uma ponte; coerência é a ponte levar ao destino esperado.",
    "steps": [
      "Localize conectivos e referências.",
      "Identifique a relação de sentido.",
      "Substitua a referência pelo trecho retomado.",
      "Verifique se a nova leitura conserva o sentido global."
    ],
    "example": "O servidor caiu; contudo, o backup permaneceu acessível. Qual relação?",
    "solution": "Contraste: contudo contrapõe os fatos.",
    "trap": "Não troque contudo por portanto sem alterar o sentido.",
    "recall": "A equipe atualizou o sistema. Essa medida reduziu falhas. O que retoma essa medida?",
    "answer": "A atualização do sistema.",
    "depth": "Conectivos, referência e reescrita."
  },
  "ACCESS 2027: Português · Pontuação da oração e do período": {
    "simple": "Pontuação organiza relações sintáticas e pode mudar o sentido.",
    "association": "Vírgulas funcionam como divisórias que destacam informações, mas não separam qualquer coisa.",
    "steps": [
      "Localize sujeito, verbo e complementos.",
      "Reconheça explicações, vocativos e termos deslocados.",
      "Confira orações restritivas e explicativas.",
      "Leia novamente para verificar o sentido."
    ],
    "example": "Os técnicos concluíram o trabalho. Cabe vírgula depois de técnicos?",
    "solution": "Não: separaria sujeito e predicado sem justificativa.",
    "trap": "Pausa da fala não é regra suficiente para vírgula.",
    "recall": "Em 'João, abra o arquivo', por que existe vírgula?",
    "answer": "João é vocativo.",
    "depth": "Orações, aposto, vocativo e enumerações."
  },
  "ACCESS 2027: Português · Tipologia e gênero textual": {
    "simple": "Gênero é a forma social do texto; tipo é sua organização predominante.",
    "association": "Uma receita é um gênero e costuma ensinar passos: predomina a injunção.",
    "steps": [
      "Identifique finalidade e público.",
      "Observe se informa, argumenta, narra, descreve ou instrui.",
      "Separe gênero e tipo.",
      "Aceite que um texto misture tipos."
    ],
    "example": "Um manual manda clicar, selecionar e confirmar. Qual tipo predomina?",
    "solution": "Injuntivo.",
    "trap": "Uma reportagem pode conter narração e exposição; não classifique só pelo nome.",
    "recall": "Um editorial defende uma tese com razões. Qual tipo?",
    "answer": "Argumentativo.",
    "depth": "Gêneros jornalísticos e sequências textuais."
  },
  "SQL · JOIN: INNER, LEFT e cardinalidade de relatórios": {
    "simple": "JOIN combina registros relacionados. INNER exige correspondência; LEFT mantém também as linhas da esquerda sem par.",
    "association": "Duas listas, uma de clientes e outra de pedidos: um cliente pode aparecer com vários pedidos ou nenhum.",
    "steps": [
      "Escolha a tabela que precisa ser preservada.",
      "Defina a chave de junção.",
      "Confira a multiplicidade de linhas.",
      "Use ON ou WHERE conforme a intenção do filtro."
    ],
    "example": "Clientes A com dois pedidos e B sem pedidos. Quantas linhas no LEFT JOIN?",
    "solution": "3: duas de A e uma de B com campos do pedido NULL.",
    "trap": "COUNT(*) conta a linha sem pedido; COUNT(pedido.id) não.",
    "recall": "Qual junção mantém clientes sem pedidos?",
    "answer": "LEFT JOIN a partir de clientes.",
    "depth": "Agregação, filtros e integridade referencial."
  },
  "Modelagem · Dependências funcionais e normalização 1FN/2FN/3FN": {
    "simple": "Normalizar ajuda a guardar cada fato no lugar correto, reduzindo repetição e inconsistências.",
    "association": "Em vez de escrever o telefone do cliente em cada pedido, mantenha uma ficha de cliente referenciada pelos pedidos.",
    "steps": [
      "Identifique chaves e dependências.",
      "Verifique valores e estrutura da relação.",
      "Separe dependências parciais e transitivas indevidas.",
      "Mantenha relacionamentos com chaves estrangeiras."
    ],
    "example": "ItemPedido tem chave pedido_id+produto_id e nome_produto depende só de produto_id. Qual problema?",
    "solution": "Dependência parcial; separe Produto e mantenha referência em ItemPedido.",
    "trap": "Normalização não equivale a criar índices, nem garante consulta sempre mais rápida.",
    "recall": "Qual tabela deve guardar nome_produto no exemplo?",
    "answer": "Produto.",
    "depth": "Formas normais, anomalias e decomposição."
  },
  "Transações · ACID, isolamento e concorrência MVCC": {
    "simple": "Uma transação agrupa operações que precisam respeitar determinadas garantias.",
    "association": "Transferir dinheiro exige debitar e creditar como uma unidade, evitando deixar a operação pela metade.",
    "steps": [
      "Identifique operações que formam uma unidade.",
      "Aplique regras de integridade.",
      "Escolha isolamento para a concorrência.",
      "Confirme ou reverta e verifique o resultado."
    ],
    "example": "Débito feito, crédito falhou. Qual propriedade exige desfazer a operação parcial?",
    "solution": "Atomicidade.",
    "trap": "Durabilidade trata commits persistentes; isolamento não é sinônimo de atomicidade.",
    "recall": "Ler alteração não confirmada de outra transação é qual fenômeno?",
    "answer": "Leitura suja.",
    "depth": "ACID, níveis de isolamento e MVCC."
  },
  "Arquitetura · Coesão, acoplamento e SOLID": {
    "simple": "Coesão é manter responsabilidades relacionadas juntas; acoplamento é a dependência entre partes.",
    "association": "Uma tomada padronizada permite trocar aparelho sem refazer toda a instalação.",
    "steps": [
      "Separe responsabilidades que mudam por motivos diferentes.",
      "Use contratos claros entre módulos.",
      "Evite dependências desnecessárias de detalhes.",
      "Teste se mudanças locais não quebram outros módulos."
    ],
    "example": "Uma classe calcula relatório, consulta banco e manda e-mail. Que melhoria faz sentido?",
    "solution": "Separar responsabilidades; o cálculo pode depender de abstração de repositório e não do banco concreto.",
    "trap": "Não transforme SOLID em regra de criar uma classe para cada linha.",
    "recall": "Uma interface permite trocar PostgreSQL por implementação de teste. Qual ganho?",
    "answer": "Menor acoplamento aos detalhes concretos.",
    "depth": "SOLID, composição e testes."
  },
  "APIs · HTTP, REST, idempotência e erros": {
    "simple": "Uma API estabelece um contrato para sistemas trocarem informações.",
    "association": "Um balcão de atendimento recebe um pedido de serviço e devolve resultado ou motivo de recusa.",
    "steps": [
      "Identifique recurso e método HTTP.",
      "Valide dados e identidade.",
      "Verifique autorização para o recurso.",
      "Interprete resposta, status e efeitos da repetição."
    ],
    "example": "Repetir PUT com a mesma representação tem qual propriedade esperada?",
    "solution": "Idempotência do efeito pretendido, ainda que a resposta possa variar.",
    "trap": "401 indica falta de credenciais válidas; 403 indica recusa de acesso. HTTPS não substitui autorização.",
    "recall": "Qual classe de status indica erro do servidor?",
    "answer": "5xx.",
    "depth": "Métodos, contratos, autenticação e retentativas."
  },
  "Testes · Testes de unidade, integração, E2E e aceitação": {
    "simple": "Testar é verificar comportamento por evidências, em diferentes níveis.",
    "association": "Teste uma peça isolada, depois seu encaixe e por fim o equipamento funcionando.",
    "steps": [
      "Defina comportamento esperado.",
      "Escolha nível de teste adequado.",
      "Prepare entradas, ambiente e condições.",
      "Compare resultado observado com critérios."
    ],
    "example": "API gravando dados em banco real: qual nível?",
    "solution": "Integração, pois verifica interação entre componentes.",
    "trap": "Teste aprovado não prova ausência de todos os defeitos.",
    "recall": "Usuário verifica se o fluxo atende à necessidade. Qual teste?",
    "answer": "Aceitação.",
    "depth": "Testes funcionais, regressão, automação e critérios."
  },
  "Criptografia · Assinatura digital, PKI e certificados": {
    "simple": "Assinatura digital permite verificar integridade e vínculo com uma chave; certificado associa identidade e chave pública conforme confiança.",
    "association": "Um selo verificável pode indicar alteração e autoria, mas não necessariamente esconder o conteúdo.",
    "steps": [
      "Identifique o objetivo: sigilo, integridade ou autenticação.",
      "Confira o mecanismo criptográfico.",
      "Valide chave, cadeia e identidade quando exigido.",
      "Não confunda assinatura com criptografia do conteúdo."
    ],
    "example": "Documento assinado pode ser lido por terceiros. Qual propriedade não foi garantida só pela assinatura?",
    "solution": "Confidencialidade.",
    "trap": "Hash isolado não autentica origem sem referência confiável; certificado não prova que todo conteúdo do site é seguro.",
    "recall": "Certificado para a.example apresentado em b.example sem nome correspondente: qual falha?",
    "answer": "Incompatibilidade de identidade do servidor.",
    "depth": "PKI, TLS, hashes e gestão de chaves."
  },
  "Identidades · MFA, TOTP e FIDO2/WebAuthn": {
    "simple": "MFA combina tipos diferentes de fatores de autenticação.",
    "association": "Saber a senha e possuir uma credencial protegida são evidências diferentes.",
    "steps": [
      "Classifique conhecimento, posse e inerência.",
      "Identifique o que o mecanismo realmente verifica.",
      "Compare resistência a phishing e recuperação.",
      "Separe autenticação da autorização."
    ],
    "example": "Senha mais PIN forma dois fatores distintos?",
    "solution": "Não, ambos são conhecimento.",
    "trap": "Dois passos não significam necessariamente dois fatores.",
    "recall": "TOTP é um código baseado em quê?",
    "answer": "Tempo e segredo compartilhado, conforme o algoritmo.",
    "depth": "WebAuthn, credenciais e políticas de acesso."
  },
  "Roteamento · Rota mais específica, rotas estáticas e OSPF": {
    "simple": "Roteadores escolhem um caminho para a rede de destino usando a tabela de rotas.",
    "association": "Uma indicação de rua específica prevalece sobre uma placa genérica de direção.",
    "steps": [
      "Encontre todos os prefixos compatíveis com o destino.",
      "Escolha o maior comprimento de prefixo.",
      "Entre rotas equivalentes, considere critérios do equipamento.",
      "Identifique o próximo salto e a interface."
    ],
    "example": "10.0.0.0/8 e 10.20.0.0/16 correspondem a 10.20.4.5. Qual prevalece?",
    "solution": "/16, por ser mais específica.",
    "trap": "A rota padrão /0 não vence uma rota mais específica correspondente.",
    "recall": "OSPF é de vetor distância ou estado de enlace?",
    "answer": "Estado de enlace.",
    "depth": "Longest prefix match, métricas e protocolos de roteamento."
  },
  "Protocolos · TCP: handshake, sequência, ACK e retransmissão": {
    "simple": "TCP transporta um fluxo ordenado de bytes com mecanismos de confirmação e recuperação.",
    "association": "Imagine páginas numeradas: o receptor informa qual é o próximo número que espera.",
    "steps": [
      "Identifique sequência inicial e bytes recebidos.",
      "Calcule o próximo byte esperado.",
      "Verifique se existe lacuna anterior.",
      "Diferencie confirmação cumulativa, fluxo e congestionamento."
    ],
    "example": "Recebeu bytes 1000 a 1199 em ordem. Qual ACK?",
    "solution": "1200, o próximo byte esperado.",
    "trap": "ACK não é o número do último byte recebido. TCP não preserva fronteiras de mensagens.",
    "recall": "Recebeu 50 bytes começando em 200 sem lacuna. ACK?",
    "answer": "250.",
    "depth": "Handshake, janelas e retransmissão."
  },
  "Arquivos · Sistemas de arquivos, permissões e ACL": {
    "simple": "Permissões controlam quem lê, escreve ou executa. No Linux, cada grupo de três bits representa uma categoria de usuário.",
    "association": "Imagine chaves com três permissões diferentes para dono, grupo e demais pessoas.",
    "steps": [
      "Separe os três dígitos: dono, grupo e outros.",
      "Converta r=4, w=2, x=1.",
      "Some os bits de cada categoria.",
      "Confira se o alvo é arquivo ou diretório e se há ACL."
    ],
    "example": "Modo 640. Quais permissões do grupo?",
    "solution": "4=r--, somente leitura.",
    "trap": "Em diretório, x permite travessia; r permite listar nomes. ACL pode alterar o acesso efetivo.",
    "recall": "Qual modo representa rwxr-x---?",
    "answer": "750.",
    "depth": "ACL, umask, permissões e privilégios."
  }
}
