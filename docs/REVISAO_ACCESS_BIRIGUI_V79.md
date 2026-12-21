# Birigui — conferência pontual de fontes V79

A auditoria V78 apontou 255 aulas ainda sem uma nota estruturada de conferência
de fonte. Selecionamos 64 delas: todas as faltantes em Legislação e Governo
Digital (13), Governança e Gestão de TI (27) e Segurança da Informação (24).
A lista exata provém da auditoria do banco descartável V78.

## O que mudou

Cada uma recebeu um ponto específico conferido, com título, referência,
links oficiais, explicação autoral, caso ou distinção aplicada, pergunta de
recuperação e resposta. A nota aparece na seção de revisão de fonte já
existente na aula. Não sobrescrevemos a aula, nem modificamos questões,
matrículas, resultados ou progresso. Não há migração de banco.

A conferência não certifica integralmente as 64 aulas. O contador de fonte
existente significa que há ao menos um ponto registrado, não que todo o texto
ou todo exercício foi conferido. 62 notas anteriores permanecem intactas.

## Base de priorização

- [Edital 220/2026 e retificações — Prefeitura de Birigui / ACCESS](https://access.selecao.net.br/informacoes/191).
- [ACCESS — CRM-PA, Analista de TI (2026)](https://arquivos.qconcursos.com/prova/arquivo_prova/147268/instituto-access-2026-crm-pa-analista-de-tecnologia-da-informacao-prova.pdf): questões 25 (COBIT), 28 (controles, criptografia, backup) e 29 (ITIL 4) comprovam cobrança de distinções entre conceitos; o bloco de legislação também inclui LGPD e LAI. Cargos e editais são diferentes. As notas e perguntas não reproduzem as questões antigas nem rotulam como oficiais as situações autorais.
- Legislação: texto compilado da LGPD, Lei 14.133, LAI, Constituição, orientações ANPD.
- Governança: ISACA, PeopleCert (ITIL 4), SISP/PDTIC, Google SRE, PMI, Scrum e Kanban Guides. O guia federal SISP é referência metodológica, não regulamento municipal.
- Segurança: publicações e glossário NIST, CISA, RFCs IETF e OWASP API Security. As versões foram indicadas conforme o ponto abordado; não se pressupõe edição de certificação diferente daquela indicada no edital.

As URLs e pontos específicos estão em `api/conteudo/aulas_revisao_fontes_v79.py`
e nos três arquivos de notas. A data de conferência é 21/12/2026.
As questões de recuperação são componentes da nota, não novas questões do banco.

## Validação esperada

| Indicador (banco de testes) | V78 | V79 |
|---|---:|---:|
| Aulas com ponto de fonte conferido | 62 | 126 |
| Aulas sem esse registro | 255 | 191 |
| Aulas publicadas | 317 | 317 |
| Questões válidas com quatro justificativas | 2360 | 2360 |
| Tópicos com menos de cinco exercícios | 0 | 0 |

Teste de integração confere o acesso normal às 64 notas nos tópicos exatos,
a preservação dos textos e datas das aulas e os indicadores estruturais.
