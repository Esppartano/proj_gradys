"""
Pub/Sub distribuído sobre o SwCore do routing-ricardo (T2).

Camadas (enunciado, seção 1): o SwCore do routing-ricardo (`routing/swcore.py`)
dá as rotas — caminho até o PSPeer mais próximo e até cada nó do Core (path
vector nos beacons) e entrega a satélites com armazenamento até a reconexão. Este
módulo gerencia tópicos, assinaturas e filtros, decide quem deve receber cada
publicação e pede o encaminhamento ao SwCore; o publicador não conhece os
assinantes.

Clientes (os 13 nós)
--------------------
- Região de origem: o eixo do satélite (N/E/S/W) ou C (Core).
- A cada PS_INTERVAL s, cada nó pode criar uma assinatura (PS_SUBSCRIBE_PROB):
  tópico sorteado (T1 ou T2) e filtro sorteado (subconjunto não vazio das regiões).
  Uma assinatura nova de um tópico que o nó já assina substitui o filtro anterior,
  então surgem assinaturas novas até o fim da missão.
- Nós do Core publicam num tópico sorteado (PS_PUBLISH_PROB por sorteio).
- Satélites publicam ao encontrar um sensor (`sensor.py`), uma vez por sensor a cada
  viagem (entre dois desacoplamentos): sensor par → T2, ímpar → T1 (enunciado). A publicação nasce na coleta e fica no satélite até o
  acoplamento: só acoplados os satélites falam com o Core. Uma assinatura feita
  longe do Core vai na próxima solicitação.

PSPeers (PSPEERS, em `scenario.py`)
-----------------------------------
Guardam a fila de cada tópico (todas as publicações, em ordem de criação) e as
assinaturas (assinante, tópico, filtro). O PSPeer que recebe a assinatura do
cliente é o PSPeer de casa daquele par (assinante, tópico).

Entrega (regra do enunciado: o assinante recebe toda a fila do tópico desde a
criação, respeitando o filtro; ao retornar e solicitar, só as não lidas)
- Assinante do Core: o PSPeer de casa manda a fila desde a criação ao receber a
  assinatura (em ordem, um pacote por publicação) e, depois, cada publicação que chega à sua fila
  (do cliente ou por sync). O pedido de assinatura leva o que o assinante já leu
  naquele tópico: ao trocar o filtro, a casa manda só o que falta pelo filtro novo.
  Se a assinatura nova chegar a outro PSPeer, ele vira a casa, e a antiga deixa de
  ser ao receber o sync dela. Cada par (assinante, publicação) tem um só remetente,
  exceto quando esse sync se perde numa falha (sem retransmissão): até a próxima
  assinatura do mesmo tópico, as duas casas empurram (o assinante descarta a cópia).
  Por que a casa, e não o PSPeer que recebeu a publicação: com o sync sem
  retransmissão, uma assinatura cujo sync se perde (cruzou um nó em falha) não
  chegaria aos outros PSPeers, e o assinante deixaria de receber as publicações
  deles até o fim da missão; com a casa, um sync perdido custa só aquela mudança.
  Em operação normal (3 PSPeers, o mais próximo vivo ao assinar), a casa fica a
  ≤ 1 salto dos seus assinantes do Core.
- Satélite: ao acoplar, solicita as não lidas ao PSPeer mais próximo do hub,
  enviando as suas assinaturas e o que já leu. O PSPeer responde com as
  publicações da fila que passam no filtro e ainda não foram lidas, uma entrada
  por publicação, pelo SwCore do routing-ricardo, que a guarda no Core se o satélite já saiu.

Sincronização (mensagem `pubsub_sync`; enunciado: "multicast de sincronização
contendo as mudanças aos demais nós do core, sem retransmissão; os PSPeers
armazenam, os demais descartam"). Cada mudança que um PSPeer recebe de um cliente
— assinatura nova ou publicação nova (as cópias são completas: tópicos e
assinaturas) — vira um multicast ao Core. Como o rádio do Core só alcança os
vizinhos da árvore, o multicast é uma inundação: cada nó do Core repassa cada
sync uma única vez (TTL SWCORE_MAX_HOPS); PSPeers guardam a mudança, os demais só
repassam e descartam. Sem retransmissão nem ACK: um sync que cruza um nó em falha
se perde para o outro lado: os assinantes de casa daquele PSPeer não recebem aquela
publicação (perda admitida pelo enunciado), e um satélite pode recebê-la de outro
PSPeer ao solicitar.

Transporte no Core (mensagem `pubsub`): salto a salto pela RT do SwCore do
routing-ricardo (`next_hop_core`), sem ACK. Pedido de cliente vai ao PSPeer mais
próximo (`nearest_pspeer`), escolhido pelo 1º nó do Core que o recebe. Sem rota
(ex.: vizinho em falha), a mensagem espera no nó e é tentada de novo a cada
SWCORE_RETRY_INTERVAL s; as seguintes para o mesmo destino esperam atrás dela
(não a ultrapassam). Como no resto do projeto, o nó não sabe que está em falha
(`scenario.failed_core` só simula o canal): o que ele envia nessa janela se perde.

Elegibilidade (gabarito das métricas): o assinante s deve receber a publicação p
se o último filtro de s para o tópico de p contém a região de p e s não é o autor
de p — inclusive publicações anteriores à assinatura. Uma entrega só é indevida se
nenhum filtro que s teve para o tópico (até a entrega) aceitava a região.
"""
import json
from bisect import insort
from math import ceil
from dataclasses import dataclass, field
from random import Random
from statistics import mean
from typing import Dict, List, Optional, Set, Tuple

