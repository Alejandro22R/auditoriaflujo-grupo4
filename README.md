# Agente de auditoría algorítmica: flujo máximo y corte mínimo (Grupo 4)

Maestría en Tecnologías de la Información, UNEG. Análisis y Diseño de Algoritmos, Profa. Msc. Sosa.
Proyecto Integrador, Producto 1 (prototipo funcional, martes 1 de diciembre de 2026). Etiqueta: `v0.1-parte1`.

Integrantes: Dulce Pérez, Ramón Maita, Ingrid Martínez y Rafael Berroterán.

**Nivel de IA declarado: ÁMBAR**, para la estructuración del código y como tutor para entender la actividad. Disponibilidad A, B, C o D: [el equipo debe completarlo antes de entregar]. Detalle en `logs/registro_ia.md`.

## Qué audita el agente

Algoritmo asignado en la Parte 1 (línea 4, flujo y corte): **Edmonds-Karp** con **red residual** y extracción del **corte mínimo**
como certificado de optimalidad (flujo máximo = corte mínimo). Ford-Fulkerson con DFS se usa como comparación.
Los datos son sintéticos. El tema se mantiene según la aclaración de la profesora sobre la distribución de la Bitácora 2.

## Comando único

```bash
./run_all.sh          # o: make all
```

Crea `.venv`, instala `requirements.txt` y ejecuta, en orden: pruebas, ciclo del agente, matriz de mutantes y medición preliminar
(unos 30 segundos en total). Si ya tienes las dependencias: `SKIP_VENV=1 ./run_all.sh`.

## Anatomía del agente

| Componente | Dónde está | Qué hace |
|---|---|---|
| Generador | `agent/generator.py` | Propone 9 hipótesis (invariantes y afirmaciones) y refina las rechazadas. Es programático, sin LLM dentro del bucle. |
| Ejecutor | `agent/executor.py`, `agent/worker.py` | Corre cada comprobación en un subproceso aislado (`python -I`, directorio temporal, entorno mínimo, límites de CPU y memoria, tiempo máximo). |
| Evaluador | `agent/evaluator.py`, `validators/` | Aplica cuatro validadores deterministas: factibilidad del flujo, certificado de corte, cota de aumentos y referencia independiente (NetworkX). |
| Registro | `logs/agent_log.jsonl`, `logs/registro_ia.md`, `bitacora/` | Cada paso del ciclo queda en JSONL; los usos de IA con su semáforo. |
| Juicio humano | `bitacora/avance_2026-12-01.md` | Decisiones y límites que corresponden al equipo. |

## Estructura

```
algorithms/   Edmonds-Karp, Ford-Fulkerson y min_cut (implementación correcta) y generadores
agent/        generador, ejecutor, evaluador, banco de instancias, matriz de detección y ciclo
mutants/      8 mutantes con un error sembrado cada uno (marcados con # MUTACIÓN)
validators/   certificados y validadores independientes del algoritmo
tests/        pytest, Hypothesis, pruebas negativas, diferenciales y de mutantes
experiments/  medición preliminar, datos crudos y resumen en experiments/results/
logs/         log JSONL del agente y registro de IA
bitacora/     avance del 1 de diciembre
report/       reservado para el informe del viernes 4 de diciembre
```

## Demo en vivo

```bash
python experiments/demo_mutante.py            # M3 sobre cuello_ultima_arista: el correcto pasa y el mutante es rechazado
python experiments/demo_mutante.py M1 requiere_inversa
```

## Resultados del prototipo (semilla 2026)

* 33 pruebas pasan: 4 validadores con pruebas positivas y 4 o más negativas cada uno; 4 propiedades con Hypothesis; la prueba diferencial contra NetworkX.
* Ciclo del agente: 2 iteraciones. De 9 hipótesis iniciales, 5 aceptadas, 3 rechazadas con contraejemplo (H6 «el corte mínimo es único», H7 «EK nunca usa más aumentos que FF» y H9, una afirmación falsa real del asistente de IA, ver `bitacora/caso_afirmacion_falsa.md`) y 1 sin evidencia (H8). H6 y H7 se refinan en la iteración 2 y se aceptan.
* Mutantes: 7 de 8 detectados; el mutante M7 (DFS en lugar de BFS) sobrevive porque devuelve flujos correctos. Es un falso negativo esperado de los validadores de corrección y se documenta en la bitácora. Sin falsos positivos en el algoritmo correcto.
* Medición preliminar: 120 corridas validadas (3 familias, 4 tamaños, 5 repeticiones). Describe estas instancias y este equipo; no demuestra una cota.

## Versiones y entorno de la corrida original

Python 3.13.18; `requirements.txt` fija networkx, hypothesis, pytest, matplotlib y numpy. Linux 6.18, Intel Xeon 2,10 GHz, 2 núcleos lógicos.
Los valores de flujo, aumentos y aristas examinadas se reproducen exactamente con la misma semilla; los tiempos en segundos cambian con la máquina.

## Seguridad y datos

Solo datos sintéticos. El código del agente no usa la red ni credenciales. El aislamiento del ejecutor es de proceso, no de contenedor.
