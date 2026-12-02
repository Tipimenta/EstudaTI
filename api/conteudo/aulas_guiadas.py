"""Introduções pedagógicas autorais, vinculadas a títulos exatos.
Não substituem a aula original; revisão de amostra em 02/12/2026.
"""
GUIDES = {
  "ACCESS 2027: Matemática · Equações do 1º grau": {
    "simple": "Uma equação é uma igualdade com um valor desconhecido. A meta é deixar esse valor sozinho, sem desequilibrar os dois lados.",
    "association": "Imagine uma balança: retirar ou colocar a mesma quantidade dos dois lados mantém o equilíbrio.",
    "steps": [
      "Identifique a incógnita e escreva a igualdade.",
      "Elimine parênteses usando a distributiva.",
      "Reúna termos com x de um lado e números do outro, fazendo operações iguais nos dois membros.",
      "Divida pelo coeficiente de x e confira por substituição."
    ],
    "example": "Resolva 3(x−2)=12.",
    "solution": "Divida ambos os lados por 3: x−2=4. Some 2: x=6. Confira: 3(6−2)=12.",
    "trap": "Não troque sinais por uma regra decorada: entenda qual operação foi aplicada aos dois lados. Não divida por zero.",
    "recall": "Resolva 2(x+3)=18 sem olhar a resolução.",
    "answer": "x=6: divida por 2, obtendo x+3=9; subtraia 3.",
    "depth": "Distribuição, frações e equações com incógnitas nos dois membros."
  },
  "ACCESS 2027: Matemática · Inequações do 1º grau": {
    "simple": "Uma inequação descreve vários valores possíveis, não necessariamente um único número.",
    "association": "Uma regra de idade mínima funciona como um limite: quem tem 18 anos ou mais satisfaz a condição.",
    "steps": [
      "Isole x como em uma equação.",
      "Se multiplicar ou dividir por número negativo, inverta o sinal.",
      "Decida se o extremo entra (≤ ou ≥) ou fica fora (< ou >).",
      "Teste um valor permitido e um proibido."
    ],
    "example": "Resolva −2x+6>10.",
    "solution": "Subtraia 6: −2x>4. Divida por −2 e inverta: x<−2. Teste −3: 12>10.",
    "trap": "Esquecer a inversão do sinal ao dividir por negativo. Somar ou subtrair não inverte a desigualdade.",
    "recall": "Qual a solução de −4x≤20?",
    "answer": "x≥−5, pois a divisão por −4 inverte ≤ para ≥.",
    "depth": "Intervalos e inequações com produtos ou quocientes."
  },
  "ACCESS 2027: Matemática · Probabilidade": {
    "simple": "Probabilidade mede a chance de um resultado. Quando os resultados são igualmente prováveis, divida os favoráveis pelos possíveis.",
    "association": "Pense em um saco de fichas: se três das cinco fichas são azuis, três das cinco escolhas possíveis são azuis.",
    "steps": [
      "Defina o evento que você quer contar.",
      "Determine o universo possível.",
      "Verifique se há reposição ou se o universo muda.",
      "Para dois eventos sucessivos, use a probabilidade condicional apropriada."
    ],
    "example": "Há 3 fichas azuis e 2 vermelhas. Qual a chance de retirar duas azuis sem reposição?",
    "solution": "Primeira azul: 3/5. Restam 2 azuis em 4 fichas: 2/4. Multiplique: 3/5 × 2/4 = 3/10.",
    "trap": "Sem reposição, o denominador muda. Não confunda 'e' com 'ou', nem independência com exclusão mútua.",
    "recall": "Há 4 fichas boas e 2 ruins. Uma boa foi retirada sem reposição. Chance de a próxima ser ruim?",
    "answer": "2/5: restam duas ruins entre cinco fichas.",
    "depth": "Probabilidade condicional, união, interseção e independência."
  },
  "ACCESS 2027: Matemática · Análise combinatória": {
    "simple": "Contagem de possibilidades começa decidindo se a ordem faz diferença.",
    "association": "Escolher presidente e vice é diferente de escolher duas pessoas para uma comissão sem cargos.",
    "steps": [
      "Identifique se existem etapas ou posições.",
      "Verifique se repetir elementos é permitido.",
      "Se a ordem importa, conte arranjos ou permutações.",
      "Se não importa, elimine as ordens repetidas usando combinações."
    ],
    "example": "Entre 5 pessoas, quantas duplas sem cargos existem?",
    "solution": "Há 5×4=20 escolhas ordenadas. Cada dupla aparece duas vezes. Portanto 20/2=10.",
    "trap": "Aplicar combinação em cargos diferentes elimina possibilidades válidas. Leia as restrições primeiro.",
    "recall": "Entre 6 pessoas, escolha presidente e vice sem repetir. Quantas escolhas?",
    "answer": "6×5=30, pois os cargos distinguem a ordem.",
    "depth": "Permutações com restrições, arranjos e combinações."
  },
  "ACCESS 2027: Português · Crase: fusão da preposição com artigo": {
    "simple": "A crase sinaliza, em muitos casos, o encontro da preposição a com o artigo feminino a ou as.",
    "association": "Imagine duas peças que se encaixam: uma vem da regência e a outra acompanha o substantivo.",
    "steps": [
      "Descubra se a palavra anterior exige preposição a.",
      "Veja se o termo seguinte aceita artigo feminino a/as.",
      "Troque por um masculino equivalente: ao costuma indicar à.",
      "Confira locuções, demonstrativos e casos especiais."
    ],
    "example": "A equipe foi ___ reunião.",
    "solution": "Ir a + a reunião = foi à reunião. Compare: foi ao encontro.",
    "trap": "Não use crase automaticamente diante de qualquer palavra feminina. Antes de verbo não há artigo.",
    "recall": "Complete: O servidor começou ___ trabalhar.",
    "answer": "a, sem crase: trabalhar é infinitivo.",
    "depth": "Regência, locuções femininas, demonstrativos e casos facultativos."
  },
  "ACCESS 2027: Português · Concordância verbal": {
    "simple": "O verbo geralmente concorda com o sujeito. Alguns verbos são impessoais e ficam no singular.",
    "association": "Encontre quem pratica ou sofre a ação antes de decidir se o verbo vai para o plural.",
    "steps": [
      "Encontre o verbo.",
      "Localize o núcleo do sujeito, se existir.",
      "Confira se o verbo é impessoal naquele sentido.",
      "Em locuções verbais, verifique se a impessoalidade afeta o auxiliar."
    ],
    "example": "Qual está correto: devem haver falhas ou deve haver falhas?",
    "solution": "Deve haver falhas: haver com sentido de existir é impessoal. Compare: devem existir falhas, porque existir concorda com falhas.",
    "trap": "Não faça o verbo concordar automaticamente com o substantivo mais próximo.",
    "recall": "Complete: ___ dois anos que o sistema foi instalado (faz/fazem).",
    "answer": "Faz dois anos: fazer indicando tempo decorrido é impessoal.",
    "depth": "Sujeito composto, partícula se e concordância com expressões partitivas."
  },
  "Compreensão textual · Inferência, pressuposição e subentendido": {
    "simple": "Interpretar é identificar o que o texto afirma e o que permite concluir sem inventar informações.",
    "association": "Leia como um investigador: a pista sustenta uma conclusão, mas não permite adivinhar qualquer coisa.",
    "steps": [
      "Separe fatos explícitos de inferências.",
      "Localize palavras que mudam o sentido, como apenas, até e voltou.",
      "Compare cada alternativa com uma evidência textual.",
      "Elimine conclusões absolutas que o texto não garante."
    ],
    "example": "A equipe voltou a revisar os backups. O que se pressupõe?",
    "solution": "A revisão já ocorria anteriormente: voltou a indica retomada.",
    "trap": "Não confunda uma possibilidade com certeza nem atribua ao texto uma causa que ele não apresenta.",
    "recall": "O setor deixou de imprimir relatórios. O que se pressupõe?",
    "answer": "O setor imprimia relatórios antes.",
    "depth": "Modalização, implícitos, ironia e textos mais extensos."
  },
  "IP · IPv4: máscaras binárias, CIDR e VLSM": {
    "simple": "O IP identifica uma interface de rede; a máscara determina qual parte representa a rede e qual parte permite endereçar hosts.",
    "association": "Imagine um condomínio: o prefixo identifica o bloco de endereços, enquanto os bits restantes distinguem unidades dentro dele. A analogia não substitui a operação binária.",
    "steps": [
      "Calcule bits de host: 32 menos o prefixo.",
      "Calcule o tamanho do bloco: 2 elevado aos bits de host.",
      "Identifique o intervalo alinhado que contém o IP.",
      "Em sub-rede convencional, rede é o primeiro endereço, broadcast o último; hosts ficam entre eles."
    ],
    "example": "Qual é a rede de 192.168.10.70/27?",
    "solution": "/27 deixa 5 bits: bloco de 32. O endereço 70 está em 64–95. Rede .64, broadcast .95, hosts .65–.94.",
    "trap": "Não aplique a fórmula de hosts convencionais automaticamente a /31 e /32.",
    "recall": "Em 192.168.1.0/26, quantos hosts convencionais utilizáveis?",
    "answer": "62: 2^6−2 = 62.",
    "depth": "AND binário, divisão VLSM e casos especiais de prefixos."
  },
  "Serviços · DNS, DHCP e sequência de diagnóstico": {
    "simple": "DHCP fornece configuração de rede; DNS resolve nomes para registros. São funções diferentes.",
    "association": "O DHCP lembra a recepção que entrega uma configuração temporária; o DNS lembra uma agenda que localiza endereços por nome.",
    "steps": [
      "Confira se a interface tem IP e máscara.",
      "Verifique gateway e caminho até o serviço.",
      "Consulte o DNS configurado para resolver o nome.",
      "Teste porta, protocolo e autenticação da aplicação."
    ],
    "example": "O servidor responde pelo IP, mas o nome não resolve. Por onde começar?",
    "solution": "Investigue a resolução DNS e a configuração do resolvedor. O teste não prova que todos os demais serviços funcionam.",
    "trap": "DNS não fornece automaticamente o IP da estação; DHCP pode fornecer o endereço do servidor DNS como parâmetro.",
    "recall": "Qual serviço costuma fornecer IP, máscara, gateway e DNS para uma estação automaticamente?",
    "answer": "DHCP.",
    "depth": "Registros DNS, TTL, DORA, concessões e diagnóstico em camadas."
  },
  "Segurança de redes · VLAN, trunk e roteamento inter-VLAN": {
    "simple": "Uma VLAN separa grupos lógicos na mesma infraestrutura Ethernet. Um trunk transporta tráfego de múltiplas VLANs.",
    "association": "Imagine setores em um prédio que compartilham corredores físicos, mas têm áreas de acesso separadas. Um controle de passagem entre setores representa a política de roteamento.",
    "steps": [
      "Identifique as VLANs de origem e destino.",
      "Confira portas access e configuração do trunk.",
      "Se forem redes IP distintas, verifique o dispositivo de camada 3.",
      "Verifique regras de acesso entre as redes."
    ],
    "example": "Recepção na VLAN 10 precisa acessar servidor na VLAN 20. O trunk resolve sozinho?",
    "solution": "Não. O trunk carrega as VLANs; roteamento inter-VLAN com autorização adequada é necessário para comunicação entre sub-redes.",
    "trap": "VLAN não é criptografia; trunk não é roteador.",
    "recall": "Dois PCs na mesma VLAN em switches distintos podem usar qual tipo de enlace configurado para transportar várias VLANs?",
    "answer": "Um trunk, normalmente com marcação IEEE 802.1Q.",
    "depth": "Tags 802.1Q, VLAN nativa e políticas de segmentação."
  },
  "Armazenamento · RAID, hot spare, rebuild e backup": {
    "simple": "RAID combina discos para capacidade, desempenho ou redundância conforme o nível; backup permite recuperar cópias de dados.",
    "association": "Um espelho acompanha o original, inclusive quando algo é apagado. Um arquivo histórico separado preserva versões anteriores.",
    "steps": [
      "Identifique quantos discos estão ativos, sem contar reserva.",
      "Aplique a regra de capacidade do nível RAID.",
      "Avalie tolerância a falhas durante a reconstrução.",
      "Planeje backup independente e teste a restauração."
    ],
    "example": "Cinco discos ativos iguais de 4 TB em RAID 5. Capacidade útil nominal?",
    "solution": "(5−1)×4=16 TB, desconsiderando overhead. A redundância equivale a um disco.",
    "trap": "RAID não protege sozinho contra exclusão, ransomware ou perda do equipamento.",
    "recall": "Quatro discos de 2 TB em RAID 6, sem reserva. Capacidade útil?",
    "answer": "(4−2)×2=4 TB.",
    "depth": "RAID 0/1/5/6/10, paridade, rebuild e falhas correlacionadas."
  },
  "Continuidade · BIA, RTO, RPO e teste de recuperação": {
    "simple": "RTO é a meta de tempo para voltar a funcionar; RPO é a meta de perda temporal aceitável de dados.",
    "association": "Imagine voltar a atender após uma pane. Um relógio mede quanto tempo demorou a retomada; outro mede quanto do passado se perdeu.",
    "steps": [
      "Marque o horário da falha.",
      "Descubra o horário do último dado recuperável.",
      "Meça quando o serviço voltou funcionalmente.",
      "Compare tempo de retorno com RTO e perda temporal com RPO separadamente."
    ],
    "example": "RTO 90 min, RPO 20 min. Retorno em 75 min; dados recuperados até 30 min antes da falha.",
    "solution": "RTO atendido (75≤90). RPO não atendido (30>20).",
    "trap": "RTO e RPO são metas; resultados de teste são observações. Backup concluído não prova continuidade.",
    "recall": "RTO 60, RPO 15; retorno 70, perda 10. Quais metas foram cumpridas?",
    "answer": "Somente RPO: 10≤15; retorno 70 excede RTO 60.",
    "depth": "BIA, dependências críticas, testes de recuperação e evidências."
  },
  "SQL · GROUP BY, HAVING e agregações": {
    "simple": "SQL pode agrupar registros e calcular resultados. WHERE filtra linhas antes dos grupos; HAVING filtra depois de agrupar.",
    "association": "Pense em separar fichas por setor: primeiro selecione as fichas desejadas, depois monte pilhas e descarte pilhas que não atingem um tamanho mínimo.",
    "steps": [
      "Identifique as linhas que entram pela cláusula WHERE.",
      "Forme os grupos pela chave do GROUP BY.",
      "Calcule COUNT, SUM ou AVG conforme a pergunta.",
      "Use HAVING para condições sobre o grupo agregado."
    ],
    "example": "Valores de uma coluna: 10, NULL, 30. Compare COUNT(*) e COUNT(valor).",
    "solution": "COUNT(*)=3 linhas; COUNT(valor)=2 valores não nulos. SUM(valor)=40.",
    "trap": "COUNT(*) não ignora linhas que contêm NULL; HAVING não substitui todo WHERE.",
    "recall": "Qual cláusula filtra os setores com mais de 5 chamados após agrupamento?",
    "answer": "HAVING COUNT(*) > 5.",
    "depth": "Junções, cardinalidade, agregação e NULL."
  },
  "Serviços · ITIL 4: incidente, problema, mudança e requisição": {
    "simple": "Incidente é uma interrupção ou redução de qualidade não planejada; problema é causa real ou potencial de incidentes. Mudança e requisição têm propósitos próprios.",
    "association": "Quando um serviço cai, primeiro restaure o atendimento. Depois investigue por que caiu e controle a alteração definitiva.",
    "steps": [
      "Identifique se existe falha ou pedido predefinido.",
      "Priorize restauração de serviço em incidentes.",
      "Investigue causas pela gestão de problemas.",
      "Avalie e autorize mudanças de acordo com risco e procedimento."
    ],
    "example": "O servidor voltou após reinício, mas a falha se repete. Qual prática investiga a causa?",
    "solution": "Gerenciamento de problemas. O gerenciamento de incidentes já atuou para restaurar o serviço.",
    "trap": "Não confunda solução temporária com eliminação da causa raiz. Uma mudança emergencial ainda precisa de controle proporcional.",
    "recall": "Pedido padronizado de instalação de software autorizado: qual prática?",
    "answer": "Gerenciamento de requisições de serviço.",
    "depth": "SLA, melhoria contínua, práticas ITIL e casos com múltiplas afirmativas."
  },
  "Windows · AD DS, DNS SRV e Kerberos": {
    "simple": "O AD DS organiza identidades e recursos do domínio. DNS ajuda a localizar serviços; Kerberos usa tickets para autenticação.",
    "association": "Pense em um diretório de funcionários, uma agenda de serviços e um crachá temporário. São mecanismos que cooperam, mas não fazem a mesma coisa.",
    "steps": [
      "Confira DNS interno e descoberta do controlador.",
      "Verifique conectividade e sincronização de horário.",
      "Identifique conta, tickets e serviço solicitado.",
      "Analise autorização e políticas separadamente da autenticação."
    ],
    "example": "A estação abre sites públicos, mas não localiza o controlador de domínio. O que testar?",
    "solution": "Consulte os registros SRV do domínio no DNS configurado e a conectividade ao controlador.",
    "trap": "Resolver um site público não prova que o DNS interno está correto. Kerberos depende de validade temporal.",
    "recall": "Qual componente emite tickets Kerberos?",
    "answer": "O KDC (Key Distribution Center), normalmente integrado ao controlador de domínio.",
    "depth": "GPO, registros SRV, tickets e diagnóstico de autenticação."
  },
  "ACCESS 2027: Atualidades · Economia: inflação e custo de vida": {
    "simple": "Inflação é o aumento do nível de preços medido por um índice. Uma taxa menor ainda pode indicar preços em alta.",
    "association": "Imagine uma cesta que custava R$100. Se sobe 10%, passa a R$110. Se a taxa depois fica menor, isso não significa automaticamente que o preço voltou a R$100.",
    "steps": [
      "Confira período e universo do índice.",
      "Transforme percentuais em fatores: 5% de alta vira 1,05.",
      "Multiplique fatores em períodos sucessivos.",
      "Para poder de compra, compare fator nominal com fator de preços."
    ],
    "example": "Preços sobem 10% e depois caem 10%. Qual o resultado sobre R$100?",
    "solution": "100×1,10×0,90=R$99. A queda usa uma base maior.",
    "trap": "Desinflação não é deflação. Não some percentuais sucessivos como se a base não mudasse.",
    "recall": "Salário sobe 5% e preços sobem 5%. Qual ganho real no conjunto de referência?",
    "answer": "Zero: 1,05/1,05−1=0.",
    "depth": "Índices de preços, juros reais, dados recentes e fontes oficiais."
  }
}

