# Article skeleton (leitmotiv D) — draft 4

> Working notes in English for the article and, later, the slides. Each section
> lists **purpose**, **content** (bullets, not prose) and **evidence** (source and
> page, as recorded in `docs/notas_artigo.md`). **TODO** = still needs a source,
> a check or a measurement. **(opinion)** = our reading, not a claim from a
> source. Draft 2 applies the agy review of 2026-12-06. Draft 3 (same day)
> turns H1 into a bounding analysis with radio sources (decision: option 1).
> Draft 4 details H3 (§5.1), revised after an agy check against the code.

**Hypothesis labels** are the ones in the notes (§8): **H3** = network continuity
during battery swaps, **H1** = communication energy, **H2** = role/position
consumption. Order used everywhere: H3, then H1, then H2. (Renumber to H1–H3
only in the final text.)

**Working title (to choose later):**
- "Keeping the Swarm Connected While It Recharges: Gaps in Energy Management for UAV Swarms"
- "Communication Energy and Network Continuity: Overlooked Costs in UAV Swarm Energy Management"

**Scope decided (2026-12-06):** chronological review → what was not analyzed /
weak tests → hypotheses. Focus: **H3 + H1**. H3 is the main, experimental
hypothesis; H1 is settled by a short **bounding analysis** with external radio
sources (no simulation change). H2 only as supporting evidence; H4
(linear-in-time energy) only as an argument in §4 (gap L3).

**Sources:** the 9 open-access sources reviewed (notes, list items 1–9); every
gap claim below means "in these 9 sources". For H1 only, 3 open sources on
radio and propulsion power were added (notes §9): Zeng et al., Gao et al., Cunha
et al. (the latter summarizing Feeney & Nilsson, paid, cited through it). Paid
items 10–12 are out of scope.

---

## Abstract (write last)

- Context: energy management of UAV swarms combines path planning, energy
  models and battery replacement.
- What we did: chronological review of 9 recent works (2020–2025).
- Findings: (i) network connectivity during battery swaps is used as motivation
  but never verified; (ii) communication energy is never measured in the
  reviewed works.
- Proposal: a testable hypothesis on network continuity during swaps (H3) with
  an evaluation design and preliminary evidence from our swarm simulation
  (GrADySim); and a bound showing that, for an 802.11-class radio on a drone
  of a few hundred watts, radio energy stays below ~1% of propulsion (H1), i.e., the common "negligible"
  premise holds but the swap's effect on the network does not come for free.

---

## 1. Introduction

**Purpose:** frame the problem and state the two questions.

- Battery is the bottleneck of UAV networks: "the bottleneck in the adoption of
  UAVs no longer lays in architectural and protocol challenges and constraints,
  but rather in the limited energy" (Arribas et al. 2022, p. 1; quote checked
  in the PDF).
- Recharging takes a UAV out of the network: "the need to recharge a UAV (or
  change its battery) affects the service provided by the network of UAV"
  (Arribas, p. 1).
- Three families of energy management (this is how our course topic frames the
  field; **TODO:** support each family with the primary sources of §3, not with
  the topic text, which has no reference list): multi-agent RL, swarm-intelligence
  metaheuristics, rotational scheduling / battery swapping.
- Our questions:
  - **RQ-A (→ H3):** does a battery swap keep the swarm network connected, and
    what does it take?
  - **RQ-B (→ H1):** how large is the communication energy of a swarm that
    keeps a routed network, compared with propulsion?
- Contributions: chronological map; gap and test-weakness analysis; an
  evaluation design for H3 with preliminary numbers; a sourced bound for H1.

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

### 3.1 2020 — Spare drones for persistent tasks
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
- **Fleet energy management (2020 → 2024):** from "how many spares" to "when to
  swap"; tests become more realistic (random instances → numerical analysis →
  SITL), but energy stays linear in time and the network is never measured.
- **Energy models (2022):** two sources agree there is no consensus; neither
  measures communication.
