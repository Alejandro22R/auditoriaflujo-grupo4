"""Ejecutor: corre cada comprobación en un subproceso con límites de recursos.

Alcance honesto del aislamiento: subproceso con intérprete en modo aislado (-I),
directorio de trabajo temporal vacío, variables de entorno mínimas (sin credenciales ni
proxys), límite de CPU y de memoria (solo Linux y macOS; en Windows queda el tiempo máximo)
y tiempo máximo. No es un contenedor: el código no
usa la red por diseño y no hay dependencias externas más que las de requirements.txt.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

try:  # solo existe en Linux y macOS
    import resource
except ImportError:  # Windows: se conserva el tiempo máximo y el aislamiento de proceso
    resource = None

WORKER = Path(__file__).resolve().parent / "worker.py"


def _limits():
    if resource is None:
        return
    resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
    resource.setrlimit(resource.RLIMIT_AS, (2 * 1024**3, 2 * 1024**3))


def run_check(name: str, seed: int, timeout: int = 60) -> dict:
    env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "LANG": "C.UTF-8"}
    if os.name == "nt":  # Windows necesita estas variables para arrancar Python
        for k in ("SYSTEMROOT", "TEMP", "TMP"):
            if k in os.environ:
                env[k] = os.environ[k]
    kwargs = {"preexec_fn": _limits} if resource is not None else {}
    with tempfile.TemporaryDirectory() as tmp:
        try:
            proc = subprocess.run([sys.executable, "-I", str(WORKER), name, str(seed)],
                                  cwd=tmp, env=env, capture_output=True, text=True,
                                  timeout=timeout, **kwargs)
        except subprocess.TimeoutExpired:
            return {"ok": None, "error": "tiempo agotado"}
    if proc.returncode != 0:
        return {"ok": None, "error": proc.stderr.strip()[-300:] or f"código {proc.returncode}"}
    return json.loads(proc.stdout)