from .aulas_guiadas_v2 import MORE_GUIDES as SECOND
from .aulas_guiadas_v3 import MORE_GUIDES as THIRD
from .aulas_guiadas_v4 import MORE_GUIDES as FOURTH
from .aulas_guiadas_v5 import MORE_GUIDES as FIFTH

assert not (set(GUIDES) & set(SECOND) or set(GUIDES) & set(THIRD) or set(SECOND) & set(THIRD))
GUIDES.update(SECOND)
GUIDES.update(THIRD)
assert not set(GUIDES) & set(FOURTH)
GUIDES.update(FOURTH)
assert not set(GUIDES) & set(FIFTH)
GUIDES.update(FIFTH)

from .aulas_guiadas_v6 import MORE_GUIDES as SIXTH
assert not set(GUIDES) & set(SIXTH)
GUIDES.update(SIXTH)

from .aulas_guiadas_v7 import MORE_GUIDES as SEVENTH
from .aulas_guiadas_adaptadas import extend_guides
assert not set(GUIDES) & set(SEVENTH)
GUIDES.update(SEVENTH)
extend_guides(GUIDES)

from .aulas_guiadas_v8 import MORE_GUIDES as EIGHTH
assert not set(GUIDES) & set(EIGHTH)
GUIDES.update(EIGHTH)

def guide_for(title):
    return GUIDES.get(title)
