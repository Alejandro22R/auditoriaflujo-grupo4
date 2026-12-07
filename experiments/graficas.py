"""Gráficas del estudio experimental a partir de experiments/results/*.csv|json.

Salidas (PNG, en experiments/results/): tiempo_vs_n.png, aumentos_vs_n.png, matriz_deteccion.png.
Solo lee datos ya medidos; no vuelve a ejecutar algoritmos.
"""

from __future__ import annotations

import csv
import json
import statistics as stats
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RES = Path(__file__).resolve().parent / "results"
COLOR = {"edmonds_karp": "#1b6ca8", "ford_fulkerson": "#c8553d"}
NOMBRE = {"edmonds_karp": "Edmonds-Karp (BFS)", "ford_fulkerson": "Ford-Fulkerson (DFS)"}
FAMILIAS = ["aleatoria", "estructurada", "adversaria"]


def _raw():
    with open(RES / "medicion_cruda.csv", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def _series(raw, familia, algoritmo, campo):
    por_n = defaultdict(list)
    for r in raw:
        if r["familia"] == familia and r["algoritmo"] == algoritmo:
            por_n[int(r["n"])].append(float(r[campo]))
    ns = sorted(por_n)
    med = [stats.median(por_n[n]) for n in ns]
    lo = [min(por_n[n]) for n in ns]
    hi = [max(por_n[n]) for n in ns]
    return ns, med, lo, hi


def _panel(campo, etiqueta, archivo, titulo):
    raw = _raw()
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), sharey=True)
    for ax, fam in zip(axes, FAMILIAS):
        for alg in ("edmonds_karp", "ford_fulkerson"):
            ns, med, lo, hi = _series(raw, fam, alg, campo)
            ax.plot(ns, med, marker="o", color=COLOR[alg], label=NOMBRE[alg])
            ax.fill_between(ns, lo, hi, color=COLOR[alg], alpha=0.15)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(fam)
        ax.set_xlabel("vértices n")
        ax.grid(alpha=0.25)
    axes[0].set_ylabel(etiqueta)
    axes[0].legend(frameon=False, fontsize=8)
    fig.suptitle(titulo + " (mediana de 5 repeticiones; banda = mínimo y máximo)", fontsize=10)
    fig.tight_layout()
    fig.savefig(RES / archivo, dpi=150)
    plt.close(fig)


def matriz():
    data = json.loads((RES / "matriz_deteccion.json").read_text(encoding="utf-8"))["matriz"]
    filas = [k for k in data["filas"] if k != "control (correcto)"] + ["control (correcto)"]
    vals = list(data["filas"]["M1"]["matriz"])
    grid = [[data["filas"][f]["matriz"][v] for v in vals] for f in filas]
    fig, ax = plt.subplots(figsize=(7, 4.6))
    ax.imshow([[1 if x else 0 for x in row] for row in grid], cmap="Blues", vmin=0, vmax=1.6)
    ax.set_xticks(range(len(vals)), [v.split("_")[0] for v in vals])
    ax.set_yticks(range(len(filas)), [f.split(" ")[0] if f.startswith("M") else "control" for f in filas])
    for i, row in enumerate(grid):
        for j, x in enumerate(row):
            ax.text(j, i, str(x), ha="center", va="center", color="white" if x else "#555", fontsize=9)
    ax.set_title(f"Instancias (de {data['instancias']}) que cada validador rechaza", fontsize=10)
    fig.tight_layout()
    fig.savefig(RES / "matriz_deteccion.png", dpi=150)
    plt.close(fig)


def main():
    _panel("segundos", "segundos", "tiempo_vs_n.png", "Tiempo de ejecución")
    _panel("aumentos", "caminos de aumento", "aumentos_vs_n.png", "Caminos de aumento")
    matriz()
    print("gráficas escritas en", RES)


if __name__ == "__main__":
    main()
