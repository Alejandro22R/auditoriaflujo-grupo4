"""Demo en vivo: el mismo caso con el algoritmo correcto y con un mutante.

Uso:  python experiments/demo_mutante.py [M1..M9] [nombre_de_instancia]
Por defecto: M3 (error sutil de frontera) sobre la instancia cuello_ultima_arista.
Muestra el valor que devuelve cada versión y qué validador la rechaza, con su mensaje.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.bank import instance_bank  # noqa: E402
from agent.evaluator import evaluate  # noqa: E402
from mutants.edmonds_karp_mutants import MUTANTS  # noqa: E402

mid = sys.argv[1] if len(sys.argv) > 1 else "M3"
iname = sys.argv[2] if len(sys.argv) > 2 else "cuello_ultima_arista"
mutant = next(m for m in MUTANTS if m.id == mid)
name, net, s, t = next(x for x in instance_bank(2026) if x[0] == iname)

print(f"Instancia: {name}  ({net.n} vértices, {len(net.to) // 2} aristas)\n")
for label, kwargs in (("Edmonds-Karp correcto", {}), (f"{mutant.id}: {mutant.nombre}", {"algorithm": mutant.algorithm, "cut_fn": mutant.cut})):
    print(f"== {label}")
    for validator, problems in evaluate(net, s, t, **kwargs).items():
        print(f"   {validator:16s} {'ACEPTA' if not problems else 'RECHAZA: ' + problems[0]}")
    print()
