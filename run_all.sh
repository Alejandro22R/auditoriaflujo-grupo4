#!/usr/bin/env bash
# Comando único: reproduce pruebas, ciclo del agente, matriz de mutantes y medición.
# Uso:  ./run_all.sh            (crea .venv e instala requirements.txt)
#       SKIP_VENV=1 ./run_all.sh (usa el Python actual con las dependencias ya instaladas)
set -euo pipefail
cd "$(dirname "$0")"

if [ "${SKIP_VENV:-0}" != "1" ]; then
  python3 -m venv .venv
  # shellcheck disable=SC1091
  source .venv/bin/activate
  pip install --quiet -r requirements.txt
fi

echo "== 1/4 Pruebas (pytest, Hypothesis, diferenciales, validadores, mutantes) =="
python -m pytest -q

echo "== 2/4 Ciclo del agente (log en logs/agent_log.jsonl) =="
python agent/run_agent.py

echo "== 3/4 Matriz de detección de mutantes =="
python -m agent.matrix

echo "== 4/4 Medición preliminar (tarda cerca de 20 s) =="
python experiments/medicion_preliminar.py --seed 2026

echo "Listo. Resultados en experiments/results/ y logs/."
