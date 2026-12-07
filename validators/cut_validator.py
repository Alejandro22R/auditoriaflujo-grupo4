"""Validador 2: certificado de optimalidad flujo máximo = corte mínimo.

Dualidad débil: el valor de cualquier flujo factible es menor o igual que la capacidad
de cualquier corte s-t. Si un flujo factible tiene el mismo valor que un corte, el flujo
es máximo y el corte es mínimo. El certificado se comprueba sin repetir el algoritmo.
"""

from __future__ import annotations

from validators.report import Report


def validate_cut_certificate(r: Report) -> list[str]:
    """Devuelve las violaciones del certificado; vacía significa que el flujo es máximo.

    Requisitos del certificado (todos independientes del algoritmo):
      1. se entrega un corte (conjunto S) con la fuente dentro y el sumidero fuera;
      2. la capacidad del corte (aristas que salen de S) es igual al valor del flujo;
      3. cada arista que sale de S está saturada;
      4. cada arista que entra a S lleva flujo cero.
    El punto 1 y el 2 bastan para la optimalidad; el 3 y el 4 se revisan porque son las
    condiciones de holgura complementaria y aíslan errores en la extracción del corte.
    """
    if r.cut_side is None:
        return ["no se entregó el corte: no hay certificado de optimalidad"]
    problems: list[str] = []
    side = r.cut_side
    if r.s not in side:
        problems.append("la fuente no pertenece al lado fuente del corte")
    if r.t in side:
        problems.append("el sumidero pertenece al lado fuente: el corte no separa s de t")
    capacity = 0
    for (u, v, c), f in zip(r.edges, r.flows):
        if u in side and v not in side:
            capacity += c
            if f != c:
                problems.append(f"la arista {u}->{v} sale del corte y no está saturada ({f} de {c})")
        elif u not in side and v in side and f != 0:
            problems.append(f"la arista {u}->{v} entra al corte y lleva flujo {f}")
    if capacity != r.value:
        problems.append(f"capacidad del corte {capacity} distinta del valor del flujo {r.value}")
    return problems
