# Article skeleton (leitmotiv D) — draft 6 (light overview)

> **Change of course (2026-12-07, professor, by audio):** fewer sources (2–3
> overview papers), no paid references, no heavy algorithm papers (bee
> foraging out), do not expand the topic. Focus: **real-time cooperation among
> UAVs to decide who flies which path**, as a general, theoretical and
> conceptual overview with **taxonomy / classification**. Not a master's
> thesis. The T2 scenario stays as a case study.
> Previous version (draft 5, replacement planning) archived in
> `docs/arquivo/artigo_esqueleto_v5.md`; its details stay in the notes.
>
> **Update (2026-12-12):** the professor's point was to be careful not to
> expand the topic, not to drop the starting paper. Qi et al. 2025 returns as
> source [4], the starting paper, treated at overview level like the others
> (no results tables, no algorithm details). The full text in
> `docs/artigo.md` is now the reference; this skeleton is not rewritten.

**Working title (to choose):**
- "Who Flies Where? A Taxonomy of Cooperative, Energy-Aware Path Planning for UAV Swarms" (preferred)
- "Cooperative Path Planning and Energy Models in UAV Swarms: A Conceptual Overview"

**Sources (4, open access: three overview papers + the starting paper):**
- [1] Beigi, Rajabi, Aghakhani 2022 — overview of energy consumption factors
  and models (arXiv:2206.10775).
- [2] Alam, Aarafat, Hossain 2024 — short survey of multi-agent actor-critic
  (MARL) frameworks in UAV swarm networks (arXiv:2410.06627).
- [3] Arshid et al. 2025 — PRISMA review of swarm trajectory design
  (Sensors 25(18):5877).
- [4] Qi et al. 2025 — starting paper of the topic: multi-UAV path planning
  with a component energy model (Scientific Reports 15:14755). Added
  2026-12-12; not an overview paper, used as the anchor example.

Page numbers below = PDF pages, checked with `pdftotext`.

**Structure:** chronological overview → classification → gaps → directions,
with the T2 swarm placed in the classification.

---

## Abstract (write last)
- Context: a UAV swarm must decide, often in real time, which UAV flies which
  path, under limited battery.
- What we do: a conceptual overview of three surveys (2022–2025), organized as
  a taxonomy along four questions: who decides, when, how, and with which
  energy model.
- Finding: the trajectory-design survey we review treats energy
  qualitatively, and, according to the energy survey, most planning work uses
  the simplest energy model class (linear in time or distance).
- Case study: a rotating V-shaped swarm classified in the taxonomy; battery
  replacement as an example of a cooperative "who goes where" decision.

---

## 1. Introduction
- Problem: cooperation in a swarm means deciding who visits which target and
  along which path, and doing it while the mission runs. Arshid: each UAV must
  "make real-time decisions while cooperating with other UAVs" [3, p. 31].
- Energy is the limit: models are many and simple ones dominate [1, pp. 5, 12]
  (classes in §3.4 of this paper).
- Questions:
  - **Q1:** how does the literature classify cooperative path planning in UAV
    swarms (who decides, when, how)?
  - **Q2:** how are energy models classified, and which class does planning
    work use?
  - **Q3:** where does a concrete swarm (our case study) fit?
- Contributions: a compact taxonomy built from three surveys; a short list of
  gaps; a worked classification of a case-study swarm.

## 2. Chronological overview (one paragraph per source)
- **2022 — Beigi et al. [1]:** narrative overview of what makes a drone spend
  energy (factors) and of the energy models used in the literature, grouped
  by application domain; most of the studies it covers are on delivery
  [1, p. 11].
- **2024 — Alam et al. [2]:** short survey of multi-agent actor-critic
  learning in UAV swarm networks; organizes works by the neural network inside
  the actor and critic.
- **2025 — Arshid et al. [3]:** systematic (PRISMA) review of 250 trajectory
  design works; treats the swarm problem as a multiple travelling salesman
  problem (MTSP).
- Reading (opinion, limited to these three surveys): they move from "how
  much energy does a drone spend" (2022) to "how do many drones learn to
  decide together" (2024) to "a map of trajectory design paradigms" (2025).

## 3. Taxonomy (core of the paper)

### 3.1 Who decides — centralized vs. decentralized [3, pp. 5–6]
- Centralized: a ground station or server decides and sends each UAV its plan.
- Decentralized: each UAV decides with local information and messages from
  neighbors; no single point of failure.
- Arshid: decentralized is "more suitable for UAV swarms where the
  communication network is limited or uncertain" [3, p. 6].
- Decision levels: local vs. collective [3, p. 31].

### 3.2 When — offline vs. online vs. hybrid [3, pp. 31–32]
- Offline: pre-computed plans or pre-trained policies; cheap; suits
  predictable missions.
- Online: decide in real time from current observations and shared
  information; adaptive, but needs computation and a robust network.
- Hybrid: learn offline, refine online (trend noted by Arshid).
- MARL view: centralized training with decentralized execution [2, p. 5].

