"""Reproduce el caso documentado de afirmación falsa del asistente de IA (ver bitacora/caso_afirmacion_falsa.md)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.bank import build  # noqa: E402
from algorithms.maxflow import edmonds_karp, ford_fulkerson  # noqa: E402

print("Afirmación de la IA: Ford-Fulkerson con DFS necesita ~2c aumentos en la red clásica.")
for c in (10, 100, 1000):
    net = build(4, [(0, 1, c), (0, 2, c), (1, 2, 1), (1, 3, c), (2, 3, c)])
    print(f"c={c:5d}  FF-DFS: {ford_fulkerson(net, 0, 3).augmentations} aumentos   EK: {edmonds_karp(net, 0, 3).augmentations} aumentos")