from gradysim.protocol.messages.communication import BroadcastMessageCommand, SendMessageCommand

from src import config, scenario
from src.config import (
    CONTACT_DWELL, PS_INTERVAL, PS_PUBLISH_PROB, PS_REGIONS, PS_SEED, PS_SUBSCRIBE_PROB, PS_TOPICS, SWCORE_MAX_HOPS,
    SWCORE_RETRY_INTERVAL,
)
from src.routing import messages as m
from src.routing.swcore import RT_CHECK_TIMER, build_core_paths
from src.routing.dock_protocol import MSG_DOCK_DELIVER
from src.scenario import PSPEER_ANY, label, region, role, sensor_topic
from src.sensor import MSG_SENSOR_DATA

PS_TIMER = "ps_tick"
PS_RETRY_TIMER = "ps_retry"


def eligible(sub: dict, pub: dict) -> bool:
    return sub["subscriber"] != pub["publisher"] and sub["topic"] == pub["topic"] and pub["region"] in sub["filter"]


# ── Métricas de pub/sub (gabarito global, só para medir) ──────────────────
#
# Definições (enunciado, "Métricas a coletar"):
# - MDR: % das publicações que chegaram a TODOS os assinantes elegíveis (só conta
#   publicação com ao menos um elegível). A taxa por par (assinante, publicação) vai
#   à parte.
# - Fora de ordem: entrega que chega depois de uma publicação mais nova do mesmo
#   autor no mesmo tópico, para o mesmo assinante; % sobre as entregas devidas (as que
#   algum filtro do assinante, até a entrega, aceitava).
# - Latência ponta a ponta: da publicação (inserção pelo publicador) à entrega, só nas
#   entregas ao vivo (o filtro vigente na criação já aceitava e nenhum seguinte, até a
#   entrega, recusou); a fila antiga conta da última vez que o assinante passou a
#   aceitar a publicação, em separado (ver `became_eligible`).
# - Recuperação após falha: do fim da falha até, ao mesmo tempo, todos os nós do Core
#   terem rota aos outros 8, o PSPeer mais próximo de antes (árvore inteira) e as linhas
#   de satélite iguais ao estado real (onde cada satélite está acoplado). Amostrada na
#   verificação de RT que o nó C1 já faz a cada 0,1 s (nenhum evento a mais: no GrADySim,
#   um evento extra muda a ordem dos simultâneos); sem recuperação em RECOVERY_HORIZON s,
#   conta como não recuperada. O estado das assinaturas tem métrica própria
#   (convergência e assinaturas que nunca chegaram aos 3 PSPeers).
# - Energia por entrega: energia de rádio (protocolo + enlace) do Core e dos satélites /
#   entregas devidas (`ps_hits`); calculada em `motor._energy_per_delivery`.
# O amostrador só lê o estado dos nós (sem gravar caches); nenhuma decisão de protocolo usa isto.

RECOVERY_HORIZON = 10.0   # s: depois disso, a falha conta como não recuperada


def _tree_hops(source: int) -> Dict[int, int]:
    """Saltos na árvore do Core (todos os nós vivos)."""
    hops, frontier = {source: 0}, [source]
    while frontier:
        nxt = []
        for node in frontier:
            for peer in scenario.TREE_NEIGHBORS[node]:
                if peer not in hops:
                    hops[peer] = hops[node] + 1
                    nxt.append(peer)
        frontier = nxt
    return hops


def healthy_pspeer(core: int) -> int:
    """PSPeer mais próximo com todos os nós vivos (mesmo desempate do SwCore: saltos, id)."""
    hops = _tree_hops(core)
    return min(scenario.PSPEERS, key=lambda p: (hops[p], p))