### 3.3 How — problem formulation and method families
- Formulation: assigning targets and routes to several UAVs = MTSP
  [3, pp. 2, 9].
- Families [3, pp. 10–30]: traditional (graph search such as Dijkstra, A*;
  geometric paths such as Dubins), bio-inspired (PSO, GA, ant/bee colonies),
  AI-based (reinforcement and imitation learning), hybrid.
- Inside AI-based, MARL actor-critic by network type [2, pp. 2–4]: MLP, RNN,
  hybrid (e.g., attention, graph or CNN layers), Transformer.

### 3.4 With which energy model [1]
- Factors: drone design, environment, drone dynamics, delivery operations
  [1, pp. 2–5].
- Model classes (our grouping of Beigi's text):
  1. **Linear** — energy linear in time or distance ("the majority of the
     research", [1, p. 12]); often only an endurance or range limit.
  2. **Physics / component models** — forces of flight, separate phases
     (take-off, hover, cruise) [1, p. 10].
  3. **Data-driven** — regression on field measurements (e.g., a nine-term
     model with speed, acceleration, payload, wind) [1, p. 10].
- Why the class matters: "different energy models can produce very different
  routes" [1, p. 12].

### 3.5 Summary table (figure for the slides)
| Axis | Options | Source |
|---|---|---|
| Who decides | centralized / decentralized | [3] |
| When | offline / online / hybrid | [3], [2] |
| How | traditional / bio-inspired / AI (MARL) / hybrid | [3], [2] |
| Energy model | linear / physics-based / data-driven | [1] |

## 4. Gaps (2–3, light)
- **G1 Energy is qualitative in the trajectory-design survey:** Arshid rates
  energy as Low/Moderate/High [3, pp. 14, 20, 28]; according to Beigi, most
  planning work uses the simplest class [1, p. 12].
- **G2 Communication energy is not part of the planning picture:** Beigi
  treats communication inside application domains (e.g., UAV-enabled
  multicasting, pp. 9–10), not as a consumption factor (§2 of [1]); Alam notes
  that frequent pilot signals for channel estimation cause "a waste of
  resources and delays in communication" [2, p. 6], without numbers. Neither
  quantifies the cost of the messages UAVs exchange to cooperate.
- **G3 No common metric:** "There is still no internationally recognised
  uniform metric for trajectory planning" [3, p. 37].

## 5. Case study: classifying the T2 swarm
- Scenario (one paragraph): 9 Core UAVs in a rotating V (one turn per 60 s,
  20 m spacing, 30 m range), 4 satellites, 12 ground sensors; multi-hop
  routing and publish/subscribe.
- Classification:
  - who decides: decentralized — the apex follows a fixed plan and each
    other Core UAV follows its parent's beacon; satellites fly fixed radial
    axes and use beacons only to dock;
  - when: paths are fixed offline (a rotation plan); only packet routing
    adapts online (routes rebuilt from neighbor beacons);
  - how: no path-planning algorithm — a fixed kinematic rule, outside the
    method families of §3.3 (opinion: the closest is "traditional");
    packet routing is a separate layer, not path planning;
  - energy model: T2 measures distance and time in motion per UAV and packets
    sent/received per node → supports class 1 (linear in distance or time);
    with constant speed per UAV, a simple class-2 estimate is possible, but no
    flight model is implemented.
- What the energy class changes (light): by distance the wing tips spend ~3.2×
  more than the UAVs near the center; a class-2 model (speed-dependent power)
  can change that ranking — one sentence, details in notes §11.
- **Example of a cooperative "who goes where" decision (option A):** battery
  replacement — which UAV leaves the formation, when, and by which path, so the
  network stays connected. One paragraph, as a direction, not analyzed.

## 6. Directions and conclusion
- Directions: online, decentralized planning with a class-2 or class-3 energy
  model; battery replacement as part of cooperative planning; a common metric.
- Conclusion: three short answers to Q1–Q3.

## References
1. Beigi, P.; Rajabi, M. S.; Aghakhani, S. "An Overview of Drone Energy
   Consumption Factors and Models". arXiv:2206.10775 (2022).
2. Alam, M. M.; Aarafat, M. Y.; Hossain, T. "Variations in Multi-Agent
   Actor-Critic Frameworks for Joint Optimizations in UAV Swarm Networks:
   Recent Evolution, Challenges, and Directions". arXiv:2410.06627 (2024).
3. Arshid, K.; Krayani, A.; Marcenaro, L.; Gomez, D. M.; Regazzoni, C. "Toward
   Autonomous UAV Swarm Navigation: A Review of Trajectory Design Paradigms".
   Sensors 25(18), 5877 (2025). DOI 10.3390/s25185877.

## Slides (later) — one line per section
Title → Problem (who flies where, in real time) → 3 sources on a timeline →
Taxonomy table → Energy model classes → Gaps → T2 classified → Battery swap as
example → Conclusion.
