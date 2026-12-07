# Article skeleton (leitmotiv D) — draft 5

> Working notes in English for the article and, later, the slides. Each section
> lists **purpose**, **content** (bullets, not prose) and **evidence** (source and
> page, as recorded in `docs/notas_artigo.md`). **TODO** = still needs a source,
> a check or a measurement. **(opinion)** = our reading, not a claim from a
> source. History: draft 2 (agy review), draft 3 (H1 as a bound), draft 4 (H3
> detailed; now archived in the notes, Appendix A), **draft 5 (2026-12-06):
> reframed as connectivity-aware replacement planning for a moving swarm,
> grounded in the literature; our simulation (T2) kept lean.**

**Framing (decided 2026-12-06):** the article stays inside the topic "Global
Path Planning and energy management strategies for swarm of UAVs" through its
third family, rotational scheduling / battery swapping "while other drones
maintain uninterrupted network connectivity". The proposal is a **planning**
problem: which UAV leaves, when, and how it reaches the station, so that the
swarm network stays usable. Our own simulation is only the case study.

**Working title (to choose later):**
- "Connectivity-Aware Battery Replacement Planning for Moving UAV Swarms: A Review and a Proposal"
- "Keeping the Swarm Connected While It Recharges: Gaps in Energy Management for UAV Swarms"

**Sources:**
- Reviewed core: the 9 open-access sources (notes, list items 1–9).
- Connectivity-aware replacement (notes §10): Sanchez-Aguero et al. 2020;
  Shinkuma & Mandayam 2018.
- Energy and radio models (notes §9): Zeng et al. and Gao et al. (flight
  energy model, used in §5.1 and §6, and the H1 bound); Cunha et al.
  (summarizing Feeney & Nilsson, paid; radio power for the H1 bound).
- Paid items 10–12 of the original list: out of scope.

**Hypothesis labels** follow the notes: H3 = network continuity during swaps
(main), H1 = communication energy (bound), H2 = role/position consumption
(supporting). Renumber only in the final text.

---

## Abstract (write last)

- Context: energy management of UAV swarms combines path planning, energy
  models and battery replacement planning.
- What we did: chronological review (2018–2025) of path planning, energy models
  and replacement planning.
- Findings: (i) replacement planning has moved from "how many spares" to "when
  to swap", and one line already schedules swaps by network importance
  (betweenness) — but only for **static** deployments and at **graph** level;
  (ii) communication energy is not measured in the reviewed works, and a bound
  shows it stays below ~1% of propulsion for an 802.11-class radio on a drone
  of a few hundred watts.
- Proposal: connectivity-aware replacement planning for a **moving** formation,
  evaluated at **message** level; case study: a rotating V-shaped swarm.

---

## 1. Introduction

**Purpose:** frame the problem and state the questions.

- Battery is the bottleneck: "the bottleneck in the adoption of UAVs no longer
  lays in architectural and protocol challenges and constraints, but rather in
  the limited energy" (Arribas et al. 2022, p. 1).
- Recharging takes a UAV out of the network: "the need to recharge a UAV (or
  change its battery) affects the service provided by the network of UAV"
  (Arribas, p. 1).
- Three families of energy management: multi-agent RL, swarm-intelligence
  metaheuristics, rotational scheduling / battery swapping (supported by the
  primary sources of §3).
- Questions:
  - **RQ-A (main):** how should battery replacements be planned in a **moving**
    swarm so that its network keeps working, and what does a departure cost at
    message level?
  - **RQ-B:** is communication energy relevant to the energy budget? (answered
    by a bound)
- Contributions: chronological map; refined gaps; a planning formulation with
  an evaluation design; a sourced bound for communication energy; an analytic
  application to a case-study swarm.

---

## 2. Background

**Purpose:** give the reader the minimum vocabulary.

### 2.1 Energy of a multirotor UAV
- Consumption factors: design, environment, dynamics, operation (Beigi 2022,
  p. 2, after Zhang et al. 2021); weight and payload weigh most (Beigi, p. 2).
