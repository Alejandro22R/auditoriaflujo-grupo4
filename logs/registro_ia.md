# Registro de uso de IA (Producto 1)

**Nivel de uso de IA declarado por el equipo: ÁMBAR**, para la estructuración del código y como tutor para entender la actividad.
**Disponibilidad de IA (A, B, C o D): [el equipo debe completarlo].**
**Criterios del semáforo: confirmar con la guía de la Unidad 5.**

| Id | Fecha | Herramienta | Qué se pidió | Semáforo propuesto | Verificación realizada en la sesión | Verificación pendiente del equipo |
|---|---|---|---|---|---|---|
| IA-01 | 2026-11-30 | Claude (Anthropic) | Estructuración del código: esqueleto del repositorio, validadores, mutantes, agente y pruebas | Ámbar | 33 pruebas pytest pasan; diferencial contra NetworkX; matriz de mutantes ejecutada; ciclo del agente ejecutado | Leer y poder explicar cada módulo; correr `./run_all.sh` desde un clon limpio; revisar dependencias |
| IA-02 | 2026-11-30 | Claude (Anthropic) | Tutor para entender la actividad: lectura de la guía del proyecto, selección de hipótesis iniciales (H1 a H9) y de los 8 mutantes | Ámbar | Cada hipótesis tiene una comprobación ejecutable; cada mutante se detectó o se documentó como equivalente | Decidir si el conjunto de hipótesis y mutantes representa lo que quieren auditar |
| IA-03 | 2026-11-30 | Claude (Anthropic) | Redacción de README y bitácora | Verde | Los números citados salen de los resultados guardados en `experiments/results/` | Revisar redacción y completar las decisiones humanas |
| IA-04 | 2026-12-03 | Claude (Anthropic) | Validador V5 (camino más corto), mutante equivalente M9, hipótesis H10, pruebas de entradas inválidas y comando único multiplataforma | Ámbar | 63 pruebas pasan; matriz regenerada: M7 detectado solo por V5, M9 aceptado, sin falsos positivos; `run_all.py` ejecutado completo en Linux | Leer V5 y explicar por qué no depende del orden de la adyacencia; correr `python run_all.py` en Windows desde un clon limpio |
| IA-05 | 2026-12-03 | Claude (Anthropic) | Borrador del informe técnico, bitácora consolidada y gráficas | Verde (redacción) y ámbar (análisis) | Cifras tomadas de `experiments/results/`; referencias comprobadas contra las páginas de origen | Verificar que consultaron cada fuente citada; reescribir el análisis crítico con su criterio |
| IA-06 | 2026-12-03 | Claude (Anthropic) | Presentación, guion y guía de defensa individual | Verde | Cifras del deck coinciden con el informe | Ensayar; cada integrante debe poder defender cada módulo |

**Datos y entorno.** Solo datos sintéticos; no se enviaron documentos ni código laborales a servicios externos. El código del agente se ejecuta en subprocesos con límites (ver `agent/executor.py`).

**Nota sobre el juicio humano.** La interpretación de resultados, la elección del núcleo y las conclusiones corresponden al equipo; delegarlas a la IA es nivel ROJO.

**Prompts.** Los prompts literales se conservan en `logs/prompts_ia.md` (pendiente de completar por el equipo).
