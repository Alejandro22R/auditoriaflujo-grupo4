# Bitácora consolidada (Producto 2, viernes 4 de diciembre de 2026)

Grupo 4, flujo y corte. Integrantes: Dulce Pérez, Ramón Maita, Ingrid Martínez y Rafael Berroterán.
Consolida el avance del 1 de diciembre (`bitacora/avance_2026-12-01.md`, BIT-P1-01) y el trabajo del 3 de diciembre (BIT-P2-01 a BIT-P2-03).

## Identificación del proyecto

| Campo | Contenido |
|---|---|
| Equipo y proyecto | Equipo 4 (Grupo 4). Proyecto: agente de auditoría algorítmica sobre flujo máximo y corte mínimo (identificadores de esta bitácora: BIT-P1-01, BIT-P2-01 a BIT-P2-03) |
| Línea temática y algoritmos asignados | Línea 4, flujo y corte, tal como se asignó en la Bitácora 2 (Parte 1): Edmonds-Karp con red residual, extracción del corte mínimo y Ford-Fulkerson con DFS |
| Problema y contexto | Dada una red dirigida con capacidades enteras, una fuente y un sumidero, hallar el flujo máximo y un corte mínimo que lo certifique. El contexto de aplicación son redes de distribución o asignación de capacidad (por ejemplo, cuántas toneladas por día puede mover una red desde un origen hasta sus clientes). Los datos del estudio son sintéticos |
| Núcleo de la auditoría profunda | Edmonds-Karp con red residual y certificado flujo máximo = corte mínimo, que es el núcleo sugerido por la guía para el grupo 4 [Completar: acuerdo con la profesora] |
| Algoritmos de comparación | Ford-Fulkerson con DFS. Se contrasta número de aumentos, tiempo, condiciones de terminación y cota de complejidad (ver sección 2, medición) |
| Repositorio, URL y commit | Etiqueta `v1.0-final` [Completar: URL del repositorio y hash del commit] |
| Nivel de IA | Ámbar, declarado por el equipo. Disponibilidad A, B, C o D: [Completar] |

| Integrante | Responsabilidad principal |
|---|---|
| Dulce Pérez | [Completar] |
| Ramón Maita | [Completar] |
| Ingrid Martínez | [Completar] |
| Rafael Berroterán | [Completar] |

Roles sugeridos por la guía: arquitecto del agente; responsable de validadores y certificados; responsable de pruebas y mutantes; responsable de experimentos; responsable de trazabilidad y registro de IA. Las responsabilidades las asigna el equipo; aquí no se inventan.

## 1. Registro de experimentos

| Campo | BIT-P2-01 (validadores y matriz) | BIT-P2-02 (ciclo del agente) | BIT-P2-03 (medición) |
|---|---|---|---|
| Hipótesis | V5 cierra el hueco de M7 sin rechazar al algoritmo correcto ni a un equivalente (M9) | H1 a H10 (ver `agent_summary.json`) | Edmonds-Karp usa muchos menos aumentos y tiempo que Ford-Fulkerson cuando las capacidades son grandes; con capacidades pequeñas la diferencia se reduce |
| Algoritmos y versiones | Edmonds-Karp, 9 mutantes, validadores V1 a V5 | Generador programático, ejecutor, evaluador | Edmonds-Karp y Ford-Fulkerson (DFS) |
| Repositorio y commit | etiqueta `v1.0-final` (URL y hash: [el equipo los anota al publicar]) | ídem | ídem |
| Python y dependencias | Python 3.13.18 en la sesión de trabajo; `requirements.txt`: networkx 3.7, hypothesis 6.170.14, pytest 9.1.1, matplotlib 3.11.2, numpy 2.5.3 | ídem | ídem |
| Sistema operativo y CPU | Linux 6.x, Intel Xeon 2,30 GHz, 2 núcleos lógicos (se repite en `ambiente.json`) | ídem | Segunda corrida del equipo en Windows PowerShell 5.1 (CPU y versión de Python: [el equipo los anota desde su `ambiente.json`]) |
| Semillas | 2026 (banco, agente y medición); Hypothesis con `derandomize=True` y 300 ejemplos | 2026 | 2026, derivadas por familia, tamaño y repetición |
| Tamaños y familias | banco de 72 instancias: 12 escritas a mano y 60 aleatorias de 4 a 12 vértices | las mismas 72 | n = 50, 100, 200 y 400; familias aleatoria, estructurada (por capas) y de capacidades grandes (aleatoria con capacidades hasta 10 000) |
| Comandos | `python -m agent.matrix`; `python -m pytest -q` | `python -m agent.run_agent` | `python experiments/medicion_preliminar.py --seed 2026`; `python experiments/graficas.py`. Todo junto: `python run_all.py` |
| Repeticiones | determinista (1) | determinista (1) | 5 por combinación, 120 corridas validadas |
| Métricas | instancias rechazadas por validador | estado de cada hipótesis | mediana y rango intercuartil de segundos; aumentos y aristas examinadas |
| Datos crudos | `experiments/results/matriz_deteccion.json` | `experiments/results/agent_summary.json`, `logs/agent_log.jsonl` | `medicion_cruda.csv`, `medicion_resumen.csv`, `ambiente.json`, PNG de gráficas |