- **Planning and learning (2024 → 2025):** metaheuristics (Qi) and multi-agent
  RL (Alam's survey, Sun) coexist rather than replace each other. Communication
  becomes part of the decision (Sun optimizes power and channel), but its
  **energy** stays out.
- Figure idea: timeline with three lanes (fleet management, energy models,
  planning/learning).

---

## 4. Gaps and test weaknesses (what has not been analyzed)

**Purpose:** justify the hypotheses. Gap table L1–L6 from the notes (§7).
All claims are "in the 9 sources reviewed".

### 4.1 Content gaps
- **L2 Network continuity during swaps is not evaluated:** used as motivation
  (Arribas, p. 1) but never measured; Hartuv swaps "roles and names" (p. 3);
  Bouček suspends the mission (p. 4).
- **L1 Communication energy is never measured:** Sun neglects it (claim not
  measured); Muli: qualitative (p. 3); Alam: "waste of resources" (p. 6);
  Beigi, Qi, Arshid: not quantified.
- L3 Linear-in-time energy in scheduling (Hartuv, Arribas, Bouček) although
  models change routes (Beigi, p. 12) — where H4 is argued, without experiment.
- L4 Homogeneous consumption assumed (supports H2).
- L5 Centralized execution (Qi, Sun, Bouček), while Arshid recommends
  decentralization where communication is limited (p. 6) and Alam says
  distributed training "still requires further study" (p. 5).
- L6 Planning and replenishment studied apart (in the 9 sources; the paid
  Kamra et al. 2018 treats both and is out of scope).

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

## 5. Hypotheses and evaluation design

**Purpose:** turn L2 and L1 into testable claims.

### 5.1 H3 — Unannounced departures lose messages; we measure how many, why, and what a planned swap must carry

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

#### 5.1.1 Swap model and absence time

- A depleted UAV leaves its slot, flies to a ground station, swaps the battery
  and returns. Absence: T_away = 2·d/v + T_swap.
- **Station position (assumption, opinion):** on the ground at the rotation
  center. The farthest slot is 68.6 m away horizontally and the Core flies at
  10 m, so d ≈ 69.3 m; at 15 m/s the round trip is ≈ 9.3 s.
- **T_swap from the sources:** Hartuv assumes it away: "we assume that battery
  exchange/refuel time is negligible in order to simplify the calculations"
  (p. 3; checked in the PDF). In Bouček's park scenario each replacement blocks
  a station for 3:00 (Table IV; whether this includes their safety window is
  **TODO**). Arribas' c is not used (5 min in the text vs. 15 s in the Fig. 4
  caption, p. 7).
- **Values to test:** T_away ∈ {10 s, 60 s, 190 s} (fast swap; intermediate;
  Bouček-like). The current outage is 1 s.

#### 5.1.2 What each node holds (state at risk), from our implementation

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

#### 5.1.3 Implementation constraints found in the code (must be fixed first)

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

#### 5.1.4 Conditions

