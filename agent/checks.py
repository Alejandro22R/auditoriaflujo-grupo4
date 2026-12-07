"""Comprobaciones que el ejecutor corre en un proceso aparte para cada hipótesis."""

from __future__ import annotations

import random
from collections import deque

from agent.bank import build, instance_bank
from agent.evaluator import evaluate
from algorithms.maxflow import edmonds_karp, ford_fulkerson, min_cut
from validators.report import make_report
from validators.reference import reference_value


def _all_clean(seed, key):
    for name, net, s, t in instance_bank(seed):
        problems = evaluate(net, s, t)[key]
        if problems:
            return {"ok": False, "instancias": len(instance_bank(seed)), "contraejemplo": name, "detalle": problems[0]}
    return {"ok": True, "instancias": len(instance_bank(seed))}


def h_feasible(seed):      return _all_clean(seed, "V1_flujo")
def h_certificate(seed):   return _all_clean(seed, "V2_corte")
def h_networkx(seed):      return _all_clean(seed, "V4_networkx")
def h_bound(seed):         return _all_clean(seed, "V3_cota")
def h_shortest(seed):      return _all_clean(seed, "V5_camino_corto")


def h_ek_equals_ff(seed):
    for name, net, s, t in instance_bank(seed):
        a, b = edmonds_karp(net, s, t).value, ford_fulkerson(net, s, t).value
        if a != b:
            return {"ok": False, "contraejemplo": name, "detalle": f"EK={a}, FF={b}"}
    return {"ok": True, "instancias": len(instance_bank(seed))}


def h_edge_order(seed):
    rng = random.Random(seed)
    for name, net, s, t in instance_bank(seed):
        edges = [(u, v, c) for _, u, v, c in net.edges()]
        rng.shuffle(edges)
        if edmonds_karp(build(net.n, edges), s, t).value != edmonds_karp(net, s, t).value:
            return {"ok": False, "contraejemplo": name, "detalle": "el valor depende del orden de las aristas"}
    return {"ok": True, "instancias": len(instance_bank(seed))}


def _min_cut_sides(net, s, t):
    """Los dos cortes mínimos extremos: S1 (alcanzables desde s) y S2 (complemento de los que alcanzan t)."""
    edmonds_karp(net, s, t)
    s1 = min_cut(net, s).source_side
    reach_t, queue = {t}, deque([t])
    while queue:
        v = queue.popleft()
        for e in net.adj[v]:           # e va de v a to[e]; e ^ 1 va de to[e] a v
            u = net.to[e]
            if net.cap[e ^ 1] > 0 and u not in reach_t:
                reach_t.add(u)
                queue.append(u)
    s2 = set(range(net.n)) - reach_t
    return s1, s2


def h_unique_cut(seed):
    for name, net, s, t in instance_bank(seed):
        s1, s2 = _min_cut_sides(net, s, t)
        if s1 != s2:
            return {"ok": False, "contraejemplo": name,
                    "detalle": f"dos cortes mínimos distintos: S1={sorted(s1)}, S2={sorted(s2)}"}
    return {"ok": True, "instancias": len(instance_bank(seed))}


def h_cut_value_unique(seed):
    for name, net, s, t in instance_bank(seed):
        s1, s2 = _min_cut_sides(net, s, t)
        value = reference_value(make_report(net, s, t, edmonds_karp(net, s, t)))
        for side in (s1, s2):
            cap = sum(c for _, u, v, c in net.edges() if u in side and v not in side)
            if cap != value:
                return {"ok": False, "contraejemplo": name, "detalle": f"corte de capacidad {cap}, flujo {value}"}
    return {"ok": True, "instancias": len(instance_bank(seed))}


def h_ek_not_more_than_ff(seed):
    for name, net, s, t in instance_bank(seed):
        e, f = edmonds_karp(net, s, t).augmentations, ford_fulkerson(net, s, t).augmentations
        if e > f:
            return {"ok": False, "contraejemplo": name, "detalle": f"EK usó {e} aumentos y FF {f}"}
    return {"ok": True, "instancias": len(instance_bank(seed))}


def h_ff_classic_2c(seed):
    """Afirmación del asistente de IA al escribir el banco: en la red clásica de 4 vértices
    (s->a, s->b, a->t, b->t con capacidad c y a->b con capacidad 1) Ford-Fulkerson con DFS
    necesita del orden de 2c aumentos. Se comprueba ejecutándola."""
    for c in (10, 100, 1000):
        net = build(4, [(0, 1, c), (0, 2, c), (1, 2, 1), (1, 3, c), (2, 3, c)])
        aug = ford_fulkerson(net, 0, 3).augmentations
        if aug < c:
            return {"ok": False, "contraejemplo": f"c={c}",
                    "detalle": f"Ford-Fulkerson con DFS usó {aug} aumentos (la afirmación esperaba del orden de {2 * c})"}
    return {"ok": True, "instancias": 3}


CHECKS = {
    "feasible": h_feasible, "certificate": h_certificate, "networkx": h_networkx,
    "ek_equals_ff": h_ek_equals_ff, "edge_order": h_edge_order, "bound": h_bound,
    "shortest": h_shortest, "unique_cut": h_unique_cut, "cut_value_unique": h_cut_value_unique,
    "ek_not_more_than_ff": h_ek_not_more_than_ff, "ff_classic_2c": h_ff_classic_2c,
}