## 2. Resultados

**Pruebas:** 63 aprobadas (pytest, Hypothesis, diferenciales, validadores con pruebas negativas, mutantes, entradas inválidas). Matriz de cobertura en `tests/MATRIZ_COBERTURA.md` y registro de cada prueba (entrada, expectativa, resultado observado, veredicto y referencia) en `tests/REGISTRO_PRUEBAS.md`, generado con `python tests/registro_pruebas.py`.

**Ciclo del agente:** 2 iteraciones. Aceptadas H1 a H5, H10, H6b y H7b; rechazadas H6, H7 y H9; sin evidencia H8. Criterio de parada: no quedan hipótesis rechazadas con refinamiento pendiente, o 3 iteraciones.

**Entorno aislado:** cada comprobación corre en un subproceso (`python -I`, directorio temporal vacío, entorno mínimo sin credenciales ni proxys, tiempo máximo; límites de CPU y memoria solo en Linux y macOS). El código del agente no usa la red por diseño y no depende de servicios externos, pero la red no está bloqueada a nivel de sistema: la medida es «no se usa», no «no se puede usar». No es un contenedor.

**Matriz de detección** (instancias de 72 que rechaza cada validador):

| Mutante | V1 | V2 | V3 | V4 | V5 | Clasificación |
|---|---|---|---|---|---|---|
| M1 sin aristas inversas | 0 | 1 | 0 | 1 | 1 | verdadero positivo (sutil: solo lo revela una instancia) |
| M2 cuello de botella máximo | 24 | 13 | 0 | 22 | 24 | verdadero positivo |
| M3 cuello sin última arista | 17 | 4 | 0 | 16 | 17 | verdadero positivo (sutil) |
| M4 corte con capacidades originales | 0 | 45 | 0 | 0 | 0 | verdadero positivo |
| M5 no actualiza la inversa | 45 | 45 | 0 | 1 | 45 | verdadero positivo |
| M6 adyacencia truncada | 0 | 26 | 0 | 26 | 27 | verdadero positivo (sutil) |
| M7 DFS en vez de BFS | 0 | 0 | 0 | 0 | 18 | verdadero positivo, solo por V5 (era el falso negativo del 1 de diciembre) |
| M8 valor = último aumento | 28 | 28 | 0 | 28 | 0 | verdadero positivo |
| M9 BFS con adyacencia inversa | 0 | 0 | 0 | 0 | 0 | equivalente: no rechazado (correcto) |
| Control (algoritmo correcto) | 0 | 0 | 0 | 0 | 0 | sin falsos positivos |

**Registro por mutante** (algoritmo: Edmonds-Karp en todos; cifras de `experiments/results/matriz_deteccion.json`):

| Id | Modificación introducida | Comportamiento esperado | Prueba que intenta detectarlo | Resultado |
|---|---|---|---|---|
| M1 | omisión de la red residual inversa | no explora las inversas: puede quedarse en un flujo factible no máximo | `test_mutants.py` (sutiles; M1 en una instancia); V2, V4, V5 | rechazado en 1 de 72 |
| M2 | operador (max por min) | envía más de lo que cabe y viola capacidades | `test_mutants.py` (ocho detectados); V1 | rechazado en 24 de 72 |
| M3 | frontera: índice del camino | sobreestima el cuello de botella y viola capacidades | `test_mutants.py` (sutiles); V1, V4 | rechazado en 17 de 72 |
| M4 | red equivocada al extraer el corte | flujo correcto, corte inconsistente con la red residual | `test_mutants.py` (ocho detectados); V2 | rechazado en 45 de 72 |
| M5 | actualización residual incompleta | conservación y valor incoherentes | `test_mutants.py` (ocho detectados); V1, V2, V5 | rechazado en 45 de 72 |
| M6 | índice: límite del recorrido de aristas | pierde caminos y devuelve un flujo menor | `test_mutants.py` (sutiles); V2, V4 | rechazado en 27 de 72 |
| M7 | cambia el orden de búsqueda (equivalente en corrección) | flujo correcto con DFS: V1 a V4 no pueden rechazarlo | `test_mutants.py` (solo V5); V5 | rechazado en 18 de 72 |
| M8 | acumulador: = en lugar de += | declara solo el último aumento como valor | `test_mutants.py` (ocho detectados); V1, V2, V4 | rechazado en 28 de 72 |
| M9 | cambia el desempate, no el algoritmo (equivalente) | equivalente a Edmonds-Karp: no debe ser rechazado | `test_mutants.py` (equivalente M9); ninguno | no rechazado (correcto) |

