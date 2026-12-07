"""Validador 3: cota de aumentos de Edmonds-Karp (certificado de rendimiento)."""

from __future__ import annotations

from validators.report import Report


def validate_augmentation_bound(r: Report) -> list[str]:
    """Edmonds-Karp usa a lo sumo n * m caminos de aumento (cota O(V E), CLRS cap. 26).

    Es un certificado empírico de rendimiento: detecta implementaciones que se comportan
    como Ford-Fulkerson (número de aumentos proporcional al flujo) aunque devuelvan el
    valor correcto. No demuestra la cota; solo rechaza corridas que la violan.
    """
    if r.augmentations is None:
        return ["no se reportó el número de aumentos"]
    bound = r.n * len(r.edges)
    if r.augmentations > bound:
        return [f"{r.augmentations} aumentos superan la cota n*m = {bound}"]
    return []
