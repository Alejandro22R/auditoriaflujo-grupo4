"""El ciclo del agente deja evidencia: al menos dos iteraciones, rechazos y un parada."""

import json

from agent import run_agent


def test_ciclo_con_dos_iteraciones_y_log_jsonl():
    summary = run_agent.main(2026)
    its = {r["iteracion"] for r in summary["hipotesis"]}
    assert its >= {1, 2}
    assert "H6" in summary["rechazadas"] and "H7" in summary["rechazadas"]
    assert "H9" in summary["rechazadas"]   # afirmación de IA refutada al ejecutarla
    assert "H8" in summary["sin_evidencia"]
    events = [json.loads(l)["evento"] for l in open(run_agent.ROOT / "logs/agent_log.jsonl", encoding="utf-8")]
    assert events[0] == "inicio" and events[-1] == "fin"
    assert "corregir" in events and "verificar" in events