| Code | Condition | Role in the test |
|---|---|---|
| (a) | No departure | Baseline (same seed) |
| (b) | Unannounced departure, memory kept | **Main comparison** with (a) |
| (b2) | Unannounced departure, reboot (state lost) | Decomposition: state |
| (b') | Announced departure, no spare: buffers flushed to a neighbor; a departing **peer's** clients re-home to another peer before it leaves | Decomposition: how much an announcement saves. When C4/C8 leave, the tip stays isolated anyway |
| (c) | Planned swap with a spare | **Cost account only**: bytes of state to hand over (serialized structures above), messages, spares needed |

#### 5.1.5 Metrics

- **Primary:** per-pair delivery ratio of the messages created inside the
  absence window [start, start + T_away + recovery] (not diluted by the whole
  run).
- Secondary: MDR; latency increase; split by subscriber type (Core /
  satellite); partition duration; recovery time after the return; duplicates
  and re-subscriptions (b2); state bytes (c); spares needed for (c) — link to
  Hartuv and Arribas, who count spares but ignore the network.

#### 5.1.6 Decision rule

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

#### 5.1.7 Experiment size and order (opinion)

- 4 roles × 3 T_away × 3 tested modes ((b), (b2), (b')) × 5 seeds + baselines
  ≈ 200 runs of 20 min (machine memory: sequential); (c) is computed, not run.
- Order: fix the constraints of §5.1.3 → (a)+(b) → (b2) → (b') → (c) account.
- Possible design finding (opinion): a resynchronization on return
  (anti-entropy for the peer copy and the home assignments) might remove most
  of the state part of the loss — a cheap alternative to a spare.

### 5.2 H1 — Communication energy is not negligible in a routed swarm (bounding analysis)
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
- **TODO:** confirm the 300 W order of magnitude for a drone class close to our
  scenario (Zeng's Table I parameters or Gao's fitted curve, Fig. 8); state the
  bound as a range, not a single number.
- **Consequence for the paper:** gap L1 is closed by a bound, and the paper's
  experimental weight goes to H3. The relative packet counts of our simulation
  (§6) are kept only as a breakdown inside the radio budget, not as energy.

### 5.3 H2 (supporting) — Consumption depends on role and position
- Evidence only: the nodes nearest the rotation center (C2, C6) fly 8.1 km and
  the wing tips 25.9 km in 60 min (~3.2×; other inner nodes 9.6–18.8 km); a
  Pub/Sub peer spends ~14% more total radio energy than a non-peer Core node
  (50,041 vs. 43,920, relative units).
- Link to L4 and to rotation of positions/roles as future work.

---

## 6. Preliminary evidence from our simulation

**Purpose:** show that H3 is grounded, without overclaiming, and give the
radio breakdown that contextualizes the H1 bound.

- Setup: GrADySim 0.8.0, 9-UAV V core + 4 satellites + 12 sensors, 60 min,
  one seed.
- H3 proxy: 1 s outage of a random core node every 30 s → MDR 98.61% vs. 100%
  without outages; routes recover in 0.19 s on average (119/119).
- Radio breakdown (context for H1, not energy in joules): link-layer traffic
  (mostly the periodic 0.2 s beacons; also route-change beacons, satellite
  beacons heard by the tips and docking handshakes) is 74–86% of each core
  node's packet-based radio count (1 per packet sent, 0.5 per packet received).
  By the bound of §5.2, the whole radio budget is below ~1% of propulsion.
- Caveats: relative units; a 1 s outage is not a battery swap (no departure,
  no spare).

---

## 7. Threats to validity

- Simulation only; fixed 30 m range. **TODO:** check whether GrADySim's
  communication medium models other losses.
- GrADySim delivers unicast only to the addressee (no overhearing), and has no
  packet-size limit or size-dependent delay (23 KB packets pass) — both bias
  the relative packet counts (§6, H2) and network delays (H3), not the H1
  bound.
- Radio energy is bounded with published power values, not simulated in
  joules; the bound assumes an 802.11-class radio and a drone of a few hundred
  watts (see where it breaks, §5.2).
- Single formation (V, a tree) and a single seed / outage phase; a mesh
  formation would be a useful comparison (opinion).
- Sources: the review covers 9 open-access works; three surveys (Beigi,
  Alam, Arshid) with weaknesses noted. The H1 bound uses a secondary citation
  (Feeney & Nilsson, paid, through the Cunha et al. technical report, whose
  venue is not yet checked).

---

## 8. Conclusion

- Restate L2 and L1 as the main findings of the review.
- H3 (continuity during swaps) remains open and is the next experiment.
- H1: bounded below 1% for an 802.11-class radio on a drone of a few hundred
  watts — communication energy can be neglected in the energy budget, but not
  the network (H3).

---

## References (publication order; format later in the venue style)

Reviewed (9):

1. Hartuv, E.; Agmon, N.; Kraus, S. ICUAS 2020, pp. 389–397.
2. Arribas, E.; Cholvi, V.; Mancuso, V. arXiv:2205.12656 (2022).
3. Muli, C.; Park, S.; Liu, M. arXiv:2206.01609 (2022).
4. Beigi, P.; Rajabi, M. S.; Aghakhani, S. arXiv:2206.10775 (2022).
5. Bouček, Z.; Flídr, M. arXiv:2407.01084 (2024).
6. Alam, M. M.; Aarafat, M. Y.; Hossain, T. arXiv:2410.06627 (2024).
7. Qi, Y. et al. Sci. Rep. 15, 14755 (2025).
8. Arshid, K. et al. Sensors 25(18), 5877 (2025).
9. Sun, T. et al. arXiv:2509.23905 (2025).

Added for the H1 bound (see notes §9; 11–13 open access, 10 paid):

10. Feeney, L. M.; Nilsson, M. IEEE INFOCOM 2001, pp. 1548–1557 (paid; values
    taken through Cunha et al.).
11. Zeng, Y.; Xu, J.; Zhang, R. "Energy Minimization for Wireless Communication
    with Rotary-Wing UAV". arXiv:1804.02238 (2018); IEEE TWC 2019 (**TODO:**
    volume/pages).
12. Gao, N. et al. "Energy Model for UAV Communications: Experimental
    Validation and Model Generalization". arXiv:2005.01305 (2020).
13. Cunha, D. O.; Costa, L. H. M. K.; Duarte, O. C. M. B. "On the Limits of
    Power Saving Techniques for Ad Hoc Networks". GTA/UFRJ technical report
    (**TODO:** venue, if published).

---

## Slides (later) — one line per section

Title → Problem and RQs → Timeline figure → Gaps L2/L1 → H3 design →
Preliminary numbers → H1 bound (one slide: radio ≤ 1.35 W vs. hundreds of W) →
Threats → Next steps.
