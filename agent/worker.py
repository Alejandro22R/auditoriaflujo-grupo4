"""Proceso aislado: ejecuta UNA comprobación y escribe su resultado como JSON en stdout."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.checks import CHECKS  # noqa: E402

if __name__ == "__main__":
    name, seed = sys.argv[1], int(sys.argv[2])
    print(json.dumps(CHECKS[name](seed), ensure_ascii=False))