@dataclass
class PubSubMetrics:
    pubs: Dict[str, dict] = field(default_factory=dict)
    subs: Dict[Tuple[int, str], dict] = field(default_factory=dict)   # (assinante, tópico) → última assinatura
    sub_history: Dict[Tuple[int, str], List[dict]] = field(default_factory=dict)  # todas, em ordem de criação
    sub_known: Dict[str, Dict[int, float]] = field(default_factory=dict)  # assinatura → PSPeer → instante
    # (assinante, pub) → instante da chegada, na ordem de chegada (dict preserva a inserção)
    deliveries: Dict[Tuple[int, str], float] = field(default_factory=dict)
    hops: Dict[Tuple[int, str], int] = field(default_factory=dict)
    duplicates: int = 0
    recovery: List[Optional[float]] = field(default_factory=list)  # por falha (None: não recuperou)
    nodes: Dict[int, object] = field(default_factory=dict)          # só para o amostrador

    def reset(self) -> None:
        self.__init__()

    def record_pub(self, pub: dict) -> None:
        self.pubs[pub["id"]] = pub

    def record_sub(self, sub: dict) -> None:
        key = (sub["subscriber"], sub["topic"])
        self.subs[key] = sub  # a nova substitui o filtro anterior
        self.sub_history.setdefault(key, []).append(sub)

    def valid(self, subscriber: int, pub: dict, at: float) -> bool:
        """Entrega devida: algum filtro que o assinante teve para o tópico até `at`
        aceitava a publicação (um filtro trocado não torna indevida a entrega feita
        pelo anterior)."""
        return any(eligible(sub, pub) for sub in self.sub_history.get((subscriber, pub["topic"]), ())
                   if sub["created_at"] <= at)

    def became_eligible(self, subscriber: int, pub: dict, at: float) -> Tuple[bool, float]:
        """(ao vivo?, instante de referência da latência), olhando os filtros que o
        assinante teve para o tópico até a entrega (`at`):
        - ao vivo: o filtro vigente quando a publicação foi criada já a aceitava e
          nenhum filtro seguinte a recusou; a latência conta da criação;
        - fila antiga: senão; a latência conta da última vez que o assinante passou a
          aceitá-la (se ele a recusou e voltou a aceitar, conta da volta). Se a entrega
          veio por um filtro anterior que outro PSPeer ainda tinha, conta do início do
          último período em que aceitava (nunca depois da entrega)."""
        history = [sub for sub in self.sub_history.get((subscriber, pub["topic"]), ())
                   if sub["created_at"] <= at]
        before = [sub for sub in history if sub["created_at"] <= pub["created_at"]]
        accepting = bool(before) and eligible(before[-1], pub)
        live, since = accepting, pub["created_at"]
        for sub in history:
            if sub["created_at"] <= pub["created_at"]:
                continue
            accepts = eligible(sub, pub)
            if accepts and not accepting:
                since = sub["created_at"]
            if not accepts:
                live = False
            accepting = accepts
        return live, since

    def record_known(self, sub_id: str, pspeer: int, now: float) -> None:
        self.sub_known.setdefault(sub_id, {}).setdefault(pspeer, now)

    def record_delivery(self, subscriber: int, pub: dict, now: float, hops: int) -> None:
        """1ª chegada (o cliente descarta e conta as cópias em `duplicates`)."""
        key = (subscriber, pub["id"])
        self.deliveries[key] = now
        self.hops[key] = hops

    # ── Recuperação após falha ────────────────────────────────────────────

    def routes_ok(self) -> bool:
        """Rotas de entrega refeitas em todo o Core (ver definições acima)."""
        core = [self.nodes[n] for n in scenario.CORE]
        if any(node.radio_down for node in core):
            return False
        truth = {}
        for sat in scenario.SATELLITES:
            node = self.nodes[sat]
            truth[sat] = node.hub if node._docked() else None
        for node in core:
            # mesmas contas de core_paths()/nearest_pspeer() do SwCore, sem gravar o cache do nó
            paths = build_core_paths(node.node_id, {n: data.get("rt") or {} for n, data in node.fresh_neighbors().items()})
            if len(paths) != len(scenario.CORE) - 1:
                return False
            peer = node.node_id if node.node_id in scenario.PSPEERS else \
                min((len(paths[p]), p) for p in scenario.PSPEERS if p in paths)[1]
            if peer != healthy_pspeer(node.node_id):
                return False
            for sat, real in truth.items():
                row = node._rt.get(sat)
                if row is None or row["state"] == "unreachable":
                    seen = None
                elif row["state"] == "direct":
                    seen = node.node_id
                else:
                    seen = row["path"][-1] if row["path"] else row["next_hop"]
                if seen != real:
                    return False
        return True

    # ── Resumo ────────────────────────────────────────────────────────────

    def out_of_order(self, hits: Set[Tuple[int, str]]) -> int:
        """Entregas (devidas) que chegaram depois de uma publicação mais nova do
        mesmo autor no mesmo tópico, para o mesmo assinante (a fila de cada tópico
        é independente: ao assinar T1, a fila antiga de T1 pode chegar depois das
        publicações recentes de T2 do mesmo autor, sem estar fora de ordem)."""
        newest: Dict[Tuple[int, str, int], float] = {}
        late = 0
        for subscriber, pub_id in self.deliveries:  # ordem de chegada
            if (subscriber, pub_id) not in hits:
                continue
            pub = self.pubs[pub_id]
            pair = (subscriber, pub["topic"], pub["publisher"])
            if pub["created_at"] < newest.get(pair, float("-inf")):
                late += 1
            else:
                newest[pair] = pub["created_at"]
        return late

    def eligible_by_pub(self) -> Dict[str, Set[int]]:
        return {pub["id"]: {sub["subscriber"] for sub in self.subs.values() if eligible(sub, pub)}
                for pub in self.pubs.values()}

    def expected(self) -> Set[Tuple[int, str]]:
        return {(s, pid) for pid, subscribers in self.eligible_by_pub().items() for s in subscribers}

    def summary(self, duration: float) -> Dict[str, float]:
        nan = float("nan")
        by_pub = self.eligible_by_pub()
        expected = {(s, pid) for pid, subscribers in by_pub.items() for s in subscribers}
        delivered = set(self.deliveries)
        # entregas devidas (algum filtro do assinante as aceitava): base de latência e ordem
        hits = {(s, pid) for s, pid in delivered if self.valid(s, self.pubs[pid], self.deliveries[(s, pid)])}
        with_subs = [pid for pid, subscribers in by_pub.items() if subscribers]
        complete = [pid for pid in with_subs if all((s, pid) in delivered for s in by_pub[pid])]
        live, backlog = [], []
        for s, pid in hits:
            pub, at = self.pubs[pid], self.deliveries[(s, pid)]
            is_live, since = self.became_eligible(s, pub, at)
            (live if is_live else backlog).append(at - since)
        live.sort()
        late = self.out_of_order(hits)
        # estado das assinaturas: a última de cada (assinante, tópico) chegou aos 3 PSPeers?
        created = {sub["id"]: sub["created_at"] for sub in self.subs.values()}
        n_peers = len(scenario.PSPEERS)
        converged = [max(self.sub_known[sid].values()) - at
                     for sid, at in created.items() if len(self.sub_known.get(sid, ())) == n_peers]
        recovered = [r for r in self.recovery if r is not None]

        def pct(q: float) -> float:  # nearest-rank
            return live[max(0, ceil(q * len(live)) - 1)] if live else nan

        return {
            "ps_pubs": len(self.pubs),
            "ps_pubs_sat": sum(1 for p in self.pubs.values() if scenario.role(p["publisher"]) == "satellite"),
            "ps_subs": sum(len(history) for history in self.sub_history.values()),
            "ps_pubs_with_subs": len(with_subs),
            "ps_mdr": 100.0 * len(complete) / len(with_subs) if with_subs else nan,
            "ps_expected": len(expected),
            "ps_delivered": len(delivered & expected),
            "ps_pair_rate": 100.0 * len(delivered & expected) / len(expected) if expected else nan,
            "ps_hits": len(hits),
            "ps_false_pos": len(delivered - hits),
            "ps_duplicates": self.duplicates,
            "ps_out_of_order": late,
            "ps_out_of_order_pct": 100.0 * late / len(hits) if hits else nan,
            "ps_lat_mean": mean(live) if live else nan,
            "ps_lat_p95": pct(0.95),
            "ps_lat_p99": pct(0.99),
            "ps_live": len(live),
            "ps_backlog_lat_mean": mean(backlog) if backlog else nan,
            "ps_backlog": len(backlog),
            "ps_hops_mean": mean(self.hops[k] for k in hits) if hits else nan,
            "ps_failures": len(self.recovery),
            "ps_recovered": len(recovered),
            "ps_rec_mean": mean(recovered) if recovered else nan,
            "ps_rec_max": max(recovered) if recovered else nan,
            "ps_sub_conv_mean": mean(converged) if converged else nan,
            "ps_sub_unsynced": sum(1 for sid in created if len(self.sub_known.get(sid, ())) < n_peers),
            "ps_throughput": len(hits) / (duration / 60.0),
        }


