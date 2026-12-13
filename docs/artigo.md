# Who Flies Where? A Taxonomy of Cooperative, Energy-Aware Path Planning for UAV Swarms

> Draft text (English), built from `docs/artigo_esqueleto.md` (draft 6).
> Citations: [1] Beigi et al. 2022, [2] Alam et al. 2024, [3] Arshid et al.
> 2025, [4] Qi et al. 2025 (starting paper of the topic); page numbers are
> PDF pages.
> Status: full draft (step 4 of 5); slides next.

---

## Abstract

A UAV swarm shares its work by deciding which UAV flies which path, often
while the mission runs, and always with limited battery capacity. This article gives a
short conceptual overview of the area. It starts from a 2025 paper on
multi-UAV path planning with a detailed flight energy model, and situates it
with respect to three open-access reviews published between 2022 and 2025, on energy
models, multi-agent reinforcement learning, and swarm trajectory design. It
organizes the three reviews into a taxonomy with four axes: who decides
(centralized or decentralized), when (offline, online or hybrid), how
(traditional, bio-inspired, AI-based or hybrid methods), and with which energy
model (linear, physics-based or data-driven), and places the starting paper
within it. In the reviewed
sources, three gaps emerge: the trajectory-design review treats energy
qualitatively,
the energy cost of the messages UAVs exchange to cooperate is not quantified,
and there is no common metric. A simulated swarm, a rotating V formation of
nine UAVs, is then classified in the taxonomy, showing that even the simplest
energy models rank its UAVs differently depending on whether energy grows with
distance or with time. Battery replacement is discussed as an example of a
cooperative "who goes where" decision that spans all four axes.

---

## 1. Introduction

A swarm of unmanned aerial vehicles (UAVs) is useful because its members
share the work: several UAVs can cover more targets, faster, than a single UAV. Sharing the
work means deciding which UAV visits which target and along which path, and,
in a changing environment, doing so while the mission runs. In the words of a
recent review, each UAV "must not only focus on its mission (such as task
execution or trajectory following) but also make real-time decisions while
cooperating with other UAVs" [3, p. 31].

These decisions are limited by energy: the battery bounds how far each UAV
can fly, and how much energy a path costs depends on the model used to
estimate it. Many models exist, and the simplest ones are the most used
[1, pp. 5, 12].

The starting point of this topic is the work of Qi et al. [4]. Several UAVs
leave a central point, visit data collection points at different altitudes
and return; the paths must minimize the total flight time while each UAV's
energy stays within its battery [4, pp. 1, 3]. Unlike most planning work,
the energy model charges each flight state separately: steady flight,
acceleration, deceleration, turning and climbing [4, p. 1].

This article gives a short conceptual overview of the area, addressing the topic
of global path planning and energy management strategies for UAV swarms through
the taxonomy and using battery replacement as an example. It organizes three
reviews into a taxonomy, places the starting paper within it, and uses the
taxonomy to classify a concrete swarm. It asks three questions:

- **Q1.** How does the literature classify cooperative path planning in UAV
  swarms: who decides, when, and how?
- **Q2.** How are UAV energy models classified, and which class does planning
  work usually adopt?
- **Q3.** Where does a concrete case-study swarm fit in this classification?

Besides the starting paper [4], the sources are three open-access reviews
published between 2022 and 2025: Beigi et al. on energy consumption factors
and models [1], Alam et al. on multi-agent reinforcement learning in UAV swarm
networks [2], and Arshid et al. on trajectory design for UAV swarms [3].
Section 2 presents all four in
chronological order, Section 3 builds the taxonomy, Section 4 lists gaps,
Section 5 classifies the case-study swarm, and Section 6 concludes.

---

## 2. Chronological overview

**2022 — Energy: what makes a drone spend energy.** Beigi et al. [1] review
the factors that affect the energy consumption of drones, grouped into drone
design, environment, drone dynamics and delivery operations [1, pp. 2–5], and
the energy models used in the literature, which "consider a variety of
parameters, aspects and missions", from path planning to battery-aware and
component models [1, pp. 5–13]. Most of the studies they
cover concern package delivery [1, p. 11]. Among the findings they report, one
matters directly for planning: "different energy models can produce very
different routes, with several energy models resulting in energy infeasible
drone routes" [1, p. 12, reporting Zhang et al. 2021].

