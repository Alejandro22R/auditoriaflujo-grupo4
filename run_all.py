"""Comando único multiplataforma (Windows, macOS, Linux) desde un clon limpio.

    python run_all.py              crea .venv, instala requirements.txt y ejecuta todo
    python run_all.py --sin-venv   usa el Python actual (dependencias ya instaladas)
    python run_all.py --rapido     omite la medición (cerca de 1 minuto menos)

Pasos: pruebas, ciclo del agente, matriz de mutantes, medición, gráficas.
"""

from __future__ import annotations

import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(py, *args):
    print("\n$", " ".join([Path(py).name, *args]), flush=True)
    subprocess.run([str(py), *args], cwd=ROOT, check=True)


def main(argv):
    py = sys.executable
    if "--sin-venv" not in argv:
        env = ROOT / ".venv"
        if not env.exists():
            venv.create(env, with_pip=True)
        py = env / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
        run(py, "-m", "pip", "install", "--quiet", "-r", "requirements.txt")
    print("== 1/5 Pruebas (pytest, Hypothesis, diferenciales, validadores, mutantes) ==")
    run(py, "-m", "pytest", "-q")
    run(py, "tests/registro_pruebas.py")
    print("== 2/5 Ciclo del agente (log en logs/agent_log.jsonl) ==")
    run(py, "-m", "agent.run_agent")
    print("== 3/5 Matriz de detección de mutantes ==")
    run(py, "-m", "agent.matrix")
    if "--rapido" not in argv:
        print("== 4/5 Medición (semilla 2026) ==")
        run(py, "experiments/medicion_preliminar.py", "--seed", "2026")
        print("== 5/5 Gráficas ==")
        run(py, "experiments/graficas.py")
    print("\nListo. Resultados en experiments/results/ y logs/.")


if __name__ == "__main__":
    main(sys.argv[1:])