PS_METRICS = PubSubMetrics()


# ── Estado de um PSPeer ───────────────────────────────────────────────────

class PSPeerState:
    """Cópia de um PSPeer: fila de cada tópico e assinaturas."""

    def __init__(self) -> None:
        self.queue: Dict[str, List[dict]] = {t: [] for t in PS_TOPICS}   # ordem de criação
        self.pub_ids: Set[str] = set()
        self.subs: Dict[Tuple[int, str], dict] = {}                        # (assinante, tópico) → assinatura

    def add_pub(self, pub: dict) -> bool:
        if pub["id"] in self.pub_ids:
            return False
        self.pub_ids.add(pub["id"])
        # desempate numérico (autor, sequência): como texto, "p9_10" viria antes de "p9_9"
        insort(self.queue[pub["topic"]], pub,
               key=lambda p: (p["created_at"], p["publisher"], int(p["id"].split("_")[1])))
        return True

    def add_sub(self, sub: dict) -> bool:
        """Guarda a assinatura se for mais nova que a do mesmo (assinante, tópico),
        substituindo o filtro anterior; False se já a tinha ou se é mais velha."""
        key = (sub["subscriber"], sub["topic"])
        current = self.subs.get(key)
        def order(x: dict) -> Tuple[float, int]:  # numérico: como texto, "s2_9" viria depois de "s2_10"
            return x["created_at"], int(x["id"].split("_")[1])

        if current is not None and order(current) >= order(sub):
            return False
        self.subs[key] = sub
        return True


