"""Questões de aplicação calculadas deterministicamente; exercícios autorais."""
from fractions import Fraction
from math import comb
from ipaddress import IPv4Network
from .birigui_pratica_v1 import item
from .birigui_pratica_v3 import SOURCE
M="ACCESS 2027: Matemática · "
G="ACCESS 2027: Atualidades · "

def build_application():
    out=[]
    def add(topic,statement,correct,reason,errors):
        t,q=item(topic,statement,[(str(correct),reason)]+[(str(v),why) for v,why in errors],12000+len(out))
        q["source"]=SOURCE
        out.append((t,q))
    for k in range(3,11):
        # 8 variantes de cada um dos 18 modelos, com gabarito calculado.
        a=k+3
        b=k+5
        add(M+"Equações do 1º grau",f"Um plano cobra R$ {a} fixos e R$ 4 por unidade. A conta totalizou R$ {a+4*b}. Quantas unidades foram utilizadas?",b,
            f"4x+{a}={a+4*b}; logo x={b}.",[(a+4*b,"Valor total, não quantidade."),(4*b,"Custo variável, não quantidade."),(b+1,"Uma unidade a mais excede a conta.")])
        add(M+"Equações do 2º grau",f"Um retângulo tem largura x e comprimento x+3, em metros, e área de {k*(k+3)} m². Qual largura positiva?",k,
            f"x(x+3)={k*(k+3)}; raízes {k} e −{k+3}, descartando a negativa.",[(k+3,"É o comprimento."),(-k-3,"Raiz negativa não é medida válida."),(k*(k+3),"É a área.")])
        add(M+"Função do 1º grau",f"Uma função custo C(x)={3*k}x+{k*10} representa aluguel e uso. Qual aumento em C ao passar de 4 para 9 unidades?",15*k,
            f"Variação = {3*k}×(9−4)={15*k}.",[(27*k,"Custo variável total para 9, sem descontar 4."),(10*k,"É custo fixo."),(37*k,"Custo total em 9 unidades.")])
        add(M+"Função do 2º grau",f"Uma função f(x)=−(x−{k})²+{k+20} modela rendimento. Em que x ocorre o máximo?",k,
            f"Parábola côncava para baixo; o termo quadrático zera em x={k}.",[(k+20,"É o valor máximo, não a abscissa."),(-k,"Sinal incorreto da abscissa."),(0,"Não é o vértice.")])
        add(M+"Análise combinatória",f"Entre {k+5} pessoas, escolhem-se presidente, vice e secretário, sem acumular cargos. Quantas escolhas?",(k+5)*(k+4)*(k+3),
            f"Ordem importa: {k+5}×{k+4}×{k+3}.",[(comb(k+5,3),"Combinação ignora distinção dos cargos."),((k+5)**3,"Permite repetir pessoas."),(3*(k+5),"Não aplica princípio multiplicativo corretamente.")])
        n=k+4
        add(M+"Probabilidade",f"Uma urna contém {k} bolas azuis e 4 verdes. Retiram-se duas bolas sem reposição, uniformemente. Qual a probabilidade de ambas serem azuis?",str(Fraction(k*(k-1),n*(n-1))),
            f"Multiplique {k}/{n} por {k-1}/{n-1}.",[(str(Fraction(k*k,n*n)),"Corresponde a reposição."),(str(Fraction(k,n)),"Probabilidade apenas da primeira retirada."),("1","Evento não é certo.")])
        add(M+"Regra de três simples e composta",f"{k} técnicos, em 6 horas, realizam 24 tarefas iguais. Com a mesma produtividade por técnico-hora, {2*k} técnicos em 9 horas realizam quantas tarefas?",72,
            "24×2×(9/6)=72.",[(48,"Considera só mudança de técnicos."),(36,"Considera só mudança de horas."),(12,"Inverte a proporcionalidade.")])
        add(M+"Razões especiais",f"Um veículo percorre {20*k} km a 40 km/h e retorna pelo mesmo caminho a 60 km/h, sem paradas. Velocidade média do percurso completo?",48,
            "Distância total / tempo total = 2d/(d/40+d/60)=48 km/h.",[(50,"Média aritmética das velocidades, inadequada a tempos distintos."),(40,"É só a velocidade de ida."),(60,"É só a de volta.")])
        add(M+"Matrizes, determinantes e sistemas lineares",f"Resolva o sistema x+y={3*k+1}, x−y={k+1}. Qual valor de x?",2*k+1,
            f"Somando: 2x={4*k+2}; x={2*k+1}.",[(k,"É y."),(4*k+2,"Esqueceu dividir por 2."),(3*k+1,"É a soma x+y.")])
        add(M+"Progressões aritmética e geométrica",f"Uma PG começa em {k} e tem razão 2. Qual a soma dos 5 primeiros termos?",31*k,
            f"S5={k}×(1+2+4+8+16)={31*k}.",[(16*k,"É o quinto termo."),(32*k,"É o sexto termo."),(15*k,"Soma apenas quatro termos.")])
        add(M+"Geometria plana e espacial",f"Uma caixa cúbica com aresta {k} cm tem a aresta duplicada. Qual novo volume?",8*k**3,
            f"(2×{k})³=8×{k}³.",[(2*k**3,"Aplicou fator linear."),(4*k**3,"Aplicou fator de área."),(k**3,"Volume original.")])
        add(M+"Trigonometria",f"Uma escada de {5*k} m forma ângulo θ com o piso e alcança altura de {4*k} m. Qual cos θ?", "3/5",
            f"Cateto adjacente=√({5*k}²−{4*k}²)={3*k}; cos=adjacente/hipotenusa.",[("4/5","É o seno."),("5/3","Inverso do cosseno."),("4/3","É a tangente.")])
        add(G+"Economia: inflação e custo de vida",f"Uma cesta hipotética de R$ {100*k} sobe 10% e depois cai 10%. Qual preço final?",f"R$ {99*k}",
            f"{100*k}×1,1×0,9={99*k}.",[(f"R$ {100*k}","Percentuais sucessivos usam bases diferentes."),(f"R$ {110*k}","Considerou só aumento."),(f"R$ {90*k}","Considerou só redução.")])
        add(G+"Energia: eficiência e consumo",f"Um equipamento hipotético de {100*k} W opera 5 h. Qual consumo em kWh?",str(Fraction(k,2)),
            f"{100*k}/1000×5={Fraction(k,2)} kWh.",[(str(k),"Dobrou o tempo ou a potência."),(str(500*k),"Resultado em Wh, sem conversão."),(str(Fraction(k,10)),"Potência em kW, sem multiplicar pelo tempo.")])
        add("Serviços · ITIL 4: SLA, SLO, SLI e melhoria contínua",f"Em janela de {1000*k} minutos, ocorreram {10*k} minutos de indisponibilidade contabilizada. Qual disponibilidade observada?", "99%",
            f"({1000*k}−{10*k})/{1000*k}×100=99%.", [("1%","É indisponibilidade."),("90%","Erro de fator decimal."),("100%","Ignora indisponibilidade.")])
        prefix=24+k%5
        net=IPv4Network(f"10.0.{k}.0/{prefix}",strict=False)
        hosts=net.num_addresses-2
        add("IP · IPv4: máscaras binárias, CIDR e VLSM",f"Quantos endereços de host utilizáveis possui a sub-rede IPv4 {net} em uso convencional (excluindo rede e broadcast)?",hosts,
            f"2^(32−{prefix})−2={hosts}.",[(net.num_addresses,"Inclui rede e broadcast."),(hosts+1,"Exclui só um endereço."),(hosts//2,"Reduz indevidamente o espaço de hosts.")])
        add("Armazenamento · RAID, hot spare, rebuild e backup",f"Arranjo RAID 5 de {k+3} discos de 4 TB cada, incluindo um hot spare fora do conjunto ativo. Qual capacidade útil teórica?",f"{4*(k+1)} TB",
            f"{k+2} ativos, menos um equivalente de paridade, vezes 4 TB.",[(f"{4*(k+3)} TB","Capacidade bruta incluindo reserva."),(f"{4*(k+2)} TB","Ignora a paridade ou a reserva."),(f"{4*k} TB","Desconta três discos do total, não dois.")])
        # SQL: dados concretos e resultados distintos.
        add("SQL · GROUP BY, HAVING e agregações",f"Tabela T tem valores da coluna v: {k}, NULL, {k+2}, {k}, NULL. Qual resultado de SELECT COUNT(*), COUNT(v), COUNT(DISTINCT v) FROM T?", "5, 3, 2",
            "Cinco linhas; três valores não nulos; dois valores distintos não nulos.",[("3, 3, 2","COUNT(*) não ignora linhas com NULL."),("5, 5, 3","COUNT(v) e DISTINCT ignoram NULL."),("5, 3, 3","DISTINCT elimina repetição.")])
    # Remover possíveis repetições de enunciado e conferir forma.
    assert len(out)==144
    assert len({q["statement"] for _,q in out})==len(out)
    return out
