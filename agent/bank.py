"""Banco de instancias: casos escritos a mano más redes aleatorias reproducibles."""

from __future__ import annotations

from algorithms.generators import derived_rng, random_network
from algorithms.maxflow import FlowNetwork


def build(n, edges):
    net = FlowNetwork(n)
    for u, v, c in edges:
        net.add_edge(u, v, c)
    return net


CLRS = [(0, 1, 16), (0, 2, 13), (1, 2, 10), (2, 1, 4), (1, 3, 12), (3, 2, 9),
        (2, 4, 14), (4, 3, 7), (3, 5, 20), (4, 5, 4)]


def handmade():
    """Casos límite escritos a mano: (nombre, red, fuente, sumidero)."""
    return [
        ("clrs", build(6, CLRS), 0, 5),
        ("sin_camino", build(4, [(0, 1, 5), (2, 3, 5)]), 0, 3),
        ("sin_aristas", build(3, []), 0, 2),
        ("capacidad_cero", build(3, [(0, 1, 0), (1, 2, 7)]), 0, 2),
        ("una_arista", build(2, [(0, 1, 9)]), 0, 1),
        ("paralelas", build(3, [(0, 1, 3), (0, 1, 4), (1, 2, 5)]), 0, 2),
        ("antiparalelas", build(3, [(0, 1, 6), (1, 0, 2), (1, 2, 5)]), 0, 2),
        ("dos_cortes_minimos", build(4, [(0, 1, 3), (1, 2, 3), (2, 3, 3)]), 0, 3),
        ("cuello_final", build(4, [(0, 1, 9), (0, 2, 9), (1, 3, 9), (2, 3, 1)]), 0, 3),
        ("cuello_ultima_arista", build(4, [(0, 1, 9), (1, 2, 9), (2, 3, 4), (0, 3, 3)]), 0, 3),
        ("requiere_inversa", build(6, [(0, 1, 1), (0, 2, 1), (1, 3, 1), (1, 4, 1), (2, 3, 1), (3, 5, 1), (4, 5, 1)]), 0, 5),
        ("capacidades_enormes", build(4, [(0, 1, 10**9), (0, 2, 10**9), (1, 2, 1), (1, 3, 10**9), (2, 3, 10**9)]), 0, 3),
    ]


def random_family(seed: int, count: int = 60):
    """Redes aleatorias pequeñas (entre 4 y 12 vértices), reproducibles por semilla."""
    out = []
    for i in range(count):
        rng = derived_rng(seed, 7, i)
        n = rng.randint(4, 12)
        net, s, t = random_network(n, rng.randint(1, 3), rng.choice([1, 3, 10, 50]), rng)
        out.append((f"aleatoria_{i:02d}", net, s, t))
    return out


def instance_bank(seed: int = 2026):
    return handmade() + random_family(seed)
