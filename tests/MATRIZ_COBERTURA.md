# Matriz de cobertura de pruebas

| Tipo de caso | Qué se prueba | Dónde |
|---|---|---|
| Normal | CLRS vale 23 con corte de capacidad 23; ejemplo del apéndice A.1 vale 5 con corte {s}; los 5 validadores aceptan el algoritmo correcto | `test_algoritmos.py::test_red_de_clrs_vale_23`, `test_ejemplo_del_apendice_a1...`; `test_validators.py` (positivas); `test_properties.py::test_todos_los_validadores_aceptan_edmonds_karp` |
| Límite | aristas paralelas y antiparalelas, capacidades de 10^9, resultado determinista, banco `capacidades_enormes`, `dos_cortes_minimos`, `cuello_final` | `test_algoritmos.py`; `agent/bank.py` (72 instancias) |
| Vacía o mínima | red de 2 vértices sin aristas, una sola arista, sumidero inalcanzable, capacidades cero | `test_algoritmos.py` |
| Inválida | lazos, vértices fuera de rango, capacidades negativas, no enteras o booleanas, menos de 2 vértices, fuente igual al sumidero | `test_algoritmos.py` (ValueError) |
| Adversa | red clásica donde la afirmación H9 resultó falsa (4 aumentos para c = 10, 100 y 1000); salidas alteradas que cada validador debe rechazar (4 o más por validador); trazas alteradas para V5 | `test_algoritmos.py`; `test_validators.py` (negativas) |
| Mutante sutil | M1 (solo una instancia lo revela), M3 (frontera), M6 (índice) detectados; M7 solo por V5 | `test_mutants.py` |
| Equivalente | M9 no es rechazado por ningún validador (no hay sobreajuste de V5 al orden de la adyacencia) | `test_mutants.py::test_mutante_equivalente_m9...` |
| Diferencial | NetworkX contra Edmonds-Karp (V4), Edmonds-Karp contra Ford-Fulkerson, orden de aristas, dualidad débil (todo corte >= flujo) con Hypothesis (300 ejemplos, `derandomize`) | `test_properties.py` |
| Agente | el ciclo deja al menos 2 iteraciones, rechaza H6, H7 y H9, deja H8 sin evidencia y escribe el JSONL | `test_agent.py` |

Condición de las pruebas de propiedades: de 2 a 9 vértices, hasta 30 aristas, capacidades enteras de 0 a 12. No se afirma nada fuera de ese dominio.