- No agreement on models: "a general consensus on the energy consumption model
  is yet to be reached" (Muli 2022, p. 1); "different energy models can produce
  very different routes, with several energy models resulting in energy
  infeasible drone routes" (Beigi, p. 12).
- On real data, MAE ranges from 21.77 W (D'Andrea) to 9.53 W (Tseng, a
  regression model), ~2.3×; an LSTM reaches 4.91 W (Muli, Tab. 2, p. 8–9).
- Communication / avionics: reported as "minimal in contribution but not
  negligible" (Muli, p. 3, citing Çabuk et al. 2020 — **TODO:** cite the primary
  source or keep as secondary citation, flagged).

### 2.2 Swarm network basics (short)
- Multi-hop routing; periodic beacons for neighbor discovery and route upkeep.
- Our setting, described self-contained (no reference to course reports): Core
  of 9 UAVs in a V (tree topology, 20 m spacing), 30 m radio range, beacons every
  0.2 s carrying the route table, neighbor timeout 0.4 s; 4 satellites dock
  periodically; 12 ground sensors.

---

## 3. Chronological review (what has been done)

**Purpose:** show how the field moved, in publication order. Each entry follows
the same template: **problem → method → energy model → communication →
validation**. Dates: arXiv stamp or journal date, checked in the PDFs.

### 3.0 2018 — Mesh networks with battery replacement
- **Shinkuma, Mandayam (arXiv, Apr 2018).**
  - Problem: UAV mesh networks whose UAVs can drop access points and replace
    batteries automatically; scheduling heuristics vs. optimal designs.
  - Metric: number of UAVs needed to keep the mesh connected.
  - **TODO:** the arXiv PDF has 3 pages (short version); find the full one.

### 3.1 2020 — Connectivity-aware replacement; spare drones for persistent tasks
- **Sanchez-Aguero et al. (Sensors 20(10):2791, May 2020)** — closest prior
  work to our proposal.
  - Problem: a multi-hop aerial network serving ground users, connected to a
    ground station through "backbone" UAVs; mission longer than battery life.
  - Method: a **replacement procedure** — the depleted UAV "directly goes back
    to the GCS to change its battery while another one comes back in its place";
    heuristic **BETA** schedules replacements by each UAV's **betweenness
    centrality** (how many shortest paths it carries).
  - Communication: connectivity is the objective (share of ground users
    connected), measured on the graph; routing convergence assumed negligible.
  - Validation: Matlab event-based simulation; BETA close to optimal.
  - Declared limit: the goal "is not to achieve accurate results"; removing the
    simplifications "opens interesting future work".

- **Hartuv, Agmon, Kraus (ICUAS, Sep 2020).**
  - Problem: minimum number of spare drones and replacement schedule, multiple
    homes (p. 1, 3).
  - Method: NP-hard even with one spare (p. 5–6); Voronoi + bin packing (p. 6).
  - Energy: linear in time; swap time negligible (p. 3).
  - Communication: not treated; drones "exchange roles and names" (p. 3), no
    state or link handover.
  - Validation: random distances, 1000 iterations, m ≤ 200; ≤ 1.6 (offline) and
    ≤ 1.7 (online) of a lower bound (p. 6–7).

### 3.2 2022 — Recharge scheduling and energy models
- **Arribas, Cholvi, Mancuso (arXiv, 25 May 2022; preliminary GLOBECOM 2021).**
  - Problem: persistent coverage with one recharge station; minimize fleet (p. 2–3).
  - Method: HORR optimal for homogeneous distances (p. 3–4); heuristics for
    heterogeneous ones (p. 6–8).
  - Energy: fixed max flight time and fixed swap time (p. 2–3).
  - Communication: relay networks as motivation only (p. 1).
  - Validation: numerical (MATLAB), N ≤ 15; PHERR < 1.1 of the lower bound (p. 8–9).
