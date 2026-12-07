# Registro de uso de IA (Producto 1)

**Nivel de uso de IA declarado por el equipo: ÁMBAR**, para la estructuración del código y como tutor para entender la actividad.
**Disponibilidad de IA (A, B, C o D): [el equipo debe completarlo].**
**Criterios del semáforo: confirmar con la guía de la Unidad 5.**

| Id | Fecha | Herramienta | Qué se pidió | Semáforo propuesto | Verificación realizada en la sesión | Verificación pendiente del equipo |
|---|---|---|---|---|---|---|
| IA-01 | 2026-11-30 | Claude (Anthropic) | Estructuración del código: esqueleto del repositorio, validadores, mutantes, agente y pruebas | Ámbar | 33 pruebas pytest pasan; diferencial contra NetworkX; matriz de mutantes ejecutada; ciclo del agente ejecutado | Leer y poder explicar cada módulo; correr `./run_all.sh` desde un clon limpio; revisar dependencias |
| IA-02 | 2026-11-30 | Claude (Anthropic) | Tutor para entender la actividad: lectura de la guía del proyecto, selección de hipótesis iniciales (H1 a H9) y de los 8 mutantes | Ámbar | Cada hipótesis tiene una comprobación ejecutable; cada mutante se detectó o se documentó como equivalente | Decidir si el conjunto de hipótesis y mutantes representa lo que quieren auditar |
| IA-03 | 2026-11-30 | Claude (Anthropic) | Redacción de README y bitácora | Verde | Los números citados salen de los resultados guardados en `experiments/results/` | Revisar redacción y completar las decisiones humanas |

**Datos y entorno.** Solo datos sintéticos; no se enviaron documentos ni código laborales a servicios externos. El código del agente se ejecuta en subprocesos con límites (ver `agent/executor.py`).

**Nota sobre el juicio humano.** La interpretación de resultados, la elección del núcleo y las conclusiones corresponden al equipo; delegarlas a la IA es nivel ROJO.
