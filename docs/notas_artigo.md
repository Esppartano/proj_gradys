# Notas de pesquisa: artigo (leitmotiv D)

**Tema escolhido:** *D — Global Path Planning and energy management strategies for
swarm of UAVs*.

**Mudança de curso (07/12/2026, professor por áudio):** artigo leve, overview
de taxonomia/classificação com 3 fontes (Beigi, Alam, Arshid); foco em
cooperação em tempo real para decidir quem percorre qual caminho; T2 como caso;
troca de bateria só como exemplo. Esqueleto novo: `docs/artigo_esqueleto.md`
(draft 6); o draft 5 está em `docs/arquivo/`. As seções abaixo ficam como
material de apoio.

**Atualização (12/12/2026):** o professor pediu para não expandir demais o
tema, não para tirar o artigo de partida. O Qi et al. 2025 volta como fonte
[4] (artigo de partida), tratado em nível de overview como os outros, sem
tabelas de resultado nem detalhes do algoritmo. Texto em `docs/artigo.md`.

**Status (06/12/2026):** as 9 fontes abertas foram lidas; linha do tempo em
rascunho (seção 6). Artigo e apresentação serão **em inglês**; estas notas
ficam em português. Usamos só as fontes que temos (as pagas, 10–12, ficam de
fora). Este trabalho é separado do T2: o relatório do T2 não cita o artigo.

Raciocínio do artigo (decidido em 06/12/2026): ordem cronológica do que tem
sido feito → o que não foi analisado ou falha nos testes → para onde
direcionar as hipóteses. Slides só depois de tudo pronto.

| Passo | Conteúdo | Status |
|---|---|---|
| 1 | Ler as fontes | feito (seções 1, 2 e 5) |
| 2 | Linha do tempo (o que tem sido trabalhado) | rascunho (seção 6) |
| 3 | Lacunas e fraquezas de teste | a fazer |
| 4 | Hipóteses (com a relação com o T1/T2) | a fazer (prévia na seção 4) |
| 5 | Texto do artigo e slides, em inglês | depois |

Legenda de leitura: **lido** = texto completo lido; **localizado** = só título,
resumo ou trechos de busca. Números só aparecem aqui quando vêm do texto lido.

---

## Lista enviada ao professor (25/11/2026), aguardando retorno

Autores conferidos na API do arXiv, no NCBI E-utilities e, para o item 6, nos
metadados do PDF e no repositório da BIU. Coluna "Pasta": ✔ = PDF em
`docs/referencias/leitmotiv/` (fora do git).

