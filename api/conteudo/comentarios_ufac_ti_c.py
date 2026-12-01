"""Comentários didáticos completos A–E das questões 51–60 UFAC 2025, Tipo 1.
Análise de DNS reverso da questão 51 respeita nuance da prova, sem alterar o gabarito.
"""
EXPLANATIONS = {
  "51": {
    "topic": "Redes: LAN, camada de transporte e DNS",
    "lesson": "Os itens I e III são verdadeiros: LAN é rede local e sistemas operacionais modernos podem suportar multiusuário e multitarefa. O item II é falso porque roteamento entre redes ocorre na camada de rede, não na de transporte. O item IV é problemático na formulação: a função DNS mais conhecida é resolver nomes em IPs, embora DNS reverso exista com registros PTR. A banca marcou C, I e III.",
    "options": [
      "Inclui II, que transfere equivocadamente o roteamento para a camada de transporte; também privilegia uma afirmação IV discutível.",
      "Inclui II e IV; transporte não roteia pacotes e o sentido usual de DNS foi invertido no item IV.",
      "I e III são corretos: rede local de alcance delimitado e suporte dos sistemas operacionais a múltiplos usuários/tarefas.",
      "Inclui IV como universal; a formulação troca a direção típica de resolução DNS, embora DNS reverso possa existir e mereça ressalva.",
      "Omitiu I, que descreve corretamente LAN, e inclui IV como regra sem ressalva sobre resolução reversa."
    ],
    "notes": "Nuance: DNS reverso pode resolver IP em nome via PTR. Para o gabarito ACCESS, considere o sentido de resolução direta do item IV.",
    "editorial": "Comentário didático autoral. Confira a alternativa no caderno da banca."
  },
  "52": {
    "topic": "Paradigmas funcional, orientado a objetos e procedural",
    "lesson": "A sequência é F, V, V, F. Programação funcional costuma favorecer funções puras e imutabilidade, não compartilhamento de estado global. Orientação a objetos utiliza encapsulamento, herança/polimorfismo conforme projeto. Programação procedural organiza operações em procedimentos. Orientação a objetos usa, e não evita, classes e abstrações.",
    "options": [
      "Marca a primeira proposição como verdadeira, embora compartilhamento de estado global não seja objetivo característico de programação funcional.",
      "Considera funcional correto no primeiro item, aceitando uma generalização que contraria práticas funcionais típicas.",
      "Trata como falsa a proposição sobre orientação a objetos, que efetivamente pode empregar encapsulamento e polimorfismo.",
      "F, V, V, F classifica corretamente o enfoque funcional, os conceitos de objetos, a estrutura procedural e a utilidade de classes.",
      "Marca procedural como falso e a alegação de que OO evita classes como verdadeira, contrariando a natureza dos paradigmas."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral. Confira a alternativa no caderno da banca."
  },
  "53": {
    "topic": "CPU, RAM e software de sistema",
    "lesson": "A sequência correta é V, F, F, V. CPU executa instruções; RAM convencional é volátil e não preserva dados após desligamento; editor de texto e planilha são normalmente aplicações de usuário, não software de sistema; sistema operacional intermedeia recursos de hardware e aplicativos.",
    "options": [
      "Inverte o item sobre CPU e classifica editores de texto como software de sistema, deixando de distinguir aplicações e componentes do sistema.",
      "Considera RAM não volátil, o que é incorreto no sentido usual de memória principal volátil.",
      "V, F, F, V identifica corretamente a execução pela CPU, volatilidade da RAM e o papel do software de sistema.",
      "Afirma que editores e planilhas são software de sistema e nega o papel intermediário do sistema operacional.",
      "Classifica RAM como permanente e CPU como não responsável por executar instruções, contradizendo a arquitetura usual."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral. Confira a alternativa no caderno da banca."
  },
  "54": {
    "topic": "Python: try, except e logging",
    "lesson": "Tratamento adequado de exceções captura falhas específicas e registra logs para diagnóstico, preservando rastreabilidade sem revelar dados sensíveis. Um erro de conexão ao banco não deve encerrar o processo inteiro quando há caminho de recuperação previsto; também não se deve engolir exceções silenciosamente.",
    "options": [
      "O bloco try/except permite capturar falhas e registrá-las; o programa pode reagir de modo controlado conforme a gravidade.",
      "Deixar toda falha propagar sem estratégia de recuperação pode interromper a solicitação sem informação útil, contrariando o objetivo proposto.",
      "Estruturas if/while controlam fluxo, mas não substituem captura de exceções inesperadas e observabilidade de falhas.",
      "Assert é destinado a invariantes/testes e pode ser desabilitado; não substitui tratamento operacional de erros de conexão.",
      "Tratamento de erros deve ser desenvolvido e testado antes de produção; ocultar exceções em desenvolvimento prejudica diagnóstico."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral. Confira a alternativa no caderno da banca."
  },
  "55": {
    "topic": "Linux: chmod, chown e permissões",
    "lesson": "Os itens I, II e IV estão corretos. Sistemas de arquivos POSIX como ext4 suportam bits de leitura, escrita e execução; o modelo básico distingue dono, grupo e outros; chown altera dono e, opcionalmente, grupo. O item III é falso: chmod 777 concede amplo acesso e costuma ser inadequado por segurança, não uma recomendação geral.",
    "options": [
      "I, II e IV são verdadeiros, enquanto III recomenda permissões excessivas sem justificativa e está falso.",
      "Inclui III e omite IV: chmod 777 não é recomendação geral; chown de fato altera proprietário.",
      "Inclui III e omite II, que descreve corretamente as classes dono, grupo e outros.",
      "Inclui III e deixa de reconhecer o item I; permissões amplas não se justificam por ser diretório público.",
      "Considera III verdadeiro e omite I/II, contrariando os mecanismos básicos de permissões do Linux."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral. Confira a alternativa no caderno da banca."
  },
  "56": {
    "topic": "Git: branches, commits e merge",
    "lesson": "A sequência é V, V, F, V segundo a configuração de fluxo citada pela banca. Em repositórios que usam main como ramo estável, ela representa a linha de produção. Commits descritivos auxiliam auditoria; merge ou rebase podem integrar ramificações; Git oferece histórico útil para inspecionar e eventualmente reverter alterações.",
    "options": [
      "Considera main não estável, contrariando a política de branch descrita no contexto da questão.",
      "Marca falsas boas práticas de commit e controle de versões, incompatível com o uso do Git.",
      "V, V, F, V reconhece main estável, mensagens claras, necessidade de integrar mudanças e rastreabilidade de versões.",
      "Considera desnecessário merge e nega a utilidade do versionamento para auditoria, contrariando o cenário.",
      "Marca como falso o item sobre mensagens de commit, embora descrições claras melhorem entendimento do histórico."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral. Confira a alternativa no caderno da banca."
  },
  "57": {
    "topic": "Depuração Python com pdb",
    "lesson": "Depuração interativa com pdb permite breakpoints, avanço passo a passo, inspeção de variáveis e pilha de chamadas. Em erros intermitentes, complemente com logs contextualizados, reprodutibilidade, testes e captura de exceções. Desligar logs ou reescrever cegamente o código costuma eliminar evidências.",
    "options": [
      "Comentar blocos até o erro desaparecer pode mascarar dependências e não prova a causa raiz.",
      "Apenas executar testes unitários existentes ignora condições de execução e não garante encontrar falha intermitente.",
      "Desativar logs remove sinais importantes justamente quando a investigação demanda contexto e rastreabilidade.",
      "pdb fornece execução interativa linha a linha, inspeção de valores e pontos de parada úteis para entender o defeito.",
      "Reescrever toda a função sem reproduzir o erro é arriscado e pode introduzir regressões sem evidência de correção."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral. Confira a alternativa no caderno da banca."
  },
  "58": {
    "topic": "Pytest: fixtures, parametrização e marcações",
    "lesson": "Pytest suporta escrita simples de testes em funções, fixtures para preparação e isolamento, parametrização e marcadores personalizados. Pode ser executado pela linha de comando, integrado a CI e ampliado por plugins. Unittest, Robot Framework e Behave possuem finalidades distintas e não correspondem tão diretamente ao conjunto de recursos descrito.",
    "options": [
      "Unittest é biblioteca de testes Python e não se limita necessariamente a funções procedurais sem organização; a descrição não identifica fixtures como no Pytest.",
      "Nose2 é runner/plugin Python; a alegação de suporte nativo a várias linguagens não caracteriza a ferramenta desejada.",
      "Robot Framework possui CLI e integração com várias bibliotecas, portanto dizer que não permite linha de comando é falso.",
      "Pytest oferece fixtures, marcadores e execução modular de testes nativamente, o que corresponde exatamente ao enunciado.",
      "Behave trabalha com BDD e especificações Gherkin, não tem YAML como formato principal obrigatório nem é framework nativamente exclusivo do Django."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral. Confira a alternativa no caderno da banca."
  },
  "59": {
    "topic": "Scrum: iterações e entregas frequentes",
    "lesson": "A descrição inclui entregas incrementais, acompanhamento diário e backlog priorizado pelo valor entregue. Isso é característico de Scrum, com ciclos denominados sprints, eventos e responsabilidades definidos. A escolha é feita entre modelos que não reúnem esse mesmo conjunto de características.",
    "options": [
      "Cascata separa etapas em ordem mais sequencial e não pressupõe sprints ou alinhamento diário como núcleo do método.",
      "Espiral destaca análise e mitigação de riscos por ciclos, não é o framework definido por backlog, sprints e Daily.",
      "Modelo V vincula verificação e validação às etapas de desenvolvimento, sem estabelecer os eventos e papéis citados.",
      "Scrum trabalha com sprints, Product Backlog, planejamento e acompanhamento para entregar incrementos de valor.",
      "RAD privilegia desenvolvimento rápido/prototipagem, mas sua definição no enunciado não coincide com o conjunto específico de eventos Scrum."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral. Confira a alternativa no caderno da banca."
  },
  "60": {
    "topic": "Barramento de endereços, chipset, cache e clock",
    "lesson": "A banca assinalou II e III. A cache costuma ter latência menor que RAM e não é usada para armazenamento em massa, tornando I falsa. Barramento de endereços identifica posições de memória, II verdadeira. Chipset participa da interconexão entre componentes conforme a arquitetura, III verdadeira. Clock indica ciclos por segundo, não frequência efetiva de instruções executadas, por isso IV é falsa.",
    "options": [
      "Inclui I, falsa: cache não é armazenamento em massa e tende a oferecer menor latência que RAM.",
      "Inclui I e IV, ambas falsas no sentido técnico da questão: cache é rápida e clock não conta instruções diretamente.",
      "Inclui IV, atribuindo ao clock contagem de instruções por segundo; o desempenho depende também de IPC e microarquitetura.",
      "II e III são corretos no contexto de arquitetura do enunciado: endereçamento de memória e interconexões do chipset.",
      "Inclui IV como verdadeira, confundindo ciclos de clock por segundo com instruções necessariamente concluídas por segundo."
    ],
    "notes": "",
    "editorial": "Comentário didático autoral. Confira a alternativa no caderno da banca."
  }
}
