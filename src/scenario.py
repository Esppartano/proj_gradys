"""
Cenário Swarm Core: papéis, plano de voo compartilhado e árvore.

Funções puras (sem GrADySim). O "plano compartilhado" é o que cada nó sabe
antes da missão (não é conhecimento global em tempo de execução):
- a geometria do V e a lei de rotação (o líder voa por ela);
- o eixo e o ponto de acoplamento de cada satélite (o GeoCast usa como
  posição prevista do destino).

IDs: 0..8 = Core (C1 ápice, C2..C5 asa direita, C6..C9 asa esquerda),
9..12 = satélites (S1 leste, S2 norte, S3 oeste, S4 sul).
"""
from math import cos, hypot, radians, sin
from random import Random
from typing import Dict, List, Optional, Tuple

from src import config

from src.config import (
    AWAY_DISTANCE, CENTER, CORE_ALT, DOCK_MARGIN, L, ROTATION_OMEGA,
    SATELLITE_ALT, SATELLITE_AXES, V_HALF_ANGLE,
)

Position = Tuple[float, float, float]

CORE = list(range(0, 9))
SATELLITES = list(range(9, 13))
ENDPOINTS = SATELLITES
ALL_NODES = CORE + SATELLITES
# Sensores (cenário do T2): 3 por eixo, ids consecutivos em cada eixo (há par e ímpar em todos)
SENSORS = list(range(len(ALL_NODES), len(ALL_NODES) + 3 * len(SATELLITES)))  # criados depois dos demais
SENSOR_SAT = {s: SATELLITES[(s - SENSORS[0]) // 3] for s in SENSORS}  # sensor → satélite do eixo
APEX = 0

# Árvore geradora do Core (já criada): as arestas do V
TREE_EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 6), (6, 7), (7, 8)]
TREE_NEIGHBORS: Dict[int, List[int]] = {n: [] for n in CORE}
for _a, _b in TREE_EDGES:
    TREE_NEIGHBORS[_a].append(_b)
    TREE_NEIGHBORS[_b].append(_a)

# Pub/Sub: 3 PSPeers afastados e distribuídos ao longo do V (enunciado): o líder C1 e o
# 3º nó de cada asa (C4, C8). PSPeers consecutivos ficam a 3 saltos, e o V se divide
# em 3 grupos iguais, cada nó a ≤ 1 salto do seu PSPeer: C3/C5 → C4, C2/C6 → C1,
# C7/C9 → C8.
PSPEERS = (0, 3, 7)
PSPEER_ANY = -1  # destino "PSPeer mais próximo" (escolhido pelo 1º nó do Core, pela RT do SwCore)


# Líder de mobilidade de cada nó (cascata pela árvore; o ápice não segue ninguém)
FORMATION_PARENT = {1: 0, 2: 1, 3: 2, 4: 3, 5: 0, 6: 5, 7: 6, 8: 7}


def label(node_id: int) -> str:
    if node_id in CORE:
        return f"C{node_id + 1}"
    if node_id in SENSORS:
        return f"X{node_id}"
    return f"S{node_id - 8}"


def role(node_id: int) -> str:
    if node_id in CORE:
        return "core"
    if node_id in SENSORS:
        return "sensor"
    return "satellite" if node_id in SATELLITES else "desconhecido"


def region(node_id: int) -> str:
    """Região de origem no Pub/Sub: eixo do satélite (N/E/S/W) ou C (Core)."""
    if node_id in CORE:
        return "C"
    sat = SENSOR_SAT.get(node_id, node_id)  # sensor: o eixo do seu satélite
    return {0: "E", 90: "N", 180: "W", 270: "S"}[SATELLITE_AXES[sat]]


SAT_BY_REGION: Dict[str, int] = {region(s): s for s in SATELLITES}  # eixo → satélite


# ── Geometria do V (referencial que gira com a formação) ──────────────────
#   u = lateral (perpendicular ao eixo do V); v = recuo atrás do ápice, ao longo
#   do eixo. A origem é o centroide do V: a formação gira em torno dele, e as
#   duas pontas (C5 e C9), simétricas em relação ao eixo, ficam à mesma
#   distância do centro — são as extremidades que varrem o perímetro.

V_SLOTS: Dict[int, Tuple[float, float]] = {}
PERIMETER_RADIUS = 0.0  # raio do nó mais afastado do centro (perímetro varrido pela rotação)
DOCK_RADIUS = 0.0


def set_spacing(spacing: float) -> None:
    """Monta o V com `spacing` m entre vizinhos (L no T1, L_T2 no T2; o motor chama a
    cada execução). Atualiza os slots e os raios de perímetro e de acoplamento."""
    global PERIMETER_RADIUS, DOCK_RADIUS
    du, dv = spacing * sin(V_HALF_ANGLE), spacing * cos(V_HALF_ANGLE)
    centroid_v = dv * 2 * (1 + 2 + 3 + 4) / 9  # recuo médio dos 9 nós
    V_SLOTS.clear()
    V_SLOTS[APEX] = (0.0, -centroid_v)
    for k in range(1, 5):
        V_SLOTS[k] = (k * du, k * dv - centroid_v)        # asa direita: C2..C5
        V_SLOTS[4 + k] = (-k * du, k * dv - centroid_v)   # asa esquerda: C6..C9
    PERIMETER_RADIUS = max(hypot(*uv) for uv in V_SLOTS.values())
    DOCK_RADIUS = PERIMETER_RADIUS + DOCK_MARGIN


