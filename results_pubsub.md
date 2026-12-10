# Resultados do Pub/Sub sobre o SwCore do professor

| Métrica | Valor | Descrição |
| :--- | :---: | :--- |
| MDR (%) | 98.61 | Publicações que chegaram a TODOS os assinantes elegíveis / publicações com ao menos um elegível × 100. |
| Fora de ordem (%) | 18.91 | Entregas que chegaram depois de uma publicação mais nova do mesmo autor, no mesmo tópico, para o mesmo assinante / entregas devidas (as que algum filtro do assinante aceitava) × 100. |
| Latência média (s) | 16.02 | Da publicação à entrega, só entregas ao vivo: o filtro vigente quando a publicação foi criada já a aceitava e nenhum filtro seguinte, até a entrega, a recusou. Inclui o tempo que a publicação de um satélite espera nele até acoplar e o que a entrega a um satélite espera até ele acoplar. |
| Latência p95 (s) | 41.14 | Percentil 95 da latência ao vivo. |
| Latência p99 (s) | 61.94 | Percentil 99 da latência ao vivo. |
| Recuperação após falha, média (s) | 0.19 | Entre as falhas recuperadas: do fim da falha até todo o Core ter de novo rota aos outros 8 nós, o PSPeer mais próximo de antes e as linhas de satélite iguais ao estado real (amostras a cada 0,1 s). |
| Recuperação após falha, máx. (s) | 0.30 | Pior caso da linha anterior. |
| Energia por entrega | 17.62 | Energia de rádio (protocolo + enlace) de todos os nós do Core e satélites / entregas devidas (as que algum filtro do assinante aceitava até a chegada; mesma base de Fora de ordem e Vazão). Unidade relativa: 1 por pacote transmitido, 0,5 por recebido. Sensores e coleta ficam de fora. |
| Energia por entrega, só protocolo | 4.15 | Como a linha anterior, sem os pacotes de enlace (beacons e handshake de acoplamento): só pacotes do Pub/Sub e do SwCore. |
| Falhas recuperadas | 119 | Falhas recuperadas em até 10 s (de `Falhas de core`). |
| Falhas de core | 119 | Janelas em que um nó do Core ficou incomunicável (1 s a cada 30 s) e cuja medição coube na simulação (terminou até 10 s antes do fim ou recuperou antes). |
| Publicações | 2597 | Publicações criadas: Core (sorteio a cada PS_INTERVAL s) e satélites (uma por sensor encontrado em cada viagem). |
| Publicações de satélites | 1398 | Das publicações, as de satélites (sensor par → T2, ímpar → T1). |
| Publicações com assinante elegível | 2597 | Base do MDR: publicações com ao menos um assinante cujo último filtro do tópico contém a região delas. |
| Assinaturas | 2666 | Assinaturas criadas (a cada PS_INTERVAL s, chance PS_SUBSCRIBE_PROB por nó; a do mesmo tópico substitui o filtro anterior). |
| Entregas esperadas | 16862 | Pares (assinante, publicação): o último filtro do assinante para o tópico contém a região da publicação (inclusive a fila anterior à assinatura); nunca ao próprio autor. |
| Entregues | 16768 | Entregas esperadas que chegaram. |
| Taxa por par (%) | 99.44 | Entregues / esperadas × 100. |
| Entregas indevidas | 0 | Entregas que nenhum filtro que o assinante teve para o tópico (até a entrega) aceitava. |
| Duplicadas | 7 | Cópias extras da mesma publicação no mesmo assinante (descartadas por ele). |
| Entregas ao vivo | 14621 | Entregas ao vivo (ver Latência média): base da latência. |
| Entregas da fila antiga | 16026 | Entregas devidas que não são ao vivo: o filtro da criação não a aceitava, ou algum filtro seguinte (até a entrega) a recusou. |
| Latência da fila antiga (s) | 6.08 | Da última vez que o assinante passou a aceitar a publicação até a entrega (média). |
| Saltos médios | 5.45 | Transmissões de rádio do autor ao PSPeer, entre PSPeers (sync) e do PSPeer ao assinante. |
| Convergência de assinatura (s) | 5.844 | Da criação da última assinatura de cada (assinante, tópico) até os 3 PSPeers a conhecerem (média). Inclui o tempo até o satélite acoplar. |
| Assinaturas não sincronizadas | 0 | Últimas assinaturas de cada (assinante, tópico) que algum PSPeer nunca conheceu (sync perdido numa falha; sem retransmissão). |
| Vazão (entregas/min) | 510.8 | Entregas devidas por minuto simulado. |
| Tx dados | 36364 | Pacotes de dados: pedidos ao PSPeer, entregas aos assinantes e dados do SwCore até os satélites. |
| Tx controle | 37870 | Pacotes de controle: atualizações e pedidos da RT de satélites do SwCore, confirmações de upload e syncs entre PSPeers. Beacons de enlace (inclusive os que levam a RT do Core) ficam de fora, como no T1. |

## Energia por nó

Critério de medição (base da métrica "Energia por entrega"; o detalhe por nó é extra):

