# Caso documentado: afirmación falsa del asistente de IA

**Qué ocurrió (real, no fabricado).** Al escribir el banco de instancias (`agent/bank.py`), el asistente de IA (Claude, Anthropic)
afirmó en el código que, en la red clásica de 4 vértices (s->a y s->b con capacidad c, a->t y b->t con capacidad c, a->b con
capacidad 1), Ford-Fulkerson con DFS necesita del orden de 2c aumentos, y la incluyó como instancia «adversaria».

**Cómo se detectó.** Al ejecutarla, Ford-Fulkerson con nuestra implementación de DFS usó solo 4 aumentos para c = 10, 100 y 1000
(Edmonds-Karp usó 2). El número de aumentos de un DFS depende del orden de las aristas, y con el orden de inserción de esta
implementación el DFS nunca alterna por la arista central. La afirmación no era cierta para esta implementación.

**Qué hizo el sistema.** La hipótesis H9 del agente reproduce la afirmación y fue **rechazada** con contraejemplo (`c=10`, 4 aumentos).
Se eliminó la instancia «adversaria» del banco y se reemplazó por `capacidades_enormes`.

**Evidencia reproducible.**
```bash
python experiments/caso_afirmacion_falsa.py
python agent/run_agent.py     # H9 aparece como rechazada en logs/agent_log.jsonl
```

**Lección para el análisis crítico (Unidad 5).** El peor caso teórico de Ford-Fulkerson (un aumento por unidad de flujo) existe,
pero que una instancia lo provoque depende de la implementación y del orden de búsqueda; una afirmación plausible no es
evidencia hasta que se ejecuta. Esto es un hallazgo genuino, no un error sembrado.

**Pendiente del equipo.** Confirmar que este es el caso que quieren presentar. Si registran otro caso real durante el trabajo,
agréguenlo aquí con su evidencia; no se deben fabricar errores.
