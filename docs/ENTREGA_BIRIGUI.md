# EstudaTI — entrega inicial Birigui/ACCESS (V67)

## Escopo fechado
A versão inicial de estudo deve satisfazer os nove critérios estruturais em
`conteudo/birigui_auditoria.py:baseline_readiness`. A auditoria da trilha
instalada é obrigatória no CI e os testes cobrem regressões. Não há meta
ilimitada de novas questões como condição de entrega.

## Base validada na V66
- 317 aulas publicadas e guiadas.
- 2.131 questões válidas, todas com quatro comentários distintos e explicação.
- Nenhum tópico com menos de três questões; nenhum grupo ou componente do
  programa sem material identificado pelo título.
- 121 testes da API em SQLite; jobs SQLite, PostgreSQL e web aprovados.
- Execução: https://github.com/Tipimenta/EstudaTI/actions/runs/46984150527

## Limitações transparentes
A auditoria estrutural e o cruzamento de títulos não certificam cobertura
integral do programa, correção factual ou atualização legal. A revisão de
fonte estava registrada para 62 aulas; as outras 255 ainda exigem revisão.
Os 78 tópicos abaixo de cinco questões, a meta de 15 por tópico e a meta
global de 5.000 questões ficam no backlog de expansão. Erros factuais
encontrados devem continuar sendo corrigidos; nenhuma garantia de aprovação.
Questões autorais não devem ser apresentadas como oficiais.

## Encerramento e publicação (somente quando solicitada)
1. Confirmar os três jobs verdes no SHA final da PR 17 e ausência de
   bloqueios da auditoria.
2. Revisar o diff e integrar a PR após autorização; não publicar como parte
   da revisão editorial.
3. Verificar variáveis e serviços Vercel/Render/Neon, backup e migrações;
   validar em ambiente de teste sem dados reais.
4. Validar cadastro/login, matrícula de Birigui, Hoje, aula guiada, leitura,
   exercícios e justificativas, revisão, flashcards, simulados e progresso.
5. Confirmar preservação de dados, privacidade e autorização. Validar build,
   URLs, logs e rollback. Registrar SHA e resultado do teste de ponta a ponta.

Não confundir prontidão estrutural com disponibilidade em produção.
