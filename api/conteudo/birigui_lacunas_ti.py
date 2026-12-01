"""Oito aulas direcionadas às lacunas de TI do Anexo II — texto original gerado com auxílio de IA."""
LESSONS = [
  [
    "Sistemas Operacionais e Virtualização",
    "Arquitetura de computadores: CPU, registradores, cache e RAM",
    "A CPU executa instruções usando registradores, unidades funcionais e controle de fluxo. Registradores armazenam dados imediatos usados nas operações; caches aproximam dados e instruções frequentemente reutilizados do núcleo; a RAM oferece maior capacidade e, em geral, latência superior à cache. A hierarquia equilibra custo, capacidade e velocidade sem transformar cache em armazenamento persistente.",
    "Em uma leitura de dado, o processador verifica níveis de cache segundo a arquitetura e, em ausência, busca níveis mais distantes como RAM. O desempenho depende de localidade, largura de banda, paralelismo, miss de cache e frequência. O escalonador do sistema operacional decide tarefas em CPU, mas não elimina a latência física. Em cargas com muita paginação, a CPU pode ficar ociosa enquanto espera armazenamento.",
    "Servidor com CPU pouco ocupada e SSD saturado não melhora automaticamente quando recebe processador mais rápido. Verifique memória, cache de páginas, I/O e gargalos de fila antes de comprar hardware. Cache de processador e cache de arquivos têm responsáveis e escalas diferentes.",
    "Não confunda cache com backup, RAM com armazenamento permanente ou vCPU com núcleo físico. Registrar o tamanho nominal de cache não basta para prever velocidade, porque perfil de acesso e contenção importam.",
    "Um servidor responde lentamente apesar de possuir CPU com frequência elevada. Qual afirmação sobre a hierarquia de memória melhor explica por que a cache pode ajudar no desempenho da aplicação?",
    [
      "Caches de baixa latência reduzem parte dos acessos à memória principal quando há localidade.",
      "Caches tornam toda informação persistente, eliminando necessidade de backup.",
      "A cache L1 é obrigatoriamente maior e mais lenta que a memória RAM.",
      "Barramento e cache substituem automaticamente qualquer necessidade de paginação."
    ],
    "A",
    "Caches armazenam cópias temporárias de dados/instruções e podem diminuir acessos a níveis mais lentos, principalmente quando existe localidade temporal ou espacial.",
    [
      "Correta: caches podem reduzir a latência média de acessos repetidos.",
      "Cache não é backup e não oferece persistência da informação.",
      "Cache L1 costuma ser pequena e muito rápida, não maior e lenta que RAM.",
      "Paginação e armazenamento dependem de memória e do sistema, não desaparecem por cache."
    ]
  ],
  [
    "Sistemas Operacionais e Virtualização",
    "Servidores físicos e virtuais: ECC, vCPU e dimensionamento",
    "Um servidor físico combina processador, memória, interfaces de rede e dispositivos de armazenamento. ECC detecta ou corrige certas falhas de bits na memória conforme implementação. Em virtualização, o hipervisor apresenta dispositivos lógicos a cada VM e compartilha recursos reais entre sistemas convidados, com isolamento que não elimina riscos de configuração.",
    "Planeje vCPU por carga, memória reservada e comprometimento do host. Alocar 16 vCPUs em host com 8 núcleos físicos não fabrica mais núcleos; o escalonador compartilha a capacidade entre VMs. Analise IOPS, largura de banda, latência, NUMA quando relevante e backups fora do host. Faça teste de inicialização e consistência após migração P2V.",
    "Um host com oito núcleos físicos executa quatro VMs com quatro vCPUs cada. Em baixa utilização todas podem atender demandas; em cargas simultâneas intensas haverá disputa por tempo de CPU e o resultado depende de afinidade, escalonamento e memória.",
    "ECC não corrige falha de software ou exclusão lógica. Snapshot não substitui cópia externa testada. Virtualização não dispensa drivers, licenças, segurança de hypervisor e plano de recuperação.",
    "Quatro máquinas virtuais recebem quatro vCPUs cada em um host com oito núcleos físicos. Qual é a interpretação tecnicamente correta da alocação?",
    [
      "O host passa a possuir dezesseis núcleos físicos com a criação das VMs.",
      "As dezesseis vCPUs são recursos lógicos agendados sobre a capacidade do host físico.",
      "A distribuição é sempre impossível, independentemente do perfil de carga.",
      "A presença de memória ECC multiplica automaticamente a quantidade de núcleos."
    ],
    "B",
    "As vCPUs são recursos virtuais que competem pela capacidade real do processador. O hipervisor pode sobrecomprometer CPU sem que surjam núcleos físicos adicionais.",
    [
      "Configurar vCPU não cria hardware físico.",
      "Correta: o agendamento compartilha núcleos reais.",
      "Overcommit é tecnicamente possível, embora possa afetar desempenho.",
      "ECC trata certos erros de memória e não cria processadores."
    ]
  ],
  [
    "Redes de Computadores",
    "LAN, WLAN e WAN: alcance, acesso e segurança",
    "LAN conecta dispositivos em alcance local, por exemplo dentro de uma unidade. WLAN é rede local sem fio e costuma usar padrões IEEE 802.11; WAN conecta locais separados geograficamente por enlaces e serviços de telecomunicações. A rede sem fio pode existir sem acesso externo à Internet, que é serviço distinto.",
    "Em WLAN, verifique SSID, canal de rádio, interferência, associação, autenticação e segurança. Em uma LAN cabeada, avalie portas, VLANs e STP; em WAN, verifique circuitos do provedor, roteamento, latência e políticas VPN. Uma VPN acrescenta encapsulamento e, conforme protocolo, proteção criptográfica, mas depende de links operacionais.",
    "Recepção e TI usam Wi-Fi e Ethernet em um prédio; as duas redes alcançam impressoras locais mesmo que o link com provedor esteja indisponível. Para conectar unidades de cidades diferentes, pode ser necessária WAN e roteamento sobre os respectivos enlaces.",
    "Wi-Fi não é sinônimo de Internet e WAN não exige uma única tecnologia. Um AP pode operar somente como ponto de acesso L2; nome do equipamento não garante firewall ou roteador incorporado.",
    "Um notebook ligado ao Wi-Fi corporativo acessa uma impressora da unidade, mas não consegue navegar na Internet externa. Qual diagnóstico inicial é coerente com as diferenças entre WLAN e WAN?",
    [
      "A WLAN local pode funcionar mesmo quando o enlace WAN ou o provedor de Internet apresenta falha.",
      "A associação Wi-Fi comprova que todos os servidores da Internet estão acessíveis.",
      "A impressora só pode ser acessada se a rede sem fio usar 5G celular.",
      "O único diagnóstico possível é falha física de todas as antenas do AP."
    ],
    "A",
    "Estar associado à WLAN e acessar dispositivo local não prova conectividade pela WAN. A falha pode estar no gateway, link, roteamento ou serviço externo.",
    [
      "Correta: WLAN e Internet são serviços distintos.",
      "A associação ao rádio não valida serviços externos.",
      "Wi-Fi 802.11 não depende de 5G celular para comunicação local.",
      "A comunicação com a impressora mostra que parte do enlace funciona."
    ]
  ],
  [
    "Redes de Computadores",
    "Switch, roteador, ponto de acesso e firewall",
    "Switch Ethernet encaminha quadros entre portas com base na tabela MAC e domínio lógico de VLAN; roteador encaminha pacotes entre redes IP segundo rotas. Ponto de acesso interliga clientes sem fio ao domínio local. Firewall aplica políticas de tráfego e pode executar funções de inspeção com estado conforme o dispositivo.",
    "Para acesso entre sub-redes, identifique IP, máscara, gateway e rota de retorno. VLANs em switch L2 isolam broadcasts, mas não criam roteamento inter-VLAN automaticamente. No firewall, confira regras por origem, destino, porta, direção e estado. Uma plataforma multifunção pode incluir switching, roteamento e proteção no mesmo aparelho.",
    "Recepção VLAN 10 192.168.10.0/24 e servidor VLAN 20 192.168.20.0/24: a troca IP requer interface L3 ou roteador com ambas redes alcançáveis. Mesmo com a rota, regra de firewall pode restringir TCP/443 aos servidores autorizados.",
    "Não confunda tabela ARP de host com tabela MAC de switch. Rota configurada não garante permissão de firewall; firewall liberado não corrige endereço de gateway errado.",
    "Dois setores estão conectados ao mesmo switch físico, mas configurados em VLANs e sub-redes IPv4 distintas. Qual elemento é necessário para que troquem pacotes IP entre as redes?",
    [
      "Somente um segundo cabo conectando as portas do switch.",
      "Roteamento de camada 3 entre as sub-redes, acompanhado das políticas cabíveis.",
      "Atribuir mesmo endereço MAC a todas as estações.",
      "Excluir a máscara de rede dos servidores para permitir broadcast global."
    ],
    "B",
    "Tráfego entre sub-redes exige encaminhamento de camada 3. Switch ou roteador com funcionalidade L3 realiza o encaminhamento, sujeito a rotas e regras.",
    [
      "Cabo físico não fornece automaticamente função L3.",
      "Correta: inter-VLAN requer roteamento.",
      "MAC duplicado prejudica comunicação e não cria rota.",
      "Máscara/IP são necessários para decisão correta do próximo salto."
    ]
  ],
  [
    "Redes de Computadores",
    "Monitoramento de redes: SNMP, Syslog e fluxos",
    "SNMP permite gerenciar e consultar métricas de equipamentos por objetos de informação; Syslog registra e transporta eventos gerados por sistemas; protocolos como NetFlow ou IPFIX exportam metadados de fluxos. São informações complementares, e não substitutos perfeitos.",
    "Para diagnosticar lentidão de enlace, compare contadores de octetos, erros e descartes por interface; consulte eventos de queda e renegociação; avalie fluxos por destino e origem para localizar padrões de consumo. SNMPv3 pode oferecer autenticação e privacidade, enquanto versões antigas exigem cuidados adicionais. Centralize logs com controle de acesso e relógio sincronizado.",
    "Em um link que satura às 10h, SNMP fornece séries de utilização e descartes; registros de fluxo mostram quais endereços/conversações consomem capacidade; Syslog indica queda ou reinício de porta nesse intervalo.",
    "Um log Syslog não mede por si toda a banda nem um contador SNMP descreve o conteúdo detalhado da aplicação. Dados de fluxo podem ser sensíveis e exigem proteção.",
    "Uma equipe precisa correlacionar utilização de interface, destinos que concentram tráfego e eventos de queda de link. Qual combinação associa corretamente ferramentas e finalidades?",
    [
      "Syslog para alterar tamanho da RAM, DNS para medir perdas físicas e NTP para cifra.",
      "SNMP para métricas, NetFlow/IPFIX para dados de fluxos e Syslog para eventos.",
      "AP exclusivamente para contabilizar consumo por IP sem registros.",
      "SNMPv1 como substituto obrigatório de criptografia ponta a ponta."
    ],
    "B",
    "SNMP pode consultar contadores, NetFlow/IPFIX sumariza fluxos, e Syslog apresenta eventos. A correlação desses sinais aumenta capacidade de diagnóstico.",
    [
      "Os serviços citados não correspondem às medições e diagnósticos pedidos.",
      "Correta: papéis e fontes de dados complementares.",
      "Ponto de acesso sozinho não substitui toda observabilidade.",
      "SNMPv1 não oferece proteção equivalente a protocolos modernos autenticados."
    ]
  ],
  [
    "Engenharia de Software",
    "Orientação a objetos: encapsulamento, composição e contratos",
    "Encapsulamento protege invariantes do estado e oferece operações controladas; composição reúne colaboradores por relações 'tem um'; polimorfismo possibilita substituir implementações conforme contrato. Herança representa especialização quando a relação é coerente e não garante correção por si só.",
    "Num sistema de folha de pagamento, valor bruto e descontos devem ser alterados por métodos que validem regras, e não por qualquer tela alterando campos arbitrários. Uma classe de notificação pode receber interface comum e selecionar implementações e-mail/SMS por composição. Testes precisam verificar pré-condições, pós-condições e falhas.",
    "Se o frontend altera diretamente saldo de conta sem validação, dois processos podem criar estado ilegal. O domínio deve expor operação transacional de débito e o banco deve proteger invariantes concorrentes.",
    "Encapsulamento não significa criptografia e nem toda relação admite herança. Polimorfismo não elimina necessidade de autorização para cada operação na API.",
    "Uma aplicação permite que qualquer módulo modifique diretamente o saldo interno de uma conta, ignorando validações de domínio. Qual princípio de orientação a objetos foi principalmente comprometido?",
    [
      "Encapsulamento e proteção das invariantes do objeto.",
      "Associação entre classes como único aspecto possível.",
      "Sobrecarga de métodos como garantia de concorrência.",
      "Uso de namespaces como mecanismo principal de segurança de dados."
    ],
    "A",
    "O encapsulamento controla acesso ao estado e canaliza alterações por operações que validam as regras do domínio. Acesso irrestrito permite violações das invariantes.",
    [
      "Correta: a regra de saldo exige operações controladas.",
      "Associação não determina validação de estado.",
      "Sobrecarga não corrige mudanças arbitrárias.",
      "Namespace organiza nomes e não assegura integridade de domínio."
    ]
  ],
  [
    "Segurança da Informação",
    "Malware: vírus, worm, trojan e ransomware",
    "Malware é categoria ampla de código malicioso. Vírus geralmente precisa de hospedeiro infectado para propagar-se, worm é capaz de se replicar de maneira autônoma em determinadas redes, trojan usa aparência de programa legítimo, e ransomware busca extorquir a vítima, frequentemente cifrando dados. Uma mesma campanha pode combinar técnicas.",
    "Prevenção combina patches, controles de execução, privilégios mínimos, MFA, filtros de e-mail, EDR e backups recuperáveis isolados. Em incidente, priorize isolamento proporcional, preservação de evidências e avaliação do impacto. Restauração requer conferir ponto seguro e integridade dos dados.",
    "Um instalador falso recebido por e-mail executa malware e cifra uma pasta de rede, exigindo pagamento para liberar arquivos. O vetor pode ser trojan, e a consequência corresponde a ransomware.",
    "Antivírus e RAID não garantem recuperação após ransomware. Snapshots conectados podem ser excluídos pelo invasor com privilégios, portanto estratégia de backup deve considerar isolamento e testes.",
    "Um programa se apresenta como utilitário legítimo, convence o usuário a instalá-lo e posteriormente cifra dados para exigir resgate. Qual associação de conceitos é mais apropriada ao cenário?",
    [
      "Worm obrigatório e exclusivo, pois todo instalador se replica sozinho.",
      "Somente vírus de macro, sem execução de programa externo.",
      "Trojan pelo disfarce e ransomware pelo efeito de extorsão.",
      "Exclusivamente força bruta de senhas, sem execução de malware."
    ],
    "C",
    "A ameaça combina técnica de enganar usuário com programa disfarçado e resultado extorsivo da cifragem. Classes de malware não precisam ser exclusivas.",
    [
      "Não foi descrita replicação autônoma que caracterizaria worm.",
      "Não há indicação de macro infectando documento.",
      "Correta: vetor e efeito podem coexistir na campanha.",
      "O relato descreve código instalado e criptografia extorsiva."
    ]
  ],
  [
    "Segurança da Informação",
    "Firewalls, IDS, IPS, logs e proteção de endpoints",
    "Firewall aplica política sobre fluxos de rede; IDS detecta comportamentos suspeitos e alerta, enquanto IPS trabalha em linha e pode interromper tráfego. EDR fornece detecção/resposta em endpoints com telemetria e regras. Logs preservam evidências para investigação e atendimento a incidentes.",
    "Em rede administrativa, monitore conexões, endpoints e sistemas críticos, correlacionando eventos em relógios sincronizados. Um IDS passivo geralmente não bloqueia o próprio fluxo, enquanto um IPS inline pode introduzir falsos positivos com bloqueios indevidos. Ajuste regras e preserve logs de modo proporcional, com acesso controlado.",
    "Um IPS identifica tráfego benigno como intrusão e bloqueia integração entre sistemas municipais. A equipe deve revisar indicadores, evidências e política antes de ajustar o mecanismo, sem simplesmente desativar toda proteção.",
    "Liberar HTTPS no firewall não autoriza leitura de registros de outro usuário. IDS/IPS não substituem patches, controle de acesso, cópias isoladas ou revisão de permissões das aplicações.",
    "Uma ferramenta é instalada em linha com o tráfego da rede e tem capacidade de bloquear automaticamente conexões consideradas maliciosas, além de gerar alertas. Qual classe melhor descreve sua função?",
    [
      "IDS passivo que exclusivamente envia alertas sem atuar no fluxo.",
      "Servidor DHCP que fornece endereços IPv4 e IPs de roteadores.",
      "IPS, por ser sistema de prevenção inline que pode bloquear tráfego.",
      "Switch comum sem políticas de proteção nem análise de conexões."
    ],
    "C",
    "IPS é sistema de prevenção capaz de atuar diretamente no tráfego inline. IDS típico detecta e notifica, mas não interrompe fluxos por si no cenário.",
    [
      "IDS passivo não bloqueia necessariamente o tráfego observado.",
      "DHCP atribui parâmetros de rede, não faz prevenção de intrusão.",
      "Correta: IPS combina detecção e capacidade de bloqueio.",
      "Switch comum não executa função IPS automaticamente."
    ]
  ]
]