**2024 — Learning: how multiple UAVs decide together.** Alam et al. [2] survey
multi-agent actor-critic methods, a family of multi-agent reinforcement
learning (MARL), applied to UAV swarm networks. Each UAV is an agent that
observes only part of the environment and learns a policy that maximizes a
long-term reward; infeasible actions are discouraged through penalty terms
in the reward, "without requiring convexity" [2, p. 2]. The survey organizes
the works by the neural network inside the actor and the critic
[2, pp. 2–4] and notes that existing frameworks are trained centrally and
executed in a decentralized or distributed way [2, p. 5].

**2025 — Planning: multiple UAVs with a detailed energy model.** Qi et al.
[4], the starting paper of this topic, formulate multi-UAV path planning as a
mixed-integer nonlinear program whose energy constraint is each UAV's
battery [4, pp. 1, 4]. Energy is the sum of three parts: distance (acceleration,
steady flight and deceleration, from polynomial equations fitted to empirical
data), turning (linear in the turn angle) and climbing (proportional to the
height gained; descending is free) [4, pp. 3–5]. They solve it with an
improved particle swarm optimization that borrows stages from bee foraging,
plus a 2-opt local search under the energy constraint [4, pp. 1, 6]. Payload is
left for future work [4, p. 14].

**2025 — Trajectory design: a map of the paradigms.** Arshid et al. [3]
present a systematic (PRISMA) review of 250 works on trajectory design for UAV
swarms. They frame the problem as a sequence: define the mission, model
targets as nodes and paths as weighted edges, classify the problem (a single
UAV is a traveling salesman problem, TSP; several UAVs are a multiple TSP,
MTSP), optimize, and test [3, p. 9]. They also compare control architectures,
method families, decision making and collision avoidance [3, pp. 5–36].

Read together (within the scope of these four sources), they move from
how much energy one drone spends (2022), to how multiple drones learn to
decide together (2024), to a concrete multi-UAV planner with a detailed energy
model and a map of the ways a swarm can plan its paths (2025).

---

## 3. A taxonomy of cooperative, energy-aware path planning

This article organizes the three reviews along four axes: who decides, when, how, and
with which energy model. Table 1 summarizes them, and Section 3.5 places the
starting paper in the taxonomy.

### 3.1 Who decides: centralized or decentralized

In a centralized swarm, a single system, such as a ground control station or
a cloud server, observes the swarm, decides, and sends each UAV its task and
flight plan [3, p. 5]. In a decentralized swarm, each UAV decides from its own
information and the messages of its neighbors; there is no single point of
failure, so the swarm keeps working if one UAV fails [3, p. 6]. Arshid et al.
consider the decentralized approach "more suitable for UAV swarms where the
communication network is limited or uncertain" [3, p. 6]. Decisions can also
be local, based on a UAV's own sensors and nearby UAVs, or collective, based on
shared data and a global strategy [3, p. 31]. Learning-based methods add a
nuance: existing multi-agent actor-critic frameworks are trained centrally but
executed in a decentralized or distributed way [2, p. 5], so the axis can
differ between training and execution.

### 3.2 When: offline, online or hybrid

Offline decision making relies on plans or policies prepared in advance, for
example trained in simulation; it is computationally light and suits
predictable missions such as mapping or fixed survey paths [3, p. 31]. Online
decision making observes the environment, shares information and decides in
real time; it adapts to obstacles, weather or new targets, but needs more
computation and "a robust communication structure" [3, p. 32]. Recent work
combines both: a basic policy learned offline and refined online during the
mission [3, p. 32].

### 3.3 How: problem formulation and method families

Deciding who visits which target is an assignment and routing problem; for
several UAVs it is an MTSP [3, p. 9]. The methods that solve it fall into four
families [3, pp. 10–30]:

- **traditional** methods: graph search (Dijkstra, A*), sampling (RRT),
  real-time local motion planning (dynamic window approach) and geometric paths (Dubins);
- **bio-inspired** methods: swarm and evolutionary metaheuristics such as
  particle swarm optimization and genetic algorithms;
- **AI-based** methods: reinforcement learning, including multi-agent
  learning, and imitation learning;
- **hybrid** methods, which combine the above.

Multi-agent reinforcement learning [2] belongs to the AI-based family; the
actor-critic frameworks surveyed by Alam et al. differ mainly in the neural
network each agent uses [2, pp. 2–4].

### 3.4 With which energy model

Beigi et al. do not propose a formal classification of energy models, but
based on their text, this article groups them into three classes:

