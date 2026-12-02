"""Expansão de associação: 216 listas de aplicação calculada (18 famílias × 12)
e 12 exercícios conceituais autorais. Cada lista contém quatro problemas.
Não são questões oficiais; os valores são calculados, não inventados por IA.
"""
from math import lcm
from fractions import Fraction

M="Raciocínio e Matemática"
T="Conhecimentos Específicos - TI"
I="Informática básica"
P="Português"
G="Conhecimentos Gerais"
A="Administração pública"
PCT=["Razões, taxas e percentuais sucessivos","Porcentagem","Situações-problema"]
RATIO=["Regra de três simples e composta","Regra de três simples","Razão e proporção"]
GEOM=["Geometria plana e espacial","Geometria plana","Geometria espacial e Pitágoras"]
EQ=["Equações do 1º grau","Equação do primeiro grau"]
PROB=["Probabilidade","Eventos independentes e probabilidade condicional"]
IP=["IPv4: máscaras binárias, CIDR e VLSM"]
RAID=["RAID, hot spare, rebuild e backup"]
FAMILIES=[
 ("aumento",M,"Aumentos percentuais",PCT,"Multiplique o preço por 1 + taxa/100.",lambda k:(f"R$ {100*k} + 10%",f"R$ {110*k}")),
 ("desconto",M,"Descontos percentuais",PCT,"Multiplique o preço por 1 − taxa/100.",lambda k:(f"R$ {100*k} − 15%",f"R$ {85*k}")),
 ("sucessivo",M,"Percentuais sucessivos",PCT,"Aplique os fatores 1,10 e 0,90; o resultado é 99% da base.",lambda k:(f"R$ {100*k}: +10% e depois −10%",f"R$ {99*k}")),
 ("proporcao",M,"Proporção direta",RATIO,"Preço total = preço unitário × quantidade.",lambda k:(f"{k+3} itens a R$ 7 cada",f"R$ {7*(k+3)}")),
 ("inversa",M,"Proporção inversa",RATIO,"Para a mesma tarefa, pessoas × tempo é constante.",lambda k:(f"2 pessoas levam {3*k} h; com 6 pessoas",f"{k} h")),
 ("equacao",M,"Equações lineares",EQ,"Subtraia 5 de ambos os membros e divida por 3.",lambda k:(f"3x + 5 = {3*k+5}",f"x = {k}")),
 ("sistema",M,"Sistemas lineares",["Matrizes, determinantes e sistemas lineares","Sistema de equações do primeiro grau"],"Somando as equações, 2x = soma dos segundos membros.",lambda k:(f"x + y = {k+4}; x − y = {k-4}",f"x = {k}")),
 ("quadratica",M,"Raízes de equações quadráticas",["Equações do 2º grau"],"Fatore como (x−a)(x−b).",lambda k:(f"x² − {2*k+1}x + {k*(k+1)} = 0",f"{k} e {k+1}")),
 ("media",M,"Média de três valores",["Média aritmética simples","Estatística descritiva"],"Some os valores e divida por três.",lambda k:(f"Média de {k}, {k+2}, {k+7}",f"{k+3}")),
 ("mmc",M,"Mínimo múltiplo comum",["Mínimo múltiplo comum","Conjuntos numéricos"],"MMC(2k,3k) = 6k.",lambda k:(f"MMC de {2*k} e {3*k}",str(lcm(2*k,3*k)))),
 ("area",M,"Área de triângulos",GEOM,"Área = base × altura / 2.",lambda k:(f"Triângulo: base {2*k} cm, altura 5 cm",f"{5*k} cm²")),
 ("volume",M,"Volume de prismas",GEOM,"Volume = comprimento × largura × altura.",lambda k:(f"Caixa de {k} × 3 × 4 cm",f"{12*k} cm³")),
 ("pitagoras",M,"Teorema de Pitágoras",GEOM,"Os lados são múltiplos do triângulo 3–4–5.",lambda k:(f"Catetos {3*k} e {4*k} cm",f"{5*k} cm")),
 ("unidades",M,"Conversão de capacidade",["Sistema métrico","Razões especiais"],"1 litro equivale a 1.000 mililitros.",lambda k:(f"{k} L",f"{k*1000} mL")),
 ("probabilidade",M,"Probabilidade em urnas",PROB,"Divida casos favoráveis pelo total de resultados equiprováveis.",lambda k:(f"1 bola azul e {k} vermelhas; chance de azul",str(Fraction(1,k+1)))),
 ("raid5",T,"Capacidade útil RAID 5",RAID,"Com discos iguais, capacidade útil = (N−1) × capacidade de um disco; não inclui overhead.",lambda k:(f"4 discos de {k} TB em RAID 5",f"{3*k} TB")),
 ("raid6",T,"Capacidade útil RAID 6",RAID,"Com discos iguais, capacidade útil = (N−2) × capacidade de um disco; não inclui overhead.",lambda k:(f"6 discos de {k} TB em RAID 6",f"{4*k} TB")),
 ("excel",I,"Referências relativas no Excel",["Excel 2016"],"Ao copiar uma linha abaixo, referências relativas mudam uma linha.",lambda k:(f"Copiar =A{k}+B{k} uma linha abaixo",f"=A{k+1}+B{k+1}")),
]
ACTIVITIES_V3=[]
for family,area,title,topics,why,fn in FAMILIES:
    for batch in range(12):
        pairs=[list(fn(k)) for k in range(2+batch*4,6+batch*4)]
        ACTIVITIES_V3.append({"id":f"v3-{family}-{batch+1:02d}","area":area,"mode":"ligar",
            "title":f"{title} · prática {batch+1}","prompt":"Resolva cada problema e associe ao resultado correto.",
            "pairs":pairs,"why":why,"topics":topics})

