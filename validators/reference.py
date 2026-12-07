"""Referencia independiente: NetworkX (implementación distinta, versionada en requirements)."""

from __future__ import annotations

import networkx as nx

from validators.report import Report


def reference_value(r: Report) -> int:
    """Valor del flujo máximo según NetworkX (suma capacidades de aristas paralelas).

    Condiciones: capacidades enteras no negativas; la red puede tener aristas paralelas
    y antiparalelas, que aquí se agregan antes de llamar a la referencia.
    """
    g = nx.DiGraph()
    g.add_nodes_from(range(r.n))
    for u, v, c in r.edges:
        if g.has_edge(u, v):
            g[u][v]["capacity"] += c
        else:
            g.add_edge(u, v, capacity=c)
    return nx.maximum_flow_value(g, r.s, r.t)


def validate_against_reference(r: Report) -> list[str]:
    expected = reference_value(r)
    if r.value != expected:
        return [f"valor {r.value} distinto de la referencia independiente {expected}"]
    return []