- **Muli, Park, Liu (arXiv, 30 May 2022).**
  - Problem: compare 5 level-flight models on real data; propose an LSTM (p. 1–6).
  - Energy: the object of study (DJI Matrice 100, 195 flights in the dataset).
  - Communication: qualitative only (p. 3).
  - Validation: one held-out test flight (flight 276, Tab. 2, p. 8–9).
- **Beigi, Rajabi, Aghakhani (arXiv, Jun 2022; v2 18 Jul 2022).**
  - Problem: narrative survey of consumption factors and models (p. 1–13).
  - Communication: mentioned inside third-party models, never quantified
    (p. 7, 10, 12–13).
  - Validation: none of its own.

### 3.3 2024 — Battery replacement planning and MARL surveys
- **Bouček, Flídr (arXiv, 1 Jul 2024).**
  - Problem: when to interrupt each UAV mission for a battery replacement (p. 1–2).
  - Method: A* over all UAVs' progress; centralized replanning (p. 3).
  - Energy: constant speed "for simplicity", SoC linear in time (p. 2–3).
  - Communication: only to mission control; mission suspended during swap (p. 3–4).
  - Validation: PX4 SITL, 2 scenarios (6 and 7 UAVs), one run each, no
    baseline (p. 4–5).
- **Alam, Aarafat, Hossain (arXiv 2024; TODO: exact date not in the PDF text).**
  - Problem: short survey of multi-agent actor-critic in swarm networks (p. 1–6).
  - Communication: central topic (routing, frequency, limited range), but the
    signaling cost is only called "waste of resources" (p. 6).
  - Validation: none (qualitative table).
  - **TODO:** a journal version (*Drones* 2025) with other authors is cited by
    Arshid ([115]); decide which version to cite.

### 3.4 2025 — Energy-aware path planning and learning
- **Qi et al. (Sci. Rep. 15:14755, 2025; TODO: exact date, not in the PDF).**
  - Problem: multi-UAV path planning for IoT data collection, minimize flight
    time under battery limits (Eq. 1, 7).
  - Method: improved bee-foraging PSO + 2-opt; centralized, offline.
  - Energy: propulsion only — distance, turning, climbing (Eq. 8–11, Tab. 1).
  - Communication: not treated.
  - Validation: 51 points, 10 runs; −22.9% to −54.6% flight time vs. PSO, GA,
    BFLPSO (Tab. 4).
- **Arshid et al. (Sensors 25(18):5877, 19 Sep 2025).**
  - Problem: PRISMA review of 250 swarm trajectory works (p. 3–5).
  - Energy: qualitative only (Tables 2–4); communication energy not treated.
  - Calls for a uniform metric (p. 37).
- **Sun et al. (arXiv, 28 Sep 2025).**
  - Problem: energy efficiency with fairness for 3 UAV base stations serving 9
    users; trajectory, speed, power and channel optimized jointly.
  - Method: MAHPPO-AM (multi-agent PPO, hybrid actions, action masking); agents
    see the global state.
  - Energy: propulsion only; communication neglected as "two orders of
    magnitude" below flight (claim cited, not measured).
  - Validation: one small scenario, 100 runs; ~25% energy saving vs. HPPO.

### 3.5 Synthesis of the timeline (opinion)
- **Replacement planning (2018 → 2024):** two lines run side by side. A
  network line (Shinkuma 2018: keep a mesh connected with battery replacement;
  Sanchez-Aguero 2020: schedule swaps by betweenness) and a fleet line (Hartuv
  2020: how many spares; Arribas 2022: optimal recharge schedule; Bouček 2024:
  when to interrupt each mission, tested in SITL). The fleet line ignores the
  network; the network line works on static deployments and at graph level.
  In both, energy is linear in time or a fixed flight time.
- **Energy models (2022):** no consensus; communication not measured.
- **Planning and learning (2024 → 2025):** metaheuristics (Qi) and multi-agent
  RL (Alam's survey, Sun) coexist. Communication enters the decision (Sun
  optimizes power and channel), but its energy stays out.