CONCEPTS=[
 ("semantica",P,"Sentido das palavras",["Sinônimos e antônimos","Sentido próprio e figurado"],"Identifique a relação no contexto.",[["Provisório / definitivo","Antônimos"],["Breve / curto","Sinônimos neste contexto"],["A notícia foi um balde de água fria","Sentido figurado"],["A água está fria","Sentido próprio"]]),
 ("conectivos",P,"Relações entre orações",["Coesão e coerência textual","Coesão e organização textual","Período composto: coordenação e subordinação"],"O conectivo orienta a relação de sentido.",[["Embora chovesse, saiu","Concessão"],["Estudou porque queria aprender","Causa"],["Estudou, portanto aprendeu","Conclusão"],["Se estudar, poderá aprender","Condição"]]),
 ("pronomes",P,"Pronomes em contexto",["Colocação pronominal","Pronomes: referência, tratamento e colocação"],"Identifique a posição ou função da forma pronominal.",[["Não me avisaram","Próclise"],["Avisaram-me ontem","Ênclise"],["Avisar-me-ão amanhã","Mesóclise"],["Este livro é meu","Pronome possessivo"]]),
 ("guerra",G,"História mundial",["Primeira Guerra Mundial","Nazifascismo e Segunda Guerra Mundial","Guerra Fria","Nova ordem mundial e geopolítica"],"Relacione marcos aos seus contextos históricos.",[["Tratado de Versalhes","Pós-Primeira Guerra Mundial"],["Criação da ONU em 1945","Pós-Segunda Guerra Mundial"],["Rivalidade EUA–URSS","Guerra Fria"],["Dissolução da URSS","1991"]]),
 ("geografia",G,"Organização do espaço",["População brasileira","Economia e urbanização do Brasil","Natureza brasileira"],"Diferencie indicadores e processos espaciais.",[["Habitantes por km²","Densidade demográfica"],["Aumento da população urbana proporcional","Urbanização"],["Mudança de residência entre regiões","Migração interna"],["Água drenada por rio e afluentes","Bacia hidrográfica"]]),
 ("ambiente",G,"Impactos e respostas ambientais",["Impactos ambientais no Brasil","Problemas ambientais globais","Meio ambiente: clima e eventos extremos"],"Relacione processos a efeitos ou medidas adequadas.",[["Solo descoberto em encosta","Maior risco de erosão"],["Recuperar mata ciliar","Proteção das margens"],["Lançar esgoto sem tratamento","Contaminação hídrica"],["Reduzir emissões de carbono","Mitigação climática"]]),
 ("office",I,"Trabalho com documentos",["Word 2016","PowerPoint 2016","Excel 2016","Correio eletrônico"],"Cada ferramenta tem recursos e finalidades próprias.",[["Quebra de página","Word"],["Transição entre slides","PowerPoint"],["Referência absoluta $A$1","Excel"],["Cópia oculta CCO","Correio eletrônico"]]),
 ("internet",I,"Navegação e comunicação",["Internet e navegação","Correio eletrônico","Google Workspace"],"Separe identificação, transporte e armazenamento.",[["URL","Localização de recurso web"],["HTTPS","Comunicação web protegida por TLS"],["Anexo","Arquivo enviado com mensagem"],["Drive","Armazenamento e compartilhamento"]]),
 ("direitos",A,"Direitos e administração pública",["CF: direitos e deveres individuais e coletivos","CF: Administração Pública","CF: militares dos Estados e segurança pública","Lei de Acesso à Informação"],"Distinga garantias, princípios, deveres e atribuições.",[["Liberdade de locomoção ameaçada ilegalmente","Habeas corpus"],["Vedação de favorecimento pessoal","Impessoalidade"],["Polícia ostensiva e preservação da ordem pública","Polícia Militar"],["Divulgação independentemente de pedido","Transparência ativa"]]),
 ("http",T,"Semântica HTTP",["HTTP, REST, idempotência e erros"],"Os códigos HTTP expressam classes distintas de resposta.",[["200","Requisição bem-sucedida"],["401","Credenciais válidas necessárias"],["403","Acesso recusado"],["404","Recurso não encontrado"]]),
 ("backup",T,"Continuidade de serviços",["BIA, RTO, RPO e teste de recuperação","Backup lógico, WAL, PITR e replicação"],"Disponibilidade e recuperação exigem objetivos e validação.",[["RTO","Tempo-alvo de recuperação"],["RPO","Perda de dados tolerável medida em tempo"],["BIA","Análise de impacto no negócio"],["Teste de restauração","Evidência de recuperabilidade"]]),
 ("scrum",T,"Papéis e eventos Scrum",["Scrum: papéis, eventos, incremento e DoD","Scrum, Kanban, WIP e métricas de fluxo"],"Diferencie responsabilidades dos eventos.",[["Product Owner","Maximizar valor do produto"],["Scrum Master","Apoiar efetividade do Scrum"],["Sprint Review","Inspecionar resultado com interessados"],["Sprint Retrospective","Planejar melhorias de qualidade e eficácia"]]),
]
for key,area,title,topics,why,pairs in CONCEPTS:
    ACTIVITIES_V3.append({"id":"v3-c-"+key,"area":area,"mode":"ligar","title":title,"prompt":"Associe cada item ao conceito correspondente.","pairs":pairs,"why":why,"topics":topics})
assert len(ACTIVITIES_V3)==228
assert len({a["id"] for a in ACTIVITIES_V3})==228
for a in ACTIVITIES_V3:
    assert len(a["pairs"])==4 and len({p[0] for p in a["pairs"]})==4 and len({p[1] for p in a["pairs"]})==4