| # | Grupo | Referência | Pasta |
|---|---|---|---|
| 1 | A: indicada no texto | Qi, Y.; Jiang, H.; Huang, G.; Yang, L.; Wang, F.; Xu, Y. "Multi-UAV path planning considering multiple energy consumptions via an improved bee foraging learning particle swarm optimization algorithm". *Scientific Reports* 15, 14755 (2025). [PMC12037825](https://pmc.ncbi.nlm.nih.gov/articles/PMC12037825/) | ✔ |
| 2 | B: MARL (MAHPPO-AM) | Sun, T.; Guo, N.; Gu, H.; Peng, Y.; Feng, Z. "Integrated Communication and Control for Energy-Efficient UAV Swarms: A Multi-Agent Reinforcement Learning Approach". [arXiv:2509.23905](https://arxiv.org/pdf/2509.23905) (2025) | ✔ |
| 3 | B: MARL (DDPG, ator-crítico) | Alam, M. M.; Aarafat, M. Y.; Hossain, T. "Variations in Multi-Agent Actor-Critic Frameworks for Joint Optimizations in UAV Swarm Networks: Recent Evolution, Challenges, and Directions". [arXiv:2410.06627](https://arxiv.org/pdf/2410.06627) (2024) | ✔ |
| 4 | B: enxame / trajetória | Arshid, K.; Krayani, A.; Marcenaro, L.; Gomez, D. M.; Regazzoni, C. "Toward Autonomous UAV Swarm Navigation: A Review of Trajectory Design Paradigms". *Sensors* 25(18) (2025). DOI 10.3390/s25185877. [PMC12473296](https://pmc.ncbi.nlm.nih.gov/articles/PMC12473296/) | ✔ |
| 5 | B: rodízio e recarga | Arribas, E.; Cholvi, V.; Mancuso, V. "Optimizing UAV Recharge Scheduling for Heterogeneous and Persistent Aerial Service". [arXiv:2205.12656](https://arxiv.org/pdf/2205.12656) (2022) | ✔ |
| 6 | B: drones reserva | Hartuv, E.; Agmon, N.; Kraus, S. "Spare Drone Optimization for Persistent Task Performance with Multiple Homes". ICUAS 2020, pp. 389–397. [PDF](https://u.cs.biu.ac.il/~agmon/HartuvICUAS20.pdf) (ordem corrigida em 06/12, conferida na 1ª página; a lista enviada dizia Hartuv, Kraus, Agmon) | ✔ |
| 7 | B: troca de bateria | Bouček, Z.; Flídr, M. "Mission Planner for UAV Battery Replacement". [arXiv:2407.01084](https://arxiv.org/pdf/2407.01084) (2024) (corrigido em 06/12: o PDF só tem esses dois autores; a lista enviada incluía Straka, O.) | ✔ |
| 8 | C: modelo de energia | Beigi, P.; Rajabi, M. S.; Aghakhani, S. "An Overview of Drone Energy Consumption Factors and Models". [arXiv:2206.10775](https://arxiv.org/pdf/2206.10775) (2022) | ✔ |
| 9 | C: modelo de energia | Muli, C.; Park, S.; Liu, M. "A Comparative Study on Energy Consumption Models for Drones". [arXiv:2206.01609](https://arxiv.org/pdf/2206.01609) (2022) | ✔ |
| 10 | D: paga | Chen, X.; Tianfield, H.; Du, W. "Bee-foraging learning particle swarm optimization". *Applied Soft Computing* 102 (2021). [DOI](https://doi.org/10.1016/j.asoc.2021.107134) | — |
| 11 | D: paga | Kamra, N.; Kumar, T. K. S.; Ayanian, N. "Combinatorial Problems in Multirobot Battery Exchange Systems". *IEEE T-ASE* 15(2), 852–862 (2018). [DOI](https://doi.org/10.1109/TASE.2017.2767379) | — |
| 12 | D: paga | Li, H.; Zhan, Z.; Wang, Z. "Energy-consumption model for rotary-wing drones". *J. Field Robotics* 41, 1940–1959 (2024). [DOI](https://doi.org/10.1002/rob.22359) | — |

Grupos:
- **A:** indicada no texto do tema.
- **B:** escolhidas por nós para cobrir as abordagens que o texto cita sem dar
  referência.
- **C:** acrescentadas para o modelo de energia.
- **D:** pagas; perguntamos ao professor se são necessárias. Na rede da PUC
  devem abrir.

**Leitura até agora:** as 9 abertas foram lidas por inteiro (1 e 2 nas seções 1
e 2; as demais na seção 5, em fichas resumidas, por extração de texto com
`pdftotext`, então fórmulas e figuras só pelas legendas).

---

## Texto original do tema (colado pelo autor em 17/11/2026)

> D- Global Path Planning and energy management strategies for swarm of UAVs
> Starting papers:
>
> Yuanhang Q, et al, "Multi-UAV path planning considering multiple energy consumptions via an improved bee foraging learning particle swarm optimization algorithm", 2025, Nature, Scientific Reports, www.nature.com/articles/s41598-025-99001-z
>
> Other Approaches for global Energy Management:
> Multi-Agent Reinforcement Learning (MARL): Algorithms like Deep Deterministic Policy Gradient (DDPG) and Proximal Policy Optimization (MAHPPO-AM) dynamically optimize 3D trajectories, speed, and power allocation in real time based on local and global swarm states. [1, 2, 3]
> Swarm Intelligence Optimization: Metaheuristic techniques—such as Particle Swarm Optimization (PSO), Genetic Algorithms (GA), and Bee-Foraging models—solve complex route sequencing and energy-aware path planning by minimizing total flight time and distance under wind or payload constraints. [1, 2, 3]
> Rotational Scheduling & Replenishment: Periodic rotational path methods and ground station (GCS) battery-swapping protocols coordinate subsets of the swarm to return for recharging or replacement while other drones maintain uninterrupted network connectivity or surveillance coverage. [1, 2]

Os marcadores [1, 2, 3] não vêm com lista de referências no texto.

## Fontes sugeridas no tema

1. **Artigo de partida:** Yuanhang Q. et al., 2025, Scientific Reports (seção 1).
2. **MARL (aprendizado por reforço multiagente):** DDPG, MAHPPO-AM (seção 2).
3. **Inteligência de enxame:** PSO, GA, forrageamento de abelhas (seção 1,
   que já compara essas técnicas).
4. **Escalonamento rotativo e reabastecimento:** rodízio de drones e troca de
   bateria em estação de solo (seção 3).

---

## 1. Artigo-base: Qi et al. (2025) — lido

**Referência:** Qi, Y.; Jiang, H.; Huang, G.; Yang, L.; Wang, F.; Xu, Y.
"Multi-UAV path planning considering multiple energy consumptions via an
improved bee foraging learning particle swarm optimization algorithm".
*Scientific Reports* 15, 14755 (2025). DOI
[10.1038/s41598-025-99001-z](https://doi.org/10.1038/s41598-025-99001-z).
Acesso aberto (CC BY-NC-ND); cópia no
[PMC12037825](https://pmc.ncbi.nlm.nih.gov/articles/PMC12037825/).

### Problema (MUAVPP-MEC)

- K drones partem de um ponto central e visitam pontos de coleta de dados IoT
  em altitudes diferentes (0–150 m, sorteadas); cada ponto é atendido por um só
  drone.
- **Objetivo:** minimizar o tempo total de voo (Eq. 1).
- **Restrição:** a energia de cada drone não passa da bateria (Eq. 7).
- **Tipo:** roteamento de veículos (MINLP), resolvido de forma **centralizada e
  offline**.

### Modelo de energia (só propulsão)

| Parcela | Modelo | Fonte no artigo |
|---|---|---|
| Distância | Aceleração e desaceleração fixas (1 m/s², 112,5 m e 15 s cada; 6096,3 J e 4944,2 J) + voo em velocidade constante (15 m/s a 429,87 W) | Eq. 8, Tab. 1 |
| Curva | Linear no ângulo de giro: 5,3316·θ + 104,65 J (ajuste de dados experimentais) | Eq. 9–10, ref. 17 |
| Subida | M·g·Δh / η, com M = 3,8 kg, η = 0,74; descer não custa | Eq. 11 |

- **Drone simulado:** hexacóptero X4108.
- **Bateria:** 10.000 mAh a 11,1 V, ou seja, 399.600 J.
- **Carga útil:** os autores notam que ela aumentaria todas as parcelas.

### Algoritmo IBFLPSO

- **Base:** BFL-PSO (Chen et al., 2021), PSO com três estágios inspirados no
  forrageamento de abelhas:
  1. aprendizado, como no PSO;
  2. reforço das regiões das melhores partículas;
  3. "escoteiras", que reiniciam partículas estagnadas.
- **Codificação:** números reais, decodificados pela divisão gulosa da sequência
  de pontos entre os drones, conforme a energia disponível.
- **Busca local:** 2-opt com restrição de energia.

### Resultados (Tab. 4; 51 pontos, 40 partículas, 500 iterações, 10 execuções)

| Comparado com | Tempo de voo (melhor solução) | Energia (melhor solução) |
|---|---|---|
| PSO | −54,64% | −53,21% |
| PSO-2OPT | −49,45% | −48,04% |
| GA | −25,78% | −24,80% |
| BFLPSO | −22,92% | −21,99% |

- **Atenção:** os percentuais do resumo medem **tempo de voo**, não energia.
- **Custo computacional:** 113,5 s por execução, contra 0,84 s do GA e 27,6 s do
  BFLPSO.

### O que o artigo não trata (verificado no texto)

- comunicação entre drones, rede, formação ou energia de comunicação (só cita,
  de passagem, um trabalho que considera comunicação);
- recarga, troca de bateria, replanejamento dinâmico ou execução
  descentralizada.
- O único trabalho futuro declarado é considerar a carga útil.

### Referências do artigo para ler em seguida

- [24] Chen, Tianfield, Du. "Bee-foraging learning particle swarm optimization".
  *Applied Soft Computing* 102 (2021). DOI 10.1016/j.asoc.2021.107134 —
  algoritmo de base.
- [17] Dong, Wu, Zhu, Li. "Energy-efficient flight planning for UAV in IoT
  environment". *J. Southeast Univ.* 50 (2020) — origem do modelo de curva.
- [32] Li, Zhan, Wang. "Energy-consumption model for rotary-wing drones".
  *J. Field Robotics* 41 (2024). DOI 10.1002/rob.22359 — modelo de energia de
  multirrotor.
- [29] Zorbas et al. "Energy efficient mobile target tracking using flying
  drones". *Procedia Comput. Sci.* 19 (2013) — energia de subida.

---

## 2. MARL: MAHPPO-AM (Sun et al., 2025) — lido

**Referência:** Sun, T.; Guo, N.; Gu, H.; Peng, Y.; Feng, Z. "Integrated
Communication and Control for Energy-Efficient UAV Swarms: A Multi-Agent
Reinforcement Learning Approach". Preprint
[arXiv:2509.23905](https://arxiv.org/abs/2509.23905) (2025).

- **Cenário:** 3 drones como estações-base aéreas atendendo 9 usuários em solo
  (OFDMA downlink, canal 3GPP), em 60 passos de 1 s.
- **Problema:** maximizar a eficiência energética com justiça entre usuários
  (índice de Jain).
  - **Variáveis:** trajetória 3D, velocidade, potência e alocação de canal.
  - **Restrições:** distância mínima de 25 m entre drones, limites de
    velocidade, aceleração e altitude, e potência total.
- **Energia:** só propulsão (em função da velocidade e da aceleração). A de
  comunicação é desprezada, por ser "duas ordens de grandeza menor que a de voo"
  segundo os autores.
- **Método:** PPO multiagente com ações híbridas (discretas e contínuas), com
  *action masking* para as restrições discretas e um crítico global. Os agentes
  recebem o **estado global**, então a execução não é descentralizada de fato.
- **Resultado:** energia média de 14,88 kJ contra 19,86 kJ do HPPO, cerca de 25%
  a menos (média de 100 execuções; o "up to 25%" do texto exagera um pouco).
- **Ressalvas:**
  - um único cenário pequeno;
  - baselines fracos (HPPO e uma variante sem aprendizado), sem DDPG/MADDPG;
  - sem seção de limitações.
- **Referências citadas para ler em seguida:**
  - Liu et al., IEEE JSAC 36(9), 2018 (energia com justiça);
  - Bai et al., "MA-HPPO for multi-UAV data collection", IEEE TWC 23(12), 2024;
  - Yin e Yu, IEEE IoT J. 9(4), 2022.

---

## 3. Outras frentes — lista original (lidas em 06/12/2026, ver seção 5)

| Frente | Fonte | Por que ler |
|---|---|---|
| MARL (DDPG, MADDPG) | [Variations in Multi-Agent Actor-Critic Frameworks for Joint Optimizations in UAV Swarm Networks (arXiv 2410.06627)](https://arxiv.org/pdf/2410.06627) | Revisão dos métodos ator-crítico multiagente em enxames |
| Planejamento de trajetória de enxames | [Toward Autonomous UAV Swarm Navigation: A Review of Trajectory Design Paradigms](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12473296/) | Revisão (2025) que trata o problema como mTSP |
| Recarga e rodízio | [Optimizing UAV Recharge Scheduling for Heterogeneous and Persistent Aerial Service (arXiv 2205.12656)](https://arxiv.org/pdf/2205.12656) | Serviço contínuo com o mínimo de drones |
| Drones reserva | [Hartuv et al., ICUAS 2020](https://u.cs.biu.ac.il/~agmon/HartuvICUAS20.pdf) | Mínimo de drones reserva e escala de substituição |
| Troca de bateria + roteamento | [Kamra et al., IEEE TASE 2018](https://act.usc.edu/publications/Kamra_TASE2018.pdf) | Escalonamento de troca e planejamento de rota juntos |
| Modelos de energia | [An Overview of Drone Energy Consumption Factors and Models (arXiv 2206.10775)](https://arxiv.org/pdf/2206.10775) | Base para escolher um modelo de energia de voo |

**Lacuna notada na busca:** nenhuma dessas fontes de recarga trata de manter a
**conectividade da rede** do enxame durante as trocas.

---

## 4. Prévia da relação com o T1/T2 (opinião, a discutir no passo 3)

- **Mesmo cenário de coleta:** os satélites do T2 coletando leituras dos
  sensores fazem o mesmo papel dos drones do artigo-base, que coletam de pontos
  IoT. Só que no T2 a rota é fixa e não há planejamento.
- **Lacuna de comunicação:** o artigo-base ignora a comunicação, e o MAHPPO-AM a
  despreza. No T2 medimos o rádio por nó (`results_pubsub.md`, seção de
  energia): nos nós do Core, 74–86% é tráfego de enlace (quase todo beacon periódico; número atualizado em 05/12). Só que a unidade é
  relativa, então ainda não dá para comparar com joules de voo.
- **Ganchos para rodízio de papéis:**
  - um PSPeer gasta cerca de 14% a mais de energia de rádio que os demais nós do
    Core;
  - as pontas do V voam cerca de 3× mais (25,9 km contra 8,1 km em 60 min) que
    os nós perto do centro de rotação.
- **Falha periódica de nó:** o T2 simula um nó do Core incomunicável por 1 s a
  cada 30 s, parecido com um drone que sai para trocar a bateria. A diferença é
  que lá o drone some de vez e não há reposição.

---

## 5. Fichas das demais fontes — lidas em 06/12/2026

Página = página do PDF. "Opinião" marca leitura nossa, não afirmação do texto.

### 5.1 Hartuv, Agmon, Kraus (ICUAS 2020) — drones reserva

- **Problema:** m locais com ≥ 1 drone sempre; n "homes" de recarga/troca; achar
  o **mínimo de drones reserva** e a escala de substituição, offline e online (p. 1, 3).
- **Método:** o esquema "próprio" (o substituído volta direto à home) basta para
  minimizar as reservas, O(m²) → O(m) (p. 4–5); NP-difícil mesmo com 1 reserva
  (p. 5–6); heurística Voronoi + bin packing BMIDP (p. 6).
- **Energia:** linear no tempo, "standard assumptions" (p. 3); troca de bateria
  instantânea: "we assume that battery exchange/refuel time is negligible in
  order to simplify the calculations" (p. 3, conferido no PDF). Sem comunicação.
- **Comunicação:** não trata. Na troca, os drones "exchange roles and names"
  (p. 3), sem passagem de estado nem enlace.
- **Validação:** distâncias sorteadas, 1000 iterações, m até 200; fator ≤ 1,6
  offline e ≤ 1,7 online contra um limitante inferior (p. 6–7).
- **Futuro declarado:** drones heterogêneos, cenários dinâmicos, solução exata,
  posicionamento de estações (p. 8).
- **Fraquezas (opinião):** sem geometria real nem voo; comparação com Park &
  Morrison em instâncias diferentes (p. 8).

### 5.2 Arribas, Cholvi, Mancuso (arXiv 2022; prévia no GLOBECOM 2021) — escala de recarga

- **Problema:** cobertura persistente de N locais com **uma estação** de recarga;
  minimizar a frota (p. 2–3). Motivação: drones como relés de comunicação (p. 1).
- **Método:** HORR, **ótimo** para distâncias iguais (Teoremas 1–2, p. 3–4);
  caso heterogêneo NP-difícil (p. 5); heurísticas HERR e PHERR (p. 6–8).
- **Energia:** tempo de voo máximo fixo e tempo de troca fixo (p. 2–3). Sem
  comunicação, sem diferença entre pairar e voar.
- **Comunicação:** só como motivação, "affects the service provided by the
  network of UAV" (p. 1); nunca medida.
- **Citável (conferido no PDF):** "the bottleneck in the adoption of UAVs no
  longer lays in architectural and protocol challenges and constraints, but
  rather in the limited energy" (p. 1).
- **Validação:** só análise numérica em MATLAB, N ≤ 15; PHERR a < 1,1 do
  limitante, contra 1,5 e 1,7 de trabalhos anteriores (p. 8–9).
- **Fraquezas (opinião):** motiva com rede e não mede rede; c = 5 min no texto e
  15 s na legenda da Fig. 4 (p. 7).

### 5.3 Bouček, Flídr (arXiv 2024) — planejador de troca de bateria

- **Problema:** decidir **quando interromper** a missão de cada UAV para trocar
  a bateria em estações (Droneport); não planeja a missão (p. 1–2).
- **Método:** A* sobre o progresso de todos os UAVs, minimizando o SoC
  consumido; replanejamento periódico centralizado (p. 3). Código aberto.
- **Energia:** distância L2, velocidade constante "for simplicity" e SoC linear
  no tempo (p. 2–3); recarga nas estações não modelada (p. 6).
- **Comunicação:** só MAVLink para a central; a missão fica **suspensa** durante
  a troca (p. 4); sem passagem de papel.
- **Validação:** 2 cenários (6 e 7 UAVs, PX4 SITL), uma execução cada, sem
  baseline; o A* não terminou em 5 h no 2º sem podar as ações (p. 4–5).
- **Futuro declarado:** trajetórias realistas, recarga, identificação online,
  replanejamento mais rápido (p. 6).
- **SoC mínimo:** 20% nos dois cenários (p. 4; conferido no PDF: "the minimum
  SoC ... was set to 20%").
- **Tempo de troca (para a H3):** no cenário do parque, cada troca bloqueia a
  estação por 3:00 (Tabela IV, p. 5; ex.: 4:55.66 → 7:55.6). Não conferi se
  inclui a janela de segurança.

### 5.4 Beigi, Rajabi, Aghakhani (arXiv 2022) — fatores e modelos de energia

- **Escopo:** revisão narrativa, multirrotores com LiPo, foco em entrega (p. 1, 5).
- **Fatores:** projeto, ambiente, dinâmica, operação; peso e payload pesam mais (p. 2).
- **Modelos citados:** D'Andrea 2014, Dorling 2016, Liu 2017, Tseng 2017,
  Stolaroff 2018, Kirschstein 2020; battery-aware 16–17% mais precisos (p. 7–10).
- **Comunicação:** citada em modelos de terceiros, **nunca quantificada** (p. 7,
  10, 12–13).
- **Citável:** "different energy models can produce very different routes, with
  several energy models resulting in energy infeasible drone routes" (p. 12).
- **Fraquezas (opinião):** sem critério de escolha de modelo; sem conclusão.

### 5.5 Muli, Park, Liu (arXiv 2022) — comparação de modelos de energia

- **Escopo:** compara 5 modelos de voo nivelado com dados reais do DJI Matrice
  100 (195 voos) e propõe um LSTM (p. 1–6).
- **Resultado (voo 276, Tab. 2, p. 8–9):** MAE de 21,77 W (D'Andrea) a 9,53 W
  (Tseng); LSTM 4,91 W. Os modelos físicos divergem ~2,3× entre si.
- **Comunicação:** só qualitativa: "minimal in contribution but not negligible"
  (p. 3), citando Çabuk et al. 2020; nos modelos, a eletrônica é uma constante.
- **Citável:** "a general consensus on the energy consumption model is yet to be
  reached" (p. 1).
- **Fraquezas (opinião):** um voo de teste, um drone; RMSE muito maior que MAE e
  MAE chamado de "mean square error" (p. 7).

### 5.6 Alam, Aarafat, Hossain (arXiv 2024) — revisão de MARL ator-crítico

- **Escopo:** revisão curta (6 p.) de MARL ator-crítico em redes de enxame;
  taxonomia pela rede neural interna (MLP, RNN, híbrida com atenção/GAT,
  Transformer) (p. 2). Quase tudo de 2023–2024.
- **Energia:** só como termo do objetivo dos trabalhos revistos (p. 1, 3, 4).
- **Comunicação:** central (roteamento, frequência, alcance limitado), mas o
  custo da sinalização não é quantificado; "the frequent transmission of pilot
  signals triggers a waste of resources" (p. 6).
- **Fraquezas (opinião):** sem protocolo de busca, 21 referências, várias dos
  próprios autores, sem comparação quantitativa.
- **Atenção:** a revisão 5.7 cita uma versão em *Drones* 2025 com outros autores
  (ref. [115]); não verifiquei qual é a versão de referência.

### 5.7 Arshid et al. (Sensors 2025) — revisão de trajetória de enxames

- **Escopo:** revisão PRISMA, 250 trabalhos incluídos (p. 3–5); problema como
  MTSP (p. 2, 9–10); taxonomia: algoritmos tradicionais, bio-inspirados, IA,
  híbridos (p. 10–29).
- **Energia:** sem modelo; coluna qualitativa Low/Moderate/High nas tabelas
  (p. 14, 20, 28). Energia de comunicação não tratada.
- **Comunicação:** qualitativa: o descentralizado é "more suitable for UAV
  swarms where the communication network is limited" (p. 6).
- **Futuro declarado:** eficiência energética, escalabilidade, falta de métrica
  padrão: "There is still no internationally recognised uniform metric for
  trajectory planning" (p. 37).
- **Fraquezas (opinião, com evidência):** várias citações não batem com a
  referência (ex.: [70] citado como estudo de enxame com bateria é sobre carro
  autônomo, p. 11 e 42); contagem PRISMA incoerente (p. 4–5). Conferir a fonte
  primária antes de citar algo por ela.

---

## 6. Passo 2 — Linha do tempo (rascunho)

Três frentes, em ordem de publicação das nossas fontes:

| Ano | Fonte | Frente | O que trouxe |
|---|---|---|---|
| 2020 | Hartuv et al. | Gestão de energia da frota | Mínimo de drones reserva para tarefa persistente |
| 2022 | Arribas et al. | Gestão de energia da frota | Escala de recarga ótima (caso homogêneo) |
| 2022 | Muli et al. | Modelo de energia | Modelos divergem ~2,3× em dados reais; LSTM |
| 2022 | Beigi et al. | Modelo de energia | Panorama dos fatores e modelos; rotas divergentes ou inviáveis |
| 2024 | Bouček, Flídr | Gestão de energia da frota | Planejador A* de trocas, testado em PX4 SITL |
| 2024 | Alam et al. | Planejamento por aprendizado | MARL ator-crítico em redes de enxame |
| 2025 | Qi et al. | Planejamento de rota | PSO melhorado com energia de distância, curva e subida |
| 2025 | Arshid et al. | Planejamento de rota (revisão) | Taxonomia de 250 trabalhos de trajetória |
| 2025 | Sun et al. | Planejamento por aprendizado | MARL que otimiza trajetória e rádio juntos |

Datas conferidas nos PDFs (06/12): Arribas 25/05/2022, Muli 30/05/2022, Beigi
jun/2022 (v2 18/07/2022), Bouček 01/07/2024, Arshid 19/09/2025, Sun 28/09/2025.
Sem data no PDF: Alam (2024) e Qi (2025) — conferir.

Leitura da evolução (opinião, a discutir):
- **Gestão de energia da frota (2020 → 2024):** de "quantos drones reserva" a
  "quando trocar a bateria". Sobe o realismo do teste (sorteio → MATLAB → SITL),
  mas a energia continua linear no tempo e ninguém olha a rede.
- **Modelo de energia (2022):** as duas fontes concordam que não há consenso e
  que a comunicação é "pequena, mas não desprezível", sem medir quanto.
- **Planejamento (2024 → 2025):** sai da meta-heurística centralizada e offline
  (Qi) para o aprendizado multiagente (Sun, Alam). A energia de propulsão fica
  detalhada; a de comunicação continua fora (Qi) ou desprezada (Sun).

---

## 7. Passo 3 — Lacunas e fraquezas de teste (rascunho)

Cada lacuna diz em que fontes foi procurada e o que se achou (páginas nas
seções 1, 2 e 5). "Não trata" = procurado no texto inteiro e não encontrado.

### 7.1 Lacunas de conteúdo (o que ninguém analisou)

| # | Lacuna | Evidência nas fontes |
|---|---|---|
| L1 | **Energia de comunicação não é medida.** | Qi: não trata. Sun: desprezada por ser "duas ordens de grandeza menor" que a de voo, afirmação citada, não medida. Muli: "minimal … but not negligible" (p. 3), sem número. Beigi: só em modelos de terceiros. Alam: sinalização como "waste of resources" (p. 6), sem número. Arshid: não trata. |
| L2 | **A rede durante a troca de bateria não é avaliada.** | Hartuv: os drones "exchange roles and names" (p. 3), sem passagem de estado. Arribas: motiva com drones relé (p. 1) e nunca mede conectividade. Bouček: a missão fica suspensa na troca (p. 4). |
| L3 | **A gestão da frota usa energia linear no tempo**, enquanto a literatura de modelos mostra que o modelo muda a rota. | Hartuv (p. 3), Arribas (p. 2–3), Bouček (p. 2–3): linear no tempo ou tempo de voo fixo. Beigi: modelos diferentes geram rotas inviáveis (p. 12). Muli: divergência de ~2,3× (p. 8–9). Ninguém testa a sensibilidade da escala ao modelo. |
| L4 | **O consumo é suposto igual para todos os drones.** Papel e posição na formação não entram. | Hartuv e Arribas: frota homogênea (heterogêneo só nas distâncias, em Arribas); Hartuv põe "heterogêneos" como trabalho futuro (p. 8). Qi: um só modelo de drone para todos. Nenhuma fonte trata papéis de rede (relé, nó com estado) gastando mais. |
| L5 | **Execução centralizada**, embora as revisões digam que o enxame pede descentralização. | Qi: centralizado e offline. Sun: agentes com estado global. Bouček: "mission control" central (p. 3). Arshid: descentralizado "more suitable … where the communication network is limited" (p. 6). Alam: treino distribuído "still requires further study" (p. 5). |
| L6 | **As frentes não conversam.** Quem planeja rota não recarrega, e quem recarrega não planeja rota. | Qi: sem recarga, troca nem replanejamento. Bouček: não planeja a missão (p. 1). Hartuv e Arribas: locais fixos, sem rota. |

### 7.2 Fraquezas de teste (fonte a fonte)

| Fonte | Escala | Repetições / baseline | Realismo | Problema notado |
|---|---|---|---|---|
| Hartuv 2020 | m ≤ 200 | 1000 sorteios; comparado a um limitante inferior | Distâncias sorteadas, sem geometria nem voo | Comparação com trabalho anterior em instâncias diferentes (p. 8) |
| Arribas 2022 | N ≤ 15 | 1000 realizações; médias de outros artigos, sem reimplementação | Só fórmulas (MATLAB) | c = 5 min no texto e 15 s na legenda (p. 7) |
| Muli 2022 | 1 drone | 1 voo de teste | Dados reais | MAE chamado de "mean square error" (p. 7) |
| Beigi 2022 | — | Nenhuma comparação própria | — | Sem critério de escolha nem conclusão |
| Bouček 2024 | 6–7 UAVs | 1 execução por cenário, sem baseline | PX4 SITL | A* não terminou em 5 h sem poda (p. 5); otimalidade sem prova da heurística |
| Alam 2024 | — | Sem protocolo de busca | — | 21 referências, várias dos próprios autores |
| Qi 2025 | 51 pontos | 10 execuções; PSO, GA, BFLPSO | Simulação estática | 113,5 s por execução; o resumo dá % de tempo de voo, não de energia |
| Sun 2025 | 3 UAVs, 9 usuários | 100 execuções; baselines fracos (sem MADDPG) | Um cenário pequeno | "Up to 25%" exagera a média; sem seção de limitações |
| Arshid 2025 | 250 trabalhos | PRISMA | — | Citações que não batem com a referência (p. 11 e 42); contagem PRISMA incoerente (p. 4–5) |

### 7.3 Fraquezas transversais

- **Sem métrica comum:** "There is still no internationally recognised uniform
  metric for trajectory planning" (Arshid, p. 37). Os percentuais de ganho de
  Qi e Sun não são comparáveis entre si.
- **Sem conjunto de dados padrão de energia:** Beigi chama de "ideal" (p. 10);
  Muli valida o LSTM num único conjunto (p. 11).
- **Cenários pequenos e uma execução:** Sun, Bouček e Muli testam um único
  cenário ou voo.

---

## 8. Passo 4 — Hipóteses (rascunho, para o autor decidir o foco)

Ponto de partida: L1, L2 e L4 (seção 7) são os pontos em que o T1/T2 já tem
dados preliminares. Os números abaixo são do T2 (`results_pubsub.md`, 60 min,
com falha); a energia de rádio do T2 está em **unidade relativa** (1 por pacote
enviado, 0,5 por recebido), não em joules.

### H1 — A comunicação não é desprezível num enxame que mantém rede (L1)

- **Enunciado:** num enxame que mantém roteamento por beacons, a energia de
  rádio deixa de ser "duas ordens de grandeza menor" que a de voo (premissa de
  Sun et al.), e o período do beacon é a principal alavanca para reduzi-la.
- **Indício no T2:** os beacons são 74–86% da energia de rádio de cada nó do
  Core (beacon a cada 0,2 s, levando a tabela de rotas).
- **Como testar:**
  1. converter pacotes em joules com um modelo de rádio (potência e taxa de um
     rádio real); **falta fonte** para esses valores, a buscar;
  2. comparar com a propulsão pelo modelo de Qi et al. (Tab. 1) ou um dos
     modelos comparados por Muli et al.;
  3. variar o período do beacon (0,2 → 0,5 → 1 s) e medir energia × MDR ×
     tempo de recuperação.
- **O que a refutaria:** a razão rádio/voo ficar perto de 1% mesmo com beacon a
  0,2 s. Nesse caso o resultado confirma a premissa de Sun com números, o que
  também é contribuição.

### H2 — O consumo depende do papel e da posição; rodiziar equilibra a bateria (L4)

- **Enunciado:** numa formação que gira, o gasto depende da posição (voo) e do
  papel na rede (rádio); rodiziar posições e papéis adia a primeira bateria
  esgotada, o que reduz o número de trocas (ligando com Hartuv e Arribas, que
  supõem consumo igual).
- **Indício no T2:** as pontas do V voam 25,9 km e os nós perto do centro 8,1 km
  em 60 min (≈ 3,2×); o PSPeer gasta ≈ 14% a mais no total (50041 contra 43920,
  unidade relativa).
- **Como testar:** trocar posições (ponta ↔ meio) e o papel de PSPeer a cada k
  voltas; medir a dispersão de energia entre nós, o instante da primeira
  bateria esgotada e o custo da troca de papel (MDR e atraso durante a troca).
- **O que a refutaria:** o custo da troca de papel (estado a transferir,
  mensagens perdidas) anular o ganho de equilíbrio.

### H3 — Troca planejada mantém a rede; saída sem aviso não (L2)

- **Enunciado:** tratar a troca de bateria como "falha planejada": se o reserva
  entra no lugar e recebe o estado antes de o drone sair, o MDR fica perto do
  caso sem falha; uma saída sem aviso derruba o MDR e exige reconstruir rotas.
- **Indício no T2:** com 1 s de falha a cada 30 s, o MDR cai de 100% para
  98,61% e as rotas se refazem em 0,19 s; as perdas se concentram em
  publicações do Core durante a falha.
- **Como testar:** estender a falha do T2 para uma saída de T segundos com um
  reserva chegando; comparar (a) sem aviso, (b) com aviso e passagem de estado;
  medir MDR, recuperação e assinaturas perdidas.
- **O que a refutaria:** a diferença entre (a) e (b) ser desprezível, ou seja, o
  roteamento já absorver a troca sozinho.

### H4 (secundária) — Energia linear no tempo erra a escala de troca (L3)

- **Enunciado:** quando os drones voam distâncias diferentes, uma escala
  calculada com energia linear no tempo (Hartuv, Arribas, Bouček) fica inviável
  ou folgada demais frente a um modelo de propulsão.
- **Como testar:** só análise: aplicar o modelo de Qi às distâncias do T2
  (ponta × centro) e comparar o instante de troca com o do modelo linear.
- **Limite:** depende de transpor um modelo de hexacóptero (Qi) para o nosso
  cenário; seria uma estimativa, não medição.

### Escopo sugerido (opinião)

- **Núcleo:** H1 + H2. Usam dados que já temos e respondem às lacunas que
  nenhuma das 9 fontes cobre (energia de comunicação e consumo por papel).
- **Extensão:** H3, se der tempo (exige mudar a simulação).
- **Discussão:** H4, só como argumento, sem experimento.

### Decisão do autor (06/12/2026)

- **Foco: H3 + H1.** H3 responde direto ao texto do tema ("while other drones
  maintain uninterrupted network connectivity", que nenhuma fonte de recarga
  verifica); H1 responde à "power allocation" do parágrafo de MARL e à
  premissa de Sun de que a comunicação é desprezível.
- H2 fica como complemento (indício na discussão); H4 só como argumento.
- Pendências: fonte para o modelo de rádio (H1); esqueleto do artigo em inglês.
- Esqueleto do artigo em inglês: `docs/artigo_esqueleto.md` (draft 2, revisado
  pelo agy em 06/12/2026).

---

## 9. Fontes de rádio (busca de 06/12/2026, fora das 9 iniciais)

Necessidade criada por nós (H1), não pelo texto do tema. Valores conferidos no
texto dos PDFs (extraídos com `pdftotext`).

| Fonte | O que dá | Acesso |
|---|---|---|
| Gao, N.; Zeng, Y.; Wang, J.; Wu, D.; Zhang, C.; Song, Q.; Qian, J.; Jin, S. "Energy Model for UAV Communications: Experimental Validation and Model Generalization". arXiv:2005.01305 (4 maio 2020) | **Medição** num quadrotor real: potência de comunicação "around 0.8 W, which is much lower than the power consumption when flight in the air (several hundreds of watts)"; por isso os autores a ignoram (seção de experimentos). Valida o modelo de propulsão de Zeng com ~12.000 pontos de potência × velocidade. | Aberto |
| Zeng, Y.; Xu, J.; Zhang, R. "Energy Minimization for Wireless Communication with Rotary-Wing UAV". arXiv:1804.02238 (6 abr. 2018; publicado na IEEE TWC 2019 — **não conferi** volume/páginas) | Modelo de propulsão de multirrotor P(V), com pairar P_h = P0 + Pi; comunicação como **constante assumida** P_c = 50 W na simulação (seção de resultados numéricos). "the UAV propulsion power is usually much higher than the communication related power" (Introdução). | Aberto |
| Cunha, D. O.; Costa, L. H. M. K.; Duarte, O. C. M. B. "On the Limits of Power Saving Techniques for Ad Hoc Networks". Relatório técnico GTA/UFRJ (CCD05b) — **não conferi** onde foi publicado | Tabela 2: aproximação das medições de Feeney & Nilsson para 802.11b a 11 Mbps: **sleep 0,050 W, idle 0,740 W, Rx 0,900 W, Tx 1,350 W**. Destaca que o custo ocioso é alto em modo ad hoc. | Aberto |
| Feeney, L. M.; Nilsson, M. "Investigating the energy consumption of a wireless network interface in an ad hoc networking environment". IEEE INFOCOM 2001, pp. 1548–1557 | Fonte primária das medições (modelo linear por pacote: energia = m·tamanho + b, para envio/recepção broadcast e ponto a ponto). | **Pago** (só citado via Cunha et al.) |

### Estimativa rápida (opinião; cota superior, sem simulação)

- Rádio 802.11b no pior caso (transmitindo 100% do tempo): 1,35 W; no caso
  típico de enlace ad hoc, perto do ocioso: ~0,74–0,9 W.
- Propulsão: "several hundreds of watts" (Gao, quadrotor medido); 429,87 W a
  15 m/s (Qi, hexacóptero, Tab. 1).
- Razão rádio/voo ≈ 1,35 / 300 ≈ 0,45% no pior caso → **abaixo de 1%**.
- Consequência para H1: com rádio da classe 802.11, H1 tende a ser **refutada**
  (confirma a premissa de Sun). O período do beacon pesa pouco, porque o
  ocioso domina o rádio.
- Ressalvas: (1) num drone pequeno (dezenas de W de propulsão) a razão sobe
  para alguns %; (2) a literatura vai de 0,8 W medido (Gao) a 50 W assumido
  (Zeng, rádio tipo estação-base) — a conclusão depende da classe de rádio.

### Decisão do autor (06/12/2026): opção 1

- H1 vira **cota superior** com as fontes da seção 9: rádio 802.11 ≤ 1,35 W
  contra centenas de W de voo → razão < 1% → H1 refutada para essa classe de
  rádio (confirma a premissa de Sun com números). Sem mudar a simulação.
- O peso experimental do artigo fica na H3. Esqueleto atualizado (draft 3).

### H3 detalhada (06/12/2026)

- Desenho completo no esqueleto, §5.1 (draft 4). Testa só (b) saída sem aviso
  × (a) sem saída; (b2) e (b') decompõem topologia × estado; (c) troca
  planejada vira conta de custo (bytes de estado, reservas).
- Antes de rodar, o código precisa: seguidores voltarem ao plano quando o pai
  some (hoje param no lugar após 1 s); nó ausente sair do slot e parar de
  assinar/publicar; agenda de saídas únicas (nó, início, T_away, modo).

---

## 10. Passo 1 do reenquadramento: planejamento de trocas com conectividade (busca de 06/12/2026)

Busca na web por trabalhos que já tratam conectividade durante trocas de bateria
(fora das 9 fontes). Lidos por extração de texto.

| Fonte | O que faz | Limite (o que deixa aberto) |
|---|---|---|
| Sanchez-Aguero, V.; Valera, F.; Vidal, I.; Tipantuña, C.; Hesselbach, X. "Energy-Aware Management in Multi-UAV Deployments: Modelling and Strategies". *Sensors* 20(10), 2791 (2020). DOI 10.3390/s20102791. Aberto (PMC7284756) | **Planeja trocas pensando na conectividade**: rede aérea multi-salto com UAV "backbone" ligado à estação; o drone substituído volta à estação "while another one comes back in its place"; heurística BETA ordena as trocas pela **centralidade de intermediação** (betweenness) de cada UAV. Simulador por eventos em Matlab; métrica = % de usuários em solo conectados. | Implantação **estática** (regiões fixas); conectividade medida só no grafo; supõe que a convergência do roteamento é desprezível ("under normal circumstances, the convergence time is negligible"); os autores dizem que o objetivo "is not to achieve accurate results" e que tirar as simplificações "opens interesting future work". |
| Shinkuma, R.; Mandayam, N. B. "Design of Ad Hoc Wireless Mesh Networks Formed by Unmanned Aerial Vehicles with Advanced Mechanical Automation". arXiv:1804.07428 (2018) | Malha de UAVs com AP separável e troca automática de bateria; heurísticas de escalonamento comparadas ao ótimo; métrica = n.º de UAVs para manter a conectividade. | PDF do arXiv tem só 3 páginas (versão curta); não li a versão completa. |
| Yen, I-L. et al. "A Distributed Energy Relay Framework for Sustainable Drone Missions". arXiv:2610.18772 (out. 2026) | Logística de energia: drones "porter" levam baterias em revezamento até a missão. | Não trata conectividade da rede de dados; fora do foco. |

**Consequência para a lacuna L2 (refinada):** planejar trocas olhando a
conectividade **já existe** (Sanchez-Aguero 2020). O que continua aberto:
1. formação **em movimento** (o momento da troca depende da rotação e dos
   acoplamentos), não regiões fixas;
2. efeitos **no nível das mensagens** (mensagens em trânsito, estado
   replicado, sincronização), que eles supõem desprezíveis;
3. juntar isso ao planejamento da **ida à estação** (energia de voo, tipo Qi).

Centralidade de intermediação no nosso V (caminho de 9 nós): posição i → (i−1)(9−i):
C1 = 16; C2, C6 = 15; C3, C7 = 12; C4, C8 = 7; C5, C9 = 0 (pontas).

---

## Apêndice A. Desenho detalhado da H3 (draft 4 do esqueleto, guardado aqui em 06/12/2026)

O esqueleto (draft 5) deixou o T2 enxuto; o desenho completo, com estado por papel
e restrições do código, fica aqui para quando formos implementar.

### H3 — Unannounced departures lose messages; we measure how many, why, and what a planned swap must carry

**Tested statement (draft 4b).** In a tree-shaped swarm network, a battery swap
in which the depleted UAV simply leaves its slot for a realistic absence time
(condition b) loses clearly more messages than having no departure
(condition a), and the loss grows with the absence time. Conditions b2 and b'
decompose the loss into **topology** (partition) and **state** (what the node
held). The planned swap (c) is **not tested**: it is a cost account (state to
transfer, spares), because in our simulation a spare already in place keeps the
channel up by construction.

> Layer note: the loss is not "the routing layer failing". Routing buffers keep
> unicast messages until a route returns; what loses messages is the partition
> combined with Pub/Sub synchronization sent once, without retransmission or
> resynchronization when a node comes back.

#### A.1 Swap model and absence time

- A depleted UAV leaves its slot, flies to a ground station, swaps the battery
  and returns. Absence: T_away = 2·d/v + T_swap.
- **Station position (assumption, opinion):** on the ground at the rotation
  center. The farthest slot is 68.6 m away horizontally and the Core flies at
  10 m, so d ≈ 69.4 m; at 15 m/s the round trip is ≈ 9.2 s.
- **T_swap from the sources:** Hartuv assumes it away: "we assume that battery
  exchange/refuel time is negligible in order to simplify the calculations"
  (p. 3; checked in the PDF). In Bouček's park scenario each replacement blocks
  a station for 3:00 (Table IV; whether this includes their safety window is
  **TODO**). Arribas' c is not used (5 min in the text vs. 15 s in the Fig. 4
  caption, p. 7).
- **Values to test:** T_away ∈ {10 s, 60 s, 190 s} (fast swap; intermediate;
  Bouček-like). The current outage is 1 s.

#### A.2 What each node holds (state at risk), from our implementation

All Core nodes hold **client state** (own subscriptions and read lists) and
**two buffers**: routing (messages waiting for a route) and Pub/Sub (requests
waiting for a route).

| Role (nodes) | Extra state | Effect of its absence |
|---|---|---|
| Apex, Pub/Sub peer (C1) | Copy of topic queues and subscriptions; **home** of its clients (C2, C6); recent replies to satellites | Splits the V into two wings (C2–C6 gap 32.8 m > 30 m range). C2 and C6 lose their home peer: pushes to them stop (C4/C8 do not take over, since home assignments are not replicated) until they subscribe again to that topic, which makes a reachable peer the new home |
| Wing peer (C4, C8) | Same as C1; home of C3, C5 / C7, C9 | Cuts off the tip (40 m gap). Satellites still dock at the isolated tip, but their requests find no peer within the 2 s contact → satellite deliveries also hit |
| Inner relay (C2, C3, C6, C7) | — | Cuts off the outer part of its wing (40 m gap) |
| Wing tip (C5, C9) | Satellite tether (direct route to the docked satellite) | Does not partition the Core; satellites should wait and dock at the **other** tip later → expected: mostly extra latency, not loss (to confirm in the runs) |

On return:
- the peer copy is **out of sync** for whatever was synchronized during the
  absence (sync is sent once, no anti-entropy), and stays so;
- in b2 (reboot) the peer copy, client state, home assignments and buffers
  start empty.

#### A.3 Implementation constraints found in the code (must be fixed first)

- **Formation:** a follower that stops hearing its formation parent for more
  than 1 s holds its position. A long absence would therefore freeze the
  absent node's subtree while the rest keeps rotating, so we would measure a
  formation collapse, not a swap. Needed: followers fall back to the shared
  flight plan (their planned slot) when the parent is silent.
- **Absent node:** it must leave its slot physically and **stop generating**
  subscriptions and publications while away; today a node with its radio down
  keeps creating them, and they enter the ground truth.
- **Schedule:** generalize the periodic outage into single events
  (node, start, T_away, mode); recovery measurement reused.

#### A.4 Conditions

| Code | Condition | Role in the test |
|---|---|---|
| (a) | No departure | Baseline (same seed) |
| (b) | Unannounced departure, memory kept | **Main comparison** with (a) |
| (b2) | Unannounced departure, reboot (state lost) | Decomposition: state |
| (b') | Announced departure, no spare: buffers flushed to a neighbor; a departing **peer's** clients re-home to another peer before it leaves | Decomposition: how much an announcement saves. When C4/C8 leave, the tip stays isolated anyway |
| (c) | Planned swap with a spare | **Cost account only**: bytes of state to hand over (serialized structures above), messages, spares needed |

#### A.5 Metrics

- **Primary:** per-pair delivery ratio of the messages created inside the
  absence window [start, start + T_away + recovery] (not diluted by the whole
  run).
- Secondary: MDR; latency increase; split by subscriber type (Core /
  satellite); partition duration; recovery time after the return; duplicates
  and re-subscriptions (b2); state bytes (c); spares needed for (c) — link to
  Hartuv and Arribas, who count spares but ignore the network.

#### A.6 Decision rule

- Paired comparison: the same seed with and without the departure; ≥ 5 seeds.
- Threshold: a drop of **more than 1 percentage point** in the primary metric
  (a seed-to-seed spread is not usable: without departures delivery is ~100%
  in every seed).
- Verdict **per role**:
  - supported for a role if (b) drops > 1 p.p. for T_away ≥ 60 s **and** the drop
    grows from 60 s to 190 s;
  - refuted for a role if (b) drops ≤ 1 p.p. at every T_away;
  - otherwise "inconclusive" for that role, reported as such.
- H3 holds overall if it is supported for the apex and the inner/peer roles.
  The tip is expected to show latency rather than loss.

#### A.7 Experiment size and order (opinion)

- 4 roles × 3 T_away × 3 tested modes ((b), (b2), (b')) × 5 seeds + baselines
  ≈ 200 runs of 20 min (machine memory: sequential); (c) is computed, not run.
- Order: fix the constraints of §5.1.3 → (a)+(b) → (b2) → (b') → (c) account.
- Possible design finding (opinion): a resynchronization on return
  (anti-entropy for the peer copy and the home assignments) might remove most
  of the state part of the loss — a cheap alternative to a spare.

---

## 11. Passo 3 — Aplicação analítica ao cenário (06/12/2026)

Cálculos sem simulação (script de rascunho no scratchpad, `energy_case.py`).
Geometria e rotação do nosso V (`src/scenario.py`, `src/config.py`);
modelos e parâmetros das fontes, conferidos no texto dos PDFs.

### 11.1 Potência de voo por posição (formato do modelo de Zeng)

Zeng et al., Eq. (6) e Tabela I (drone de W = 100 N ≈ 10 kg): P0 = 580,65 W,
Pi = 790,67 W, pairar = 1371,3 W; potência mínima a 21,5 m/s. Velocidade de
cada nó = ω·raio (1 volta/60 s).

| Nó | Raio | Velocidade | P (Zeng) | vs. pairar |
|---|---|---|---|---|
| C2, C6 | 21,6 m | 2,26 m/s | 1352 W | −1,4% |
| C1 | 25,5 m | 2,67 m/s | 1345 W | −1,9% |
| C3, C7 | 32,9 m | 3,44 m/s | 1328 W | −3,1% |
| C4, C8 | 50,0 m | 5,23 m/s | 1277 W | −6,9% |
| C5, C9 (pontas) | 68,6 m | 7,19 m/s | 1208 W | −11,9% |

- **Leitura:** no modelo, voar devagar gasta **menos** que pairar; as pontas
  voam 3,2× mais distância que C2/C6 e gastam ~11% **menos** potência que
  eles (~12% menos que pairar). Distância não é energia num multirrotor → reforça L3 e corrige a
  leitura ingênua da H2 (que usava distância).
- **Ressalva (corrigida 06/12):** Gao et al. ajustaram o MESMO modelo aos
  dados do quadrotor deles ("the measured result matches quite well with the
  theoretical model curve"); com os parâmetros ajustados, a curva "first
  increases then decreases, and then increases" (texto da Fig. 8). Ou seja, a
  tendência em baixa velocidade depende dos parâmetros do drone; outro drone
  pode não ter a queda a 2–7 m/s. (Leitura anterior, errada: "o drone real
  desvia do modelo".) Velocidades da subida só na Fig. 8 (não lida). Os % acima são do
  modelo, não medidos. E os valores absolutos são de um drone de ~10 kg; uso
  só o **formato**.

### 11.2 Autonomia e trocas (drone de Gao, um só drone para ser coerente)

- Drone medido por Gao: quadrotor de 1,64 kg + bateria de 1,36 kg; bateria de
  10.000 mAh, 6 células (3,5–4,2 V por célula; Tab. I e II). Energia nominal
  estimada com 3,7 V/célula: ≈ 799 kJ (**estimativa nossa**; o artigo não dá
  a tensão nominal).
- Potência: "several hundreds of watts" (Gao) → faixa 300–500 W (**suposição**).
- Usável: 80% (SoC mínimo de 20%, como em Bouček).
- Autonomia útil: **21 a 36 min** → 1,7 a 2,8 trocas por nó por hora.

### 11.3 Exposição à partição sem reserva

- Estação no centro, 10 m abaixo; 15 m/s constantes (velocidade do simulador,
  sem aceleração nem limite de subida).
- Os 7 nós que não são ponta partem o V quando saem (centralidade > 0); ida e
  volta de 3,2–6,8 s (pontas: 9,2 s).
- T_away = ida e volta + tempo de troca c; cada nó troca 1 vez por ciclo f + c.
- Potência igual para todos (simplificação). Soma por hora (pode sobrepor):

| Potência | c = 0 s | c = 60 s | c = 180 s |
|---|---|---|---|
| 300 W (36 min) | 0,9 min/h | 12,4 min/h | 33,6 min/h |
| 500 W (21 min) | 1,5 min/h | 20,3 min/h | 53,2 min/h |

- Correção após revisão do agy: a 1ª versão usava 9,2 s (distância das pontas)
  para todos e ciclo f em vez de f + c → superestimava.

### 11.4 Reservas necessárias (Arribas, HORR)

M = N + ⌈(c + 2g)/(f − 2g) · N⌉, com N = 9, g = 4,6 s (nó mais longe, conservador):
- **1 reserva** (frota de 10) em todos os casos, exceto c = 180 s com 500 W
  → **2 reservas** (frota de 11).
- Ressalvas:
  - HORR supõe f e g iguais para todos; aqui variam por posição.
  - Intervalo entre trocas x = (f − 2g)/N: 236 s (300 W), 141 s (500 W). Com
    estação de uma baia bloqueada 3 min por troca (Bouček), 500 W com
    c = 180 s precisa de ≥ 2 baias; só reservas não bastam.
  - O reserva só elimina a partição se chegar antes de o nó sair e assumir o
    estado de roteamento (e, nos PSPeers C1, C4, C8, o de Pub/Sub), não só a
    posição.

### 11.5 Quem deve ter prioridade (centralidade de intermediação no V)

C1 = 16; C2, C6 = 15; C3, C7 = 12; C4, C8 = 7; C5, C9 = 0.

- É a centralidade **sem pesos** do Core (critério do BETA, Sanchez-Aguero);
  ignora o tráfego dos satélites (nas pontas) e dos PSPeers (C1, C4, C8), que
  o objetivo do §5.1 do esqueleto inclui.
- Pelo formato de Zeng, os 3 mais centrais (C1, C2, C6) são também os que mais
  gastam (C2/C6 um pouco acima de C1) → esgotam primeiro e partem a rede ao
  sair. Vale só se o drone tiver o trecho decrescente da curva a 2–7 m/s
  (ressalva de Gao, 11.1).
- **Opinião:** em outra geometria a ordem por bateria e a por betweenness
  podem conflitar; é aí que um planejador conjunto faz diferença.

### 11.6 Resultados para o artigo (resumo)

1. Sem reserva, as trocas partem o V de ~1 a ~53 min por hora, conforme a
   potência e o tempo de troca (troca instantânea: 1,5–2,6% do tempo).
2. Com 1 reserva (2 no pior caso) e baias suficientes, a troca planejada pode
   cobrir todas as saídas.
3. Distância ≠ energia: as pontas, que mais voam, gastam menos (modelo).
4. Prioridade da reserva: C1, C2, C6 (mais centrais e, no modelo, os que mais
   gastam).
