"""Matriz de detección de mutantes y clasificación de hallazgos."""

from __future__ import annotations

import json
from pathlib import Path

from agent.bank import instance_bank
from agent.evaluator import VALIDATORS, evaluate
from mutants.edmonds_karp_mutants import MUTANTS


def detection_matrix(seed: int = 2026) -> dict:
    bank = instance_bank(seed)
    rows = {}
    # Control: la implementación correcta no debe ser rechazada (falsos positivos).
    control = {v: 0 for v in VALIDATORS}
    for _, net, s, t in bank:
        for v, problems in evaluate(net, s, t).items():
            control[v] += bool(problems)
    rows["control (correcto)"] = {"matriz": control, "detectado": any(control.values())}
    for m in MUTANTS:
        counts = {v: 0 for v in VALIDATORS}
        killers = set()
        for name, net, s, t in bank:
            for v, problems in evaluate(net, s, t, m.algorithm, m.cut).items():
                if problems:
                    counts[v] += 1
                    killers.add(name)
        rows[m.id] = {"nombre": m.nombre, "error": m.error, "sutil": m.subtle,
                      "matriz": counts, "instancias_que_lo_rechazan": len(killers),
                      "detectado": bool(killers)}
    return {"semilla": seed, "instancias": len(bank), "filas": rows}


def classify(matrix: dict) -> dict:
    """Verdadero positivo: mutante rechazado. Falso negativo: mutante que sobrevive.
    Falso positivo: la implementación correcta rechazada."""
    rows = matrix["filas"]
    tp = [k for k, v in rows.items() if k != "control (correcto)" and v["detectado"]]
    fn = [k for k, v in rows.items() if k != "control (correcto)" and not v["detectado"]]
    fp = rows["control (correcto)"]["detectado"]
    return {"verdaderos_positivos": tp, "falsos_negativos": fn, "falso_positivo_en_control": fp}


def write(path: str = "experiments/results/matriz_deteccion.json", seed: int = 2026) -> dict:
    m = detection_matrix(seed)
    out = {"matriz": m, "clasificacion": classify(m)}
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    return out


if __name__ == "__main__":
    out = write()
    for k, v in out["matriz"]["filas"].items():
        print(f"{k:20s} {v['matriz']}  detectado={v['detectado']}")
    print(out["clasificacion"])
