"""Informe neutral de una corrida: lo único que los validadores conocen.

Los validadores NO importan el algoritmo ni FlowNetwork. Reciben la lista de aristas
(u, v, capacidad), la fuente, el sumidero y lo que el algoritmo afirma (flujo por
arista, valor, lado fuente del corte, número de aumentos). Así son independientes de
la implementación que auditan.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Report:
    n: int
    edges: list[tuple[int, int, int]]
    s: int
    t: int
    flows: list[int]
    value: int
    cut_side: set[int] | None = None
    augmentations: int | None = None
    trace: list | None = None
    meta: dict = field(default_factory=dict)


def make_report(net, s, t, result, cut=None) -> Report:
    """Construye el informe a partir de una FlowNetwork, un FlowResult y un MinCut."""
    return Report(
        n=net.n,
        edges=[(u, v, c) for _, u, v, c in net.edges()],
        s=s,
        t=t,
        flows=list(result.flows),
        value=result.value,
        cut_side=None if cut is None else set(cut.source_side),
        augmentations=result.augmentations,
        trace=getattr(result, "trace", None),
    )