- Figure idea: timeline with three lanes (replacement planning, energy models,
  path planning/learning).

---

## 4. Gaps and test weaknesses (what has not been analyzed)

**Purpose:** justify the proposal. Gap table L1–L6 from the notes (§7),
L2 refined with notes §10.

### 4.1 Content gaps
- **L2 (refined) Connectivity during swaps is planned only for static
  deployments and checked only at graph level.** Sanchez-Aguero schedules by
  betweenness, but regions are fixed and routing convergence is "negligible";
  Hartuv swaps "roles and names" (p. 3); Arribas motivates with relays (p. 1)
  and never measures them; Bouček suspends the mission (p. 4). Open: (i) a
  **moving** formation, where the swap time interacts with motion and with
  docking; (ii) **message-level** effects (in-flight data, replicated state,
  resynchronization); (iii) the **trip to the station** as a path-planning
  decision with a flight-energy model (as in Qi).
- **L1 Communication energy is not measured** in the reviewed works → closed in
  §5.3 by a bound.
- L3 Linear-in-time energy in scheduling (Hartuv, Arribas, Bouček) although
  models change routes (Beigi, p. 12).
- L4 Homogeneous consumption assumed (supports H2).
- L5 Centralized execution (Qi, Sun, Bouček), while Arshid recommends
  decentralization where communication is limited (p. 6).
- L6 Path planning and replenishment studied apart (in the reviewed sources).

### 4.2 Test weaknesses
- Table: source × scale × repetitions/baseline × realism × issue (notes §7.2).
- Single scenario: Sun (1 scenario, 100 runs); Muli (1 test flight).
- Single run per scenario, no baseline: Bouček (2 scenarios).
- No flight or network simulation: Hartuv (random distances), Arribas
  (formulas only).
- No common metric (Arshid, p. 37); no standard energy dataset (Beigi, p. 10).
- Citation integrity: Arshid cites [70] as a swarm/battery study, but [70] is
  about a smart car (p. 11 vs. 42) — cite primary sources only.

---

## 5. Proposal: connectivity-aware replacement planning for a moving swarm

### 5.1 Problem formulation (to be written as text, opinion)
- **Given:** a formation that moves on a known plan (e.g., rotation); each UAV's
  energy state; a flight-energy model (Zeng et al., validated by Gao et al.);
  one or more ground stations; the swap time.
- **Decide:** which UAV leaves, **when** (phase of the motion), which station
  and which path; whether a spare replaces it.