**Medición (n = 400, mediana de 5 repeticiones, Linux):**

| Familia | EK aumentos | EK segundos | FF aumentos | FF segundos |
|---|---|---|---|---|
| aleatoria | 7 | 0,0006 | 89 | 0,013 |
| estructurada (n = 398) | 116 | 0,029 | 146 | 0,040 |
| capacidades grandes | 6 | 0,0008 | 6 118 | 1,70 |

En la corrida de Windows del 1 de diciembre los aumentos (6, 6 118, 7 y 89) y las aristas examinadas fueron idénticos y los tiempos distintos (Ford-Fulkerson con capacidades grandes, 3,2 s): los contadores no dependen del equipo y los tiempos sí.

## 3. Hallazgos y clasificación

| Id | Hallazgo | Clasificación |
|---|---|---|
| HAL-1 | M7 devolvía flujos correctos y sobrevivía a V1 a V4; V3 (cota n*m) es demasiado holgada: Ford-Fulkerson con 6 118 aumentos no la supera | falso negativo de los validadores de corrección; cerrado con V5 |
| HAL-2 | V5 se escribió después de ver que M7 sobrevivía: riesgo de sobreajuste. Se comprueba con M9 (equivalente, aceptado) y con la propiedad de Hypothesis (V5 acepta Edmonds-Karp en redes aleatorias) | límite reconocido |
| HAL-3 | M1 solo se revela con una instancia (`requiere_inversa`) | falso negativo probable con bancos aleatorios; el banco necesita casos construidos |
| HAL-4 | H6 («el corte mínimo es único») es falsa (`dos_cortes_minimos`, `sin_aristas`); H7 («EK nunca usa más aumentos que FF») es falsa (`aleatoria_05`: 5 frente a 4) | hipótesis refutadas por contraejemplo; refinadas en H6b y H7b |
| HAL-5 | H9, afirmación del asistente de IA sobre la red clásica de 4 vértices («del orden de 2c aumentos»): con nuestro DFS se usan 4 aumentos para c = 10, 100 y 1000 | afirmación plausible refutada al ejecutarla (`bitacora/caso_afirmacion_falsa.md`) |
| HAL-6 | H8 («EK corre en O(V E^2) en cualquier equipo») no tiene validador | sin evidencia; la cota es del peor caso y no se mide con tiempos |
| HAL-7 | Los contadores de aumentos y aristas son reproducibles entre equipos; los tiempos no | límite del estudio experimental |

## 4. Límites de interpretación

El banco tiene 72 instancias (60 aleatorias de 4 a 12 vértices). La medición llega a 400 vértices, con 5 repeticiones por combinación y una máquina por corrida; no permite concluir una cota asintótica ni comparar con otros lenguajes o equipos. La familia «capacidades grandes» no es el peor caso teórico. El aislamiento del ejecutor es de proceso, no de contenedor, y en Windows solo existe el tiempo máximo. Los validadores prueban salidas de instancias concretas; no demuestran la corrección del algoritmo.

## 5. Conclusión respaldada

Los cinco validadores aceptan Edmonds-Karp en todo el banco y rechazan los ocho mutantes con error sembrado; el equivalente M9 no es rechazado. El certificado flujo máximo = corte mínimo detecta errores de valor, de conservación y de extracción del corte; solo la verificación de la traza (V5) detecta que se usó DFS en lugar de BFS. Esto respalda la utilidad de combinar un certificado de optimalidad con una verificación de adherencia al algoritmo, pero no demuestra la corrección general de la implementación.

## 6. Uso de IA y semáforo por uso

Nivel declarado: ÁMBAR (estructuración del código y tutor para entender la actividad). Disponibilidad A, B, C o D: [el equipo la completa]. Detalle por uso en `logs/registro_ia.md` (IA-01 a IA-06). Los prompts literales que afectaron resultados van en `logs/prompts_ia.md` [Completar: pegar cada prompt].

## 7. Decisiones humanas y justificación

Las decisiones que siguen son del equipo. Las que están entre corchetes deben completarse antes de entregar; no se llenan por el asistente de IA.

* [Completar: núcleo elegido y acuerdo con la profesora.]
* [Completar: quién revisó cada módulo (algorithms, validators, mutants, agent, tests) y qué cambió.]
* [Completar: si aceptan V5 como validador definitivo o prefieren presentarlo como propuesta tras el hallazgo de M7, y por qué.]
* [Completar: cómo presentan el caso de afirmación falsa (H9) y si registran otro caso real.]
* [Completar: URL y hash del commit de la etiqueta `v1.0-final`.]
* [Completar: responsabilidad principal de cada integrante y disponibilidad de IA, A, B, C o D.]
* [Completar: decisión final y reflexión del equipo sobre el caso H9 (ver `bitacora/caso_afirmacion_falsa.md`).]
* [Completar: prompts literales en `logs/prompts_ia.md`.]