# ── Cliente (todos os nós) ────────────────────────────────────────────────

class PubSubClient:
    """Assina, publica e recebe. As subclasses dizem como um pedido chega ao PSPeer."""

    def initialize(self) -> None:
        super().initialize()
        self.region = region(self.node_id)
        self._rng = Random(PS_SEED * 1000 + self.node_id)
        self._ps_count = 0
        self.ps_subs: Dict[str, dict] = {}                         # tópico → minha assinatura
        self.ps_read: Dict[str, Set[str]] = {t: set() for t in PS_TOPICS}  # tópico → publicações lidas
        PS_METRICS.nodes[self.node_id] = self  # só para as métricas (amostrador de recuperação)
        self.provider.schedule_timer(PS_TIMER, self._rng.uniform(0, PS_INTERVAL))

    def _ps_id(self, kind: str) -> str:
        self._ps_count += 1
        return f"{kind}{self.node_id}_{self._ps_count}"

    def _ps_to_pspeer(self, body: dict) -> None:
        raise NotImplementedError

    def _ps_tick(self) -> None:
        if self.provider.current_time() > config.TRAFFIC_END:
            return
        if self._rng.random() < PS_SUBSCRIBE_PROB:
            self._subscribe(self._rng.choice(PS_TOPICS))
        if self.role == "core" and self._rng.random() < PS_PUBLISH_PROB:
            self._publish(self._rng.choice(PS_TOPICS))

    def _subscribe(self, topic: str, regions: Optional[List[str]] = None) -> dict:
        """Assina `topic` (se já assinava, o filtro novo substitui o anterior); sem
        `regions`, o filtro é sorteado (os testes passam um fixo)."""
        if regions is None:
            regions = sorted(self._rng.sample(PS_REGIONS, self._rng.randint(1, len(PS_REGIONS))))
        sub = {"id": self._ps_id("s"), "subscriber": self.node_id, "topic": topic, "filter": regions,
               "created_at": self.provider.current_time()}
        self.ps_subs[topic] = sub
        PS_METRICS.record_sub(sub)
        self._note("created", f"Assinou {topic} filtro {{{','.join(regions)}}}")
        self._on_subscribed(sub)
        return sub

    def _on_subscribed(self, sub: dict) -> None:
        raise NotImplementedError

    def _publish(self, topic: str, source: Optional[int] = None) -> dict:
        pub = {"id": self._ps_id("p"), "topic": topic, "region": self.region, "publisher": self.node_id,
               "created_at": self.provider.current_time()}
        if source is not None:
            pub["sensor"] = source
        PS_METRICS.record_pub(pub)
        origin = f" (sensor {label(source)})" if source is not None else ""
        self._note("created", f"Publicou {pub['id']} em {topic}{origin}", "created")
        self._ps_to_pspeer({"kind": "pub", "pubs": [pub]})
        return pub

    def _ps_deliver(self, pubs: List[dict], hops: int) -> None:
        """Chegada de publicações (push do PSPeer de casa ou resposta a uma solicitação)."""
        now = self.provider.current_time()
        for pub in pubs:
            read = self.ps_read[pub["topic"]]
            if pub["id"] in read:
                PS_METRICS.duplicates += 1
                continue
            read.add(pub["id"])
            PS_METRICS.record_delivery(self.node_id, pub, now, pub.get("req_hops", 0) + hops)
            self._note("delivered", f"Recebeu {pub['id']} ({pub['topic']}, de {pub['region']})", "received")

    def handle_timer(self, timer: str) -> None:
        if timer == PS_TIMER:
            self._ps_tick()
            self.provider.schedule_timer(PS_TIMER, self.provider.current_time() + PS_INTERVAL)
            return
        super().handle_timer(timer)


# ── Nó do Core (cliente; PSPeer nos de PSPEERS) ───────────────────────────

