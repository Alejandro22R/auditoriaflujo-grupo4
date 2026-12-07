"""Medición preliminar: tamaños crecientes, tres familias, 5 repeticiones, mediana y dispersión.

Familias
  aleatoria    : n vértices, ~3n aristas, capacidades 1..100.
  estructurada : red por capas (L capas de ancho 4, aristas completas entre capas, capacidades 1..100).
  adversaria   : red aleatoria con capacidades hasta 10 000 (hace que Ford-Fulkerson con DFS
                 empuje pocas unidades por aumento; no es el peor caso teórico).
Cada corrida se valida (flujo, certificado de corte, NetworkX). Una medición aislada no demuestra una cota:
aquí solo se describe el comportamiento observado en estas instancias y este equipo.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import platform
import subprocess
import statistics as stats
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from algorithms.generators import derived_rng, random_network  # noqa: E402
from algorithms.maxflow import FlowNetwork, edmonds_karp, ford_fulkerson, min_cut  # noqa: E402
from validators.cut_validator import validate_cut_certificate  # noqa: E402
from validators.flow_validator import validate_flow  # noqa: E402
from validators.reference import validate_against_reference  # noqa: E402
from validators.report import make_report  # noqa: E402
from validators.shortest_path_validator import validate_shortest_paths  # noqa: E402

OUT = Path(__file__).resolve().parent / "results"
SIZES = [50, 100, 200, 400]
REPS = 5


def layered(n, rng, width=4, max_cap=100):
    layers = max(2, (n - 2) // width)
    net = FlowNetwork(layers * width + 2)
    s, t = 0, layers * width + 1
    node = lambda l, i: 1 + l * width + i
    for i in range(width):
        net.add_edge(s, node(0, i), rng.randint(1, max_cap))
        net.add_edge(node(layers - 1, i), t, rng.randint(1, max_cap))
    for l in range(layers - 1):
        for i in range(width):
            for j in range(width):
                net.add_edge(node(l, i), node(l + 1, j), rng.randint(1, max_cap))
    return net, s, t


def make(family, n, rep, seed):
    rng = derived_rng(seed, {"aleatoria": 1, "estructurada": 2, "adversaria": 3}[family], n, rep)
    if family == "aleatoria":
        return random_network(n, 3, 100, rng)
    if family == "estructurada":
        return layered(n, rng)
    return random_network(n, 4, 10_000, rng)


def main(seed: int):
    OUT.mkdir(parents=True, exist_ok=True)
    raw = []
    for family in ("aleatoria", "estructurada", "adversaria"):
        for n in SIZES:
            for rep in range(REPS):
                net, s, t = make(family, n, rep, seed)
                for name, algo in (("edmonds_karp", edmonds_karp), ("ford_fulkerson", ford_fulkerson)):
                    t0 = time.perf_counter()
                    res = algo(net, s, t)
                    dt = time.perf_counter() - t0
                    rep_obj = make_report(net, s, t, res, min_cut(net, s))
                    bad = validate_flow(rep_obj) + validate_cut_certificate(rep_obj) + validate_against_reference(rep_obj)
                    if name == "edmonds_karp":   # V5 aplica solo a Edmonds-Karp (FF con DFS no usa caminos más cortos)
                        bad += validate_shortest_paths(rep_obj)
                    if bad:
                        raise SystemExit(f"validación fallida en {family} n={n} rep={rep} {name}: {bad[0]}")
                    raw.append({"familia": family, "n": net.n, "m": len(net.to) // 2, "rep": rep,
                                "algoritmo": name, "valor": res.value, "aumentos": res.augmentations,
                                "aristas_examinadas": res.scans, "segundos": round(dt, 6)})
    with open(OUT / "medicion_cruda.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(raw[0]))
        w.writeheader()
        w.writerows(raw)
    summary = []
    keys = sorted({(r["familia"], r["algoritmo"], r["n"]) for r in raw})
    for fam, alg, n in keys:
        rows = [r for r in raw if (r["familia"], r["algoritmo"], r["n"]) == (fam, alg, n)]
        sec = [r["segundos"] for r in rows]
        q = stats.quantiles(sec, n=4) if len(sec) >= 2 else [sec[0]] * 3
        summary.append({"familia": fam, "algoritmo": alg, "n": n, "repeticiones": len(rows),
                        "mediana_segundos": round(stats.median(sec), 6), "rango_intercuartil": round(q[2] - q[0], 6),
                        "mediana_aumentos": stats.median(r["aumentos"] for r in rows),
                        "mediana_aristas_examinadas": stats.median(r["aristas_examinadas"] for r in rows)})
    with open(OUT / "medicion_resumen.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(summary[0]))
        w.writeheader()
        w.writerows(summary)
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                                cwd=Path(__file__).resolve().parents[1]).stdout.strip() or "sin git"
    except OSError:
        commit = "sin git"
    env = {"python": platform.python_version(), "sistema": platform.platform(), "procesador": platform.processor(),
           "nucleos_logicos": os.cpu_count(), "commit": commit,
           "semilla": seed, "tamanos": SIZES, "repeticiones": REPS}
    (OUT / "ambiente.json").write_text(json.dumps(env, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{len(raw)} corridas validadas; resultados en {OUT}")
    for r in summary:
        if r["n"] == SIZES[-1]:
            print(r)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=2026)
    main(ap.parse_args().seed)
