from typing import Tuple

from src.node import SwarmNode
from src.pubsub import PubSubCore, PubSubSatellite
from src.routing.dtn_mixin import DTNMixin
from src.routing.flooding_mixin import FloodingMixin
from src.routing.geocast_mixin import GeocastMixin
from src.routing.routing_adapter import RoutingCoreAdapter, RoutingSatelliteAdapter, RadioGate
from src.routing.swcore_mixin import SwCoreMixin
from src.routing.swcore import SWCoreMixin as RefSwCore
from src.viz import SwarmVizMixin

PROTOCOLS = {
    "flooding": FloodingMixin,
    "geocast": GeocastMixin,
    "dtn": DTNMixin,
    "swcore": SwCoreMixin,
}
# SwCore reutilizado do routing-ricardo: o mixin dele só vai nos nós do Core
REF_SWCORE = {
    "core": (RadioGate, RefSwCore, RoutingCoreAdapter),
    "satellite": (RadioGate, RoutingSatelliteAdapter),
}
# Pub/Sub (T2) sobre o SwCore do routing-ricardo: a camada de pub/sub vem antes do roteamento
PUBSUB = {
    "core": (RadioGate, PubSubCore, RefSwCore, RoutingCoreAdapter),
    "satellite": (RadioGate, PubSubSatellite, RoutingSatelliteAdapter),
}


def _mixins(protocol: str, role: str) -> Tuple[type, ...]:
    if protocol == "swcore_ref":
        return REF_SWCORE[role]
    if protocol == "pubsub":
        return PUBSUB[role]
    return (PROTOCOLS[protocol],)


def make_node(protocol: str, viz: bool = False, role: str = "core") -> type:
    """
    Factory que combina os mixins de roteamento com o nó do cenário (mixins
    antes da classe base). Nos protocolos do T1 a classe é a mesma para os 13
    nós (o papel vem do ID); no SwCore do routing-ricardo, Core e satélites usam
    classes diferentes (também no Pub/Sub, que roda sobre ele).
    """
    bases = _mixins(protocol, role) + (SwarmNode,)
    name = f"Node_{protocol}_{role}"
    if not viz:
        return type(name, bases, {})
    return type(name, (SwarmVizMixin,) + bases, {"_protocol_name": protocol})