class PubSubCore(PubSubClient):
    """Vem antes do SwCore do routing-ricardo na MRO do nó do Core."""

    def initialize(self) -> None:
        super().initialize()
        self.is_pspeer = self.node_id in scenario.PSPEERS
        self.ps_state: Optional[PSPeerState] = PSPeerState() if self.is_pspeer else None
        # (assinante do Core, tópico) de que sou o PSPeer de casa; dict: ordem de inserção (determinística)
        self._home: Dict[Tuple[int, str], None] = {}
        self._ps_pending: List[dict] = []      # mensagens sem rota, em ordem; tentadas de novo
        self._ps_draining = False
        self._ps_deliver_seq = 0
        self._ps_sync_seq = 0
        self._ps_synced: Set[str] = set()      # syncs já repassados (cada um, uma vez)
        # satélite → (instante, ids) da última resposta: um 2º pedido no mesmo contato (ex.: o
        # satélite assinou acoplado) chega antes de a 1ª resposta ser lida e não a repete
        self._sat_recent: Dict[int, Tuple[float, Set[str]]] = {}
        self.provider.schedule_timer(PS_RETRY_TIMER, self.provider.current_time() + SWCORE_RETRY_INTERVAL)
        self._rec_k = 1  # métrica: próxima falha a medir (só o amostrador, C1, usa)

    def _rec_end(self) -> float:
        return config.FAILURE_OFFSET + self._rec_k * config.FAILURE_PERIOD + config.FAILURE_DURATION

    def _sample_recovery(self) -> None:
        """Métrica: após cada falha, amostra até as rotas de entrega estarem refeitas."""
        now = self.provider.current_time()
        end = self._rec_end()
        if now < end - 1e-6:
            return
        ok = PS_METRICS.routes_ok()
        if ok or now - end >= RECOVERY_HORIZON - 1e-6:
            PS_METRICS.recovery.append(max(0.0, now - end) if ok else None)
            self._rec_k += 1

    # ── Cliente ───────────────────────────────────────────────────────────

    def _ps_to_pspeer(self, body: dict) -> None:
        self._ps_route({"msg_type": m.PUBSUB, "dest": PSPEER_ANY, "hops": 0, "body": body})

    def _on_subscribed(self, sub: dict) -> None:
        # leva o que já li no tópico: ao trocar o filtro, a casa manda só o que falta
        self._ps_to_pspeer({"kind": "sub", "sub": sub, "read": sorted(self.ps_read[sub["topic"]])})

    # ── Transporte no Core (RT do SwCore do routing-ricardo) ────────────────────

    def _ps_route(self, msg: dict) -> None:
        """Entra no fim da fila do nó e a fila anda: nada ultrapassa uma mensagem
        mais antiga para o mesmo destino."""
        self._ps_pending.append(msg)
        if not self._ps_draining:  # criada durante uma drenagem (ex.: push ao receber): entra na próxima volta
            self._ps_drain()

    def _ps_drain(self) -> None:
        self._ps_draining = True
        blocked: Set[int] = set()   # destinos sem rota agora: as seguintes esperam atrás
        kept: List[dict] = []
        while self._ps_pending:     # as criadas durante uma volta vêm depois das que já esperavam
            pending, self._ps_pending = self._ps_pending, []
            for msg in pending:
                if msg["dest"] in blocked or not self._ps_try(msg):
                    blocked.add(msg["dest"])
                    kept.append(msg)
        self._ps_pending = kept
        self._ps_draining = False

    def _ps_try(self, msg: dict) -> bool:
        """Entrega aqui ou envia ao próximo salto; False se não há rota agora."""
        if msg["dest"] == PSPEER_ANY:
            peer, _ = self.nearest_pspeer()
            if peer is None:
                return False
            msg["dest"] = peer
        if msg["dest"] == self.node_id:
            self._ps_receive(msg)
            return True
        next_hop = self.next_hop_core(msg["dest"])
        if next_hop is None:
            return False
        if msg["hops"] < SWCORE_MAX_HOPS:  # acima disso, descarta (perda admitida pelo enunciado)
            self.provider.send_communication_command(SendMessageCommand(json.dumps(
                dict(msg, hops=msg["hops"] + 1, sender_id=self.node_id, next_hop=next_hop)), next_hop))
        return True

    def _on_packet(self, raw: dict) -> None:
        if raw.get("msg_type") == m.PUBSUB_SYNC:
            if role(raw.get("sender_id")) == "core":
                self._ps_on_sync(raw)
            return
        if raw.get("msg_type") != m.PUBSUB:
            super()._on_packet(raw)
            return
        sender = raw.get("sender_id")
        if role(sender) == "satellite":
            if sender in self.tethered:  # pedido de um satélite acoplado a mim
                self._ps_route(dict(raw, dest=PSPEER_ANY))
        elif raw.get("next_hop") == self.node_id:
            self._ps_route(raw)

    def _ps_receive(self, msg: dict) -> None:
        body = msg["body"]
        kind = body["kind"]
        if kind == "deliver":
            self._ps_deliver(body["pubs"], msg["hops"])
        elif self.is_pspeer:
            if kind == "pub":
                self._ps_on_pubs([dict(pub, req_hops=msg["hops"]) for pub in body["pubs"]])
            elif kind == "sub":
                self._ps_on_sub(body["sub"], from_client=True, read=body.get("read"))
            elif kind == "pull":
                self._ps_on_pull(body)

    # ── PSPeer ────────────────────────────────────────────────────────────

    def _ps_add_pubs(self, pubs: List[dict]) -> List[dict]:
        """Publicações novas na fila (do cliente ou por sync): vão aos assinantes do Core
        de que sou o PSPeer de casa, um pacote por publicação (ver `_ps_push`). O simulador
        não garante a ordem de dois pacotes enviados no mesmo instante (a fila de eventos
        do GrADySim compara só o horário): a métrica "fora de ordem" mede esse efeito."""
        new = [pub for pub in pubs if self.ps_state.add_pub(pub)]
        for key in self._home:
            sub = self.ps_state.subs[key]
            matching = [pub for pub in new if eligible(sub, pub)]
            if matching:
                self._ps_push(sub["subscriber"], matching)
        return new

    def _ps_on_pubs(self, pubs: List[dict]) -> None:
        """Publicações vindas do cliente (um satélite manda as da viagem juntas): entram
        na fila e vão aos demais PSPeers."""
        new = self._ps_add_pubs(pubs)
        if new:
            self._ps_sync({"pubs": new})

    def _ps_on_sub(self, sub: dict, from_client: bool, read: Optional[List[str]] = None) -> None:
        """Assinatura nova (ou filtro novo para um tópico já assinado). Vinda do
        cliente, sou o PSPeer de casa do assinante: um assinante do Core recebe já a
        fila desde a criação que passa no filtro e que ele ainda não leu (enviada em
        ordem, um pacote por publicação) e, depois, cada publicação que chegar à minha fila. Por sync, só guardo
        a cópia; se eu era a casa, deixo de ser (a assinatura nova tem outra casa)."""
        if not self.ps_state.add_sub(sub):
            return
        key = (sub["subscriber"], sub["topic"])
        PS_METRICS.record_known(sub["id"], self.node_id, self.provider.current_time())
        if not from_client:
            self._home.pop(key, None)
            return
        if role(sub["subscriber"]) == "core":
            self._home[key] = None
            skip = set(read or ())
            backlog = [p for p in self.ps_state.queue[sub["topic"]] if p["id"] not in skip and eligible(sub, p)]
            if backlog:
                self._ps_push(sub["subscriber"], backlog)
        self._ps_sync({"sub": sub})

    # ── Sincronização: multicast (inundação) pelo Core, sem retransmissão ─

    def _ps_sync(self, change: dict) -> None:
        self._ps_sync_seq += 1
        sync_id = f"y{self.node_id}_{self._ps_sync_seq}"
        self._ps_synced.add(sync_id)
        self._ps_broadcast_sync({"msg_type": m.PUBSUB_SYNC, "id": sync_id, "hops": 0, "change": change})

    def _ps_broadcast_sync(self, msg: dict) -> None:
        self.provider.send_communication_command(BroadcastMessageCommand(json.dumps(
            dict(msg, hops=msg["hops"] + 1, sender_id=self.node_id))))

    def _ps_on_sync(self, msg: dict) -> None:
        if msg["id"] in self._ps_synced:
            return  # já repassado: cada nó repassa cada sync uma vez
        self._ps_synced.add(msg["id"])
        # Repassa se há outro vizinho do Core além de quem me mandou (a ponta do V não devolve)
        if msg["hops"] < SWCORE_MAX_HOPS and any(n != msg["sender_id"] for n in self.fresh_neighbors()):
            self._ps_broadcast_sync(msg)
        if not self.is_pspeer:
            return  # os demais nós do Core só repassam e descartam
        change = msg["change"]
        if "pubs" in change:  # saltos: cliente → PSPeer de origem + sync até aqui
            self._ps_add_pubs([dict(pub, req_hops=pub.get("req_hops", 0) + msg["hops"])
                               for pub in change["pubs"]])
        if "sub" in change:
            self._ps_on_sub(change["sub"], from_client=False)

    def _ps_on_pull(self, body: dict) -> None:
        """Satélite acoplado solicitou: responde com as não lidas que passam no filtro,
        menos o que mandei a ele há até CONTACT_DWELL s (ainda a caminho)."""
        sat, now = body["subscriber"], self.provider.current_time()
        sent_at, recent = self._sat_recent.get(sat, (float("-inf"), set()))
        in_flight = recent if now - sent_at <= CONTACT_DWELL else set()
        unread = []
        for sub in body["subs"]:
            self._ps_on_sub(sub, from_client=True)
            skip = set(body["read"].get(sub["topic"], ())) | in_flight
            unread += [p for p in self.ps_state.queue[sub["topic"]] if p["id"] not in skip and eligible(sub, p)]
        if unread:
            self._sat_recent[sat] = (now, in_flight | {p["id"] for p in unread})
            self._ps_to_satellite(sat, unread)

    def _ps_push(self, subscriber: int, pubs: List[dict]) -> None:
        """Um pacote por (publicação, assinante), como no Pub/Sub do repositório
        routing-ricardo ( `PubSubCoreMixin._ps_push`)."""
        for pub in pubs:
            body = {"kind": "deliver", "pubs": [pub]}
            self._ps_route({"msg_type": m.PUBSUB, "dest": subscriber, "hops": 0, "body": body})

    def _ps_to_satellite(self, sat: int, pubs: List[dict]) -> None:
        """Entrega pelo SwCore do routing-ricardo, uma entrada por publicação (como em `_ps_push`):
        direta se o satélite está acoplado aqui, senão pela RT; sem rota, fica no
        `_core_buffer` até ele reconectar."""
        for pub in pubs:
            self._ps_deliver_seq += 1
            entry = {
                "id": f"ps{self.node_id}_{self._ps_deliver_seq}", "origin_face": self.region,
                "dest_face": region(sat), "origin_sat": None, "dest_sat": sat,
                "created_at": self.provider.current_time(), "hops": 0,
                "payload": {"name": f"{pub['id']} para {label(sat)}",
                            "ps": {"kind": "deliver", "pubs": [pub]}},
            }
            self._core_buffer[entry["id"]] = entry
            self._route(entry)

    def handle_timer(self, timer: str) -> None:
        if timer == RT_CHECK_TIMER and config.CORE_FAILURE and self.node_id == scenario.CORE[0]:
            super().handle_timer(timer)  # o SwCore trata a verificação; depois, só leitura
            self._sample_recovery()
            return
        if timer == PS_RETRY_TIMER:
            self._ps_drain()
            self.provider.schedule_timer(PS_RETRY_TIMER, self.provider.current_time() + SWCORE_RETRY_INTERVAL)
            return
        super().handle_timer(timer)


