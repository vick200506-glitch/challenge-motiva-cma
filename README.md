# FIAP - Faculdade de Informática e Administração Paulista

<p align="center">
<a href="https://www.fiap.com.br/">
  <img src="assets/logo-fiap.png"
       alt="FIAP - Faculdade de Informática e Administração Paulista"
       width="40%">
</a>
</p>

<br>

# CMA – Centro Inteligente de Monitoramento de Ativos Rodoviários

Challenge 2026.2: Motiva | Sprint 1 – Pesquisa e documentação

## Nome do grupo

**[nome do grupo]**

## 👨‍🎓 Integrantes


 | Nome                         | RM |
|------------------------------| --- |
| Gabriela de Sousa Reis       | RM574514 |
| Kauan Henrique Martins Alves | RM576109 |
| Leonardo Gomes Gonçalves     | RM574801 |
| Rosangela Sousa de Oliveira  | RM575137 |
| Victoria Nascimento Santana  | RM574434 |

## 👩‍🏫 Professor
- André Godoi Chiovato

### Coordenador(a)
- <a href="https://www.linkedin.com/in/andregodoichiovato/">André Godoi Chiovato</a>

---


## 📑 Sumário

- [Descrição do problema e contexto](#-descrição-do-problema-e-contexto)
- [Estrutura do repositório](#-estrutura-do-repositório)
- [Frente 1 – Contexto e problema](#-frente-1--contexto-e-problema)
- [Frente 2 – Base técnica e organização dos dados](#-frente-2--base-técnica-e-organização-dos-dados)
- [Frente 3 – Arquitetura e inteligência de decisão](#-frente-3--arquitetura-e-inteligência-de-decisão)
- [Dados e indicadores](#-dados-e-indicadores)
- [Arquitetura do CMA](#-arquitetura-do-cma)
- [Regras de diagnóstico, classificação e priorização](#-regras-de-diagnóstico-classificação-e-priorização)
- [Painel operacional](#-painel-operacional)
- [Papel da análise computacional e da Inteligência Artificial](#-papel-da-análise-computacional-e-da-inteligência-artificial)
- [Plano para a Sprint 02](#-plano-para-a-sprint-02)
- [Referências](#-referências)

---

## 📜 Descrição do problema e contexto

O transporte rodoviário é a base da mobilidade no Brasil. Segundo o Panorama de Transporte Rodoviário de Cargas da Infra S.A., divulgado em 2026, as rodovias respondem por 68,5% da movimentação de mercadorias no país, medida em tonelada-quilômetro [1]. No transporte de pessoas, a dependência é ainda maior: em 2017, 89,2% dos deslocamentos intermunicipais e interestaduais foram feitos por rodovia [2]. Quando uma rodovia perde eficiência ou segurança, o impacto chega à economia e ao dia a dia da população.

Grande parte da malha mais movimentada do país é operada por concessionárias privadas, sob contratos fiscalizados por agências reguladoras como a ANTT e a ARTESP. Nesses contratos, a concessão não se limita à pista. O chamado **Sistema Rodoviário** abrange tudo o que está dentro da faixa de domínio: pistas principais e marginais, acostamentos, canteiros, pontes e viadutos, sinalização, acessos e dispositivos de interseção, como trevos e rotatórias. Também fazem parte dele as instalações operacionais e administrativas da concessão [3]. Ou seja, a concessionária responde por um conjunto amplo de ativos físicos e tecnológicos distribuídos ao longo de centenas de quilômetros. Neste trabalho, a referência regulatória é o Programa de Exploração da Rodovia (PER) da **Rodovia Fernão Dias (BR-381/MG/SP)**, concessão que a Motiva venceu em leilão em dezembro de 2025 [4] e passou a operar em março de 2026 [5].

A Motiva (antiga CCR) é a maior operadora desse setor. Em 2026, a empresa se tornou a maior do setor em receita e em quilômetros administrados, com cerca de 5 mil, e metade dos veículos comerciais do país passam pelas rodovias de suas 12 concessões [6]. Para operar essa malha, a Motiva mantém um Centro de Controle Operacional (CCO) em Jundiaí (SP), inaugurado em fevereiro de 2025, que monitora as rodovias 24 horas por dia, sete dias por semana [7].

Esse monitoramento depende de **Sistemas Inteligentes de Transporte (ITS)**, que aplicam uma variedade de tecnologias para monitorar, avaliar, operar e gerenciar sistemas de transporte, visando aumentar a eficiência, a confiabilidade e a segurança [8]. Nas rodovias, esses sistemas aparecem como câmeras (CFTV), painéis de mensagens variáveis (PMV), sistemas de análise de tráfego (SAT), estações meteorológicas (SCA) e telefones de emergência (Callbox). Se um desses equipamentos falha, o centro de controle perde a capacidade de ver, medir ou comunicar o que acontece na via.

É nesse ponto que surge o problema central deste trabalho. Os equipamentos geram alarmes, registros e históricos de manutenção espalhados em sistemas e planilhas diferentes, o que dificulta saber quais ativos estão realmente em risco. Este documento propõe o **Centro Inteligente de Monitoramento de Ativos Rodoviários (CMA)**: uma plataforma que reúne esses dados, calcula indicadores de saúde dos equipamentos e recomenda prioridades de manutenção com base no risco e no impacto operacional.

### Pergunta central do Challenge

> Como transformar dados de condição de ativos rodoviários em decisões de manutenção preditiva, rastreáveis e orientadas por risco, por meio de um Centro Inteligente de Monitoramento de Ativos?

> **Vocabulário:** neste trabalho, a sigla **SCA**, usada no enunciado do Challenge, se refere às estações meteorológicas. Nos contratos federais da ANTT, esse papel é chamado de **SMM — Sistema de Monitoramento Meteorológico** [3].

### Escopo: por que cinco equipamentos

O PER da Fernão Dias lista mais sistemas de controle e monitoramento do que os cinco tratados neste trabalho [3]. Este documento segue o escopo definido pela Motiva no Challenge (CFTV, PMV, SAT, SCA e Callbox). Os demais sistemas do contrato ficam fora da análise, mas foram identificados:

| Sistema (PER) | O que faz |
|---|---|
| SRF – Sistema de Reversão de Faixas de Rolamento | Inverte o sentido de faixas de acordo com o fluxo de tráfego |
| SII – Sistema de Iluminação Inteligente | Controla e ajusta a iluminação da via |
| SCDV – Sistema de Controle Dinâmico de Velocidade | Altera o limite de velocidade conforme as condições da via |
| SCV – Sistema de Controle de Velocidade | Fiscaliza a velocidade dos veículos (radares) |
| SDA – Sistema de Detecção de Altura | Detecta veículos com altura acima do permitido antes de estruturas como viadutos e pórticos |

Embora cada equipamento tenha particularidades, a lógica do CMA separa a **estrutura**, comum a todos os ativos, dos **parâmetros**, específicos de cada tipo. O cadastro, o histórico, as regras de classificação e o fluxograma são bases que permanecem iguais; o que muda de um tipo para outro é apenas a variável principal e seus limites, guardados em uma tabela de configuração. Assim, incluir um novo sistema, como o SDA, não exige reescrever o algoritmo: basta definir qual métrica melhor traduz a degradação do equipamento (por exemplo, a taxa de acionamentos sem veículo confirmado), acrescentar uma linha com seus limites de atenção e crítica na tabela de configuração e cadastrar cada detector com sua localização e criticidade. Por isso, os sistemas fora do escopo atual podem ser incorporados em etapas futuras sem alterar a base da solução.

---

## 📁 Estrutura do repositório

```text
challenge-motiva-cma/
├── README.md                          ← documento central (este arquivo)
├── assets/
│   ├── logo-fiap.png
│   ├── corredor-rodoviario.png        ← Figura 1
│   ├── cadeia-equipamentos.png        ← Figura 2
│   ├── falha-abrupta-degradacao.png   ← Figura 3
│   ├── tabela-per-fernao-dias.png     ← Figura 4
│   ├── arquitetura-dados.png          ← Figura 5
│   └── fluxograma-classificacao.png   ← Figura 6
├── dados/
│   └── equipamentos_simulados.csv     ← registros simulados (Frente 2)
├── prototipo/
│   └── classificador.py               ← protótipo do algoritmo de classificação
└── docs/
    └── uso_ia.md                      ← como a IA apoiou o desenvolvimento
```

---

## 🔍 Frente 1 – Contexto e problema

**Opção de aprofundamento escolhida:** Opção A – análise de equipamentos rodoviários.

### 1. Equipamentos tecnológicos nas operações rodoviárias e seu papel

A operação de rodovias depende de sistemas tecnológicos interligados, que funcionam como os "sentidos" e a "voz" do Centro de Controle Operacional (CCO): eles coletam o que acontece na rodovia e comunicam as decisões aos motoristas. Com isso, garantem a segurança viária, a fluidez do tráfego e a continuidade dos serviços prestados aos usuários.

**Figura 1 – Equipamentos de um corredor rodoviário monitorado**

![Equipamentos de um corredor rodoviário monitorado](assets/corredor-rodoviario.png)

Fonte: elaborado pelos autores com apoio de IA generativa (2026). Imagem ilustrativa.

#### 1.1 CFTV (Sistema de Circuito Fechado de TV)

O Sistema de Circuito Fechado de TV, conhecido como câmeras de monitoramento, é usado para monitorar visualmente a rodovia, as vias marginais, as edificações e as passarelas da faixa de domínio [3]. As câmeras fornecem vídeo em tempo real da pista e servem de base para a **detecção automática de incidentes (DAI)** e para o acompanhamento contínuo da via e do tráfego. Na **segurança**, permitem visualizar rapidamente acidentes, veículos parados, comportamentos de risco e congestionamentos, para acionar o socorro. Para a **continuidade do serviço**, confirmam a ocorrência visualmente e acompanham a liberação da pista.

Nos contratos federais, o CFTV deve cobrir os trechos críticos (travessias urbanas, serras e túneis) e pelo menos 30% dos demais trechos. Nos trechos operacionais críticos, as câmeras usadas na detecção automática de incidentes devem ficar a no máximo 1.000 m umas das outras, sem pontos cegos, detectando veículo parado, veículo na contramão e objeto na pista [3].

#### 1.2 PMV (Painel de Mensagens Variáveis)

Os Painéis de Mensagens Variáveis (PMVs) são dispositivos eletrônicos de sinalização instalados ao longo da rodovia. Eles exibem mensagens que podem ser alteradas a qualquer momento, programadas ou enviadas em tempo real pelo CCO da concessionária [3]. A sinalização convencional é estática; o PMV, por outro lado, informa o motorista sobre o que está acontecendo na via naquele momento.

Existem dois tipos:

- **PMV fixo (PMVf):** instalado de forma permanente em pórticos ou estruturas aéreas, em pontos estratégicos da rodovia.
- **PMV móvel (PMVm):** montado em reboque e levado para onde houver necessidade temporária, como obras, emergências ou trechos sem painel fixo.

Os PMVs são a principal forma de falar diretamente com o motorista enquanto ele está dirigindo. Com eles, a concessionária consegue:

- avisar sobre acidentes, interdições, congestionamentos, obras e condições climáticas adversas;
- orientar sobre rotas alternativas antes de acessos e entroncamentos;
- divulgar os canais de atendimento (0800 e aplicativo) e mensagens educativas quando não há alertas.

Esse equipamento contribui para a segurança e a continuidade do serviço de várias formas:

- **Prevenção de acidentes secundários:** o motorista avisado com antecedência reduz a velocidade e se prepara para filas, pistas bloqueadas ou neblina. Isso diminui o risco de colisões em cadeia.
- **Tomada de decisão antecipada:** o painel fica cerca de 2 km antes de saídas estratégicas, para que o usuário possa deixar a rodovia com segurança se houver interrupção do tráfego.
- **Distribuição do fluxo:** ao indicar desvios, os PMVs evitam que o congestionamento aumente e ajudam a manter a rodovia operando mesmo durante ocorrências.
- **Resposta rápida:** as mensagens são atualizadas remotamente pelo CCO em tempo real, então a informação chega ao usuário logo depois que o incidente é identificado.
- **Operação ininterrupta:** o funcionamento é permanente, 24 horas, e precisa cumprir índices mínimos de disponibilidade (ver seção 2.4). A comunicação com o usuário não pode falhar justamente quando é mais necessária.
- **Integração e fiscalização:** os painéis se conectam à ANTT e aos sistemas da concessionária, o que permite acompanhar em tempo real o que está sendo informado aos usuários.

##### Diferenças entre os PMVs fixos e móveis

- **Finalidade:** o PMV fixo fornece informação permanente em pontos estratégicos da rodovia. O PMV móvel atende situações especiais e temporárias, como emergências, obras e trechos sem painel fixo.
- **Instalação:** o fixo é montado em pórticos ou estruturas aéreas, à distância regulamentar do acostamento. O móvel é instalado em reboque ou semirreboque próprio, com engate.
- **Localização:** o fixo fica em locais estratégicos, com grande volume de tráfego e usuários frequentes, para que o motorista possa mudar o roteiro ou a programação da viagem. Preferencialmente, fica cerca de 2 km antes de acessos estratégicos, e a localização é proposta pela concessionária e aceita pela ANTT. A localização do móvel é definida conforme a necessidade de informar o usuário em emergências, obras, serviços na via, entre outras situações.
- **Regime de operação:** o fixo funciona de forma permanente. O móvel também funciona de forma permanente, mas só enquanto durar a necessidade.
- **Mensagens e caracteres:** os dois têm no mínimo 2 linhas de mensagem, com a opção de dobrar o tamanho do caractere em uma linha. O fixo exige no mínimo 15 caracteres por linha, com 45 cm de altura. O móvel exige no mínimo 7 caracteres por linha, com 35 cm de altura.
- **Área útil:** o fixo deve ter no mínimo 12 m². Para o móvel, a área não é especificada.
- **Modos de exibição:** o fixo deve ter os modos fixo, piscante, sequencial, brilhante, roll-up e roll-down. O móvel deve ter, no mínimo, os modos fixo, piscante e sequencial.
- **Tecnologia:** o fixo usa LED de alta luminosidade, com brilho ajustável à luz do ambiente, e exibe sinais de trânsito do CTB nas cores verde, vermelha e âmbar.
- **Visibilidade:** os dois devem ser legíveis a pelo menos 300 m, a 80 km/h, de dia e de noite, em qualquer condição climática.
- **Alimentação elétrica:** o móvel tem alimentação própria, com autonomia mínima de 12 horas. Para o fixo, isso não é especificado.
- **Controle das mensagens:** nos dois tipos, as mensagens são controladas pelo CCO em tempo real. No fixo, elas são programadas ou enviadas pelo CCO. No móvel, são acionadas e atualizadas remotamente.
- **Conectividade:** o fixo é conectado à ANTT por webservice e à rede sem fio da rodovia. O móvel é conectado à rede da rodovia e tem telemetria com dados invioláveis, integrada ao SGO.
- **Mensagens sem alerta:** quando não há alertas, o fixo exibe os canais de contato com a concessionária (0800 e aplicativo) e mensagens educativas.
- **Reinstalação:** depois de obras de ampliação no local, a ANTT pode pedir que o fixo seja mudado de lugar, sem reequilíbrio do contrato. Isso não se aplica ao móvel, que já é móvel por natureza.

*Fonte das especificações: ANTT, PER Fernão Dias, seções 3.4.2.5 e 3.4.2.6 [3].*

#### 1.3 SAT (Sistema de Análise de Tráfego)

O SAT conta, mede a velocidade e classifica os veículos por faixa. Ele também processa dados de ocupação, intervalo entre veículos, comprimento e densidade do tráfego [3]. Na **segurança**, ajuda a detectar quedas bruscas de velocidade que podem indicar um incidente na via. Para a **continuidade do serviço**, fornece dados de volume, fluxo e gargalos, usados no planejamento, na gestão da fluidez e na operação diária.

Nos contratos federais, o SAT deve cobrir todas as faixas, nos dois sentidos, 24 horas por dia. A concessionária envia todo mês à ANTT relatórios de volume de tráfego e de funcionamento dos equipamentos [3].

A tecnologia de classificação mais comum é o **laço indutivo**, um cabo embutido no pavimento que detecta a passagem dos veículos. Ele exige um laço por faixa, o que aumenta os custos de instalação e manutenção, e nem todo tipo de pavimento permite sua instalação [9]. Também existem **detectores não intrusivos**, instalados acima ou ao lado da faixa, como sensores infravermelhos e de micro-ondas [10]. Eles não dependem do pavimento, então não são afetados por obras de recapeamento.

#### 1.4 SCA — estações meteorológicas

O SCA reúne as estações meteorológicas instaladas ao longo da rodovia. Elas medem temperatura, chuva, umidade, pressão atmosférica, vento e visibilidade, e enviam os dados ao CCO [11]. Nos contratos federais, o mesmo papel é chamado de **SMM (Sistema de Monitoramento Meteorológico)**. Nele, os dados das estações são combinados com radar e satélite, e o CCO fica responsável por divulgar os alertas, inclusive de neblina [3]. Na **segurança**, as estações antecipam neblina e chuva intensa, o que permite alertas no PMV e interdições preventivas. Para a **continuidade do serviço**, apoiam operações especiais, como comboios e o sistema "pare e siga".

Os dados das estações já mudam decisões na prática. Nas rodovias concedidas paulistas, que somam 32 estações, há um trecho em que o CCO pode fechar a rodovia quando a chuva passa de 100 mm [11]. Na BR-277 (PR), um sensor de visibilidade registrou neblina com apenas 60 m de alcance visual [12]. Sem a estação, esses riscos só seriam percebidos quando já estivessem afetando os motoristas.

#### 1.5 Callbox (telefone de emergência)

O Callbox é um telefone de emergência instalado à margem da rodovia que oferece um canal **direto e gratuito** entre o usuário e o CCO. Como fica instalado ao longo da via, permite pedir ajuda mesmo em trechos sem sinal de celular.

Na **segurança**, o Callbox permite acionar rapidamente o atendimento pré-hospitalar e o resgate mecânico. Como cada aparelho tem uma localização fixa e conhecida, o CCO sabe exatamente onde está a ocorrência, o que ajuda a reduzir o tempo de resposta e o tempo que o usuário fica exposto no acostamento. Para a **continuidade do serviço**, o aviso rápido de panes, detritos ou animais na pista acelera a liberação das faixas, o que ajuda a evitar congestionamentos e colisões secundárias.

O Callbox é usado em concessões estaduais, como as paulistas [13]. O PER federal da Fernão Dias não usa Callbox: exige uma linha 0800, rede sem fio ao longo da rodovia e um botão de emergência geolocalizado em aplicativo [3]. Em São Paulo, a ARTESP incentiva complementar os telefones com antenas de internet móvel [13]. Mesmo assim, enquanto estiverem instalados, os Callbox precisam funcionar, porque são o canal de emergência de quem está na via.

> Cada um desses equipamentos tem um tempo máximo de parada e uma performance mínima definidos em contrato (ver seção 2.4).

Em conjunto, esses ativos formam uma cadeia contínua em que SAT, CFTV e estações detectam, o CCO decide e o PMV comunica ou o Callbox acolhe o usuário — de modo que a falha em um elo enfraquece todo o sistema. Se a estação registra neblina, mas o PMV à frente está fora de operação, o aviso ao motorista se perde, evidenciando a necessidade de o CMA medir o impacto da falha no trecho, e não apenas no equipamento isolado.

**Figura 2 – Cadeia de funcionamento dos equipamentos rodoviários**

![Cadeia de funcionamento dos equipamentos rodoviários](assets/cadeia-equipamentos.png)

Fonte: elaborado pelos autores (2026).


### 2. Falhas, sinais de alerta e impactos da indisponibilidade

Os equipamentos instalados ao longo das rodovias ficam expostos o tempo todo a sol, chuva, poeira, umidade, vibração, variações de temperatura e oscilações elétricas ou de rede. Esta seção mostra como essas condições se transformam em falhas, quais informações ajudam a identificá-las antes da parada e o que acontece quando um equipamento fica indisponível.

#### 2.1 Como as falhas acontecem

##### 2.1.1 Falhas abruptas e falhas por degradação

De modo geral, os problemas surgem de duas formas:

- **Falhas abruptas (interrupção súbita):** o equipamento ou um módulo para de funcionar de repente. Exemplos: queda de energia sem comutação para a bateria, perda total do enlace de comunicação, queima de fonte ou de componente eletrônico e travamento do software ou da controladora.
- **Falhas progressivas (degradação):** começam de forma sutil e pioram com o tempo, podendo levar a uma parada crítica se não forem percebidas. Exemplos: perda gradual de calibração de sensores, oxidação de conectores, desgaste de baterias e fontes, perda intermitente de pacotes de rede e acúmulo de sujeira ou umidade.

**Figura 3 – Comportamento de uma falha abrupta e de uma falha por degradação**

![Falha abrupta e falha por degradação](assets/falha-abrupta-degradacao.png)

Fonte: elaborado pelos autores (2026). Gráfico ilustrativo, com valores simulados.

No gráfico (b), o ponto **P** marca o momento em que a degradação começa a dar sinais detectáveis, e o ponto **F** marca o momento em que o equipamento atinge o limite crítico. O intervalo entre P e F é a janela em que a manutenção pode ser feita antes da falha. Na falha abrupta (a), essa janela não existe.

Essa diferença é importante para o CMA. A falha abrupta só pode ser tratada depois que acontece, com manutenção corretiva. Já a degradação deixa sinais antes da parada, e é nela que a manutenção preditiva faz diferença (ver seção 3).

##### 2.1.2 Causas: responsabilidade da concessionária × expurgos

O PER da Fernão Dias separa as paradas em dois grupos: as que contam contra a concessionária e os **expurgos**, que não contam, como a manutenção preventiva avisada com antecedência, obras programadas com o consentimento da agência, falta de energia da distribuidora e casos fortuitos ou de força maior [3] (ver seção 2.4). A tabela abaixo organiza as falhas por categoria de causa:

| Categoria | Exemplos | Equipamentos mais afetados |
|---|---|---|
| **Energia** | Queda da rede elétrica, bateria/no-break degradado, falha de painel solar | Todos (Callbox e PMV móvel dependem muito de bateria) |
| **Comunicação** | Rompimento de fibra, perda de link de rádio/4G, falha de switch | CFTV, PMV, SAT (deixam de reportar ao CCO) |
| **Ambiente** | Umidade, calor dentro do gabinete, poeira, sujeira em lentes e sensores ópticos | CFTV, estação (sensor de visibilidade), PMV |
| **Descargas elétricas** | Raios e surtos queimando placas e DPS | Equipamentos em postes e pórticos |
| **Desgaste de componentes** | LEDs/pixels apagados, motor PTZ travado, laço indutivo rompido, sensor descalibrado | PMV, CFTV, SAT, estação |
| **Software/firmware** | Travamento, reinicialização em loop, relógio dessincronizado | Todos os equipamentos conectados |
| **Terceiros** | Furto de cabos/baterias, vandalismo, colisão com poste/pórtico, obras na pista | Callbox, SAT, PMV |

##### 2.1.3 Falhas por tipo de equipamento

- **CFTV:** perda de conexão ou do sinal de vídeo, travamento, problemas de alimentação elétrica, perda de foco ou enquadramento e lente obstruída ou embaçada.
- **PMV:** falha de comunicação com o CCO, problemas na fonte ou na alimentação, falhas de controle que impedem atualizar a mensagem e módulos de LED com defeito. Fabricantes de painéis de LED apontam como sintomas comuns pixels apagados, manchas escuras e cores incorretas, causados por falha do LED ou do módulo [14].
- **SAT:** erros ou perda de leituras dos sensores, falhas no envio dos dados e inconsistências nos registros de fluxo. O laço indutivo depende do pavimento: nem todo pavimento permite a instalação [9], e, como fica embutido no asfalto, pode ser danificado em obras de recapeamento.
- **SCA (estação meteorológica):** falhas de leitura nos sensores, perda de transmissão dos dados e problemas de alimentação no ponto de instalação. Os sensores de visibilidade de uso rodoviário têm janelas ópticas aquecidas para evitar embaçamento e monitoram a contaminação das lentes, porque a sujeira altera a medição [15].
- **Callbox:** falha na linha ou na rede de comunicação, ausência de áudio ou ruído excessivo, falha no acionamento, bateria descarregada ou com defeito, além de danos físicos e vandalismo.

> O detalhamento de cada equipamento, com os dados que podem ser monitorados, está na seção 4 (Opção A).

#### 2.2 Como identificar problemas antes da parada

##### 2.2.1 Fontes de informação

Para diagnosticar falhas e antecipar degradações, o CMA precisa combinar quatro fontes de informação:

- **Telemetria e registros de funcionamento:** tensão de alimentação, temperatura interna, latência e perda de comunicação, tempo de operação e status dos módulos.
- **Alarmes e eventos do sistema:** alertas de falha de comunicação, erros de leitura, reinicializações e avisos de hardware.
- **Histórico de manutenção e inspeções:** recorrência de chamados, trocas de peças, laudos de campo e calibrações anteriores.
- **Correlação entre as fontes:** cruzar registros que hoje ficam isolados em sistemas e planilhas diferentes ajuda a separar ruído de degradação real.

##### 2.2.2 Sinais precoces de degradação

| Sinal | O que pode indicar |
|---|---|
| Perda de comunicação intermitente / latência crescente | Degradação de link, conector oxidado, switch falhando |
| Reinicializações frequentes | Fonte instável, superaquecimento, firmware com defeito |
| Temperatura interna do gabinete subindo ao longo dos dias | Ventilação/ventoinha com defeito, risco de queima |
| Tensão da bateria caindo mais rápido a cada ciclo | Bateria no fim da vida útil (crítico para Callbox e PMV móvel) |
| Aumento de pixels com defeito no PMV | Degradação do módulo LED, infiltração |
| Leituras "congeladas" ou fora da faixa física (ex.: visibilidade sempre 0 m) | Sensor sujo, descalibrado ou travado |
| SAT contando zero veículos em horário de pico | Laço rompido ou detector com defeito (e não "pista vazia") |
| Alarmes repetitivos do mesmo tipo | Problema crônico não resolvido pela última manutenção |
| Callbox sem teste de chamada bem-sucedido | Linha, áudio ou bateria com falha |

##### 2.2.3 A armadilha dos alarmes

Um ponto central do Challenge é que olhar apenas para o número de alarmes, ou para registros isolados, pode levar a conclusões erradas:

- **Excesso de alarmes sem risco imediato:** um equipamento pode disparar muitos alarmes sem comprometer a operação crítica. Sem um critério de priorização, isso vira ruído.
- **Estabilidade aparente com degradação oculta:** outro equipamento pode disparar poucos alertas e, mesmo assim, estar se degradando aos poucos, até falhar num momento crítico.
- **Dados espalhados:** como alarmes, registros de funcionamento e históricos de manutenção ficam em sistemas e planilhas diferentes, é difícil cruzar os sinais e descobrir o que realmente exige ação.

Se a quantidade de alarmes não mede a gravidade, o CMA precisa de outros critérios. O primeiro é a **degradação funcional**: a variável principal de cada ativo mostra se ele ainda cumpre sua função essencial, como um PMV legível ou uma câmera que transmite imagem. O segundo é a **tendência**: sinais precoces como temperatura subindo, latência crescente ou bateria durando menos revelam a degradação pela direção e pela velocidade da mudança, e não por um valor isolado ou por uma média, que pode esconder o problema. O terceiro é a **recorrência**: falhas que se repetem depois de uma intervenção indicam um problema crônico que a manutenção anterior não resolveu. Por fim, a gravidade da condição precisa ser cruzada com a **criticidade do local**, porque o mesmo defeito tem impacto diferente em um trecho de serra e em um trecho secundário. Esses critérios orientam a classificação da Frente 2 e a priorização da Frente 3.


#### 2.3 Impactos da indisponibilidade

- **Perda de visibilidade ou de comunicação:** pontos cegos de imagem, perda de dados de tráfego e de clima ou falta de um canal de emergência.
- **Segurança viária:** atraso na detecção de acidentes e na orientação preventiva aos motoristas, o que aumenta o risco de **acidente secundário** (motoristas chegando a uma ocorrência sem aviso). O guia da FHWA cita a falha de um PMV como exemplo de falha com consequência grave para a segurança e a operação [16].
- **Atendimento ao usuário:** atraso no acionamento do socorro. Um Callbox inoperante pode deixar um motorista sem ajuda em um trecho sem sinal de celular.
- **Fluidez e continuidade do serviço:** sem dados de tráfego e de clima, as respostas a gargalos e ocorrências ficam mais lentas, e decisões como interdições preventivas são prejudicadas.
- **Manutenção reativa:** sem visão clara de condição, risco e impacto, as equipes acabam "apagando incêndios" em vez de atuar onde o risco é maior.
- **Regulatório e financeiro:** nos contratos federais, cada equipamento tem um tempo máximo de parada e cada sistema tem uma performance mínima (ver seção 2.4) [3]. O descumprimento desses parâmetros pode gerar medidas sancionatórias [17].

Saber apenas que um equipamento parou não basta para decidir o que fazer. Uma câmera parada por falha técnica exige diagnóstico e envio da equipe de manutenção, e o tempo parado conta contra a concessionária. Já uma câmera parada por falta de energia da distribuidora se enquadra nos expurgos do contrato: o tempo não conta como indisponibilidade, e a ação adequada é acionar a distribuidora e verificar a alimentação de reserva, e não trocar o equipamento. Por isso, o CMA deve registrar a **causa** de cada parada no histórico de ocorrências, indicando se ela é ou não um expurgo. Esse registro garante a rastreabilidade das decisões, a conformidade regulatória na apuração do contrato, uma análise técnica mais confiável, já que separa defeitos do equipamento de problemas externos, e uma priorização de manutenção orientada a risco.


#### 2.4 Parâmetros de desempenho exigidos em contrato

O PER da Fernão Dias (seção 3.4.12, Tabela 1) define dois limites para os equipamentos e sistemas [3]:

1. **Indisponibilidade máxima, por equipamento:** o tempo contínuo máximo, em horas, que cada equipamento pode ficar fora de operação. Passado esse limite, ele precisa ser reparado ou substituído.
2. **Performance mínima, por sistema:** apurada todo mês com a fórmula abaixo, considerando todos os equipamentos do sistema.

**Performance (%) = horas efetivas de operação ÷ horas previstas de operação × 100**

**Tabela 1 – Tempo máximo de indisponibilidade e performance mínima dos equipamentos monitorados pelo CMA**

| Sistema | Parada máx. em trecho operacional crítico | Parada máx. nos demais trechos | Performance mín. do sistema |
|---|---|---|---|
| CFTV | 24 h | 72 h | 99% |
| DAI (detecção automática de incidentes, sobre o CFTV) | 24 h | — | 99% |
| PMV fixo | 48 h | 72 h | 97% |
| PMV móvel | 6 h | 6 h | — |
| SAT | 72 h | 72 h | 97% |
| SMM (meteorologia) | 72 h | 72 h | 97% |
| Sistema de comunicação (sem fio) | 24 h | 24 h | 98% |
| Linha telefônica 0800 | 6 h | 6 h | 99% |

Fonte: adaptado de ANTT (2025), PER – Rodovia BR-381/MG/SP – Fernão Dias, seção 3.4.12, Tabela 1 [3].

Quando o PER traz um único valor para as duas colunas, o mesmo limite vale para qualquer trecho. A tabela original completa, com todos os sistemas do contrato, está na Figura 4:

**Figura 4 – Tabela original de parâmetros de desempenho do PER Fernão Dias**

![Tabela 1 original do PER Fernão Dias](assets/tabela-per-fernao-dias.png)

Fonte: ANTT (2025), PER – Rodovia BR-381/MG/SP – Fernão Dias, seção 3.4.12, Tabela 1 [3].

Uma nota da tabela original amplia o conceito de trecho crítico: um equipamento instalado fora de um trecho operacional crítico, mas que atua diretamente na operação dele, também deve seguir o limite do trecho crítico [3]. Por exemplo, um PMV posicionado antes de uma serra, avisando sobre a neblina nela, tem 48 h de tolerância, e não 72 h.

Algumas paradas não contam como indisponibilidade (os chamados **expurgos**). Entre elas estão a manutenção preventiva avisada com antecedência à fiscalização, obras programadas com o consentimento da agência, falta de energia da distribuidora (exceto para a linha 0800, que precisa ter energia alternativa) e casos fortuitos ou de força maior [3]. O Callbox não aparece nessa tabela, porque o PER federal usa a linha 0800 e o aplicativo no lugar dele.

A diferença entre os prazos reflete o impacto operacional e o nível de risco do local onde o equipamento atua. Trechos operacionais críticos concentram maior exposição a incidentes, retenções e condições adversas, de modo que a indisponibilidade de um ativo nesses pontos reduz mais rapidamente a visibilidade, a segurança viária e a capacidade de resposta do CCO. Por isso, o próprio contrato exige recomposição mais rápida nesses trechos. O CMA deve incorporar essa regra ao decidir a ordem de atendimento, em vez de olhar apenas para a classificação isolada ou para a contagem de alarmes. Isso significa dar maior peso aos equipamentos em trechos críticos, ou que atuam diretamente neles, e acompanhar o **tempo restante até o limite de parada**. Por exemplo, uma câmera parada há 20 h em trecho crítico tem apenas 4 h de margem, enquanto outra parada há 40 h em trecho comum ainda tem 32 h. A primeira deve ser atendida antes, mesmo estando parada há menos tempo. Combinar condição, criticidade e tendência permite ordenar a fila de manutenção de forma rastreável e orientada a risco, como será detalhado na Frente 3.



### 3. Manutenção corretiva, preventiva e preditiva

A **ABNT NBR 5462** padroniza os termos de manutenção e confiabilidade no Brasil e é a referência mais citada para essas definições [18][19].

| Critério | Corretiva | Preventiva | Preditiva |
|---|---|---|---|
| **Quando age** | Depois da falha | Em intervalos fixos (tempo ou uso) | Quando os dados indicam degradação |
| **Base da decisão** | Ocorrência da falha | Calendário / contador | Condição medida continuamente |
| **Vantagem** | Simples; aproveita toda a vida útil | Reduz falhas inesperadas; fácil de planejar | Age no momento certo; prioriza onde há risco |
| **Desvantagem** | Parada não planejada, custo emergencial, impacto na segurança | Pode trocar peças ainda boas; não evita falhas aleatórias | Exige sensores, dados históricos e análise |
| **Exemplo rodoviário** | Trocar a câmera depois que ela saiu do ar | Limpar lentes e testar baterias a cada 3 meses | Programar a troca da bateria do Callbox quando a curva de descarga mostra queda |

Detalhes importantes:
- A **corretiva** pode ser **não planejada** (emergencial) ou **planejada** (o defeito já foi identificado e o reparo é agendado) [20].
- A **preventiva**, segundo a NBR 5462, é feita em intervalos predeterminados ou por critérios prescritos, para reduzir a probabilidade de falha ou degradação.
- A **preditiva** monitora e inspeciona os equipamentos para avaliar indicadores de desempenho, e deve ser implantada como um plano de ações contínuas [21].

A FHWA (agência rodoviária federal dos EUA) tem um guia específico para gestão de ativos ITS (os mesmos tipos de equipamentos do Challenge). Ele descreve três abordagens [16]:
- **Reativa:** responde a falhas reportadas; faz sentido quando o risco da falha é baixo ou coletar dados é caro.
- **Por intervalo:** comum em ativos ITS e um bom ponto de partida.
- **Baseada em condição:** programa a manutenção a partir do monitoramento regular do desempenho; o custo do monitoramento precisa ser equilibrado com o risco de falha.

O guia também recomenda a **RCM (Manutenção Centrada em Confiabilidade)** para escolher a melhor abordagem para cada ativo, de acordo com as consequências da falha [16].

#### Benefícios do acompanhamento contínuo
1. **Antecipação:** a falha é detectada como tendência, antes da parada.
2. **Priorização:** a equipe de campo vai primeiro onde o risco × impacto é maior.
3. **Menos deslocamentos desnecessários:** evita a troca de componentes ainda saudáveis.
4. **Mais disponibilidade:** reduz o tempo de parada e o risco contratual.
5. **Rastreabilidade:** cada decisão fica registrada com os dados que a justificaram, como pede a pergunta central do Challenge.

Em vez de tratar a manutenção preditiva como solução única, o CMA ganha eficiência com um modelo híbrido guiado pela criticidade do ativo (RCM): preditiva para ativos críticos com dados ricos de condição (CFTV em trecho crítico, PMV antes de entroncamento), preventiva para desgastes previsíveis (limpeza de lentes, baterias) e corretiva planejada para falhas de baixo impacto.


### 4. Aprofundamento — Opção A: análise de equipamentos rodoviários

A equipe escolheu a **Opção A** e analisou os cinco equipamentos citados no Challenge.

#### 4.1 CFTV
- **Função:** monitoramento visual 24h e base para a detecção automática de incidentes [3].
- **Problemas comuns:** perda de vídeo (link/PoE), embaçamento ou sujeira na lente, travamento do motor PTZ, superaquecimento, falha de gravação, furto e vandalismo.
- **Dados monitoráveis:** status online/offline, latência e perda de pacotes, FPS e bitrate do vídeo, temperatura interna, número de reinicializações, tensão de alimentação, tempo desde a última limpeza.
- **Consequência da falha:** ponto cego e atraso na detecção de acidentes; em trecho crítico, quebra a exigência de cobertura sem lacunas [3].

#### 4.2 PMV (fixo e móvel)
- **Função:** comunicar advertências e orientações aos motoristas em tempo real [3].
- **Problemas comuns:** pixels/LEDs com defeito, perda de comunicação com o CCO, falha de fonte, infiltração; no PMV móvel, bateria e painel solar [3][14].
- **Dados monitoráveis:** percentual de pixels com falha, status da comunicação, mensagem exibida × mensagem enviada, temperatura, luminosidade, tensão da bateria (móvel).
- **Consequência da falha:** o motorista não é avisado sobre acidentes ou condições climáticas adversas (como neblina) à frente, elevando o risco de colisões em sequência (engavetamentos); além disso, a exibição de mensagens ilegíveis também configura falha operacional.

#### 4.3 SAT
- **Função:** contar, medir velocidade e classificar veículos por faixa [3].
- **Problemas comuns:** laço indutivo rompido por obra ou desgaste do pavimento, detector descalibrado, perda de comunicação [9].
- **Dados monitoráveis:** contagem por intervalo (zero suspeito em horário de pico), coerência entre faixas, taxa de leituras inválidas, status de comunicação.
- **Consequência da falha:** perda de dados para detectar incidentes e planejar a operação; descumprimento do relatório mensal exigido pela ANTT [3].

#### 4.4 SCA — Estação meteorológica
- **Função:** medir temperatura, chuva, umidade, visibilidade e vento para prever riscos climáticos [3][11].
- **Problemas comuns:** sensor óptico sujo ou embaçado, pluviômetro entupido, descalibração, falha de energia ou comunicação [15].
- **Dados monitoráveis:** valores fora da faixa física, leitura "congelada", divergência com estações vizinhas ou dados de satélite, status do aquecimento das janelas ópticas.
- **Consequência da falha:** neblina ou chuva extrema sem alerta → nenhuma interdição preventiva ou mensagem no PMV [11][12].

#### 4.5 Callbox
- **Função:** canal de emergência do usuário com o CCO, inclusive em trechos sem sinal de celular.
- **Problemas comuns:** bateria descarregada, painel solar sujo ou danificado, falha de áudio, perda de linha, furto e vandalismo.
- **Dados monitoráveis:** resultado de chamadas de teste, tensão e ciclo de carga da bateria, status da linha, abertura indevida do gabinete.
- **Consequência da falha:** usuário sem socorro em trecho sem celular, exposto por mais tempo no acostamento.


### 5. Síntese — o que a Frente 1 entrega para as Frentes 2 e 3

Cada descoberta da Frente 1 entra no CMA de um jeito, conforme sua função. Atributos estruturais e de registro compõem o cadastro ou o histórico. Critérios de condição e limites orientam as regras do algoritmo. Parâmetros de impacto e de urgência regulatória atuam como peso na priorização, principalmente na Frente 3.

| Achado da Frente 1 | Onde entra no CMA | Uso prático na solução |
|---|---|---|
| Sinais precoces por equipamento (temperatura, pixels, latência etc.) | Regra no algoritmo, a partir das variáveis do histórico | Detectar degradação e classificar a condição (NORMAL, ATENÇÃO, CRÍTICA), sem depender apenas da contagem de alarmes |
| Causa da parada (técnica ou expurgo) | Campo no registro de ocorrência, usado também nas regras e nos indicadores | Distinguir falhas técnicas de expurgos, garantindo rastreabilidade e apuração correta da indisponibilidade |
| Prazo de 24 h ou 72 h conforme o trecho | Peso na priorização e regra de limite, ligados ao campo `trecho_critico` do cadastro | Aumentar a urgência dos ativos em trechos críticos ou próximos do limite contratual de parada |
| Tendência pesa mais do que a contagem de alarmes (3.2.3) | Critério de análise e priorização: complementar na Frente 2 e central na Frente 3, com regressão linear | Priorizar sinais de degradação progressiva e risco real, em vez do volume bruto de alarmes isolados |
| Modelo híbrido de manutenção (seção 3) | Regra de recomendação de ação na saída do processo decisório (Frente 3), guiada pela criticidade e pela RCM | Indicar à equipe a ação adequada (preditiva, preventiva ou corretiva planejada) conforme condição, risco e criticidade do ativo |

---

## 🗂️ Frente 2 – Base técnica e organização dos dados

**Opção de aprofundamento escolhida:** Opção B – algoritmo de classificação.

### 1. Cadastro e histórico dos equipamentos no CMA

O guia de gestão de ativos de Sistemas Inteligentes de Transporte (ITS) da Federal Highway Administration (FHWA) recomenda que o inventário registre atributos essenciais: identificação, fabricante, data de instalação, localização, classe e condição. O guia também recomenda coletar apenas os dados que serão usados nas decisões, para evitar gastar com dados que ninguém consulta [22]. Seguindo essa ideia, a base do Centro Inteligente de Monitoramento de Ativos Rodoviários (CMA) divide os dados em dois conjuntos complementares:

- **Cadastro (dados mestres):** atributos estruturais e de contexto que mudam pouco. Há um registro por equipamento, o que evita repetir informações estáticas, como quilometragem ou coordenadas, em cada leitura enviada ao sistema.
- **Histórico (séries temporais e eventos):** medições, alarmes, ocorrências de indisponibilidade, intervenções de manutenção e decisões de classificação acumuladas ao longo do tempo, todas ligadas ao identificador único do ativo.

**Figura 5 – Fluxo de dados do CMA: dos equipamentos de campo à classificação da condição**

![Fluxo de dados do CMA](assets/arquitetura-dados.png)

Fonte: elaborado pelos autores com apoio de IA generativa (2026).

#### 1.1 Cadastro do equipamento

| Grupo | Campo | Exemplo | Finalidade no CMA |
|---|---|---|---|
| Identificação | `id_ativo` | PMV-078N | Chave única usada em buscas, cruzamentos e históricos |
| Identificação | `tipo` | PMV | Define o domínio do ativo, sua variável principal e os limites aplicáveis |
| Identificação | `fabricante`, `modelo`, `firmware` | Fabricante/versão | Rastrear falhas recorrentes por modelo, lote ou versão de firmware |
| Identificação | `data_instalacao` | 2026-04-10 | Determinar a idade do equipamento e apoiar análises de ciclo de vida |
| Localização | `rodovia`, `km`, `sentido` | BR-381, km 78,0, Norte | Localizar o equipamento em campo e no mapa do painel |
| Localização | `latitude`, `longitude` | -22,9 / -46,4 | Georreferenciar o ativo em mapas e painéis operacionais |
| Localização | `trecho_critico` | sim | Indicar se o ativo está em trecho crítico e quais limites contratuais se aplicam |
| Criticidade | `criticidade` | Alta | Ponderar o peso operacional do ativo na priorização e na análise de risco |
| Condição | `status` | em operação / parado | Situação atual |
| Condição | `classe` | NORMAL / ATENÇÃO / CRÍTICA | Registrar o resultado mais recente do algoritmo de classificação |
| Condição | `indice_saude` | 0 a 100 | Indicador sintético de saúde, que será detalhado na Frente 3 |

A definição de criticidade segue a lógica do próprio Programa de Exploração da Rodovia (PER), que trata como mais urgentes os trechos operacionais críticos e os ativos instalados neles ou que atuam sobre eles [3]:

| Criticidade | Critério |
|---|---|
| **Alta** | Instalado em trecho operacional crítico (serra, túnel, travessia urbana) ou atuando diretamente nele, como um PMV que avisa sobre a serra à frente |
| **Média** | Fora do trecho crítico, mas em ponto de decisão do motorista, como um PMV 2 km antes de uma saída estratégica, ou com função de detecção em trecho de alto volume |
| **Baixa** | Demais equipamentos |

#### 1.2 Histórico do equipamento

| Registro | Campos principais | Exemplo |
|---|---|---|
| **Leituras** | `id_ativo`, `data_hora`, `variavel`, `valor` | PMV-078N, 27/11 06:00, pixels_falha_pct, 6,2 |
| **Alarmes** | `id_ativo`, `data_hora`, `tipo_alarme`, `severidade` | CFTV-112S, 27/11 03:12, perda_link, baixa |
| **Ocorrências (paradas)** | `id_ativo`, `inicio`, `fim`, `causa`, `expurgo` | CBX-014, 25/11 23:40, —, bateria, não |
| **Manutenções** | `id_ativo`, `data`, `tipo` (corretiva, preventiva ou preditiva), `acao`, `pecas` | SAT-020S, 10/11, corretiva, troca de laço |
| **Classificações** | `id_ativo`, `data_hora`, `classe`, `motivos` | PMV-078N, 27/11 06:00, CRÍTICA, C2 |

O campo `expurgo` registra se a parada conta ou não contra a concessionária na apuração regulatória [3]. Já o registro de **classificações** guarda cada decisão do algoritmo com os motivos que a geraram, o que garante a rastreabilidade exigida na pergunta central do Challenge.

#### 1.3 Registros simulados, consultas e atualizações

O diagrama abaixo mostra a relação lógica entre o cadastro mestre e o histórico de cada ativo:

```mermaid
erDiagram
    CADASTRO_ATIVO {
        string id_ativo PK
        string tipo
        string fabricante_modelo_firmware
        date data_instalacao
        string rodovia_km_sentido
        string coordenadas_lat_lon
        boolean trecho_critico
        string criticidade
        string status_classe_indice
    }
    HISTORICO_TELEMETRIA {
        string id_leitura PK
        string id_ativo FK
        datetime data_hora
        string variavel
        float valor
    }
    HISTORICO_OCORRENCIA_MANUTENCAO {
        string id_evento PK
        string id_ativo FK
        datetime inicio_ou_data
        datetime fim
        string causa_ou_acao
        boolean expurgo_ou_tipo
    }
    CADASTRO_ATIVO ||--o{ HISTORICO_TELEMETRIA : "gera"
    CADASTRO_ATIVO ||--o{ HISTORICO_OCORRENCIA_MANUTENCAO : "registra"
```

Na modelagem relacional, a **PK** (*Primary Key*, chave primária) identifica cada registro de uma tabela sem duplicidade nem valores nulos. A **FK** (*Foreign Key*, chave estrangeira) liga o registro à chave primária de outra tabela. No modelo do CMA, `id_ativo` é a PK em `CADASTRO_ATIVO` e a FK nas tabelas de histórico. Isso garante a integridade referencial, evita repetir atributos estáticos e mantém a rastreabilidade das leituras e ocorrências de cada equipamento.

Os dados abaixo são simulados e estão no arquivo [`dados/equipamentos_simulados.csv`](dados/equipamentos_simulados.csv). Eles representam o **resumo mais recente** de cada equipamento, ou seja, o que o algoritmo da Opção B recebe:

| id_ativo | tipo | km | trecho crítico | criticidade | min. sem comunicação | var. principal | temp. (°C) | reinícios 24 h | alarme repetido 7 d | disp. 30 d (%) | leituras válidas |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CFTV-045N | CFTV | 45,2 | sim | Alta | 0 | 0,5 | 38 | 0 | 0 | 99,8 | sim |
| CFTV-112S | CFTV | 112,7 | não | Baixa | 0 | 1,2 | 41 | 1 | 14 | 99,4 | sim |
| PMV-078N | PMV | 78,0 | sim | Alta | 0 | 6,2 | 47 | 0 | 1 | 98,9 | sim |
| SAT-020S | SAT | 20,4 | não | Média | 0 | 7,0 | 44 | 0 | 2 | 98,1 | sim |
| SCA-090N | SCA | 90,5 | sim | Alta | 0 | 0 | 58 | 2 | 0 | 99,0 | não |
| CBX-014 | Callbox | 14,0 | não | Média | 1800 | 0 | 0 | 0 | 0 | 91,7 | sim |

**Consultas e atualizações:**
- **Nova leitura:** é acrescentada ao fim do histórico, e o resumo do equipamento é recalculado.
- **Manutenção concluída:** gera um registro de manutenção, fecha a ocorrência aberta e muda o `status` para "em operação".
- **Mudança de local** (por exemplo, PMV fixo reinstalado depois de uma obra): altera só o cadastro. O histórico continua ligado ao mesmo `id_ativo`.

### 2. Organização e consulta dos registros

#### 2.1 Estruturas de dados

Cada pergunta que o CMA precisa responder pede uma estrutura de dados diferente [23][24][25]:

| Pergunta do CMA | Estrutura | Por quê | Custo médio | Em Python |
|---|---|---|---|---|
| "Mostre o equipamento PMV-078N" | **Dicionário** (tabela hash) com chave `id_ativo` | Acesso direto pela chave, sem percorrer a lista | O(1) [23] | `dict` |
| "Liste todos os equipamentos" | **Lista** de registros | Simples de percorrer em ordem | O(n) para buscar um item [23] | `list` |
| "Quais equipamentos estão entre o km 70 e o km 95?" | **Lista ordenada por km** + **busca binária** | Divide o intervalo pela metade a cada passo | O(log n) [24] | `bisect` |
| "Quem a equipe atende primeiro?" | **Fila de prioridade** (heap) | O mais urgente fica sempre no topo [25] | O(log n) por inserção | `heapq` |
| "Leituras das últimas 24 h" | **Lista em ordem cronológica** | Leituras novas entram no fim | O(1) por inserção [23] | `list` / `collections.deque` |

#### 2.2 Comparação de buscas no CMA

- **Busca linear:** examina os registros um por um. Funciona em qualquer coleção, mesmo sem ordenação, mas fica custosa quando há milhares de equipamentos e milhões de leituras.
- **Busca binária:** exige que os registros estejam ordenados pela chave de busca, como o quilômetro. Em um conjunto de 1.000 registros ordenados, encontra a posição desejada em cerca de 10 comparações (log₂ 1.000 ≈ 10).
- **Busca por hash:** dá acesso imediato por chave exata (`id_ativo`), mas não atende consultas por intervalo, como faixas de quilometragem. Para essas consultas, são mais indicadas as estruturas ordenadas ou, quando o CMA evoluir para um banco de dados, índices por `id_ativo` e por `rodovia + km`.

Cada tipo de consulta do CMA usa a estratégia mais adequada ao problema. Quando o operador digita o código de um equipamento, o CMA faz uma busca por chave exata no dicionário indexado por `id_ativo` e recupera o registro na hora, sem percorrer a base. Quando o técnico pede os equipamentos entre o km 70 e o km 95, o CMA usa busca binária sobre a lista ordenada por quilômetro (ou um índice por `rodovia + km`), reduzindo o intervalo a cada passo. Quando o sistema monta a fila de atendimento, usa a fila de prioridade e a ordenação multicritério (classe, criticidade e tempo de parada), mantendo no topo os equipamentos que exigem ação mais imediata. Já na rotina de classificação, em que todos os equipamentos precisam ser avaliados, a busca linear é suficiente: como o algoritmo visita cada registro de qualquer forma, uma busca mais rápida não traria ganho. Essa especialização evita gargalos à medida que crescem o número de ativos e o volume do histórico, garantindo respostas rápidas para consultas pontuais do operador, recortes por trecho do técnico e priorização da equipe de manutenção.

#### 2.3 Ordenação multicritério

No painel operacional, os registros são ordenados por vários critérios em sequência: primeiro a classe (CRÍTICA antes de ATENÇÃO e NORMAL), depois a criticidade operacional e, por fim, o tempo de parada. Em Python, a função `sorted()` aceita uma chave em forma de tupla e faz uma ordenação **estável**: itens empatados nos critérios mantêm a ordem original [26]. O custo é O(n log n) [23].

### 3. Algoritmos, condicionais, repetições e funções

O processamento segue sempre o mesmo padrão: **repetir** para cada equipamento, chamar **funções** que calculam indicadores e usar **condicionais** para decidir a classe.

| Recurso | Uso no CMA | Exemplo |
|---|---|---|
| **Função** | Encapsula um cálculo que se repete, para não duplicar lógica | `disponibilidade(horas_efetivas, horas_previstas)` |
| **Repetição** | Percorre todos os equipamentos, ou todas as leituras de um equipamento | `for eq in equipamentos:` |
| **Condicional** | Compara valores com limites e decide a classe | `if temp >= 65: ...` |
| **Dicionário de limites** | Guarda os limites por tipo, para não espalhar números pelo código | `LIMITES["PMV"] = (1.0, 5.0)` |

#### 3.1 Indicadores produzidos

- **Disponibilidade (%):** horas efetivas de operação ÷ horas previstas de operação × 100, a mesma fórmula da apuração de performance prevista no PER [3].
- **Horas restantes até o limite contratual:** limite de parada − horas parado. Mostra quanto tempo falta até o teto de indisponibilidade contínua [3].
- **Alarmes repetidos:** maior número de ocorrências de um mesmo tipo de alarme em uma janela de 7 dias, o que indica um possível problema crônico não resolvido.
- **Reinicializações em 24 h:** contagem de reinícios no histórico de eventos, associada a instabilidade de alimentação ou de firmware.
- **Classe de condição:** NORMAL, ATENÇÃO ou CRÍTICA, produzida pelo algoritmo da Opção B.

#### 3.2 Estrutura base da função de classificação

Exemplo de função, no protótipo [`prototipo/classificador.py`](prototipo/classificador.py):

```python
def classificar(eq):
    """Verifica do mais grave para o menos grave e guarda todos os motivos."""
    criticas = regras_criticas(eq)
    atencao = regras_atencao(eq)
    if criticas:
        classe = "CRÍTICA"
    elif atencao:
        classe = "ATENÇÃO"
    else:
        classe = "NORMAL"
    return classe, criticas + atencao
```

### 4. Aprofundamento — Opção B: algoritmo de classificação

#### 4.1 Variáveis utilizadas

| Variável | Significado | Origem |
|---|---|---|
| `minutos_sem_comunicacao` | Tempo desde a última leitura recebida | Telemetria |
| `var_principal` | Medida que melhor indica a saúde de cada tipo (tabela 4.2) | Telemetria |
| `temp_interna_c` | Temperatura dentro do gabinete | Telemetria |
| `leituras_validas` | Se as leituras estão dentro da faixa física possível (ex.: visibilidade não pode ser negativa) | Validação |
| `reinicios_24h` | Reinicializações nas últimas 24 h | Eventos |
| `alarme_repetido_7d` | Maior número de repetições de um mesmo alarme em 7 dias | Alarmes |
| `disponibilidade_30d` | Disponibilidade dos últimos 30 dias (%) | Ocorrências |

#### 4.2 Variável principal por tipo de equipamento

Os limites abaixo são parâmetros de referência definidos pela equipe para simular e validar a lógica com dados simulados, como o enunciado permite. Na operação real, eles devem ser calibrados com os manuais dos fabricantes e o histórico de falhas da concessionária. Por isso ficam em uma tabela (ou dicionário) de configuração separada, e não espalhados pelo código.

| Tipo | Variável principal | Atenção | Crítica |
|---|---|---|---|
| CFTV | Perda de pacotes de vídeo (%) | ≥ 2% | ≥ 10% |
| PMV | Pixels com falha (%) | ≥ 1% | ≥ 5% |
| SAT | Leituras inválidas no dia (%) | ≥ 5% | ≥ 20% |
| SCA | Sensores da estação com falha (quantidade) | ≥ 1 | ≥ 3 |
| Callbox | Testes de chamada com falha (últimos 3) | ≥ 1 | ≥ 2 |

#### 4.3 Regras de decisão

O algoritmo verifica **primeiro as regras críticas e depois as de atenção**. Basta uma regra verdadeira para definir a classe. Mesmo assim, o algoritmo registra **todas** as regras que dispararam, para que o técnico veja o quadro completo.

| Regra | Condição | Por que essa regra |
|---|---|---|
| **C1** | Sem comunicação há mais de 15 min | O equipamento já está indisponível, e o prazo do contrato está correndo |
| **C2** | Variável principal na faixa crítica | O equipamento ainda funciona, mas não cumpre sua função (ex.: PMV ilegível) |
| **C3** | Temperatura interna ≥ 65 °C | Risco de queima iminente |
| **A1** | Leitura fora da faixa física | O dado não é confiável: pode ser sensor sujo ou travado |
| **A2** | Variável principal na faixa de atenção | Degradação em andamento |
| **A3** | Temperatura interna entre 55 °C e 65 °C | Ventilação com defeito |
| **A4** | 3 ou mais reinicializações em 24 h | Fonte instável ou firmware com defeito |
| **A5** | Mesmo alarme 3 ou mais vezes em 7 dias | Problema crônico que a última manutenção não resolveu |
| **A6** | Disponibilidade de 30 dias abaixo da performance mínima do sistema no PER | Risco de descumprir o contrato no fechamento do mês [3] |

Se nenhuma regra disparar, o equipamento é classificado como **NORMAL**.

#### 4.4 Fluxograma

**Figura 6 – Fluxograma do algoritmo de classificação do CMA**

![Fluxograma do algoritmo de classificação](assets/fluxograma-classificacao.png)

Fonte: elaborado pelos autores (2026).

#### 4.5 Resultados esperados

O protótipo foi executado com os seis equipamentos simulados da seção 1.3:

| id_ativo | Classe | Criticidade | Regras disparadas | Leitura do resultado |
|---|---|---|---|---|
| PMV-078N | 🔴 CRÍTICA | Alta | C2 | Painel com 6,2% de pixels com falha, em trecho de serra: a mensagem pode ficar ilegível justamente onde há neblina |
| CBX-014 | 🔴 CRÍTICA | Média | C1, A6 | Parado há 30 h; usuários sem canal de emergência no trecho |
| SCA-090N | 🟡 ATENÇÃO | Alta | A1, A3 | Leitura inválida e temperatura de 58 °C: inspecionar sensor e ventilação antes que pare |
| SAT-020S | 🟡 ATENÇÃO | Média | A2 | 7% de leituras inválidas: provável desgaste do laço indutivo |
| CFTV-112S | 🟡 ATENÇÃO | Baixa | A5 | 14 alarmes repetidos, mas todas as medidas normais: investigar o link, sem urgência |
| CFTV-045N | 🟢 NORMAL | Alta | — | Nenhuma regra disparada |

**Síntese analítica:** os resultados mostram que o algoritmo evita a chamada armadilha dos alarmes. O ativo CFTV-112S acumula 14 alarmes repetidos e permanece em ATENÇÃO, enquanto o PMV-078N dispara apenas 1 evento ligado à variável principal e é classificado como CRÍTICO. A classificação diagnostica o estado do equipamento e registra os motivos da decisão. A definição da ordem exata de atendimento, que combina condição, criticidade e risco ou tendência (como a regressão linear para degradações lentas), fica para a Frente 3.

---

## 🧠 Frente 3 – Arquitetura e inteligência de decisão

**Opção de aprofundamento escolhida:** [A, B ou C]

> *Em desenvolvimento.* Camadas e funcionalidades do CMA; combinação de condição, risco de falha e criticidade operacional; apresentação dos resultados aos gestores.

---

## 📊 Dados e indicadores

> Os dados de cadastro e histórico e os indicadores de condição estão na [Frente 2, seções 1 a 3](#-frente-2--base-técnica-e-organização-dos-dados). *Em desenvolvimento:* índice de saúde (0 a 100).

---

## 🏗️ Arquitetura do CMA

> *Em desenvolvimento.* Diagrama da arquitetura (imagem em `assets/`), com os componentes, suas responsabilidades e o fluxo de informações.

---

## ⚙️ Regras de diagnóstico, classificação e priorização

> A classificação em normal, atenção ou crítica está na [Frente 2, seção 4 (Opção B)](#-frente-2--base-técnica-e-organização-dos-dados). *Em desenvolvimento (Frente 3):* priorização e recomendação das ações (monitorar, inspecionar, programar manutenção ou priorizar atendimento).

---

## 🖥️ Painel operacional

> *Em desenvolvimento.* Funcionalidades e visualizações do painel: gráficos de tendência, comparação dos índices de saúde e mapa de localização dos ativos.

---

## 🤖 Papel da análise computacional e da Inteligência Artificial

> *Em desenvolvimento.* Como algoritmos, indicadores e técnicas de IA (como a regressão linear simples) são usados na solução. O uso de IA como apoio ao desenvolvimento do trabalho está documentado em :

---

## 🗓️ Plano para a Sprint 02

> *Em desenvolvimento.*

| Ordem | Funcionalidade | Tecnologia |
| --- | --- | --- |
| 1 | [ex.: cadastro e carga dos dados simulados] | [ex.: Python] |
| 2 | [ex.: cálculo do índice de saúde] | |
| 3 | [ex.: regras de classificação e priorização] | |
| 4 | [ex.: painel com gráficos e mapa] | |

---

## 📎 Links e observações

### 🧠 Decisões técnicas

> - **Referência regulatória:** o trabalho usa o PER da Rodovia Fernão Dias (BR-381/MG/SP), concessão operada pela Motiva desde 2026, para que as exigências citadas sejam regras que a própria Motiva precisa cumprir.
> - **Escopo de cinco equipamentos:** segue o enunciado do Challenge (CFTV, PMV, SAT, SCA e Callbox). Os demais sistemas do contrato foram identificados, mas ficam para etapas futuras.
> - **Dados simulados:** os gráficos e exemplos com valores são ilustrativos, como permitido pelo enunciado.
> - **Limites da classificação:** valores de referência definidos pela equipe, guardados em tabela separada para serem ajustados com dados reais.
> - **Condição ≠ prioridade:** a Frente 2 classifica a condição do equipamento; a prioridade de atendimento (condição × criticidade × risco) fica para a Frente 3.
> - **Uso de IA:** documentado em:

---

## 📚 Referências

Numeradas na ordem em que aparecem no texto.

1. AGÊNCIA iNFRA. *Transporte rodoviário responde por 68,5% da carga movimentada, diz estudo*. 25 jun. 2026. Disponível em: https://agenciainfra.com/blog/transporte-rodoviario-responde-por-685-da-carga-movimentada-diz-estudo/. Acesso em: 27 nov. 2026.
2. INSTITUTO BRASILEIRO DE GEOGRAFIA E ESTATÍSTICA (IBGE). *Brasil em Números 2021 – Transportes*. Rio de Janeiro: IBGE, 2021. Disponível em: https://biblioteca.ibge.gov.br/visualizacao/periodicos/2/bn_2021_v29_art16.pdf. Acesso em: 27 nov. 2026.
3. AGÊNCIA NACIONAL DE TRANSPORTES TERRESTRES (ANTT). *Programa de Exploração da Rodovia (PER) – Volume I: Rodovia BR-381/MG/SP – Fernão Dias*. Brasília: ANTT, 2025. Disponível em: https://www.gov.br/antt/pt-br/assuntos/rodovias/reestruturacao-de-contratos-de-concessao/Fernao-dias/processo%20competitivo/edital-e-anexos/programa-de-exploracao-da-rodovia-per-volume-i. Acesso em: 27 nov. 2026.
4. B3. *Ministério dos Transportes e ANTT realizam leilão na B3 para otimização de contrato da Autopista Fernão Dias*. 11 dez. 2025. Disponível em: https://www.b3.com.br/pt_br/noticias/ministerio-dos-transportes-e-antt-realizam-leilao-na-b3-para-otimizacao-de-contrato-da-autopista-fernao-dias.htm. Acesso em: 27 nov. 2026.
5. AGÊNCIA GOV. *Formalizada transferência da Fernão Dias com pacote de R$ 14,8 bilhões em investimentos*. 30 mar. 2026. Disponível em: https://agenciagov.ebc.com.br/noticias/202603/ministerio-dos-transportes-e-antt-formalizam-transferencia-da-fernao-dias-com-pacote-de-r-14-8-bilhoes-em-investimentos. Acesso em: 27 nov. 2026.
6. MOTIVA SOROCABANA. *CCR Sorocabana agora é Motiva Sorocabana*. Mar. 2026. Disponível em: https://rodovias.motiva.com.br/sorocabana/noticias/2026/marco/ccr-sorocabana-agora-e-motiva-sorocabana/. Acesso em: 27 nov. 2026.
7. CNN BRASIL. *Tecnologia e resiliência garantem segurança nas estradas*. Conteúdo patrocinado (Motiva). Disponível em: https://www.cnnbrasil.com.br/branded-content/nacional/tecnologia-e-resiliencia-garantem-seguranca-nas-estradas/. Acesso em: 27 nov. 2026.
8. U.S. DEPARTMENT OF TRANSPORTATION. *Módulo 1 – Introdução ao ITS*. Disponível em: https://www.transportation.gov/sites/dot.gov/files/docs/M%C3%B3dulo1_Introdu%C3%A7%C3%A3o_ao_ITS_1.pdf. Acesso em: 27 nov. 2026.
9. KRZYZANOVSKI, A. *Classificadores de veículos contribuem para o monitoramento das rodovias*. Portal do Trânsito. Disponível em: https://portaldotransito.com.br/noticias/artigo-classificadores-de-veiculos-contribuem-para-o-monitoramento-das-rodovias/. Acesso em: 27 nov. 2026.
10. DEPARTAMENTO NACIONAL DE INFRAESTRUTURA DE TRANSPORTES (DNIT). *A importância dos dados de tráfego para estudos de planejamento*. 2ª Semana do Planejamento. Disponível em: https://www.gov.br/dnit/pt-br/assuntos/campanhas-e-eventos/semana-do-planejamento/2a-semana-do-planejamento/1-importancia-dos-dados-de-trafego-marc-olivier.pdf. Acesso em: 27 nov. 2026.
11. ABC DO ABC. *Estações meteorológicas reforçam segurança nas rodovias concedidas do Estado*. Disponível em: https://abcdoabc.com.br/estacoes-meteorologicas-reforcam-seguranca-nas-rodovias-concedidas-do-estado/. Acesso em: 27 nov. 2026.
12. BEM PARANÁ. *Com neblina, visibilidade na BR-277 chegou a apenas 60 metros*. Disponível em: https://www.bemparana.com.br/noticias/com-neblina-visibilidade-na-br-277-na-grande-curitiba-chegou-a-apenas-60-metros-e-indicou-perigo/. Acesso em: 27 nov. 2026.
13. VIVA. *Artesp vai incentivar a troca de telefones nas rodovias por antenas de internet*. Disponível em: https://viva.com.br/noticias/artesp-vai-incentivar-a-troca-de-telefones-nas-rodovias-por-antenas-de-internet.html. Acesso em: 27 nov. 2026.
14. DAKTRONICS. *Display Modules: Blank Pixels, Dead pixels, LED Module*. Disponível em: https://www.daktronics.com/en-us/support/kb/000009041. Acesso em: 27 nov. 2026.
15. ENGINEERING NEWS. *Weather measurement technology helps reduce road accidents*. Out. 2025. Disponível em: https://www.engineeringnews.co.za/article/weather-measurement-technology-helps-reduce-road-accidents-2025-10-01. Acesso em: 27 nov. 2026.
16. FEDERAL HIGHWAY ADMINISTRATION (FHWA). *Applying Transportation Asset Management to Intelligent Transportation Systems Assets: A Primer* (FHWA-HOP-20-047), cap. 6. 2022. Disponível em: https://ops.fhwa.dot.gov/publications/fhwahop20047/chap6.htm. Acesso em: 27 nov. 2026.
17. AGÊNCIA NACIONAL DE TRANSPORTES TERRESTRES (ANTT). *Manual de Fiscalização SUROD – rev. 2*. Disponível em: https://www.gov.br/antt/pt-br/assuntos/rodovias/normativos-surod/manuais/manual-de-fiscalizacao/manual_fiscalizacao_surod___rev2.pdf. Acesso em: 27 nov. 2026.
18. ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS (ABNT). *NBR 5462: Confiabilidade e mantenabilidade – Terminologia*. Rio de Janeiro: ABNT, 1994.
19. FM2S. *NBR 5462: tipos de manutenção e aplicações na indústria*. Nov. 2025. Disponível em: https://www.fm2s.com.br/blog/nbr-5462. Acesso em: 27 nov. 2026.
20. PRODUTTIVO. *Manutenção: conceito, tipos e como aplicar*. Disponível em: https://www.produttivo.com.br/blog/tipos-de-manutencao-quais-suas-diferencas. Acesso em: 27 nov. 2026.
21. UNIVERSIDADE DE SÃO PAULO (USP). *LOQ4263 – Planejamento e Controle da Manutenção – Aula I*. Disponível em: https://edisciplinas.usp.br/pluginfile.php/9020290/mod_resource/content/2/LOQ4263%20-Aula%20I.pdf. Acesso em: 27 nov. 2026.
22. FEDERAL HIGHWAY ADMINISTRATION (FHWA). *Applying Transportation Asset Management to Intelligent Transportation Systems Assets: A Primer* (FHWA-HOP-20-047), cap. 3 – Asset Identification. 2022. Disponível em: https://ops.fhwa.dot.gov/publications/fhwahop20047/chap3.htm. Acesso em: 27 nov. 2026.
23. PYTHON SOFTWARE FOUNDATION. *Time complexity of built-in types*. Documentação do Python 3. Disponível em: https://docs.python.org/3/builtins/time-complexity.html. Acesso em: 27 nov. 2026.
24. PYTHON SOFTWARE FOUNDATION. *bisect — Array bisection algorithm*. Documentação do Python 3. Disponível em: https://docs.python.org/3/library/bisect.html. Acesso em: 27 nov. 2026.
25. PYTHON SOFTWARE FOUNDATION. *heapq — Heap queue algorithm*. Documentação do Python 3. Disponível em: https://docs.python.org/3/library/heapq.html. Acesso em: 27 nov. 2026.
26. PYTHON SOFTWARE FOUNDATION. *Sorting Techniques*. Documentação do Python 3. Disponível em: https://docs.python.org/3/howto/sorting.html. Acesso em: 27 nov. 2026.

---

## 📋 Licença

Projeto acadêmico desenvolvido para o Challenge Motiva da FIAP.
