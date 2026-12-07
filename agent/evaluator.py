"""Evaluador: aplica los validadores deterministas a una corrida."""

from __future__ import annotations

from algorithms.maxflow import edmonds_karp, min_cut
from validators.complexity_validator import validate_augmentation_bound
from validators.cut_validator import validate_cut_certificate
from validators.flow_validator import validate_flow
from validators.reference import validate_against_reference
from validators.report import make_report
from validators.shortest_path_validator import validate_shortest_paths

VALIDATORS = {
    "V1_flujo": validate_flow,
    "V2_corte": validate_cut_certificate,
    "V3_cota": validate_augmentation_bound,
    "V4_networkx": validate_against_reference,
    "V5_camino_corto": validate_shortest_paths,
}


def evaluate(net, s, t, algorithm=edmonds_karp, cut_fn=min_cut) -> dict[str, list[str]]:
    """Corre el algoritmo y devuelve {validador: violaciones}. Las excepciones se capturan."""
    try:
        result = algorithm(net, s, t)
        cut = cut_fn(net, s)
        report = make_report(net, s, t, result, cut)
    except Exception as exc:  # un mutante que falla o no termina cuenta como detectado
        return {name: [f"excepción: {type(exc).__name__}: {exc}"] for name in VALIDATORS}
    return {name: fn(report) for name, fn in VALIDATORS.items()}
