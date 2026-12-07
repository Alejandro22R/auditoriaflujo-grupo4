# Agente de auditoría algorítmica: flujo máximo y corte mínimo (Grupo 4)

Maestría en Tecnologías de la Información, UNEG. Análisis y Diseño de Algoritmos, Profa. Msc. Sosa.
Proyecto Integrador. Producto 1 (etiqueta `v0.1-parte1`) y Producto 2, expediente técnico (etiqueta `v1.0-final`).

Integrantes: Dulce Pérez, Ramón Maita, Ingrid Martínez y Rafael Berroterán.

**Nivel de IA declarado: ÁMBAR**, para la estructuración del código y como tutor para entender la actividad. Disponibilidad A, B, C o D: [el equipo debe completarlo antes de entregar]. Detalle en `logs/registro_ia.md`.

## Qué audita el agente

Algoritmo asignado (línea 4, flujo y corte): **Edmonds-Karp** con **red residual** y extracción del **corte mínimo** como
certificado de optimalidad (flujo máximo = corte mínimo). Ford-Fulkerson con DFS se usa como comparación.
Los datos son sintéticos.

## Comando único (desde un clon limpio, Windows, macOS o Linux)

```bash
git clone <URL del repositorio> && cd auditoria_flujo
git checkout v1.0-final
python run_all.py
```

Crea `.venv`, instala `requirements.txt` (versiones fijadas) y ejecuta, en orden: pruebas (pytest, Hypothesis, diferenciales,
validadores, mutantes), ciclo del agente, matriz de detección, medición con 120 corridas y gráficas. Tarda alrededor de un minuto
(más en equipos lentos). Opciones: `--sin-venv` usa el Python actual; `--rapido` omite la medición. Requiere Python 3.10 o superior.

## Anatomía del agente

| Componente | Dónde está | Qué hace |
|---|---|---|
| Generador | `agent/generator.py` | Propone 10 hipótesis (invariantes y afirmaciones) y refina las rechazadas. Programático, sin LLM dentro del bucle. |
| Ejecutor | `agent/executor.py`, `agent/worker.py` | Corre cada comprobación en un subproceso (`python -I`, directorio temporal, entorno mínimo, tiempo máximo; límites de CPU y memoria solo en Linux y macOS). No es un contenedor. |
| Evaluador | `agent/evaluator.py`, `validators/` | Cinco validadores deterministas: V1 factibilidad, V2 certificado de corte, V3 cota de aumentos, V4 referencia independiente (NetworkX) y V5 camino más corto en cada aumento. |
| Registro | `logs/agent_log.jsonl`, `logs/registro_ia.md`, `bitacora/` | Cada paso del ciclo en JSONL; los usos de IA con su semáforo. |
| Juicio humano | `bitacora/bitacora_consolidada.md` | Decisiones, límites y conclusiones que corresponden al equipo. |

## Estructura

```
algorithms/   Edmonds-Karp, Ford-Fulkerson, min_cut (con traza de aumentos) y generadores
agent/        generador, ejecutor, evaluador, banco de instancias, matriz de detección y ciclo
mutants/      9 mutantes (8 con error sembrado y 1 equivalente), marcados con # MUTACIÓN o # CAMBIO
validators/   validadores independientes del algoritmo (V1 a V5)
tests/        pytest, Hypothesis, pruebas negativas, diferenciales, de mutantes y de entradas inválidas
experiments/  medición, gráficas, demos y datos crudos en experiments/results/
logs/         log JSONL del agente y registro de IA
bitacora/     bitácora consolidada, avance del 1 de diciembre y caso de afirmación falsa
report/       informe técnico (PDF y fuente) y anexos
web/          visor interactivo (HTML) que ilustra el algoritmo y el certificado
```

## Demos

```bash
python experiments/demo_mutante.py                       # M3 sobre cuello_ultima_arista: el correcto pasa y el mutante es rechazado
python experiments/demo_mutante.py M1 requiere_inversa
python experiments/demo_mutante.py M7 clrs               # solo V5 lo rechaza
```

## Resultados (semilla 2026)

* 63 pruebas pasan. Matriz de cobertura en `tests/MATRIZ_COBERTURA.md` y registro de cada prueba en `tests/REGISTRO_PRUEBAS.md`.
* Ciclo del agente: 2 iteraciones; de 10 hipótesis iniciales, 6 aceptadas, 3 rechazadas con contraejemplo (H6, H7 y H9, esta última una afirmación falsa real del asistente de IA, ver `bitacora/caso_afirmacion_falsa.md`) y 1 sin evidencia (H8). H6 y H7 se refinan y se aceptan.
* Mutantes: 8 de 8 con error sembrado detectados, 0 falsos positivos en el algoritmo correcto. M7 (DFS en lugar de BFS) solo lo detecta V5; M9 (BFS con otro desempate) es equivalente y ningún validador lo rechaza, como debe ser.
* Medición: 3 familias, 4 tamaños, 5 repeticiones. Los contadores de aumentos y aristas examinadas son idénticos en Linux y en Windows; los tiempos dependen del equipo.

## Límites

Los validadores solo comprueban salidas de instancias concretas; no demuestran la corrección del algoritmo. V5 verifica adherencia a la
especificación de Edmonds-Karp y se escribió después de ver que M7 sobrevivía a V1 a V4 (riesgo de sobreajuste; se contrarresta con M9 y con
pruebas de propiedades). El banco tiene 72 instancias y la medición llega a 400 vértices en una sola máquina por corrida. Detalle en `report/`.