- **Comunicação:** cada pacote transmitido pelo nó conta 1 e cada pacote recebido
  conta 0,5 (`E_TX`, `E_RX` em `src/config.py`); um broadcast conta uma recepção por
  ouvinte, e um unicast só chega ao destinatário (o GrADySim não entrega a terceiros ao
  alcance). O nó em falha não transmite nem recebe. Unidade relativa (não joules),
  a mesma do T1. Classes de pacote:
  - **protocolo:** Pub/Sub e SwCore (pedidos, entregas, syncs, RT de satélites,
    confirmações de upload);
  - **enlace:** beacons periódicos e disparados por mudança de rota, e handshake de
    acoplamento (`link*`); no SwCore do professor, os beacons do Core levam a RT do Core;
  - **coleta:** leituras entregues pelos sensores aos satélites (`sensor_data`).
- **Voo:** distância = soma dos deslocamentos entre telemetrias consecutivas (a cada
  0,05 s); tempo em movimento = soma dos intervalos com deslocamento
  > 1 mm. Dados brutos, sem coeficientes físicos (o gasto por metro
  depende do drone).

### Por papel (média por nó)

| Papel (nós) | E protocolo | E enlace | E coleta | E total | Tx / Rx protocolo | Distância (m) | Em movimento (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| PSPeer (3) | 16846 | 38304 | 0 | 55150 | 13042 / 7609 | 15757 | 3596 |
| Core (não PSPeer) (6) | 11594 | 34999 | 0 | 46593 | 5679 / 11831 | 15464 | 3595 |
| Satélite (4) | 1756 | 21982 | 900 | 24638 | 259 / 2994 | 9568 | 1914 |
| Sensor (12) | 1 | 7872 | 600 | 8473 | 0 / 1 | 0 | 0 |

### Por nó

| Nó | E protocolo | E enlace | E coleta | E total | Tx / Rx protocolo | Distância (m) | Em movimento (s) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| C1 (PSPeer) | 15082 | 36446 | 0 | 51527 | 10110 / 9943 | 9610 | 3600 |
| C2 (Core (não PSPeer)) | 11470 | 36456 | 0 | 47926 | 5576 / 11788 | 8131 | 3596 |
| C3 (Core (não PSPeer)) | 11403 | 36501 | 0 | 47904 | 5545 / 11716 | 12386 | 3595 |
| C4 (PSPeer) | 18444 | 39781 | 0 | 58224 | 15236 / 6415 | 18824 | 3596 |
| C5 (Core (não PSPeer)) | 13008 | 32138 | 0 | 45146 | 6625 / 12767 | 25866 | 3595 |
| C6 (Core (não PSPeer)) | 11410 | 36418 | 0 | 47828 | 5545 / 11730 | 8130 | 3596 |
| C7 (Core (não PSPeer)) | 11490 | 36365 | 0 | 47855 | 5600 / 11780 | 12391 | 3594 |
| C8 (PSPeer) | 17014 | 38684 | 0 | 55698 | 13780 / 6468 | 18835 | 3593 |
| C9 (Core (não PSPeer)) | 10784 | 32114 | 0 | 42898 | 5182 / 11205 | 25879 | 3592 |
| S1 (Satélite) | 1756 | 22052 | 900 | 24707 | 257 / 2997 | 9532 | 1906 |
| S2 (Satélite) | 1763 | 21916 | 901 | 24580 | 250 / 3026 | 9612 | 1922 |
| S3 (Satélite) | 1751 | 22044 | 900 | 24694 | 270 / 2962 | 9542 | 1908 |
| S4 (Satélite) | 1754 | 21916 | 900 | 24571 | 258 / 2993 | 9587 | 1917 |
| X13 (Sensor) | 2 | 10425 | 720 | 11147 | 0 / 4 | 0 | 0 |
| X14 (Sensor) | 0 | 9546 | 720 | 10266 | 0 / 0 | 0 | 0 |
| X15 (Sensor) | 0 | 3705 | 359 | 4064 | 0 / 0 | 0 | 0 |
| X16 (Sensor) | 0 | 10317 | 720 | 11037 | 0 / 0 | 0 | 0 |
| X17 (Sensor) | 0 | 9540 | 720 | 10260 | 0 / 0 | 0 | 0 |
| X18 (Sensor) | 0 | 3736 | 362 | 4098 | 0 / 0 | 0 | 0 |
| X19 (Sensor) | 6 | 10413 | 720 | 11138 | 0 / 11 | 0 | 0 |
| X20 (Sensor) | 0 | 9546 | 720 | 10266 | 0 / 0 | 0 | 0 |
| X21 (Sensor) | 0 | 3678 | 359 | 4037 | 0 / 0 | 0 | 0 |
| X22 (Sensor) | 0 | 10316 | 720 | 11036 | 0 / 0 | 0 | 0 |
| X23 (Sensor) | 0 | 9540 | 720 | 10260 | 0 / 0 | 0 | 0 |
| X24 (Sensor) | 0 | 3700 | 361 | 4062 | 0 / 0 | 0 | 0 |
