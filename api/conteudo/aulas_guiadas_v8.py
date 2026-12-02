"""Guias autorais dos sete complementos V32."""
MORE_GUIDES = {
  "ACCESS 2027: TI · Engenharia de software: ciclo de vida e manutenção": {
    "simple": "O ciclo de vida acompanha o software da necessidade inicial até a evolução e retirada. Manutenção pode corrigir, adaptar, melhorar ou prevenir problemas.",
    "association": "Como cuidar de um carro: consertar uma peça quebrada, adaptar a combustível diferente, melhorar conforto ou revisar antes de falhar.",
    "steps": [
      "Identifique a necessidade e os requisitos.",
      "Projete e implemente uma solução verificável.",
      "Teste e implante de forma controlada.",
      "Monitore e classifique as mudanças conforme sua finalidade."
    ],
    "example": "O sistema precisa continuar funcionando após uma alteração do banco de dados, sem novo recurso para o usuário.",
    "solution": "Se a mudança responde ao ambiente, é manutenção adaptativa.",
    "trap": "Não confunda ciclo de vida com modelo cascata; atividades podem se repetir.",
    "recall": "Qual manutenção corrige um erro de cálculo existente?",
    "answer": "Corretiva.",
    "depth": "Modelos iterativos, manutenção perfectiva e preventiva, gestão de configuração."
  },
  "ACCESS 2027: TI · Documentação técnica e rastreabilidade": {
    "simple": "Rastrear significa relacionar requisitos a decisões, código, testes e entregas. Documentar é preservar conhecimento útil.",
    "association": "Como uma etiqueta de encomenda que permite verificar origem, destino e histórico.",
    "steps": [
      "Numere os requisitos.",
      "Relacione critérios de aceite a cada requisito.",
      "Vincule testes e mudanças aos identificadores.",
      "Revise os vínculos quando houver alteração."
    ],
    "example": "O requisito R05 muda o formato de exportação. Como saber o que testar novamente?",
    "solution": "Consulte a matriz de rastreabilidade e revise os testes e contratos ligados a R05.",
    "trap": "Documentação extensa não é necessariamente atualizada nem útil.",
    "recall": "Cobertura de código comprova cobertura de todos os requisitos?",
    "answer": "Não. É necessário verificar os vínculos e critérios de aceite.",
    "depth": "Rastreabilidade bidirecional, ADR, documentação de API e operação."
  },
  "ACCESS 2027: TI · Programação orientada a objetos: polimorfismo e encapsulamento": {
    "simple": "Objetos combinam estado e comportamento. Encapsulamento protege regras internas; polimorfismo permite implementações diferentes de um contrato.",
    "association": "Um controle remoto tem comandos comuns, mas aparelhos diferentes executam esses comandos de formas próprias.",
    "steps": [
      "Identifique a responsabilidade de cada objeto.",
      "Proteja o estado por operações que respeitem invariantes.",
      "Defina um contrato comum para comportamentos substituíveis.",
      "Escolha composição ou herança conforme a relação real."
    ],
    "example": "Uma fila de mensagens usa uma interface de envio, com implementações para e-mail e SMS.",
    "solution": "O código cliente depende do contrato; o objeto concreto determina a execução.",
    "trap": "Herança não é condição obrigatória para todo polimorfismo.",
    "recall": "Qual mecanismo protege o saldo contra alterações que violem regras de negócio?",
    "answer": "Encapsulamento por operações controladas.",
    "depth": "Interfaces, substituição, composição e distinção entre sobrecarga e sobrescrita."
  },
  "ACCESS 2027: TI · Não repúdio, autenticidade e evidências digitais": {
    "simple": "Não repúdio busca produzir evidências verificáveis sobre autoria ou participação. Assinaturas digitais podem apoiar essa finalidade.",
    "association": "Uma entrega com recibo verificável é mais fácil de demonstrar do que uma entrega sem registro.",
    "steps": [
      "Identifique a ação e o agente.",
      "Verifique assinatura e integridade do conteúdo.",
      "Confira a confiança na identidade e na chave.",
      "Preserve evidências e considere revogação e comprometimento."
    ],
    "example": "Uma assinatura é válida para a versão original, mas o arquivo foi modificado depois.",
    "solution": "A verificação sobre o arquivo alterado deve falhar; preserve a versão original e as evidências.",
    "trap": "Hash isolado não comprova autoria; assinatura não elimina a análise do contexto.",
    "recall": "Criptografar para proteger sigilo comprova autoria por si só?",
    "answer": "Não. Confidencialidade e evidência de autoria são propriedades distintas.",
    "depth": "PKI, carimbo temporal, revogação e cadeia de custódia."
  },
  "ACCESS 2027: TI · Vulnerabilidades, ameaças e risco residual": {
    "simple": "Vulnerabilidade é uma fraqueza, ameaça é fonte potencial de dano e risco considera probabilidade e consequências.",
    "association": "Uma janela sem fechadura é uma fraqueza; uma tentativa de entrada é uma ameaça; o prejuízo possível compõe o risco.",
    "steps": [
      "Identifique o ativo e sua importância.",
      "Mapeie ameaças e fraquezas.",
      "Avalie exposição e consequências.",
      "Trate, teste controles e registre o risco residual."
    ],
    "example": "Um serviço desatualizado foi isolado da internet. O problema está totalmente resolvido?",
    "solution": "Não necessariamente. A exposição pode diminuir, mas a fraqueza continua até ser corrigida ou tratada.",
    "trap": "Severidade técnica não equivale automaticamente a risco para o negócio.",
    "recall": "Qual termo designa o risco que permanece depois dos controles?",
    "answer": "Risco residual.",
    "depth": "Critérios de risco, controles compensatórios e priorização de correções."
  },
  "ACCESS 2027: TI · Especificação técnica e critérios de aceite em TI": {
    "simple": "Uma especificação descreve necessidades verificáveis. Aceite comprova que a entrega atende às condições previstas.",
    "association": "Em vez de pedir uma bateria boa, defina a autonomia necessária e as condições do ensaio.",
    "steps": [
      "Descreva a necessidade e o resultado esperado.",
      "Traduza necessidades em requisitos mensuráveis.",
      "Defina condições de teste e evidências.",
      "Compare a entrega aos critérios e registre o resultado."
    ],
    "example": "O sistema deve atender 200 usuários simultâneos com latência p95 de até dois segundos em carga definida.",
    "solution": "O teste precisa reproduzir a carga, medir a distribuição de tempos e confrontar o percentil com o limite.",
    "trap": "Um catálogo comercial ou entrega física não demonstra por si só conformidade funcional.",
    "recall": "O que torna um requisito verificável?",
    "answer": "Métrica, limite, condições de avaliação e evidência objetiva.",
    "depth": "Requisitos funcionais, não funcionais, interoperabilidade e fiscalização."
  },
  "ACCESS 2027: TI · Segurança de dados e governança de dados no Poder Público": {
    "simple": "Governança define responsabilidades e regras de uso dos dados; segurança protege os dados durante todo o ciclo de vida.",
    "association": "Uma biblioteca precisa de catálogo, responsáveis, regras de empréstimo e proteção do acervo, não apenas de fechadura.",
    "steps": [
      "Mapeie finalidade, dados e responsáveis.",
      "Classifique informações e limite o acesso.",
      "Defina retenção, compartilhamento e proteção.",
      "Acompanhe qualidade, registros de acesso e incidentes."
    ],
    "example": "Uma secretaria precisa apenas do total mensal de atendimentos por bairro.",
    "solution": "Forneça agregados adequados à finalidade e avalie possibilidade de reidentificação, evitando identificadores desnecessários.",
    "trap": "Remover nomes não garante anonimização. Transparência não autoriza exposição indiscriminada.",
    "recall": "Governança de dados é apenas instalar ferramentas de segurança?",
    "answer": "Não. Inclui responsabilidade, qualidade, ciclo de vida e regras de uso.",
    "depth": "Minimização, classificação, qualidade de dados e responsabilização."
  }
}