# ── Satélite (cliente) ────────────────────────────────────────────────────

class PubSubSatellite(PubSubClient):
    """Vem antes do adaptador do satélite na MRO. Só fala com o hub, acoplado."""

    def initialize(self) -> None:
        super().initialize()
        self._ps_outbox: List[dict] = []  # pedidos à espera do acoplamento (publicações da viagem)
        self._trip_sensors: Set[int] = set()  # sensores já encontrados nesta viagem

    def _ps_to_pspeer(self, body: dict) -> None:
        self._ps_outbox.append(body)
        self._ps_flush()

    def _on_subscribed(self, sub: dict) -> None:
        if self._docked():  # acoplado: solicita já; senão, vai ao acoplar
            self._ps_pull()

    def _docked(self) -> bool:
        return self.hub is not None and self.flight == "contato"

    def _ps_flush(self) -> None:
        if not self._docked():
            return
        outbox, self._ps_outbox = self._ps_outbox, []
        # As publicações da viagem vão num só pacote até o PSPeer, em ordem de criação
        # (o lote vale só na ida e no sync; a entrega é um pacote por publicação, `_ps_push`)
        pubs = [pub for body in outbox if body["kind"] == "pub" for pub in body["pubs"]]
        outbox = ([{"kind": "pub", "pubs": pubs}] if pubs else []) + [b for b in outbox if b["kind"] != "pub"]
        for body in outbox:
            self.provider.send_communication_command(SendMessageCommand(json.dumps({
                "msg_type": m.PUBSUB, "dest": PSPEER_ANY, "hops": 1, "body": body, "sender_id": self.node_id,
            }), self.hub))

    def _ps_pull(self) -> None:
        """Solicita as não lidas dos tópicos que assina (com o que já leu)."""
        if not self.ps_subs:
            return
        self._ps_to_pspeer({
            "kind": "pull", "subscriber": self.node_id, "subs": list(self.ps_subs.values()),
            "read": {t: sorted(self.ps_read[t]) for t in self.ps_subs},
        })

    def _on_hub(self, hub) -> None:
        super()._on_hub(hub)
        if hub is None and self.flight == "contato":  # saiu do contato: começa outra viagem
            self._trip_sensors.clear()                  # (um link_ack atrasado que expira não conta)
        if self._docked():  # acoplou (um link_ack atrasado, já se afastando, não conta)
            self._ps_flush()
            self._ps_pull()

    def _on_traffic(self, destination: int, name: str) -> None:
        """Acoplamento: no T2 não gera a mensagem ponto a ponto do T1 (publica na coleta)."""

    def _on_packet(self, raw: dict) -> None:
        if raw.get("msg_type") == MSG_SENSOR_DATA:
            sensor = raw.get("sender_id")
            # Um encontro por sensor por viagem (entre dois desacoplamentos): os sensores
            # perto do ponto de acoplamento ficam ao alcance durante a espera e o contato
            if (role(sensor) == "sensor" and sensor not in self._trip_sensors
                    and self.provider.current_time() <= config.TRAFFIC_END):
                self._trip_sensors.add(sensor)
                self._publish(sensor_topic(sensor), source=sensor)
            return
        ps = (raw.get("payload") or {}).get("ps") if raw.get("msg_type") == MSG_DOCK_DELIVER else None
        if ps is None:
            super()._on_packet(raw)
        elif role(raw.get("sender_id")) == "core":
            self._ps_deliver(ps["pubs"], raw["hops"])
