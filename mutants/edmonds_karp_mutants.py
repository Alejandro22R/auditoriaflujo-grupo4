"""Banco de mutantes: Edmonds-Karp y extracción de corte con un error sembrado cada uno.

Cada mutante cambia UNA cosa respecto de algorithms/maxflow.py y el cambio está marcado
con el comentario ``# MUTACIÓN``. Todos usan la misma estructura (FlowNetwork) y devuelven
FlowResult, de modo que los validadores los tratan igual que al algoritmo correcto.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Callable

from algorithms.maxflow import (FlowNetwork, FlowResult, MinCut, _check_terminals,
                                _find_path_dfs, path_edges, min_cut as correct_min_cut)

MAX_AUGMENTATIONS = 20_000  # tope de seguridad: un mutante que no termina se reporta


class MutantNonTermination(RuntimeError):
    """El mutante superó el tope de aumentos (se cuenta como detectado)."""


# ---------------------------------------------------------------- piezas correctas
def bfs_ok(net, s, t, counter):
    visited = [False] * net.n
    parent_edge = [-1] * net.n
    visited[s] = True
    queue = deque([s])
    while queue:
        u = queue.popleft()
        for e in net.adj[u]:
            counter[0] += 1
            v = net.to[e]
            if net.cap[e] > 0 and not visited[v]:
                visited[v] = True
                parent_edge[v] = e
                if v == t:
                    return parent_edge
                queue.append(v)
    return None


def augment_ok(net, parent_edge, s, t):
    path, v, b = [], t, None
    while v != s:
        e = parent_edge[v]
        path.append(e)
        b = net.cap[e] if b is None else min(b, net.cap[e])
        v = net.to[e ^ 1]
    for e in path:
        net.cap[e] -= b
        net.cap[e ^ 1] += b
    return b


def run(net, s, t, finder, augment, accumulate="sum") -> FlowResult:
    _check_terminals(net, s, t)
    net.reset()
    value, augmentations, counter, trace = 0, 0, [0], []
    while True:
        parent_edge = finder(net, s, t, counter)
        if parent_edge is None:
            break
        path = path_edges(net, parent_edge, s, t)
        b = augment(net, parent_edge, s, t)
        trace.append((path, b))
        value = value + b if accumulate == "sum" else b   # M5 usa accumulate="last"
        augmentations += 1
        if augmentations > MAX_AUGMENTATIONS:
            raise MutantNonTermination("el mutante no termina")
    return FlowResult(value, augmentations, counter[0], net.flows(), trace)


# ---------------------------------------------------------------- mutaciones
def bfs_sin_inversas(net, s, t, counter):
    """M1: la búsqueda ignora las aristas inversas (no hay cancelación de flujo)."""
    visited = [False] * net.n
    parent_edge = [-1] * net.n
    visited[s] = True
    queue = deque([s])
    while queue:
        u = queue.popleft()
        for e in net.adj[u]:
            if e % 2 == 1:          # MUTACIÓN: salta las aristas inversas
                continue
            counter[0] += 1
            v = net.to[e]
            if net.cap[e] > 0 and not visited[v]:
                visited[v] = True
                parent_edge[v] = e
                if v == t:
                    return parent_edge
                queue.append(v)
    return None


def augment_maximo(net, parent_edge, s, t):
    """M2: el cuello de botella se toma como el MÁXIMO del camino, no el mínimo."""
    path, v, b = [], t, None
    while v != s:
        e = parent_edge[v]
        path.append(e)
        b = net.cap[e] if b is None else max(b, net.cap[e])   # MUTACIÓN: max en vez de min
        v = net.to[e ^ 1]
    for e in path:
        net.cap[e] -= b
        net.cap[e ^ 1] += b
    return b


def augment_sin_ultima_arista(net, parent_edge, s, t):
    """M3 (sutil, frontera): el cuello de botella ignora la arista que llega al sumidero."""
    path, v = [], t
    while v != s:
        e = parent_edge[v]
        path.append(e)
        v = net.to[e ^ 1]
    considered = path[1:] if len(path) > 1 else path        # MUTACIÓN: path[0] llega a t
    b = min(net.cap[e] for e in considered)
    for e in path:
        net.cap[e] -= b
        net.cap[e ^ 1] += b
    return b


def min_cut_con_capacidades_originales(net: FlowNetwork, s: int) -> MinCut:
    """M4: el corte se busca con las capacidades originales y no con la red residual."""
    seen = [False] * net.n
    seen[s] = True
    queue = deque([s])
    while queue:
        u = queue.popleft()
        for e in net.adj[u]:
            v = net.to[e]
            if net.orig[e] > 0 and not seen[v]:      # MUTACIÓN: orig en vez de cap
                seen[v] = True
                queue.append(v)
    side = {v for v in range(net.n) if seen[v]}
    cut = [(u, v, c) for _, u, v, c in net.edges() if u in side and v not in side]
    return MinCut(side, cut, sum(c for _, _, c in cut))


def augment_sin_inversa(net, parent_edge, s, t):
    """M5: se olvida actualizar la capacidad residual de la arista inversa."""
    path, v, b = [], t, None
    while v != s:
        e = parent_edge[v]
        path.append(e)
        b = net.cap[e] if b is None else min(b, net.cap[e])
        v = net.to[e ^ 1]
    for e in path:
        net.cap[e] -= b                                  # MUTACIÓN: falta cap[e ^ 1] += b
    return b


def bfs_adyacencia_truncada(net, s, t, counter):
    """M6 (sutil, índice): el recorrido de adyacencia omite la última arista de cada vértice."""
    visited = [False] * net.n
    parent_edge = [-1] * net.n
    visited[s] = True
    queue = deque([s])
    while queue:
        u = queue.popleft()
        for e in net.adj[u][:-1]:                        # MUTACIÓN: [:-1]
            counter[0] += 1
            v = net.to[e]
            if net.cap[e] > 0 and not visited[v]:
                visited[v] = True
                parent_edge[v] = e
                if v == t:
                    return parent_edge
                queue.append(v)
    return None


def bfs_adyacencia_inversa(net, s, t, counter):
    """M9 (equivalente): BFS que recorre la adyacencia en orden inverso. Elige otros caminos
    de igual longitud, pero siempre uno más corto: el algoritmo sigue siendo Edmonds-Karp."""
    visited = [False] * net.n
    parent_edge = [-1] * net.n
    visited[s] = True
    queue = deque([s])
    while queue:
        u = queue.popleft()
        for e in reversed(net.adj[u]):                   # CAMBIO: orden de desempate
            counter[0] += 1
            v = net.to[e]
            if net.cap[e] > 0 and not visited[v]:
                visited[v] = True
                parent_edge[v] = e
                if v == t:
                    return parent_edge
                queue.append(v)
    return None


@dataclass
class Mutant:
    id: str
    nombre: str
    error: str
    subtle: bool
    algorithm: Callable
    cut: Callable
    equivalent: bool = False   # True: sigue siendo Edmonds-Karp correcto (no debe ser rechazado)


def _alg(finder, augment, accumulate="sum"):
    return lambda net, s, t: run(net, s, t, finder, augment, accumulate)


MUTANTS = [
    Mutant("M1", "sin aristas inversas", "omisión de la red residual inversa", False,
           _alg(bfs_sin_inversas, augment_ok), correct_min_cut),
    Mutant("M2", "cuello de botella máximo", "operador (max por min)", False,
           _alg(bfs_ok, augment_maximo), correct_min_cut),
    Mutant("M3", "cuello sin última arista", "frontera: índice del camino", True,
           _alg(bfs_ok, augment_sin_ultima_arista), correct_min_cut),
    Mutant("M4", "corte con capacidades originales", "red equivocada al extraer el corte", False,
           _alg(bfs_ok, augment_ok), min_cut_con_capacidades_originales),
    Mutant("M5", "no actualiza la inversa", "actualización residual incompleta", False,
           _alg(bfs_ok, augment_sin_inversa), correct_min_cut),
    Mutant("M6", "adyacencia truncada", "índice: límite del recorrido de aristas", True,
           _alg(bfs_adyacencia_truncada, augment_ok), correct_min_cut),
    Mutant("M7", "DFS en vez de BFS", "cambia el orden de búsqueda (equivalente en corrección)", False,
           _alg(_find_path_dfs, augment_ok), correct_min_cut),
    Mutant("M8", "valor = último aumento", "acumulador: = en lugar de +=", False,
           _alg(bfs_ok, augment_ok, accumulate="last"), correct_min_cut),
    Mutant("M9", "BFS con adyacencia inversa", "cambia el desempate, no el algoritmo (equivalente)", False,
           _alg(bfs_adyacencia_inversa, augment_ok), correct_min_cut, equivalent=True),
]