- **Objective:** minimize the network damage of the replacements — partition
  time weighted by the traffic that crosses the missing node (a dynamic version
  of the betweenness used by Sanchez-Aguero) — subject to no UAV going below a
  minimum state of charge (as in Bouček's 20%).
- **Relation to prior work:** extends BETA (static → moving), HORR/Hartuv
  (fleet size and timing, now with a network term) and Qi (energy-aware path
  to the station).

### 5.2 Evaluation design (H3, lean)
- **Tested claim:** an unannounced departure for a realistic absence time
  loses clearly more messages than no departure, and the loss grows with the
  absence; a planned swap is reported as a **cost** (state to hand over,
  spares), not tested.
- **Absence time:** round trip to a station at the rotation center ≈ 9 s plus
  the swap time, from negligible (Hartuv, p. 3) to a station blocked 3 min per
  replacement (Bouček, Table IV) → test 10, 60 and 190 s.
- **Conditions:** (a) no departure; (b) unannounced departure; (b2) departure
  with state lost on return; (b') announced departure without spare; (c)
  planned swap, cost only.
- **Primary metric:** delivery ratio of the messages created during the
  absence window; per role of the departing UAV; ≥ 5 seeds; decision threshold
  1 percentage point (rule in the notes, Appendix A.6).
- **Case-study simulator:** our GrADySim implementation (9-UAV rotating V,
  multi-hop routing, publish/subscribe with replicated state). Its details and
  the code changes needed before running are in the notes (Appendix A); in the
  article they take one paragraph.

### 5.3 H1 — Communication energy is not negligible in a routed swarm (bounding analysis)
- **Statement (as tested):** with beacon-based routing, radio energy is not "two
  orders of magnitude" below propulsion (premise of Sun et al.). Threshold:
  supported if radio/propulsion > 1%; refuted if ≤ 1%.
- **Method:** an upper bound, no simulation. Take the most expensive radio state
  for the whole mission and compare it with propulsion power.
- **Data (notes §9; checked in the PDFs):**
  - 802.11b interface (Feeney & Nilsson measurements, as summarized by Cunha
    et al., Table 2): sleep 0.05 W, idle 0.74 W, receive 0.90 W, transmit
    1.35 W.
  - Measured communication power on a real quadrotor: "around 0.8 W, which is
    much lower than the power consumption when flight in the air (several
    hundreds of watts)" (Gao et al. 2020).
  - Propulsion: "several hundreds of watts" (Gao, measured); 429.87 W at 15 m/s
    (Qi, Tab. 1); rotary-wing model of Zeng et al.: P(V) for forward flight and
    P_h = P0 + Pi for hover, validated in flight by Gao.
- **Bound:** transmitting 100% of the time, 1.35 W / ~300 W ≈ 0.45% < 1%.
  → **H1 is refuted for an 802.11-class radio**: Sun's premise holds, now with
  numbers. Since idle listening alone costs 0.74 W, changing the beacon period
  barely moves the radio total (supports dropping the beacon sweep).
- **Where the bound breaks (to state explicitly):**
  - small drones (tens of watts of propulsion) → ratio of a few %;
  - heavier communication payloads: Zeng et al. **assume** P_c = 50 W (a
    base-station-like payload), against 0.8 W **measured** by Gao — the
    conclusion depends on the radio class.
- Range for our case study (§6.2): 300–500 W for Gao's 3 kg drone → radio
  share ≤ 1.35/300 = 0.45%. Zeng's Table I airframe (~10 kg, hover 1371 W)
  would make it ~0.1%.
- **Consequence for the paper:** gap L1 is closed by a bound, and the paper's
  experimental weight goes to H3. The relative packet counts of our simulation are kept only as a breakdown inside the radio budget, not as energy.

### 5.4 H2 (supporting) — Consumption depends on role and position
- Evidence only: the nodes nearest the rotation center (C2, C6) fly 8.1 km and
  the wing tips 25.9 km in 60 min (~3.2×; other inner nodes 9.6–18.8 km); a
  Pub/Sub peer spends ~14% more total radio energy than a non-peer Core node
  (50,041 vs. 43,920, relative units).
- Distance is not energy for a multirotor: in Zeng's model the tips need
  ~12% less power than hover (§6.1).
- Link to L4 and to rotation of positions/roles as future work.

---

---

## 6. Application to our scenario (analytic; computed, notes §11)

**Purpose:** apply the reviewed energy-management methods to the case-study
swarm and give numbers, without new simulations.

**6.1 Flight power per position (shape of Zeng's model).** Node speed =
ω · radius (one turn per 60 s). With Zeng's Eq. (6) and Table I (hover
1371 W, a ~10 kg airframe), power relative to hover:

| Node | Radius | Speed | vs. hover |
|---|---|---|---|
| C2, C6 | 21.6 m | 2.26 m/s | −1.4% |
| C1 (apex) | 25.5 m | 2.67 m/s | −1.9% |
| C3, C7 | 32.9 m | 3.44 m/s | −3.1% |
| C4, C8 | 50.0 m | 5.23 m/s | −6.9% |
| C5, C9 (tips) | 68.6 m | 7.19 m/s | −11.9% |

- The tips fly ~3.2× more distance than C2/C6 but need ~11% less power
  than them (~12% less than hover): in a
  multirotor, distance is not energy (supports L3; corrects a distance-based
  reading of H2).
- Caveat: only the relative shape is used. Gao et al. fitted the same model
  to their quadrotor ("the measured result matches quite well with the
  theoretical model curve"), and with the fitted parameters the curve "first
  increases then decreases, and then increases": the low-speed trend depends on
  the airframe parameters, so another drone may not show the 2–7 m/s decrease.

**6.2 Endurance and swap rate (Gao's measured drone, one coherent airframe).**
3 kg quadrotor, 10,000 mAh 6S battery (≈ 799 kJ, assuming 3.7 V nominal per
cell — our estimate), 80% usable (20% minimum SoC, as in Bouček), flight
power 300–500 W ("several hundreds of watts", Gao): endurance 21–36 min →
1.7–2.8 swaps per UAV per hour.

**6.3 Partition exposure without spares.** Station at the center, 10 m
below the formation, 15 m/s (the simulator's constant speed; no acceleration
or climb limits). The 7 non-tip UAVs (betweenness > 0) partition the V when
they leave; their round trips take 3.2–6.8 s (tips 9.2 s). T_away = round
trip + swap time c, and each UAV swaps once per cycle f + c. Summed partition
time per hour (uniform power for all UAVs; events may overlap):

| Flight power | c = 0 s | c = 60 s | c = 180 s |
|---|---|---|---|
| 300 W (36 min) | 0.9 min/h | 12.4 min/h | 33.6 min/h |
| 500 W (21 min) | 1.5 min/h | 20.3 min/h | 53.2 min/h |

**6.4 Spares needed (Arribas' HORR).** M = N + ⌈(c + 2g)/(f − 2g) · N⌉ with
N = 9 and g = 4.6 s (the farthest UAV, conservative): one spare (fleet of 10)
in all cases except c = 180 s at 500 W, which needs two (fleet of 11).
Caveats:
- HORR assumes homogeneous f and g; here power and distance vary by position.
- HORR spaces swaps by x = (f − 2g)/N: 236 s at 300 W, 141 s at 500 W. If
  the station serves one UAV at a time and is blocked 3 min per swap (as in
  Bouček), 500 W with c = 180 s needs at least two swap bays; spares alone do
  not suffice.
- A spare removes the partition only if it reaches the slot before the
  leaving UAV departs and takes over its routing state (and, for Pub/Sub peers C1, C4, C8, the
  Pub/Sub state), not only its position.

**6.5 Who gets the spare first (betweenness of the V).** Unweighted
betweenness of the 9-UAV path (the BETA criterion of Sanchez-Aguero et al.):
C1 = 16; C2, C6 = 15; C3, C7 = 12; C4, C8 = 7; tips = 0. It ignores traffic
weights (satellites attached to the tips, Pub/Sub peers C1, C4, C8), which
the §5.1 objective includes. In Zeng's shape the three most central UAVs (C1,
C2, C6) are also the most power-hungry (C2/C6 slightly above C1), so they
drain first and partition the network when they leave. This holds only if the
airframe shows the decreasing part of the curve at 2–7 m/s (Gao's caveat,
§6.1).
Opinion: in other geometries battery order and betweenness order may
conflict, which is where a joint planner matters.

- **Preliminary simulation evidence (one paragraph):** 1 s outages of a random
  core node every 30 s → MDR 98.61% vs. 100% without outages; routes recover in
  0.19 s on average (119/119). A 1 s outage is not a swap (no departure, no
  spare).

---

## 7. Threats to validity

- Simulation only; fixed 30 m range. **TODO:** check whether GrADySim's
  communication medium models other losses.
- GrADySim delivers unicast only to the addressee (no overhearing), and has no
  packet-size limit or size-dependent delay (23 KB packets pass) — both bias
  the relative packet counts (H2, §5.4) and network delays (H3), not the H1
  bound.
- Radio energy is bounded with published power values, not simulated in
  joules; the bound assumes an 802.11-class radio and a drone of a few hundred
  watts (see where it breaks, §5.3).
- Single formation (V, a tree) and a single seed / outage phase in the preliminary evidence (§6; the proposed evaluation uses ≥ 5 seeds); a mesh
  formation would be a useful comparison (opinion).
- Case-study numbers (§6) are analytic: Zeng's shape is transferred from a
  ~10 kg airframe to Gao's 3 kg drone; 300–500 W and 3.7 V per cell are our
  assumptions; HORR assumes homogeneous UAVs and parallel swaps.
- Sources: the review covers 11 open-access works (9 + 2 on connectivity-aware replacement); three surveys (Beigi,
  Alam, Arshid) with weaknesses noted. The H1 bound uses a secondary citation
  (Feeney & Nilsson, paid, through the Cunha et al. technical report, whose
  venue is not yet checked).

---

## 8. Conclusion

- Replacement planning already considers connectivity, but statically and at
  graph level; a moving swarm and message-level effects remain open.
- Communication energy can be neglected in the budget (bound, §5.3), but the
  network cannot be ignored when UAVs leave to recharge.
- Case study (§6): without spares, swaps partition the V for ~1–53 min per
  hour; one or two spares (and enough swap bays) can remove it, and the spare
  should go first to C1, C2, C6.
- Next steps: formulate the planning problem (§5.1), then run the evaluation
  (§5.2).

---

## References (publication order; format later in the venue style)

1. Feeney, L. M.; Nilsson, M. IEEE INFOCOM 2001, pp. 1548–1557. (paid; values
   taken through [15]) — radio power.
2. Shinkuma, R.; Mandayam, N. B. arXiv:1804.07428 (Apr 2018). — review.
3. Zeng, Y.; Xu, J.; Zhang, R. "Energy Minimization for Wireless Communication
   with Rotary-Wing UAV". arXiv:1804.02238 (Apr 2018); IEEE TWC 2019
   (**TODO:** volume/pages). — flight energy model.
4. Gao, N. et al. "Energy Model for UAV Communications: Experimental Validation
   and Model Generalization". arXiv:2005.01305 (May 2020). — flight energy
   validation; measured communication power.
5. Sanchez-Aguero, V.; Valera, F.; Vidal, I.; Tipantuña, C.; Hesselbach, X.
   "Energy-Aware Management in Multi-UAV Deployments: Modelling and
   Strategies". Sensors 20(10), 2791 (May 2020). DOI 10.3390/s20102791. — review.
6. Hartuv, E.; Agmon, N.; Kraus, S. ICUAS 2020, pp. 389–397 (Sep 2020). — review.
7. Arribas, E.; Cholvi, V.; Mancuso, V. arXiv:2205.12656 (May 2022). — review.
8. Muli, C.; Park, S.; Liu, M. arXiv:2206.01609 (May 2022). — review.
9. Beigi, P.; Rajabi, M. S.; Aghakhani, S. arXiv:2206.10775 (Jun 2022). — review.
10. Bouček, Z.; Flídr, M. arXiv:2407.01084 (Jul 2024). — review.
11. Alam, M. M.; Aarafat, M. Y.; Hossain, T. arXiv:2410.06627 (2024). — review.
12. Qi, Y. et al. Sci. Rep. 15, 14755 (2025). — review (starting paper).
13. Arshid, K. et al. Sensors 25(18), 5877 (Sep 2025). — review.
14. Sun, T. et al. arXiv:2509.23905 (Sep 2025). — review.

15. Cunha, D. O.; Costa, L. H. M. K.; Duarte, O. C. M. B. "On the Limits of Power
    Saving Techniques for Ad Hoc Networks". GTA/UFRJ technical report (**TODO:**
    year and venue; placed last until dated). — radio power.

---

## Slides (later) — one line per section

Title → Problem and RQs → Timeline figure → Refined gap (static vs. moving,
graph vs. message) → Planning formulation → Case-study numbers (§6) →
Evaluation design → H1 bound (one slide) → Threats → Next steps.
