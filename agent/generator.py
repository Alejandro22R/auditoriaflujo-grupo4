"""Generador programático de hipótesis (A-D: aquí es determinista, sin LLM en el bucle).

Cada hipótesis tiene un identificador, un enunciado, el nombre de la comprobación que la
pone a prueba y, si el enunciado se refuta, el enunciado refinado que se propone en la
iteración siguiente. Una hipótesis con ``check=None`` no tiene validador disponible y
termina clasificada como «sin evidencia».
"""

from __future__ import annotations

INITIAL = [
    {"id": "H1", "enunciado": "El flujo de Edmonds-Karp respeta capacidades y conservación.",
     "check": "feasible"},
    {"id": "H2", "enunciado": "Existe un corte s-t con capacidad igual al valor del flujo (certificado de optimalidad).",
     "check": "certificate"},
    {"id": "H3", "enunciado": "El valor coincide con el de NetworkX en todo el banco.", "check": "networkx"},
    {"id": "H4", "enunciado": "Edmonds-Karp y Ford-Fulkerson devuelven el mismo valor.", "check": "ek_equals_ff"},
    {"id": "H5", "enunciado": "El valor no depende del orden en que se insertan las aristas.", "check": "edge_order"},
    {"id": "H6", "enunciado": "El corte mínimo es único.", "check": "unique_cut", "refina": "H6b"},
    {"id": "H7", "enunciado": "Edmonds-Karp nunca usa más caminos de aumento que Ford-Fulkerson.",
     "check": "ek_not_more_than_ff", "refina": "H7b"},
    {"id": "H10", "enunciado": "Cada camino de aumento de Edmonds-Karp es un camino más corto de la red residual en su momento.",
     "check": "shortest"},
    {"id": "H8", "enunciado": "Edmonds-Karp corre en tiempo O(V E^2) en cualquier equipo.", "check": None},
    {"id": "H9", "enunciado": "En la red clásica de 4 vértices con capacidad c, Ford-Fulkerson con DFS usa del orden de 2c aumentos.",
     "check": "ff_classic_2c", "origen": "afirmación del asistente de IA (Claude) al escribir el banco de instancias"},
]

REFINED = {
    "H6b": {"id": "H6b", "enunciado": "El valor de todo corte mínimo es único (aunque el corte no lo sea): "
            "los dos cortes extremos tienen la misma capacidad que el flujo.", "check": "cut_value_unique"},
    "H7b": {"id": "H7b", "enunciado": "Edmonds-Karp usa a lo sumo n*m caminos de aumento.", "check": "bound"},
}


def propose(iteration: int, previous: list[dict]) -> list[dict]:
    """Iteración 1: hipótesis iniciales. Siguientes: refinamientos de las refutadas."""
    if iteration == 1:
        return [dict(h) for h in INITIAL]
    out = []
    for r in previous:
        if r["estado"] == "rechazada" and r.get("refina"):
            out.append(dict(REFINED[r["refina"]]))
    return out
