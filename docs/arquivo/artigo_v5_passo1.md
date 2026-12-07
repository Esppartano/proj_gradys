# Connectivity-Aware Battery Replacement Planning for Moving UAV Swarms: A Review and a Proposal

> Draft text (English). Built section by section from `docs/artigo_esqueleto.md`
> (draft 5) and `docs/notas_artigo.md`. Citations use the numbering of the
> skeleton's reference list (publication order). **TODO** marks open checks.
> Status: §1–§2 drafted (step 1 of 6).

---

## Abstract

*(written last — step 6)*

---

## 1. Introduction

Battery capacity limits how long a UAV swarm can provide a service. As
Arribas et al. note, "the bottleneck in the adoption of UAVs no longer lays
in architectural and protocol challenges and constraints, but rather in the
limited energy" [7, p. 1]. A mission that outlasts one battery therefore needs
some UAVs to leave, recharge or swap their batteries, and return. For a swarm
that also acts as a communication network, each departure has a second cost:
"the need to recharge a UAV (or change its battery) affects the service
provided by the network of UAV [sic]" [7, p. 1].

Energy management for UAV swarms can be grouped into three families:
multi-agent reinforcement learning, which jointly optimizes trajectories,
speed and transmission parameters [11], [14]; swarm-intelligence
metaheuristics, which plan energy-aware routes offline [12]; and rotational
scheduling with battery replacement, which decides when each UAV returns to a
ground station [6], [7], [10]. The third family is expected to keep part of
the swarm in service, and its network connected, while other UAVs recharge.
Whether the network actually remains connected is, however, rarely checked in
the works we review: most replacement planners count UAVs and flight time, not
links or messages.

This paper reviews the field in chronological order, from 2018 to 2025, and
asks what has not yet been analyzed. Two questions guide it:

- **RQ-A (main):** how should battery replacements be planned in a *moving* swarm so that its network remains operational, and what does a departure cost at
  the level of delivered messages?
- **RQ-B:** is communication energy relevant to the energy budget of such a
  swarm?

Our contributions are:

1. a chronological map of replacement planning, energy models and energy-aware
   path planning (§3);
2. an analysis of gaps and test weaknesses (§4), the main one being that,
   in the reviewed literature, connectivity-aware replacement has been studied
   only for static deployments and at graph level;
3. a formulation of connectivity-aware replacement planning for a moving
   formation, with an evaluation design (§5);
4. an analytical bound, grounded in published measurements, showing that
   for an 802.11-class radio on a multirotor of a few hundred watts,
   communication energy stays below 1% of propulsion, which answers RQ-B (§5);
5. an analytic application of the reviewed methods to a case-study swarm, a
   rotating V formation of nine UAVs (§6).

---

## 2. Background

### 2.1 Energy of a multirotor UAV

The energy a multirotor spends depends on its design, its environment, its
dynamics and its operation; weight and payload have the largest effect
[9, p. 2]. There
is no agreed model: "a general consensus on the energy consumption model is yet
to be reached" [8, p. 1]. The choice matters, because "different energy models
can produce very different routes, with several energy models resulting in
energy infeasible drone routes" [9, p. 12]. On a held-out test flight of a
DJI Matrice 100, the mean absolute error of five level-flight models ranges
from 21.77 W to 9.53 W, a factor of about 2.3, and a learned (LSTM) model
reaches 4.91 W [8, Tab. 2, pp. 8–9].

For rotary-wing UAVs, Zeng et al. [3] give a closed-form propulsion model in
which power depends on forward speed: it starts at the hover power, decreases
at moderate speeds, and grows again at high speed because of parasite drag.
Gao et al. [4] fitted the parameters of this model to about 12,000
power–speed measurements on a quadrotor and report that "the measured result
matches quite well with the theoretical model curve" [4, p. 6]. With their fitted
parameters, however, the curve "first increases then decreases, and then
increases" [4, p. 6]: at low speed, whether power rises or falls with speed depends on
the airframe. We therefore use the model with Zeng's parameters only for
relative comparisons (§6), and flag this as a limitation.

Communication and avionics are usually reported as a small share of the
budget, "minimal in contribution but not negligible" [8, p. 3] (a secondary
citation in [8]; **TODO:** cite the primary source or keep it flagged).
Gao et al. measured about 0.8 W for communication on their quadrotor, against
"several hundreds of watts" in flight [4, p. 3].

### 2.2 Swarm network basics

A UAV swarm that relays data forms a multi-hop network: messages travel from
UAV to UAV until they reach their destination. Each UAV keeps a routing table
and learns its neighbors through periodic beacons; a neighbor that stays
silent longer than a timeout is dropped, and routes are recomputed. When a
UAV that carries many routes leaves, the network may split into parts that
cannot reach each other (a *partition*). Recomputing routes does not repair
a partition: it lasts until the UAV returns, a spare takes its place, or the
motion of the swarm reconnects the parts. Betweenness centrality, the sum over
pairs of other nodes of the fraction of shortest paths that pass through a node,
measures how topologically important each UAV is (it does not weight
traffic); Sanchez-Aguero et al. [5] use it to schedule replacements.

**Case-study swarm.** Throughout the paper we use one swarm as a running
example. Its Core is a formation of nine UAVs in a V shape, 20 m apart, which
rotates around its centroid once every 60 s. With a 30 m radio range, each UAV
only reaches its neighbors in the V, so the network is a path of nine nodes:
the apex (C1), three inner nodes on each wing (C2–C4, C6–C8), and the two
wing tips (C5, C9).
Every Core UAV sends a beacon with its routing table every 0.2 s; routing
drops a neighbor after 0.4 s of silence (the formation controller after
1 s). Four satellite UAVs fly along fixed axes, collect readings from 12
ground sensors, and, when they dock at a wing tip, publish those readings into
the Core and pull the messages of the topics they subscribe to;
Core UAVs also publish and subscribe to messages themselves. Because the V is a path, any UAV other than a tip splits the
network when it leaves.

---

## 3. Chronological review

*(step 2)*

## 4. Gaps and test weaknesses

*(step 3)*

## 5. Proposal: connectivity-aware replacement planning

*(step 4)*

## 6. Application to the case-study swarm

*(step 5)*

## 7. Threats to validity

*(step 6)*

## 8. Conclusion

*(step 6)*

## References

*(step 6 — use the list in `docs/artigo_esqueleto.md`)*
