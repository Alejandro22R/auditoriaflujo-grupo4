"""Validador 1: factibilidad del flujo (capacidad, conservación y valor)."""

from __future__ import annotations

from validators.report import Report


def validate_flow(r: Report) -> list[str]:
    """Devuelve la lista de violaciones; vacía significa que el flujo es factible.

    Comprueba, sin confiar en el algoritmo:
      1. hay un flujo por cada arista;
      2. 0 <= flujo <= capacidad en cada arista;
      3. conservación en todo vértice distinto de fuente y sumidero;
      4. el valor declarado es el flujo neto que sale de la fuente y llega al sumidero;
      5. el valor no es negativo.
    Lo que NO prueba: que el flujo sea máximo (eso lo hace el validador de corte).
    """
    problems: list[str] = []
    if len(r.flows) != len(r.edges):
        return [f"se esperaban {len(r.edges)} flujos y hay {len(r.flows)}"]
    balance = [0] * r.n  # entrada menos salida
    for (u, v, c), f in zip(r.edges, r.flows):
        if f < 0 or f > c:
            problems.append(f"capacidad violada en {u}->{v}: flujo {f}, capacidad {c}")
        balance[v] += f
        balance[u] -= f
    for v in range(r.n):
        if v not in (r.s, r.t) and balance[v] != 0:
            problems.append(f"conservación violada en el vértice {v}: {balance[v]}")
    if balance[r.t] != r.value:
        problems.append(f"el flujo neto en el sumidero es {balance[r.t]} y se declaró {r.value}")
    if -balance[r.s] != r.value:
        problems.append(f"el flujo neto de la fuente es {-balance[r.s]} y se declaró {r.value}")
    if r.value < 0:
        problems.append("el valor del flujo es negativo")
    return problems
