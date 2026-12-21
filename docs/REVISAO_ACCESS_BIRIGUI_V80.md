# Birigui — conferência pontual de fontes V80

A auditoria V79, executada em banco descartável, indicou 191 aulas sem um ponto estruturado de conferência de fonte. Nesta rodada, foram selecionadas as 87 restantes nas seguintes disciplinas: Banco de Dados e SQL (18), Engenharia de Software (25), Redes de Computadores (21) e Sistemas Operacionais e Virtualização (23). O manifesto contém o par disciplina/título exato.

## O que mudou

Cada aula selecionada recebe título do ponto, referência, links oficiais, explicação aplicada, pergunta de recuperação autoral e resposta. A camada é exibida na seção de revisão de fontes já existente. As aulas, questões, resultados, matrículas e progresso não são sobrescritos. Não há migração de banco. As 126 notas anteriores permanecem intactas.

Os pontos foram escolhidos pela afinidade com as aulas existentes e pelas distinções conceituais exigidas em provas anteriores. O contador indica um registro de conferência pontual, não certificação integral da aula, nem previsão do que será cobrado em Birigui. Não se reproduzem questões anteriores nos exercícios autorais.

## Base de priorização e fontes

- [Edital 220/2026 e retificações — Prefeitura de Birigui / ACCESS](https://access.selecao.net.br/informacoes/191).
- [ACCESS — UNIPAMPA, Analista de TI (2026), prova 1](https://arquivos.qconcursos.com/prova/arquivo_prova/145496/instituto-access-2026-unipampa-analista-de-tecnologia-da-informacao-prova.pdf): questão 31 (virtualização e RAID), 37 (redes, protocolos, nuvem), 41 (modelagem, normalização, integridade e SQL) e 42 (orientação a objetos). O formato exige discriminar conceitos próximos; o cargo e o edital não são idênticos aos de Birigui.
- Banco de Dados: documentação PostgreSQL (exemplos e peculiaridades explicitamente vinculados ao SGBD); Microsoft sobre normalização e modelos de dados.
- Engenharia: RFC HTTP 9110, OWASP, Pro Git, GitHub Actions, OMG UML, ISO/IEC 25010:2023 (resumo oficial), IEEE SWEBOK, ISTQB CTFL e Microsoft Learn. Não se pressupõe que uma edição recente seja a exigida por todo edital.
- Redes: RFCs IETF sobre ARP, CIDR, DNS, NAT, UDP, ICMP, TCP, SNMP, Syslog, IPFIX e IEEE 802; guias Cisco e NIST para funções de equipamentos, VLANs, VPN e firewall.
- Sistemas: documentação Microsoft, Linux man-pages e kernel, Docker, NIST, IBM e Intel, com distinções entre ACL POSIX e Windows, entre RAID, checkpoint e backup e entre vCPU e hardware físico.

As referências completas estão no módulo V80 e nos quatro arquivos de notas. Data de conferência: 21/12/2026. As perguntas de recuperação não alteram a quantidade de questões do banco.

## Validação esperada

| Indicador (banco de testes) | V79 | V80 |
|---|---:|---:|
| Aulas com ponto de fonte conferido | 126 | 213 |
| Aulas sem esse registro | 191 | 104 |
| Aulas publicadas | 317 | 317 |
| Questões válidas com quatro justificativas | 2360 | 2360 |
| Tópicos com menos de cinco exercícios | 0 | 0 |

O teste de integração verifica a disponibilidade das 87 notas para um aluno comum nos tópicos exatos, a ausência de substituição das 126 anteriores e a preservação do texto e da data de atualização das aulas.