1. **Linear models.** Consumption is a linear function of flight time or
   distance; "the majority of the research" makes this assumption
   [1, p. 12]. In several optimization models energy appears only indirectly,
   as a limit on endurance or range [1, p. 12].
2. **Physics-based (component) models.** Power is derived from the forces of
   flight, often with separate terms for take-off, hover, cruise and landing
   [1, p. 10]. The starting paper [4] uses a component model of this kind,
   although some of its terms are fitted to measurements (see Section 2).
3. **Data-driven models.** Power is fitted to field measurements, for example
   a nine-term regression on speed, acceleration, payload and wind [1, p. 10].

The class matters because, as noted above, different models lead to
different, and sometimes infeasible, routes [1, p. 12].

### 3.5 Summary

**Table 1.** Taxonomy of cooperative, energy-aware path planning used in this article.

| Axis | Options | Sources |
|---|---|---|
| Who decides | centralized / decentralized; local / collective; (MARL) centralized training, decentralized execution | [3], [2] |
| When | offline / online / hybrid | [3] |
| How | traditional / bio-inspired / AI-based (incl. MARL) / hybrid | [3], [2] |
| Energy model | linear / physics-based (component) / data-driven | [1] (grouped in this article) |

In this taxonomy, the starting paper [4] is classified as centralized
and offline, since one optimizer computes every UAV's path before the flight;
its method is bio-inspired (particle swarm with bee-foraging stages) with a
classical local search (2-opt), and is thus close to hybrid; and its energy model is
physics-based (component) in structure, with terms fitted to measurements.

---

## 4. Gaps

Reading the four sources against the taxonomy shows three gaps.

**G1 — Energy is treated qualitatively in trajectory design.** Arshid et al.
compare methods with an energy column filled with qualitative labels (such
as Low, Moderate or High) [3, pp. 14, 20, 28], without an energy model. On the energy side, Beigi et al.
report that most research assumes consumption linear in time or distance
[1, p. 12], the simplest of the three classes in Section 3.4. The starting
paper [4] is an exception that joins multi-UAV planning with a component
energy model, but its plan is computed offline by a single optimizer. In the reviewed sources, online cooperative planning and detailed
energy modeling are therefore studied mostly apart.

**G2 — The energy cost of cooperation messages is not quantified.** A
cooperating swarm exchanges messages all the time, and Arshid et al. note that
online decisions need "a robust communication structure" [3, p. 32]. Yet
Beigi et al. do not list communication among the consumption factors
[1, pp. 2–5]; it appears only inside some of the models they review, for
example as one empirical factor of a battery-aware model [1, p. 7] or as
transmission energy in UAV-enabled multicasting [1, pp. 9–10]. Alam et al.
note that frequent pilot signals for channel estimation cause "a waste of resources and delays in
communication" [2, p. 6], without numbers. The energy model of the starting
paper covers flight only [4, pp. 3–5]; communication appears there only in a
related work it cites [4, p. 2]. None of the four quantifies the cost of the
messages UAVs exchange in order to cooperate.

**G3 — No common metric.** "There is still no internationally recognised
uniform metric for trajectory planning" [3, p. 37], which makes the methods of
Section 3.3 hard to compare.

---

## 5. Case study: classifying a rotating V-shaped swarm

To answer Q3, this article classifies a simulated swarm (GrADySim). Its main formation, the Core, has nine UAVs in a V shape, 29 m apart,
and rotates around its centroid once every 60 s; with a 30 m radio range,
each UAV only reaches its neighbors in the V. Four satellite UAVs fly along
fixed radial axes, collect readings from 12 ground sensors and deliver them to
the Core when they dock at a wing tip. Messages cross the Core by multi-hop
routing, and UAVs publish and subscribe to topics; three Core UAVs also keep
a replicated copy of the publish/subscribe state.

**Table 2.** The case-study swarm classified in the taxonomy of Section 3.

| Axis | Case study | Comment |
|---|---|---|
| Who decides | decentralized, local | the apex follows a fixed plan; every other Core UAV follows the beacon of its parent in the V; satellites use beacons only to dock |
| When | offline paths, online routing | the paths are fixed (rotation for the Core, radial axes for satellites); only message routing adapts online, from neighbor beacons |
| How | no path-planning method | a fixed kinematic rule, outside the families of Section 3.3 (closest: traditional); routing is a separate network layer |
| Energy model | none for flight; linear count for radio | flight: raw distance and time in motion per UAV, no energy model; radio: weighted count of packets sent and received |

