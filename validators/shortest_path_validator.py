"""Validador 5: cada camino de aumento debe ser un camino más corto de la red residual.

Reproduce (replay) la traza que el algoritmo declara sobre una red residual propia,
construida solo a partir de las aristas del informe. En cada paso comprueba que el camino
es válido (cada arista tiene capacidad residual), que su longitud es la distancia BFS de s a t
en ese momento, que la cantidad empujada es el cuello de botella y, al final, que no queda
camino de aumento y que el flujo reproducido coincide con el declarado.
Verifica adherencia a la especificación de Edmonds-Karp; no es una condición de corrección
del flujo (Ford-Fulkerson con DFS también es correcto y este validador lo rechaza por diseño).
"""

from __future__ import annotations

from collections import deque

from validators.report import Report


def _distance(adj, cap, to, s, t):
    dist = {s: 0}
    queue = deque([s])
    while queue:
        u = queue.popleft()
        for e in adj[u]:
            v = to[e]
            if cap[e] > 0 and v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist.get(t)


def validate_shortest_paths(r: Report) -> list[str]:
    if r.trace is None:
        return ["el informe no incluye la traza de aumentos"]
    adj = [[] for _ in range(r.n)]
    to, cap = [], []
    for u, v, c in r.edges:
        e = len(to)
        to += [v, u]
        cap += [c, 0]
        adj[u].append(e)
        adj[v].append(e + 1)
    problems: list[str] = []
    for k, (path, amount) in enumerate(r.trace, start=1):
        if not path or any(not (0 <= e < len(to)) for e in path):
            return problems + [f"aumento {k}: camino vacío o con aristas inexistentes"]
        node, ok = r.s, True
        for e in path:
            if to[e ^ 1] != node or cap[e] <= 0:
                ok = False
                break
            node = to[e]
        if not ok or node != r.t:
            return problems + [f"aumento {k}: el camino declarado no es un camino s-t con capacidad residual"]
        shortest = _distance(adj, cap, to, r.s, r.t)
        if len(path) != shortest:
            problems.append(f"aumento {k}: camino de {len(path)} aristas y la distancia residual es {shortest}")
        bottleneck = min(cap[e] for e in path)
        if amount != bottleneck:
            problems.append(f"aumento {k}: se empujó {amount} y el cuello de botella es {bottleneck}")
        for e in path:
            cap[e] -= bottleneck
            cap[e ^ 1] += bottleneck
    if _distance(adj, cap, to, r.s, r.t) is not None:
        problems.append("al terminar la traza todavía existe un camino de aumento")
    replay = [cap[2 * i + 1] for i in range(len(r.edges))]
    if replay != list(r.flows):
        problems.append("el flujo reproducido desde la traza no coincide con el flujo declarado")
    return problems
