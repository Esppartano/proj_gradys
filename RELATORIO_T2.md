# Relatório — T2: Pub/Sub distribuído sobre o SwCore

**Disciplina:** INF2541 · **Simulador:** GrADySim 0.8.0

---

## 1. Objetivo

Implementar e avaliar um sistema **Publish/Subscribe distribuído** para o enxame
em V do T1, em duas camadas, como pede o enunciado:

| Camada | Papel | Origem |
|---|---|---|
| **SwCore Routing** | Roteamento em múltiplos saltos, alcançabilidade dos satélites e armazenamento até a reconexão | SwCore **fornecido pelo professor**, implementado no repositório [routing-ricardo](https://github.com/INF2541-Intro-Mobile-Ubiquous-Computing/routing-ricardo) (Ricardo Leta), reutilizado sem alterar a lógica |
| **Pub/Sub distribuído** | Tópicos, assinaturas e filtros; decidir quem deve receber e pedir o encaminhamento ao SwCore, sem que o publicador conheça os assinantes | Implementação deste trabalho (`src/pubsub.py`) |

Requisitos atendidos:

- os 13 nós (Core e satélites) assinam os tópicos fixos **T1** e **T2** ao
  longo de toda a missão (uma assinatura nova do mesmo tópico troca o filtro); o
  Core publica ao acaso e os satélites publicam ao encontrar sensores (par → T2,
  ímpar → T1);
- **filtro pela região de origem**: N, E, S, W (eixo do satélite) ou C (Core);
- **fila do tópico**: quem assina recebe todas as mensagens do tópico desde a
  criação, respeitando o filtro; ao voltar e pedir de novo, só as não lidas;
- **3 PSPeers** afastados e distribuídos no V, com cópias completas;
- **sincronização por multicast**, sem retransmissão;
- **falha de core**: a cada 30 s, um nó do Core sorteado fica incomunicável
  por 1 s, e as rotas são refeitas para pular o nó;
- sem ACKs nem tolerância a falhas obrigatórias: perda admitida.

---

## 2. Cenário

O Core é o do T1 ([RELATORIO.md](RELATORIO.md)): 9 nós em V, uma volta por
minuto em torno do próprio centro, rádio de 30 m. O T2 muda o espaçamento e os
satélites e acrescenta sensores. Essas mudanças valem **só na opção 6** do menu;
os protocolos do T1 (opções 1–5) rodam no cenário do T1 (20 m, sem satélites
afastados nem sensores). A falha de core, ligada por padrão nesta branch, vale
para todos.

**Espaçamento de 29 m** (`L_T2` em `src/config.py`; o T1 segue com 20 m). O
enunciado pede 30 m, igual ao alcance do rádio. Fica 1 m abaixo porque:

- **Oscilação:** durante o giro, cada aresta oscila cerca de ±0,75 m em torno
  do espaçamento. O GrADySim só entrega se a distância for ≤ 30 m
  (`gradysim/simulator/handler/communication.py:95`).
- **Formação:** cada nó segue o pai pelos beacons. Depois de `LINK_TIMEOUT`
  (1 s) sem ouvi-lo, para (`SwarmNode._core_target`), e a distância só cresce.
- **Medido** (20 min, com falha, mesma carga):

| Espaçamento | Arestas (mín.–máx.) | Amostras > 30 m | MDR |
|---|---|---|---|
| 30 m | 2,9–94,6 m (a formação desmonta) | 60,9% | 18,59% |
| 29,5 m | 28,81–30,33 m | 0,1% | 97,69% |
| **29 m** | **28,32–29,82 m** | **0%** | **98,42%** |
| 20 m | 19,53–20,57 m | 0% | 98,42% |

- **Em 60 min, com 29 m:** arestas entre 28,32 e 29,82 m, nunca acima de 30 m.
  Nós de asas opostas ficam a ≥ 47,3 m e não se ouvem.
- **Repositório do professor:** a estrela de `routing-ricardo` usa uma margem
  parecida, de 0,75 m (`CORE_RADIUS = 29.25`, com
  `assert CORE_RADIUS < COMM_RANGE`, em `utils/common/config.py`).

| Elemento | T2 |
|---|---|
| **Satélites** | Começam afastados (144,5 m do centro), no eixo de cada lado: S1 leste e S3 oeste se movem na horizontal, S2 norte e S4 sul na vertical. Aproximam-se em linha reta, esperam no limite da área varrida pelo Core (ponto de acoplamento, 104,5 m do centro, 5 m além do raio varrido de 99,5 m; as pontas do V andam a 10,4 m/s), acoplam na ponta do V que passa, trocam mensagens por 2 s e se afastam de novo. |
| **Sensores** (`src/sensor.py`) | 12 nós fixos, 3 por eixo, entre o ponto de acoplamento e o de afastamento (+8, +22 e +36 m, com desvio lateral de 6 m). IDs 13 a 24, consecutivos em cada eixo, então há sensor par e ímpar em todos os eixos. Cada sensor gera uma leitura a cada 5 s e a entrega ao satélite que passa. |
| **Falha de core** | Em t = 30, 60, 90… s, um nó do Core sorteado (semente fixa) não transmite nem recebe nada durante 1 s. Nenhum nó sabe da falha de outro: os vizinhos só deixam de ouvi-lo. O próprio nó só sabe que o seu rádio voltou (seção 3). |
| **Duração** | 60 min simulados. As duas últimas voltas só entregam o que está pendente, porque a publicação de um satélite espera nele até o acoplamento. |

---

## 3. SwCore do professor (`src/routing/swcore_professor.py`)

O arquivo é uma cópia do `src/swcore_mixin.py` do repositório routing-ricardo
(commit `98392c1`). Só os imports mudaram, para apontar para os módulos deste
projeto. O que o código espera do nó é fornecido por
`src/routing/professor_adapter.py`.

| Função | Como o SwCore do professor faz |
|---|---|
| **RT para os satélites** | Linha por satélite (`direct`, próximo salto ou `unreachable`), com versão. Conectar/desconectar gera uma atualização inundada pelo Core; cópias da mesma versão por outros vizinhos viram caminhos alternativos. |
| **RT para o Core** | *Path vector* nos beacons: cada nó anuncia o caminho até cada outro nó do Core e monta os seus a partir dos vizinhos ouvidos há até 0,4 s. Mudou um caminho, beacon na hora. |
| **PSPeer mais próximo** | `nearest_pspeer()`: o PSPeer com o caminho mais curto na RT do Core. |
| **Armazenamento** | Mensagem para satélite sem rota fica no `_core_buffer` e é tentada de novo a cada 0,25 s e quando chega um "alcançável". |
| **Volta da falha** | `on_comm_restored()`: o nó pede aos vizinhos as linhas de satélite que perdeu. |

**Integração** (no adaptador e em `src/node.py`, sem tocar no código do professor):

- **Limite de saltos:** `SWCORE_MAX_HOPS` = 10, contra 8 no original. De
  ponta a ponta, o V tem 8 saltos, mais o upload e a entrega ao satélite.
- **Volta da falha** (bug achado no passo de testes de falha, seção 5): logo
  após a falha, o nó ainda não ouviu os vizinhos, porque todos ficaram
  "velhos". O que ele pedia ou detectava nesse instante, como um satélite que
  saiu durante a falha, era repassado a ninguém. Por isso:
  - o aviso de volta (`on_comm_restored`) só sai depois de um ciclo de
    beacons mais uma margem (0,2 + 0,05 s);
  - o nó reanuncia as suas linhas de satélite com a mesma versão.

---

## 4. Pub/Sub (`src/pubsub.py`)

### 4.1 PSPeers

**C1, C4 e C8:** o líder e o 3º nó de cada asa. PSPeers vizinhos ficam a 3
saltos, e o V se divide em 3 grupos iguais, cada nó a no máximo 1 salto do
seu PSPeer.

| Nó | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 |
|---|---|---|---|---|---|---|---|---|---|
| PSPeer mais próximo | C1 | C1 | C4 | C4 | C4 | C1 | C8 | C8 | C8 |

Cada PSPeer guarda a **fila de cada tópico** (todas as publicações, em ordem de
criação) e todas as **assinaturas** (assinante, tópico, filtro). Os demais nós
do Core não guardam estado de Pub/Sub.

### 4.2 Clientes

| Quem | Assina | Publica |
|---|---|---|
| **Nó do Core** (região C) | A cada 5 s, 30% de chance de uma assinatura nova: tópico sorteado (T1 ou T2) e filtro sorteado (subconjunto não vazio de {N, E, S, W, C}) | A cada 5 s, 20% de chance, tópico sorteado |
| **Satélite** (região do eixo) | Igual; a assinatura feita longe do Core vai no próximo acoplamento (só a mais recente de cada tópico) | Ao **encontrar um sensor**: sensor par → T2, ímpar → T1. Uma publicação por sensor a cada viagem (entre dois desacoplamentos). A publicação nasce no encontro e espera no satélite até ele acoplar. |

Uma assinatura nova de um tópico que o nó já assina **substitui o filtro
anterior**, como no repositório de referência (routing-ricardo). Assim surgem
assinaturas novas até o fim do tráfego (58 min): 2666 em 60 min, cerca de 450 a
cada 10 min.

### 4.3 Entrega

| Assinante | Como recebe |
|---|---|
| **Nó do Core** | O PSPeer que recebeu a assinatura dele vira o seu **PSPeer de casa**. O pedido de assinatura leva o que o nó já leu no tópico. A casa manda, em ordem e um pacote por publicação, a fila do tópico desde a criação que passa no filtro e ainda não foi lida; depois, cada publicação nova que chega à sua fila (do cliente ou por sync). Ao trocar o filtro, chega só o que falta pelo filtro novo. Se a assinatura nova cair em outro PSPeer, ele vira a casa, e o antigo deixa de ser ao receber o sync. |
| **Satélite** | Ao acoplar, **solicita** as não lidas ao PSPeer mais próximo do hub, enviando a assinatura mais recente de cada tópico e o que já leu. O PSPeer responde, um pacote por publicação, com as publicações da fila que passam no filtro e ainda não foram lidas, menos o que mandou a ele nos últimos 2 s (um 2º pedido no mesmo contato, por uma assinatura feita acoplado, chega antes de a 1ª resposta ser lida). A resposta vai pelo SwCore do professor, que a guarda no Core se o satélite já tiver saído. |

Cada par (assinante, publicação) tem um só remetente. A exceção é quando o sync
de uma troca de casa se perde numa falha (sem retransmissão): até a próxima
assinatura do mesmo tópico, as duas casas empurram, e o assinante descarta a
cópia. É a causa provável das 7 duplicadas em 60 min; não separei por causa, e
um envio que ficou esperando rota durante uma falha também pode chegar depois de
a fila antiga ser reenviada.

### 4.4 Mensagens

| Mensagem | Caminho |
|---|---|
| `pubsub` | Cliente → PSPeer mais próximo (pedido de assinatura, publicação ou solicitação) e PSPeer de casa → assinante do Core. Salto a salto pela RT do Core do professor (`next_hop_core`). O pedido de satélite vai ao hub, que escolhe o PSPeer mais próximo dele. |
| `pubsub_sync` | PSPeer → todo o Core (multicast, seção 4.5) |
| `routing_swcore` e `dock_deliver` | PSPeer → satélite, pelo SwCore do professor (`_core_buffer` e `_route`): `routing_swcore` entre nós do Core, `dock_deliver` do hub ao satélite |

- **Sem ACK.** Sem rota (vizinho em falha, PSPeer inalcançável), a mensagem
  espera no nó e é tentada de novo a cada 0,25 s. As seguintes para o mesmo
  destino esperam atrás dela, para não a ultrapassar.
- **Lote na ida, um pacote por publicação na entrega** (como no Pub/Sub do
  repositório do professor, `routing-ricardo`, `PubSubCoreMixin._ps_push`):
  - **Lote:** as publicações de uma viagem de satélite vão num só pacote ao hub
    e ao PSPeer, e cada sync leva todas as mudanças num só broadcast.
  - **Entrega:** o PSPeer manda 1 pacote por (publicação, assinante), tanto ao
    assinante do Core quanto ao satélite (1 entrada do SwCore por publicação).
  - **Efeito na ordem:** o GrADySim não garante a ordem de dois pacotes enviados
    no mesmo instante: a fila de eventos compara só o horário (`Event.__lt__`
    em `gradysim/simulator/event.py`), e o `heapq` não é estável. Publicações
    da mesma viagem ou da fila antiga, enviadas juntas, podem chegar invertidas
    (cerca de 21–22% fora de ordem, seção 8).

### 4.5 Sincronização

Cada mudança que um PSPeer recebe de um cliente vira um `pubsub_sync`. A
mudança pode ser uma assinatura nova ou as publicações novas: as cópias são
completas, de tópicos e de assinaturas.

- **Multicast:** o rádio do Core só alcança os vizinhos da árvore, então o
  multicast é uma inundação. Cada nó do Core repassa cada sync uma vez (a
  ponta do V não o devolve). PSPeers guardam a mudança; os demais nós
  repassam e descartam.
- **Sem retransmissão:** um sync que cruza um nó em falha se perde para o
  outro lado do V. Com o PSPeer de casa, isso custa só aquela mudança: os
  assinantes daquele PSPeer não recebem aquela publicação, e um satélite pode
  recebê-la de outro PSPeer ao solicitar.

---

## 5. Falha e reconstrução das rotas

Medido nas 119 falhas de 60 min, com scripts de verificação à parte (as
métricas de recuperação da seção 6 entram na tabela):

- **Exclusão:** o nó em falha some das rotas de todos os outros em média
  0,31 s (máximo 0,6 s): é o timeout de vizinho, de 0,4 s, mais a
  propagação.
- **Pular o nó:** o V é uma árvore, sem caminho físico alternativo. "Pular" é
  trocar de PSPeer quando possível:

| Nó em falha | Efeito |
|---|---|
| C1 | C2 passa a usar C4 (via C3); C6 passa a usar C8 (via C7) |
| C4 | C3 passa a usar C1; C5 fica 1 s sem PSPeer (os pedidos esperam) |
| C8 | C7 passa a usar C1; C9 fica 1 s sem PSPeer |

- **Fases das falhas:** como a volta dura 60 s e a falha começa em múltiplos
  de 30 s, os acoplamentos caem sempre nas mesmas fases. No cenário padrão,
  nenhum acoplamento cruza uma falha (0 de 480 no cenário do T1; 0 de 479 no do
  T2). Para testar falhas durante
  acoplamentos, `FAILURE_OFFSET` (em `src/config.py`) desloca as falhas.
  Foi assim que apareceu o bug da seção 3: em cerca de 90 das 119 falhas, as
  linhas de satélite ficavam erradas por mais de 10 s. Depois da correção,
  119/119 se acertam em todos os deslocamentos testados (0; 1,5; 3,3; 3,5;
  10,5; 12,5; 13,7 s).

---

## 6. Métricas

Definidas em `src/pubsub.py` (`PubSubMetrics`), sobre um gabarito global,
como no repositório de referência. A exceção é a energia por entrega, calculada
em `src/motor.py` a partir da energia por nó de `src/metrics.py`:
- **Deve receber:** o assinante *s* deve receber a publicação *p* se o
  **último** filtro de *s* para o tópico de *p* contém a região de *p* e *s*
  não é o autor. Isso vale **inclusive** para publicações anteriores à
  assinatura (fila desde a criação).
- **Entrega indevida:** só é indevida a entrega que **nenhum** filtro que *s*
  teve para o tópico, até a entrega, aceitava. Uma entrega feita pelo filtro
  anterior não é erro.

| Métrica do enunciado | Definição adotada |
|---|---|
| **MDR** | % das publicações que chegaram a **todos** os assinantes elegíveis. Só entram publicações com ao menos um elegível. A taxa por par (assinante, publicação) vai à parte. |
| **Fora de ordem** | % das entregas devidas que chegam depois de uma publicação mais nova do mesmo autor, no mesmo tópico, para o mesmo assinante. As filas de tópicos diferentes são independentes. |
| **Latência ponta a ponta** | Da publicação à entrega (média, p95 e p99), só para entregas **ao vivo**: o filtro vigente quando a publicação foi criada já a aceitava e nenhum filtro seguinte, até a entrega, a recusou. As demais são da fila antiga e contam da última vez que o assinante passou a aceitar a publicação, medidas à parte. Contar a fila antiga desde a publicação mediria a idade do tópico e as idas e vindas do filtro, não a notificação. |
| **Recuperação após falha** | Do fim da falha até, ao mesmo tempo, todo o Core ter rota aos outros 8 nós, o mesmo PSPeer mais próximo de antes e as linhas de satélite iguais ao estado real. Amostrada na verificação de RT que C1 já faz a cada 0,1 s (nenhum evento a mais; um evento extra muda a ordem dos simultâneos no GrADySim). Acima de 10 s, conta como não recuperada. O estado das assinaturas tem métricas próprias: convergência e assinaturas nunca sincronizadas, sobre a última assinatura de cada (assinante, tópico). |
| **Energia por entrega** | Energia de rádio (protocolo + enlace) de todos os nós do Core e dos satélites, dividida pelas entregas devidas: as que algum filtro do assinante aceitava até a chegada, a mesma base de fora de ordem. Sensores e coleta ficam de fora, porque não fazem parte da malha que roteia. Também é dada só com o protocolo, sem os pacotes de enlace. O critério de energia está na seção 7.1. |

---

## 7. Resultados

Gerados por `python main.py 6 2` (60 min, `results_pubsub.md`). A coluna "sem
falha" usa `CORE_FAILURE = False`, com a mesma carga.

| Métrica | Com falha | Sem falha |
|---|---|---|
| **MDR** | **98,61%** | **100%** |
| **Fora de ordem** | **20,90%** | **22,25%** |
| **Latência média / p95 / p99** | **16,17 / 41,53 / 61,94 s** | **15,97 / 41,52 / 61,94 s** |
| **Recuperação após falha (média / máx.)** | **0,19 / 0,30 s** (119/119) | — |
| **Energia por entrega (só protocolo)** | **17,03 (4,09)** | **16,75 (4,01)** |
| Publicações (Core / satélites) | 2597 (1199 / 1398) | 2597 (1199 / 1398) |
| Assinaturas | 2666 | 2666 |
| Entregas esperadas (pelo último filtro) / entregues | 16862 / 16768 | 16862 / 16862 |
| Taxa por par | 99,44% | 100% |
| Indevidas / duplicadas | 0 / 7 | 0 / 0 |
| Entregas ao vivo / da fila antiga | 14608 / 16039 | 14749 / 16109 |
| Latência da fila antiga | 6,05 s | 5,74 s |
| Saltos médios | 5,45 | 5,45 |
| Convergência de assinatura | 5,97 s (0 não sincronizadas) | 5,97 s |
| Tx dados / Tx controle (dos quais sync) | 36316 / 37758 (28315) | 36426 / 36427 (28763) |

As entregas ao vivo e da fila antiga somam mais que as esperadas porque contam
também o que foi entregue por um filtro que depois mudou.

**Latência ao vivo por tipo** (com falha):

| Assinante ← autor | Entregas | Média | p95 | Saltos |
|---|---|---|---|---|
| Core ← Core | 5489 | 0,07 s | 0,08 s | 4,31 |
| Core ← satélite | 5287 | 26,36 s | 32,38 s | 5,66 |
| Satélite ← Core | 2342 | 14,87 s | 33,15 s | 5,66 |
| Satélite ← satélite | 1490 | 41,30 s | 62,33 s | 7,34 |

**Falhas durante acoplamentos** (`FAILURE_OFFSET = 3,5`, 20 min; medido com a
versão de filtro fixo e espaçamento de 20 m, mas a recuperação mede só as rotas): 0,67 s em média,
máximo 2,9 s, 39/39.

**Exemplo** (`p11_47`, com falha): em 300,1 s, S3 (oeste) passa por um sensor
ímpar e publica em T1. A publicação espera em S3 até o acoplamento.

- **Ao vivo:** C3, C5, C6 e C7 a recebem entre 332,45 e 332,51 s (cerca de 32 s,
  quase tudo espera no satélite). S4 a recebe em 347,5 s, no acoplamento dele.
- **Fila antiga, depois de S3 acoplar:** C1, C9, C2 e C4 passam a aceitar a
  região W ao trocar o filtro e a recebem até 0,1 s depois. S2 troca o filtro
  acoplado e a recebe 0,14 s depois.
- **Fila antiga, antes de S3 acoplar:** C8 (322,98 s) e S1 (323,31 s) trocaram o
  filtro antes de a publicação chegar ao Core. C8 a recebe junto com os outros
  (332,50 s). S1 a recebe no acoplamento seguinte ao de S3 (362,46 s).
- **Elegibilidade:** pelo último filtro, 8 nós deviam recebê-la, e os 8
  receberam; os outros 4 a receberam por um filtro que depois mudou.

### 7.1 Energia

Base da métrica de energia por entrega (seção 6). O detalhe por nó está em
`results_pubsub.md`.

**Energia por entrega** (com falha): as entregas devidas são 14608 ao vivo +
16039 da fila antiga = 30647.

- Total: 521961 / 30647 = 17,03.
- Só protocolo: 125284 / 30647 = 4,09.
- Sem falha: 16,75 e 4,01. A falha quase não muda o custo por entrega.
- **Entrega em lote × um pacote por publicação** (medido com espaçamento de
  20 m, mesma carga): em lote, 16,46 e 2,99; um pacote por publicação, 17,62 e
  4,15. Cerca de 39% a mais só no protocolo e 7% no total. A
  energia conta pacotes, não bytes: um lote custa o mesmo que uma publicação só.
- Cerca de 76% do numerador é enlace: beacons (que, no SwCore do professor,
  levam a RT do Core) e handshake de acoplamento. O resto é protocolo, do Pub/Sub
  e do SwCore. O custo por entrega depende mais do enlace do que do Pub/Sub.

**Critério de medição** (`src/metrics.py`):

| Gasto | Como é medido | Unidade |
|---|---|---|
| **Comunicação** | Cada pacote transmitido pelo nó conta 1 (`E_TX`) e cada pacote recebido conta 0,5 (`E_RX`). Um broadcast conta uma recepção por ouvinte; um unicast só chega ao destinatário (o GrADySim não o entrega a terceiros ao alcance). O nó em falha não transmite nem recebe. A contagem é feita na entrada e na saída do rádio de cada nó, antes de qualquer protocolo, e não cria eventos. | Relativa (a mesma do T1), não joules |
| ↳ protocolo | Pub/Sub e SwCore: pedidos, entregas, syncs, RT de satélites, confirmações de upload | |
| ↳ enlace | Beacons (periódicos e disparados por mudança de rota) e handshake de acoplamento (`link*`). No SwCore do professor, os beacons do Core levam a RT do Core. No T1, ficavam fora da energia. | |
| ↳ coleta | Leituras entregues pelos sensores aos satélites (`sensor_data`) | |
| **Voo** | Distância = soma dos deslocamentos entre telemetrias consecutivas (a cada 0,05 s). Tempo em movimento = soma dos intervalos com deslocamento > 1 mm. Sem coeficientes físicos, porque o gasto por metro depende do drone. | m, s |

**Por papel** (média por nó, 60 min, com falha):

| Papel (nós) | E protocolo | E enlace | E coleta | E total | Tx / Rx protocolo | Distância | Em movimento |
|---|---|---|---|---|---|---|---|
| PSPeer (3) | 16816 | 36416 | 0 | 53231 | 13026 / 7579 | 22,8 km | 3596 s |
| Core, não PSPeer (6) | 11564 | 34615 | 0 | 46179 | 5664 / 11800 | 22,4 km | 3595 s |
| Satélite (4) | 1363 | 19935 | 900 | 22198 | 253 / 2220 | 9,6 km | 1913 s |
| Sensor (12) | 0 | 7631 | 600 | 8231 | 0 / 0 | 0 | 0 |

- **O enlace domina a comunicação:** 67–76% da energia de rádio de cada nó do Core
  é de enlace, quase toda dos beacons a cada 0,2 s, que levam a RT do Core (o
  resto são beacons disparados por mudança de rota, beacons de satélites ouvidos
  pelas pontas e o handshake de acoplamento).
- **Ser PSPeer custa:**
  - **Energia de protocolo:** cerca de 45% a mais que nos demais nós do Core (16816 contra 11564).
  - **Energia total:** cerca de 15% a mais (53231 contra 46179).
  - **Distribuição do custo:** o PSPeer transmite mais (respostas, entregas e syncs: 13026 transmissões contra 5664), enquanto os demais nós do Core recebem mais: os internos (C2, C3, C6, C7) ouvem os dois lados do sync, e a ponta C5 tem o maior Rx de protocolo da rede (12667). As pontas C9 e C5 são os nós do Core que menos gastam no total.
- **Voo:**
  - **Core:** está sempre em movimento, girando. A distância cresce com o raio de rotação: C2 e C6 andam 11,8 km; as pontas C5 e C9, 37,5 km.
  - **Satélites:** passam 53% do tempo em movimento (o resto, esperando ou acoplados) e percorrem cerca de 9,6 km.

---

## 8. Discussão

- **Onde se perde (MDR 98,61%):**
  - **Publicações do Core:** 97,00% chegam a todos.
    - **Mecanismo provável** (não separei as perdas por causa): uma publicação feita durante uma falha não atravessa o nó caído. O pedido ao PSPeer pode ir para o vizinho em falha antes de a rota ser refeita (até 0,4 s), ou o sync se perde do outro lado do V.
  - **Publicações de satélites:** 100% chegam a todos.
    - **Causa:** efeito do cenário, não do protocolo. Os satélites só entregam ao acoplar, e no cenário padrão nenhum acoplamento coincide com uma falha (seção 5).
  - **Sem falha:** MDR de 100%, sem entregas indevidas e sem duplicatas.
  - **Duplicadas (7, com falha):** causa provável, duas casas ao mesmo tempo
    quando o sync de uma troca de casa se perde numa falha (seção 4.3).
- **A latência é dos satélites, não do Pub/Sub:**
  - **Entre nós do Core:** 0,07 s.
  - **Com satélites:** a mensagem espera o satélite autor voltar (até ~32 s) e/ou o satélite assinante acoplar.
  - **Satélite → satélite:** soma as duas esperas (41 s em média).
  - **p99 (62 s):** são esses casos.
  - **Conclusão:** com rádio de 30 m e satélites que só falam acoplados, nenhum desenho entrega antes do acoplamento.
- **Fora de ordem:**
  - **Sem falha, 22,25%; com falha, 20,90%:** a causa é a entrega em 1 pacote por publicação (seção 4.4), não a falha. O PSPeer envia no mesmo instante as publicações de uma viagem de satélite ou da fila antiga, e o GrADySim não garante a ordem de pacotes simultâneos.
  - **Com a entrega em lote** (versão anterior, mesma carga, espaçamento de 20 m): 0% sem falha e 0,10% com falha. O lote fica num pacote do começo ao fim, então a ordem de criação se mantém. Os 0,10% vinham de uma publicação cujo sync se perdeu e que chegou depois por outro caminho: outro PSPeer, uma solicitação de satélite ou a fila antiga de um assinante do Core que trocou de casa. É o efeito de "roteamento alterado durante a propagação" que o enunciado descreve.
  - **Escolha:** seguimos o repositório do professor (1 pacote por publicação) e registramos o custo em ordem e energia (seção 7.1).
- **Recuperação de 0,19 s:**
  - **O que domina:** o tempo de os vizinhos voltarem a se ouvir e trocarem caminhos nos beacons.
  - **Falha durante acoplamento (até 2,9 s):** o hub que volta ainda ouve, por alguns segundos, o satélite que saiu durante a falha. A linha "direct" só cai quando ele sai do alcance. A entrega não se perde, porque o satélite ainda está ao alcance e aceita.
- **Custo:**
  - **Controle:** o sync domina, com 28315 dos 37758 pacotes (75%). Cada mudança percorre o Core inteiro, em cerca de 7 transmissões. É o preço de manter 3 cópias completas sem retransmissão; com assinaturas novas a cada sorteio, há muito mais mudanças a sincronizar.
  - **Lista de lidas:** o pedido de assinatura do Core e a solicitação do satélite levam os ids já lidos. Ela cresce com a missão (até cerca de 2200 ids, ou 23 KB, num pedido de satélite em 60 min). No simulador não há limite de tamanho de pacote; num rádio real, seria preciso compactá-la (por exemplo, a maior sequência lida de cada autor).
  - **Dados:** o PSPeer de casa fica a ≤ 1 salto dos assinantes do Core. Com a entrega em 1 pacote por publicação, os pacotes de dados (36316) quase empatam com os de controle (37758); em lote (medido com 20 m) eram 12672.
- **Troca de filtro:** com filtro fixo, as assinaturas paravam aos 34 min (26 no total), o que contrariava o enunciado ("de tempos em tempos devem surgir novas assinaturas"). Com a troca, o MDR foi de 97,67% para 98,61% (as duas medidas com espaçamento de 20 m). As duas execuções não têm a mesma carga (os sorteios mudam: 22241 contra 16862 pares esperados), então a diferença não mede só o efeito da troca.
- **PSPeer de casa × dono da publicação** (medido antes dos sensores e da troca de filtro, mesma carga do Core):
  - **Desenho alternativo:** o PSPeer que recebe a publicação a empurra.
  - **Prós do alternativo:** sobrevive melhor a uma falha no momento da publicação (MDR 99,43% contra 98,65%).
  - **Contras do alternativo:**
    - um único sync de assinatura perdido deixava o assinante sem as publicações dos outros PSPeers até o fim (MDR 95,62% contra 99,32% com falhas deslocadas);
    - gastava 3,3 vezes mais pacotes de dados.
  - **Escolha:** a casa, porque não fica presa a uma perda e porque a métrica de recuperação do enunciado pede "sincronizar os estados de assinatura".

---

## 9. Testes funcionais (`tests/test_pubsub.py`)

`python -m unittest tests.test_pubsub -v`: 8 testes, cerca de 17 s. Cada um
roda 150 s simulados sem falha, com as assinaturas e publicações aleatórias
desligadas e um roteiro fixo.

| Teste | Roteiro | Verifica |
|---|---|---|
| TF01 | C3 assina T1 {C}; C7 publica | C3 recebe |
| TF02 | C3, C9 e S1 assinam T2; C5 publica | os três recebem |
| TF03 | C3 assina T1 {N, S}; C9 assina T1 {C}; C7 publica | C3 não recebe; C9 (controle) recebe |
| TF04 | C8 e S2 assinam T1; C2 publica | os dois recebem |
| TF05 | C6 assina T2 {E} aos 40 s | recebe o que S1 publicou antes (sensor par) |
| TF06 | S3 assina T1; C2 publica aos 5 e aos 45 s | 1º acoplamento: só a 1ª; S3 longe aos 45 s; 2º acoplamento: só a 2ª; depois, nada |
| Troca de filtro 1 | C3 assina T1 {N} e, aos 20 s, {C}; C7 publica aos 10 e aos 30 s | a 1ª chega só depois do filtro novo (fila antiga); a 2ª chega; sem duplicata |
| Troca de filtro 2 | C3: {C} → {C, N} aos 20 s → {N} aos 40 s; C7 publica aos 10 e aos 50 s | a 1ª, já lida, não volta ao trocar o filtro; a 2ª (região C) não chega |

Todos verificam também que ninguém recebeu nada indevido (nos de troca de
filtro, nada que algum filtro do assinante, até a entrega, não aceitasse) nem em
dobro. Os
testes pegam erros de propósito: com o PSPeer ignorando o filtro ao entregar
aos assinantes do Core, TF01–TF05 falham; ignorando a lista de lidas, TF02, TF04
e TF06 falham.

---

## 10. Decisões de projeto e premissas

| Ponto do enunciado | Decisão |
|---|---|
| "SwCore fornecido pelo professor, só reutilizar" | Cópia do arquivo original; integração num adaptador, sem mudar a lógica |
| "Multicast de sincronização [...] sem retransmissão" | Inundação pelo Core, cada nó repassa uma vez; sem reenvio nem ACK |
| "Mudanças (novas assinaturas)" e "cópias completas dos tópicos e assinaturas" | O sync leva assinaturas e publicações novas |
| "Recebe todas as mensagens da fila desde que foi criado" | Fila completa ao assinar; o gabarito a inclui, e a latência a mede à parte |
| "Ao retornar e solicitar, só as não lidas" | O satélite solicita a cada acoplamento, com a lista do que já leu |
| "Encontrar um sensor" | Uma vez por sensor a cada viagem; os sensores perto do ponto de acoplamento ficam ao alcance durante a espera |
| Momento da publicação do satélite | O encontro com o sensor; a latência inclui o tempo até acoplar |
| "De tempos em tempos devem surgir novas assinaturas" | Assinatura nova a cada sorteio (30%), com tópico e filtro sorteados; a do mesmo tópico substitui o filtro (modelo do repositório de referência). O gabarito usa o último filtro |
| Não há tolerância a falhas obrigatória | A mensagem espera rota no nó (até o vizinho voltar), mas o que é enviado a um nó em falha se perde |

---

## 11. Como reproduzir

```bash
python main.py 6 2                     # 60 min sem browser: results_pubsub.md e logs/pubsub.log
python main.py 6 1                     # visualizador 3D (30× mais rápido)
python -m unittest tests.test_pubsub -v
```

- **Sem falha:** `CORE_FAILURE = False` em `src/config.py`.
- **Falhas durante acoplamentos:** `FAILURE_OFFSET` em `src/config.py` (ex.: 3,5).
- **Visualizador:**
  - o nó em falha fica vermelho-escuro;
  - os sensores aparecem em azul (par, T2) e verde-oliva (ímpar, T1);
  - o painel do nó do Core mostra o caminho até o PSPeer mais próximo.

## 12. Estrutura do código (T2)

| Arquivo | Conteúdo |
|---|---|
| `src/pubsub.py` | Clientes, PSPeers (fila, assinaturas, casa, sync), transporte no Core e métricas |
| `src/routing/swcore_professor.py` | SwCore do professor (cópia do routing-ricardo) |
| `src/routing/professor_adapter.py`, `src/routing/dock_protocol.py` | Integração do SwCore do professor ao nó deste projeto |
| `src/sensor.py` | Sensores par/ímpar |
| `src/scenario.py` | PSPeers, sensores, falha de core, região de cada nó |
| `src/node.py` | Ciclo dos satélites (começando afastados no T2), corte do rádio na falha, aviso de volta |
| `src/motor.py`, `main.py` | Opção 6 do menu e tabela `results_pubsub.md` (com a seção de energia) |
| `src/metrics.py` | Energia por nó: contagem por classe de pacote e voo (critério na seção 7.1) |
| `tests/test_pubsub.py` | TF01–TF06 e troca de filtro |

## 13. Referências

- Enunciado do T2 e slides da disciplina INF2541 (Swarm Core, Pub/Sub
  distribuído e métricas de avaliação).
- SwCore fornecido pelo professor: repositório
  [INF2541-Intro-Mobile-Ubiquous-Computing/routing-ricardo](https://github.com/INF2541-Intro-Mobile-Ubiquous-Computing/routing-ricardo),
  Ricardo Leta, `src/swcore_mixin.py`, commit `98392c1`.