**What the energy model changes.** The swarm shows why the model choice of
Section 3.4 matters, using only its geometry. Even inside the simplest class,
the choice of variable changes the picture. Linear in *distance*: the wing
tips, which fly about 37.5 km in one hour, spend about 3.2 times more than the
UAVs nearest the center (about 11.8 km). Linear in *time*: all nine Core UAVs
fly the same 60 minutes and spend about the same. The two variants rank the
UAVs differently, so they would also suggest different UAVs to relieve first.
Deciding between them needs a model in which power depends on speed (the
physics-based or data-driven classes), since the Core UAVs fly at different
speeds (about 3.3 to 10.4 m/s). The model of the starting paper [4] would not
settle it as is, because it assumes a single cruising speed [4, p. 2]. The simulation does not implement such a model,
so this is presented as a limitation rather than a result.

**Communication.** For G2, the simulation counts packets per node, weighting
each transmission as 1 and each reception as 0.5 (relative units, not
joules). On average, the three Core UAVs that keep the replicated state carry
about 15% more load than the other Core UAVs, and in both groups most of the
load (about 68–75%) is periodic beacons and other link-layer traffic. This shows *where* the communication load of cooperation
concentrates, but not how much energy it costs.

**An example of a cooperative "who goes where" decision.** The swarm cannot
fly longer than its batteries. A natural cooperative decision is therefore
battery replacement: which UAV leaves the formation, when, and along which
path to a charging station, so that the rest of the swarm keeps working. In a V
where each UAV only reaches its neighbors, any UAV other than a wing tip
splits the network when it leaves. This decision touches all four axes of the
taxonomy: it can be centralized or decentralized, planned offline or decided
online, solved by any of the method families, and it depends on the energy
model, which says *when* each UAV must leave. It is left as a direction for
future work.

## 6. Conclusion and directions

This article organized three reviews into a taxonomy of cooperative,
energy-aware path planning for UAV swarms, placed the starting paper of the
topic within it, and used the taxonomy to classify a simulated swarm. In short,
the three questions can be answered as follows.

- **Q1.** Cooperative path planning can be classified by who decides
  (centralized or decentralized, local or collective), when (offline, online
  or hybrid) and how (traditional, bio-inspired, AI-based or hybrid methods,
  solving what is, for several UAVs, a multiple traveling salesman problem).
- **Q2.** Energy models can be grouped into linear, physics-based and
  data-driven classes; according to the energy review, most of the
  research assumes the linear class. The starting paper is an exception, with
  a component model, but plans offline and centrally.
- **Q3.** The case-study swarm is decentralized, with fixed (offline) paths and
  online routing, no path-planning algorithm and no flight energy model. Even
  so, it shows that the choice of energy model changes which UAVs look most
  loaded.

From the gaps and the case study, four directions for future work emerge:

1. online, decentralized planning that uses a speed-dependent energy model
   instead of a linear one;
2. counting the energy of the messages that cooperation requires, so that
   communication enters the same budget as flight;
3. treating battery replacement as part of cooperative planning, deciding
   which UAV leaves, when and by which path, without breaking the swarm's
   network;
4. a common metric, so that methods from different families can be compared
   on the same scenarios.

## References

1. Beigi, P.; Rajabi, M. S.; Aghakhani, S. "An Overview of Drone Energy
   Consumption Factors and Models". arXiv:2206.10775 (2022).
2. Alam, M. M.; Aarafat, M. Y.; Hossain, T. "Variations in Multi-Agent
   Actor-Critic Frameworks for Joint Optimizations in UAV Swarm Networks:
   Recent Evolution, Challenges, and Directions". arXiv:2410.06627 (2024).
3. Arshid, K.; Krayani, A.; Marcenaro, L.; Gomez, D. M.; Regazzoni, C. "Toward
   Autonomous UAV Swarm Navigation: A Review of Trajectory Design Paradigms".
   Sensors 25(18), 5877 (2025). DOI 10.3390/s25185877.
4. Qi, Y.; Jiang, H.; Huang, G.; Yang, L.; Wang, F.; Xu, Y. "Multi-UAV path
   planning considering multiple energy consumptions via an improved bee
   foraging learning particle swarm optimization algorithm". Scientific
   Reports 15, 14755 (2025). DOI 10.1038/s41598-025-99001-z.
