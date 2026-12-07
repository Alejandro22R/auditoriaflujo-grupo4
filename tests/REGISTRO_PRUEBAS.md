# Registro de pruebas (una fila por prueba)

Generado por `tests/registro_pruebas.py` a partir de la ejecución real de pytest; no se edita a mano.
Veredicto: APROBADA si la prueba cumplió su expectativa. «Resultado observado» resume lo que ocurrió al ejecutarla.

| N.º | Tipo | Prueba (referencia) | Entrada | Expectativa | Resultado observado | Veredicto |
|---|---|---|---|---|---|---|
| 1 | Agente | `tests/test_agent.py::test_ciclo_con_dos_iteraciones_y_log_jsonl` | ciclo completo con semilla 2026 | al menos 2 iteraciones; H6, H7 y H9 rechazadas; H8 sin evidencia; JSONL de inicio a fin | cumplió la expectativa (2.064 s) | APROBADA |
| 2 | Normal | `tests/test_algoritmos.py::test_red_de_clrs_vale_23` | red de libro (CLRS), 6 vértices y 10 aristas | flujo 23 y corte de capacidad 23 | cumplió la expectativa (0.001 s) | APROBADA |
| 3 | Normal | `tests/test_algoritmos.py::test_ejemplo_del_apendice_a1_vale_5_con_corte_solo_fuente` | red del apéndice A.1 de la guía, 4 vértices y 5 aristas | flujo 5 y corte {s} de capacidad 5 | cumplió la expectativa (0.000 s) | APROBADA |
| 4 | Vacía o mínima | `tests/test_algoritmos.py::test_red_minima_sin_aristas` | 2 vértices sin aristas | valor 0, 0 aumentos y ningún flujo | cumplió la expectativa (0.000 s) | APROBADA |
| 5 | Vacía o mínima | `tests/test_algoritmos.py::test_una_sola_arista` | 2 vértices y una arista de capacidad 9 | valor 9 | cumplió la expectativa (0.000 s) | APROBADA |
| 6 | Vacía o mínima | `tests/test_algoritmos.py::test_sumidero_inalcanzable` | 0→1 y 2→3 de capacidad 5; el sumidero 3 no se alcanza | valor 0 | cumplió la expectativa (0.000 s) | APROBADA |
| 7 | Límite | `tests/test_algoritmos.py::test_capacidades_cero` | 0→1 con capacidad 0 y 1→2 con 7 | valor 0 | cumplió la expectativa (0.000 s) | APROBADA |
| 8 | Límite | `tests/test_algoritmos.py::test_aristas_paralelas_y_antiparalelas` | dos aristas 0→1 en paralelo (3 y 4) y un par 0→1 / 1→0 | valor 5 en ambas redes | cumplió la expectativa (0.000 s) | APROBADA |
| 9 | Límite | `tests/test_algoritmos.py::test_capacidades_enormes_sin_desbordar` | capacidades de 10^9 | valor 2·10^9 | cumplió la expectativa (0.000 s) | APROBADA |
| 10 | Límite | `tests/test_algoritmos.py::test_resultado_determinista` | la red de libro ejecutada dos veces | mismo valor, mismos flujos y misma traza | cumplió la expectativa (0.000 s) | APROBADA |
| 11 | Adversa | `tests/test_algoritmos.py::test_red_clasica_con_este_orden_de_aristas_no_es_adversa_para_dfs[10]` | red clásica de 4 vértices con c = 10 | Ford-Fulkerson con DFS usa 4 aumentos y Edmonds-Karp 2 (refuta H9) | cumplió la expectativa (0.001 s) | APROBADA |
| 12 | Adversa | `tests/test_algoritmos.py::test_red_clasica_con_este_orden_de_aristas_no_es_adversa_para_dfs[100]` | red clásica de 4 vértices con c = 100 | Ford-Fulkerson con DFS usa 4 aumentos y Edmonds-Karp 2 (refuta H9) | cumplió la expectativa (0.000 s) | APROBADA |
| 13 | Adversa | `tests/test_algoritmos.py::test_red_clasica_con_este_orden_de_aristas_no_es_adversa_para_dfs[1000]` | red clásica de 4 vértices con c = 1000 | Ford-Fulkerson con DFS usa 4 aumentos y Edmonds-Karp 2 (refuta H9) | cumplió la expectativa (0.000 s) | APROBADA |
| 14 | Inválida | `tests/test_algoritmos.py::test_aristas_invalidas_se_rechazan[0-0-1]` | lazo (0, 0) | ValueError al agregar la arista | cumplió la expectativa (0.000 s) | APROBADA |
| 15 | Inválida | `tests/test_algoritmos.py::test_aristas_invalidas_se_rechazan[0-5-1]` | vértice 5 fuera de rango | ValueError al agregar la arista | cumplió la expectativa (0.000 s) | APROBADA |
| 16 | Inválida | `tests/test_algoritmos.py::test_aristas_invalidas_se_rechazan[-1-1-1]` | vértice negativo | ValueError al agregar la arista | cumplió la expectativa (0.000 s) | APROBADA |
| 17 | Inválida | `tests/test_algoritmos.py::test_aristas_invalidas_se_rechazan[0-1--3]` | capacidad -3 | ValueError al agregar la arista | cumplió la expectativa (0.000 s) | APROBADA |
| 18 | Inválida | `tests/test_algoritmos.py::test_aristas_invalidas_se_rechazan[0-1-1.5]` | capacidad 1,5 (no entera) | ValueError al agregar la arista | cumplió la expectativa (0.000 s) | APROBADA |
| 19 | Inválida | `tests/test_algoritmos.py::test_aristas_invalidas_se_rechazan[0-1-True]` | capacidad booleana | ValueError al agregar la arista | cumplió la expectativa (0.000 s) | APROBADA |
| 20 | Inválida | `tests/test_algoritmos.py::test_red_con_menos_de_dos_vertices` | red de 1 vértice | ValueError | cumplió la expectativa (0.000 s) | APROBADA |
| 21 | Inválida | `tests/test_algoritmos.py::test_fuente_y_sumidero_invalidos[0-0]` | fuente igual al sumidero | ValueError al ejecutar | cumplió la expectativa (0.000 s) | APROBADA |
| 22 | Inválida | `tests/test_algoritmos.py::test_fuente_y_sumidero_invalidos[0-9]` | sumidero 9 fuera de rango | ValueError al ejecutar | cumplió la expectativa (0.000 s) | APROBADA |
| 23 | Inválida | `tests/test_algoritmos.py::test_fuente_y_sumidero_invalidos[-1-2]` | fuente negativa | ValueError al ejecutar | cumplió la expectativa (0.000 s) | APROBADA |
| 24 | Mutante: control | `tests/test_mutants.py::test_el_algoritmo_correcto_no_es_rechazado` | algoritmo correcto sobre las 72 instancias | ningún validador lo rechaza (sin falsos positivos) | cumplió la expectativa (0.000 s) | APROBADA |
| 25 | Mutante | `tests/test_mutants.py::test_hay_al_menos_seis_mutantes_y_ocho_se_detectan` | banco de 9 mutantes sobre las 72 instancias | M1 a M8 detectados (verdaderos positivos) | cumplió la expectativa (0.000 s) | APROBADA |
| 26 | Mutante: orden | `tests/test_mutants.py::test_m7_solo_lo_detecta_el_validador_de_camino_corto` | M7 (DFS en lugar de BFS) | solo V5 lo rechaza; V1 a V4 en 0 | cumplió la expectativa (0.000 s) | APROBADA |
| 27 | Mutante: equivalente | `tests/test_mutants.py::test_mutante_equivalente_m9_sobrevive_y_queda_documentado` | M9 (BFS con otro desempate) | ningún validador lo rechaza | cumplió la expectativa (0.000 s) | APROBADA |
| 28 | Mutante sutil | `tests/test_mutants.py::test_errores_sutiles_son_detectados` | M3 (frontera), M6 (índice) y M1 (omisión de inversas) | los tres se detectan | cumplió la expectativa (0.000 s) | APROBADA |
| 29 | Mutante sutil | `tests/test_mutants.py::test_m1_solo_lo_revela_una_instancia_que_necesita_aristas_inversas` | M1 sobre las 72 instancias | lo rechaza exactamente una instancia | cumplió la expectativa (0.000 s) | APROBADA |
| 30 | Propiedad y diferencial | `tests/test_properties.py::test_todos_los_validadores_aceptan_edmonds_karp` | 300 redes aleatorias (2 a 9 vértices, hasta 30 aristas, capacidades de 0 a 12) | los cinco validadores aceptan; V4 compara con NetworkX | cumplió la expectativa (0.346 s) | APROBADA |
| 31 | Diferencial | `tests/test_properties.py::test_diferencial_ford_fulkerson_y_edmonds_karp` | las mismas 300 redes aleatorias | Ford-Fulkerson y Edmonds-Karp dan el mismo valor | cumplió la expectativa (0.255 s) | APROBADA |
| 32 | Propiedad | `tests/test_properties.py::test_valor_independiente_del_orden_de_las_aristas` | las mismas redes con las aristas barajadas | el valor no cambia | cumplió la expectativa (0.323 s) | APROBADA |
| 33 | Propiedad | `tests/test_properties.py::test_dualidad_debil_ningun_corte_baja_del_flujo` | las mismas redes, todos sus cortes s-t | capacidad de todo corte >= valor del flujo | cumplió la expectativa (0.242 s) | APROBADA |
| 34 | Normal (V1) | `tests/test_validators.py::test_v1_acepta_flujo_correcto` | salida correcta sobre la red de libro (flujo 23) | V1 no devuelve errores | cumplió la expectativa (0.000 s) | APROBADA |
| 35 | Negativa (V1) | `tests/test_validators.py::test_v1_rechaza_salidas_alteradas[flujo mayor que la capacidad-<lambda>]` | flujo mayor que la capacidad | al menos un error | cumplió la expectativa (0.001 s) | APROBADA |
| 36 | Negativa (V1) | `tests/test_validators.py::test_v1_rechaza_salidas_alteradas[flujo negativo-<lambda>]` | flujo negativo | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 37 | Negativa (V1) | `tests/test_validators.py::test_v1_rechaza_salidas_alteradas[conservaci\xf3n rota en un v\xe9rtice interno-<lambda>]` | conservaci\xf3n rota en un v\xe9rtice interno | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 38 | Negativa (V1) | `tests/test_validators.py::test_v1_rechaza_salidas_alteradas[valor declarado distinto del flujo neto-<lambda>]` | valor declarado distinto del flujo neto | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 39 | Negativa (V1) | `tests/test_validators.py::test_v1_rechaza_salidas_alteradas[valor negativo-<lambda>]` | valor negativo | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 40 | Negativa (V1) | `tests/test_validators.py::test_v1_rechaza_salidas_alteradas[cantidad de flujos distinta de las aristas-<lambda>]` | cantidad de flujos distinta de las aristas | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 41 | Normal (V2) | `tests/test_validators.py::test_v2_acepta_certificado_correcto` | flujo y corte correctos sobre la red de libro | V2 no devuelve errores | cumplió la expectativa (0.000 s) | APROBADA |
| 42 | Negativa (V2) | `tests/test_validators.py::test_v2_rechaza_salidas_alteradas[sin corte-<lambda>]` | sin corte | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 43 | Negativa (V2) | `tests/test_validators.py::test_v2_rechaza_salidas_alteradas[la fuente fuera del corte-<lambda>]` | la fuente fuera del corte | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 44 | Negativa (V2) | `tests/test_validators.py::test_v2_rechaza_salidas_alteradas[el sumidero dentro del corte-<lambda>]` | el sumidero dentro del corte | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 45 | Negativa (V2) | `tests/test_validators.py::test_v2_rechaza_salidas_alteradas[corte que no es m\xednimo (capacidad mayor al flujo)-<lambda>]` | corte que no es m\xednimo (capacidad mayor al flujo) | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 46 | Negativa (V2) | `tests/test_validators.py::test_v2_rechaza_salidas_alteradas[flujo no m\xe1ximo con el mismo corte-<lambda>]` | flujo no m\xe1ximo con el mismo corte | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 47 | Normal (V3) | `tests/test_validators.py::test_v3_acepta_cantidad_normal_de_aumentos` | la cantidad real de aumentos de la red de libro | V3 no devuelve errores | cumplió la expectativa (0.000 s) | APROBADA |
| 48 | Negativa (V3) | `tests/test_validators.py::test_v3_rechaza_salidas_alteradas[aumentos por encima de n*m-<lambda>]` | aumentos por encima de n*m | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 49 | Negativa (V3) | `tests/test_validators.py::test_v3_rechaza_salidas_alteradas[no reporta aumentos-<lambda>]` | no reporta aumentos | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 50 | Negativa (V3) | `tests/test_validators.py::test_v3_rechaza_salidas_alteradas[aumentos enormes-<lambda>]` | aumentos enormes | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 51 | Negativa (V3) | `tests/test_validators.py::test_v3_rechaza_salidas_alteradas[un aumento m\xe1s que la cota-<lambda>]` | un aumento m\xe1s que la cota | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 52 | Normal (V4) | `tests/test_validators.py::test_v4_acepta_valor_igual_a_networkx` | valor 23 de la red de libro | V4 no devuelve errores (igual a NetworkX) | cumplió la expectativa (0.001 s) | APROBADA |
| 53 | Negativa (V4) | `tests/test_validators.py::test_v4_rechaza_valores_distintos[22]` | valor declarado 22 (el real es 23) | error: difiere de NetworkX | cumplió la expectativa (0.000 s) | APROBADA |
| 54 | Negativa (V4) | `tests/test_validators.py::test_v4_rechaza_valores_distintos[24]` | valor declarado 24 (el real es 23) | error: difiere de NetworkX | cumplió la expectativa (0.000 s) | APROBADA |
| 55 | Negativa (V4) | `tests/test_validators.py::test_v4_rechaza_valores_distintos[0]` | valor declarado 0 (el real es 23) | error: difiere de NetworkX | cumplió la expectativa (0.000 s) | APROBADA |
| 56 | Negativa (V4) | `tests/test_validators.py::test_v4_rechaza_valores_distintos[1000000]` | valor declarado 1000000 (el real es 23) | error: difiere de NetworkX | cumplió la expectativa (0.000 s) | APROBADA |
| 57 | Normal (V5) | `tests/test_validators.py::test_v5_acepta_la_traza_correcta` | traza de aumentos de la red de libro | V5 no devuelve errores | cumplió la expectativa (0.000 s) | APROBADA |
| 58 | Negativa (V5) | `tests/test_validators.py::test_v5_rechaza_trazas_alteradas[sin traza-<lambda>]` | sin traza | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 59 | Negativa (V5) | `tests/test_validators.py::test_v5_rechaza_trazas_alteradas[traza vac\xeda (el flujo declarado no se reproduce)-<lambda>]` | traza vac\xeda (el flujo declarado no se reproduce) | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 60 | Negativa (V5) | `tests/test_validators.py::test_v5_rechaza_trazas_alteradas[cantidad distinta del cuello de botella-<lambda>]` | cantidad distinta del cuello de botella | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 61 | Negativa (V5) | `tests/test_validators.py::test_v5_rechaza_trazas_alteradas[camino con una arista inexistente-<lambda>]` | camino con una arista inexistente | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 62 | Negativa (V5) | `tests/test_validators.py::test_v5_rechaza_trazas_alteradas[camino m\xe1s largo que el m\xe1s corto-<lambda>]` | camino m\xe1s largo que el m\xe1s corto | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |
| 63 | Negativa (V5) | `tests/test_validators.py::test_v5_rechaza_trazas_alteradas[se omite el \xfaltimo aumento-<lambda>]` | se omite el \xfaltimo aumento | al menos un error | cumplió la expectativa (0.000 s) | APROBADA |

Total: 63 pruebas; 63 aprobadas, 0 rechazadas.
