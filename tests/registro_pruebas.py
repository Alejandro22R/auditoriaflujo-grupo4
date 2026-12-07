"""Genera tests/REGISTRO_PRUEBAS.md: una fila por prueba con entrada, expectativa, resultado
observado, veredicto y referencia al archivo. Ejecuta pytest (junitxml) y lee el resultado real;
las descripciones de entrada y expectativa están escritas aquí a mano para cada prueba.

    python tests/registro_pruebas.py
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tests" / "REGISTRO_PRUEBAS.md"

UNA = "al menos un error"
AMBAS = "los cinco validadores aceptan"

INVALID_EDGE = {
    "0-0-1": "lazo (0, 0)", "0-5-1": "vértice 5 fuera de rango", "-1-1-1": "vértice negativo",
    "0-1--3": "capacidad -3", "0-1-1.5": "capacidad 1,5 (no entera)", "0-1-True": "capacidad booleana",
}
INVALID_ST = {"0-0": "fuente igual al sumidero", "0-9": "sumidero 9 fuera de rango", "-1-2": "fuente negativa"}
NEG_NAME = lambda p: p.split("-<lambda>")[0]  # noqa: E731

# función -> (tipo, entrada, expectativa); la entrada puede ser texto o función del parámetro
D = {
    "test_red_de_clrs_vale_23": ("Normal", "red de libro (CLRS), 6 vértices y 10 aristas", "flujo 23 y corte de capacidad 23"),
    "test_ejemplo_del_apendice_a1_vale_5_con_corte_solo_fuente": ("Normal", "red del apéndice A.1 de la guía, 4 vértices y 5 aristas", "flujo 5 y corte {s} de capacidad 5"),
    "test_red_minima_sin_aristas": ("Vacía o mínima", "2 vértices sin aristas", "valor 0, 0 aumentos y ningún flujo"),
    "test_una_sola_arista": ("Vacía o mínima", "2 vértices y una arista de capacidad 9", "valor 9"),
    "test_sumidero_inalcanzable": ("Vacía o mínima", "0→1 y 2→3 de capacidad 5; el sumidero 3 no se alcanza", "valor 0"),
    "test_capacidades_cero": ("Límite", "0→1 con capacidad 0 y 1→2 con 7", "valor 0"),
    "test_aristas_paralelas_y_antiparalelas": ("Límite", "dos aristas 0→1 en paralelo (3 y 4) y un par 0→1 / 1→0", "valor 5 en ambas redes"),
    "test_capacidades_enormes_sin_desbordar": ("Límite", "capacidades de 10^9", "valor 2·10^9"),
    "test_resultado_determinista": ("Límite", "la red de libro ejecutada dos veces", "mismo valor, mismos flujos y misma traza"),
    "test_red_clasica_con_este_orden_de_aristas_no_es_adversa_para_dfs": ("Adversa", lambda p: f"red clásica de 4 vértices con c = {p}", "Ford-Fulkerson con DFS usa 4 aumentos y Edmonds-Karp 2 (refuta H9)"),
    "test_aristas_invalidas_se_rechazan": ("Inválida", lambda p: INVALID_EDGE.get(p, p), "ValueError al agregar la arista"),
    "test_red_con_menos_de_dos_vertices": ("Inválida", "red de 1 vértice", "ValueError"),
    "test_fuente_y_sumidero_invalidos": ("Inválida", lambda p: INVALID_ST.get(p, p), "ValueError al ejecutar"),
    "test_v1_acepta_flujo_correcto": ("Normal (V1)", "salida correcta sobre la red de libro (flujo 23)", "V1 no devuelve errores"),
    "test_v1_rechaza_salidas_alteradas": ("Negativa (V1)", lambda p: NEG_NAME(p), UNA),
    "test_v2_acepta_certificado_correcto": ("Normal (V2)", "flujo y corte correctos sobre la red de libro", "V2 no devuelve errores"),
    "test_v2_rechaza_salidas_alteradas": ("Negativa (V2)", lambda p: NEG_NAME(p), UNA),
    "test_v3_acepta_cantidad_normal_de_aumentos": ("Normal (V3)", "la cantidad real de aumentos de la red de libro", "V3 no devuelve errores"),
    "test_v3_rechaza_salidas_alteradas": ("Negativa (V3)", lambda p: NEG_NAME(p), UNA),
    "test_v4_acepta_valor_igual_a_networkx": ("Normal (V4)", "valor 23 de la red de libro", "V4 no devuelve errores (igual a NetworkX)"),
    "test_v4_rechaza_valores_distintos": ("Negativa (V4)", lambda p: f"valor declarado {p} (el real es 23)", "error: difiere de NetworkX"),
    "test_v5_acepta_la_traza_correcta": ("Normal (V5)", "traza de aumentos de la red de libro", "V5 no devuelve errores"),
    "test_v5_rechaza_trazas_alteradas": ("Negativa (V5)", lambda p: NEG_NAME(p), UNA),
    "test_todos_los_validadores_aceptan_edmonds_karp": ("Propiedad y diferencial", "300 redes aleatorias (2 a 9 vértices, hasta 30 aristas, capacidades de 0 a 12)", AMBAS + "; V4 compara con NetworkX"),
    "test_diferencial_ford_fulkerson_y_edmonds_karp": ("Diferencial", "las mismas 300 redes aleatorias", "Ford-Fulkerson y Edmonds-Karp dan el mismo valor"),
    "test_valor_independiente_del_orden_de_las_aristas": ("Propiedad", "las mismas redes con las aristas barajadas", "el valor no cambia"),
    "test_dualidad_debil_ningun_corte_baja_del_flujo": ("Propiedad", "las mismas redes, todos sus cortes s-t", "capacidad de todo corte >= valor del flujo"),
    "test_el_algoritmo_correcto_no_es_rechazado": ("Mutante: control", "algoritmo correcto sobre las 72 instancias", "ningún validador lo rechaza (sin falsos positivos)"),
    "test_hay_al_menos_seis_mutantes_y_ocho_se_detectan": ("Mutante", "banco de 9 mutantes sobre las 72 instancias", "M1 a M8 detectados (verdaderos positivos)"),
    "test_m7_solo_lo_detecta_el_validador_de_camino_corto": ("Mutante: orden", "M7 (DFS en lugar de BFS)", "solo V5 lo rechaza; V1 a V4 en 0"),
    "test_mutante_equivalente_m9_sobrevive_y_queda_documentado": ("Mutante: equivalente", "M9 (BFS con otro desempate)", "ningún validador lo rechaza"),
    "test_errores_sutiles_son_detectados": ("Mutante sutil", "M3 (frontera), M6 (índice) y M1 (omisión de inversas)", "los tres se detectan"),
    "test_m1_solo_lo_revela_una_instancia_que_necesita_aristas_inversas": ("Mutante sutil", "M1 sobre las 72 instancias", "lo rechaza exactamente una instancia"),
    "test_ciclo_con_dos_iteraciones_y_log_jsonl": ("Agente", "ciclo completo con semilla 2026", "al menos 2 iteraciones; H6, H7 y H9 rechazadas; H8 sin evidencia; JSONL de inicio a fin"),
}


def main() -> int:
    xml = Path(tempfile.mkdtemp()) / "junit.xml"
    proc = subprocess.run([sys.executable, "-m", "pytest", "-q", f"--junitxml={xml}"], cwd=ROOT,
                          capture_output=True, text=True)
    cases = ET.parse(xml).getroot().iter("testcase")
    rows, missing = [], []
    for i, c in enumerate(cases, 1):
        file = c.get("classname").replace(".", "/") + ".py"
        name = c.get("name")
        base, _, rest = name.partition("[")
        param = rest[:-1] if rest else ""
        failed = c.find("failure") is not None or c.find("error") is not None
        if base not in D:
            missing.append(base)
            continue
        tipo, ent, exp = D[base]
        ent = ent(param) if callable(ent) else ent
        obs = "no cumplió la expectativa" if failed else f"cumplió la expectativa ({float(c.get('time')):.3f} s)"
        rows.append((tipo, f"`{file}::{name}`", ent, exp, obs, "RECHAZADA" if failed else "APROBADA"))
    head = ["# Registro de pruebas (una fila por prueba)", "",
            "Generado por `tests/registro_pruebas.py` a partir de la ejecución real de pytest; no se edita a mano.",
            "Veredicto: APROBADA si la prueba cumplió su expectativa. «Resultado observado» resume lo que ocurrió al ejecutarla.", "",
            "| N.º | Tipo | Prueba (referencia) | Entrada | Expectativa | Resultado observado | Veredicto |", "|---|---|---|---|---|---|---|"]
    body = [f"| {n} | {t} | {p} | {e} | {x} | {o} | {v} |" for n, (t, p, e, x, o, v) in enumerate(rows, 1)]
    total, bad = len(rows), sum(r[5] != "APROBADA" for r in rows)
    foot = ["", f"Total: {total} pruebas; {total - bad} aprobadas, {bad} rechazadas."]
    OUT.write_text("\n".join(head + body + foot) + "\n", encoding="utf-8")
    if missing:
        print("Pruebas sin descripción:", sorted(set(missing)))
    print(f"Escrito {OUT.relative_to(ROOT)}: {total} pruebas, {bad} rechazadas.")
    return 1 if (bad or missing or proc.returncode) else 0


if __name__ == "__main__":
    raise SystemExit(main())
