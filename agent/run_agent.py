"""Ciclo del agente: proponer -> ejecutar -> verificar -> corregir, con criterio de parada.

Criterio de parada: no quedan hipótesis rechazadas con refinamiento pendiente, o se llegó
a MAX_ITER iteraciones. Cada paso se registra en logs/agent_log.jsonl.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent import generator  # noqa: E402
from agent.executor import run_check  # noqa: E402

MAX_ITER = 3
ROOT = Path(__file__).resolve().parents[1]


def log(fh, **event):
    event["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    fh.write(json.dumps(event, ensure_ascii=False) + "\n")
    fh.flush()


def main(seed: int = 2026) -> dict:
    (ROOT / "logs").mkdir(exist_ok=True)
    (ROOT / "experiments/results").mkdir(parents=True, exist_ok=True)
    history, previous = [], []
    with open(ROOT / "logs/agent_log.jsonl", "w", encoding="utf-8") as fh:
        log(fh, evento="inicio", semilla=seed, max_iter=MAX_ITER, generador="programático")
        for it in range(1, MAX_ITER + 1):
            hyps = generator.propose(it, previous)
            if not hyps:
                log(fh, evento="parada", iteracion=it, motivo="sin hipótesis rechazadas por refinar")
                break
            log(fh, evento="proponer", iteracion=it, hipotesis=[h["id"] for h in hyps])
            previous = []
            for h in hyps:
                if h["check"] is None:
                    verdict = {"estado": "sin evidencia", "detalle": "no hay validador para este enunciado"}
                    log(fh, evento="verificar", iteracion=it, hipotesis=h["id"], **verdict)
                else:
                    log(fh, evento="ejecutar", iteracion=it, hipotesis=h["id"], comprobacion=h["check"])
                    res = run_check(h["check"], seed)
                    if res.get("ok") is True:
                        verdict = {"estado": "aceptada", "instancias": res.get("instancias")}
                    elif res.get("ok") is False:
                        verdict = {"estado": "rechazada", "contraejemplo": res["contraejemplo"], "detalle": res["detalle"]}
                    else:
                        verdict = {"estado": "sin evidencia", "detalle": res.get("error", "")}
                    log(fh, evento="verificar", iteracion=it, hipotesis=h["id"], **verdict)
                row = {"iteracion": it, "id": h["id"], "enunciado": h["enunciado"], **verdict}
                if h.get("refina"):
                    row["refina"] = h["refina"]
                if h.get("origen"):
                    row["origen"] = h["origen"]
                history.append(row)
                previous.append(row)
            for r in previous:
                if r["estado"] == "rechazada" and r.get("refina"):
                    log(fh, evento="corregir", iteracion=it, hipotesis=r["id"], refinada_como=r["refina"])
        log(fh, evento="fin", iteraciones=max(r["iteracion"] for r in history))
    summary = {"semilla": seed, "hipotesis": history,
               "aceptadas": [r["id"] for r in history if r["estado"] == "aceptada"],
               "rechazadas": [r["id"] for r in history if r["estado"] == "rechazada"],
               "sin_evidencia": [r["id"] for r in history if r["estado"] == "sin evidencia"]}
    (ROOT / "experiments/results/agent_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    return summary


if __name__ == "__main__":
    s = main()
    for r in s["hipotesis"]:
        print(f"it{r['iteracion']} {r['id']:4s} {r['estado']:14s} {r['enunciado']}")