set_spacing(L)


def to_world(u: float, v: float, angle: float) -> Tuple[float, float]:
    """Vetor (u, v) do referencial girante → (x, y) do mundo (sem o centro)."""
    return u * cos(angle) + v * sin(angle), u * sin(angle) - v * cos(angle)


def formation_angle(t: float) -> float:
    return ROTATION_OMEGA * t


def slot_position(slot: int, t: float) -> Position:
    """Posição planejada do slot no instante t."""
    x, y = to_world(*V_SLOTS[slot], formation_angle(t))
    return (CENTER[0] + x, CENTER[1] + y, CORE_ALT)


def rotate(position: Position, angle: float) -> Position:
    """Gira a posição em torno de CENTER (sentido da formação)."""
    x, y = position[0] - CENTER[0], position[1] - CENTER[1]
    c, s = cos(angle), sin(angle)
    return (CENTER[0] + x * c - y * s, CENTER[1] + x * s + y * c, position[2])


def slot_offset(child: int, parent: int, angle: float) -> Tuple[float, float]:
    """Deslocamento (x, y) do filho em relação ao pai na formação."""
    (uc, vc), (up, vp) = V_SLOTS[child], V_SLOTS[parent]
    return to_world(uc - up, vc - vp, angle)



# ── Falha de core ──────────────────────────────────────────────────────────

def failed_core(t: float) -> Optional[int]:
    """Nó do Core incomunicável no instante t (None se nenhum). Simula o canal:
    nenhum protocolo consulta isto para decidir rotas."""
    if not config.CORE_FAILURE:
        return None
    since = t - config.FAILURE_OFFSET
    k = int(since // config.FAILURE_PERIOD)
    if k <= 0 or since - k * config.FAILURE_PERIOD >= config.FAILURE_DURATION:
        return None
    return _failure_core(k)


def _failure_core(k: int) -> int:
    return Random(config.FAILURE_SEED * 1000 + k).choice(CORE)


def failure_windows(duration: float) -> List[Tuple[float, float, int]]:
    """Falhas que começam antes de `duration`: (início, fim, nó do Core). Só para métricas."""
    if not config.CORE_FAILURE:
        return []
    count = int((duration - config.FAILURE_OFFSET - 1e-9) // config.FAILURE_PERIOD)
    starts = [(k, config.FAILURE_OFFSET + k * config.FAILURE_PERIOD) for k in range(1, count + 1)]
    return [(start, start + config.FAILURE_DURATION, _failure_core(k)) for k, start in starts]


# ── Satélites ──────────────────────────────────────────────────────────────

def axis_point(sat: int, radius: float) -> Position:
    angle = radians(SATELLITE_AXES[sat])
    return (CENTER[0] + radius * cos(angle), CENTER[1] + radius * sin(angle), SATELLITE_ALT)


def satellite_dock(sat: int) -> Position:
    """Ponto de acoplamento: no eixo do satélite, 5 m além do perímetro."""
    return axis_point(sat, DOCK_RADIUS)


def satellite_away(sat: int) -> Position:
    """Ponto de afastamento: mais para fora, no mesmo eixo."""
    return axis_point(sat, DOCK_RADIUS + AWAY_DISTANCE)


def planned_position(node_id: int) -> Position:
    """Posição que o plano compartilhado atribui a um satélite (usada pelo GeoCast)."""
    return satellite_dock(node_id)


def sensor_position(sensor: int) -> Position:
    """No eixo do seu satélite, além do ponto de acoplamento, com desvio lateral alternado."""
    i = (sensor - SENSORS[0]) % 3
    angle = radians(SATELLITE_AXES[SENSOR_SAT[sensor]])
    radius = DOCK_RADIUS + config.SENSOR_OFFSETS[i]
    side = config.SENSOR_LATERAL * (1 if i % 2 == 0 else -1)
    return (CENTER[0] + radius * cos(angle) - side * sin(angle),
            CENTER[1] + radius * sin(angle) + side * cos(angle), 0.0)


def sensor_topic(sensor: int) -> str:
    """Enunciado: sensor par → T2; ímpar → T1."""
    return "T2" if sensor % 2 == 0 else "T1"


def initial_position(node_id: int) -> Position:
    if node_id in CORE:
        return slot_position(node_id, 0.0)
    if node_id in SENSORS:
        return sensor_position(node_id)
    # T2: o satélite começa afastado e se aproxima em linha reta; T1: espera no ponto de acoplamento
    return satellite_away(node_id) if config.T2_SCENARIO else satellite_dock(node_id)
