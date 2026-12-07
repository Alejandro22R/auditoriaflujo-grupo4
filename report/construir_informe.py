from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import json, csv

import pathlib
R = str(pathlib.Path(__file__).resolve().parents[1]) + "/"
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, m, Inches(1))
st = doc.styles["Normal"]
st.font.name = "Calibri"; st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 1.15
for name, size in (("Heading 1", 13), ("Heading 2", 11.5)):
    h = doc.styles[name]; h.font.name = "Calibri"; h.font.size = Pt(size); h.font.bold = True
    h.font.color.rgb = RGBColor(0, 0, 0); h.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    h.paragraph_format.space_before = Pt(10); h.paragraph_format.space_after = Pt(4)
doc.styles["Heading 2"].font.italic = True

# número de página centrado abajo
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for t, txt in (("begin", None), (None, "PAGE"), ("end", None)):
    r = fp.add_run()
    if t:
        e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t); r._r.append(e)
    else:
        e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt; r._r.append(e)

def P(text, bold=False, italic=False, align=None, indent=True, size=None):
    p = doc.add_paragraph()
    if indent: p.paragraph_format.first_line_indent = Inches(0.3)
    if align == "c": p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part: continue
        r = p.add_run(part); r.bold = bold or (i % 2 == 1); r.italic = italic
        if size: r.font.size = Pt(size)
    return p

def H1(t): doc.add_heading(t, 1)
def H2(t): doc.add_heading(t, 2)

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), color); tcPr.append(sh)

def caption(num, title, kind="Tabla"):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
    p.add_run(f"{kind} {num}").bold = True
    q = doc.add_paragraph(); q.paragraph_format.space_after = Pt(3); q.paragraph_format.keep_with_next = True
    q.add_run(title).italic = True

def table(header, rows, widths=None, size=9):
    t = doc.add_table(rows=1, cols=len(header)); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]; c.text = ""; r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(size)
        shade(c, "E7ECF1")
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""; r = cells[i].paragraphs[0].add_run(str(v)); r.font.size = Pt(size)
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(1); p.paragraph_format.line_spacing = 1.0
    if widths:
        t.autofit = False
        for i, w in enumerate(widths): t.columns[i].width = Inches(w)
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Inches(w)
    for row in t.rows[:-1]:
        for c in row.cells:
            for p in c.paragraphs: p.paragraph_format.keep_with_next = True
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def note(text):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(6)
    r = p.add_run("Nota. "); r.italic = True; r.font.size = Pt(9)
    r2 = p.add_run(text); r2.font.size = Pt(9)

def figure(path, num, title, width=6.4):
    caption(num, title, "Figura")
    doc.add_picture(path, width=Inches(width)); doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

# ------------------------------------------------------------------ portada
for _ in range(1): doc.add_paragraph()
P("Agente de auditoría algorítmica para flujo máximo y corte mínimo", bold=True, align="c", indent=False, size=16)
P("Edmonds-Karp con red residual y certificado flujo máximo = corte mínimo", align="c", indent=False, size=12)
P("Informe técnico del Producto 2, Proyecto Integrador", align="c", indent=False)
P("Dulce Pérez, Ramón Maita, Ingrid Martínez y Rafael Berroterán (Equipo 4, Grupo 4)", align="c", indent=False)
P("Maestría en Tecnologías de la Información, Universidad Nacional Experimental de Guayana (UNEG)", align="c", indent=False)
P("Análisis y Diseño de Algoritmos, Profa. Msc. Sosa", align="c", indent=False)
P("4 de diciembre de 2026", align="c", indent=False)
P("Repositorio: [URL del repositorio, a completar por el equipo], etiqueta v1.0-final, commit [hash, a completar]", align="c", indent=False, size=10)
doc.add_paragraph()
P("**Resumen.** Se construyó un agente que audita una implementación de Edmonds-Karp: propone hipótesis, las ejecuta en un subproceso, las verifica con cinco validadores deterministas y registra cada paso. Los validadores aceptan el algoritmo correcto en las 72 instancias del banco y rechazan los ocho mutantes con error sembrado; el mutante M7, que cambia BFS por DFS y devuelve flujos correctos, solo es detectado por el validador V5, que reproduce la traza de aumentos. Una variante equivalente (M9) no es rechazada, lo que limita el riesgo de que V5 haya sido ajustado al mutante que lo motivó. El estudio experimental, con 120 corridas, muestra que con capacidades grandes Ford-Fulkerson con DFS usó 6 118 aumentos frente a 6 de Edmonds-Karp (mediana, n = 400), y que esa diferencia desaparece casi por completo en redes por capas. Se discuten los límites de estos resultados y su relación con la lectura crítica de la IA algorítmica de la Unidad 5.", indent=False, size=10)
P("Palabras clave: flujo máximo, corte mínimo, Edmonds-Karp, certificado de optimalidad, validadores, pruebas de mutación", indent=False, size=10, italic=True)
doc.add_page_break()

# ------------------------------------------------------------------ 1
H1("1. Problema y supuestos")
P("Una red de flujo es un grafo dirigido G = (V, E) con una capacidad entera no negativa c(u, v) en cada arista, una fuente s y un sumidero t distintos. Un flujo f asigna a cada arista un valor entre 0 y su capacidad y conserva el flujo en todo vértice distinto de s y t; su valor es el flujo neto que sale de s. El problema de optimización pide un flujo de valor máximo, mientras que la versión de decisión pregunta si existe un flujo de valor al menos k. Como ambas versiones se resuelven en tiempo polinomial, el problema está en P y no se plantea aquí una discusión de NP-dureza, pero sí interesa el hecho de que la respuesta afirmativa admite un certificado que se verifica en tiempo lineal (Guía consolidada, 2026, sección 3.7).")
P("Los supuestos del estudio son los siguientes. Las capacidades son enteros (lo que garantiza que Ford-Fulkerson termina), se permiten aristas paralelas y antiparalelas, se rechazan los lazos y las capacidades negativas o no enteras, y los datos son sintéticos. En las pruebas de propiedades la fuente es el vértice 0 y el sumidero el vértice n − 1, con entre 2 y 9 vértices, hasta 30 aristas y capacidades de 0 a 12; nada de lo que se afirma sobre esas pruebas se extiende fuera de ese dominio. El algoritmo asignado es Edmonds-Karp (Edmonds y Karp, 1972) y Ford-Fulkerson con búsqueda en profundidad se usa solo como comparación (Ford y Fulkerson, 1956).")

# ------------------------------------------------------------------ 2
H1("2. Paradigma y estructura de datos")
P("Edmonds-Karp es una instancia del método de Ford-Fulkerson, que mejora un flujo factible de forma iterativa buscando caminos de aumento en la red residual, y se distingue por elegir siempre un camino con el menor número de aristas mediante una búsqueda en anchura (BFS). La red residual permite deshacer decisiones previas porque cada arista (u, v) tiene asociada una arista inversa (v, u) cuya capacidad residual es el flujo actual, de modo que un camino de aumento puede cancelar flujo ya enviado; este es el mecanismo que evita que el algoritmo codicioso quede atrapado en un flujo que no es máximo.")
P("La implementación guarda cada arista junto con su inversa en posiciones consecutivas (e, e xor 1) de tres listas paralelas, a saber, destino, capacidad residual y capacidad original, y mantiene para cada vértice una lista de índices de aristas. Con esta disposición la inversa de e es siempre e xor 1, el flujo sobre una arista directa e es la capacidad residual de su inversa, y la reinicialización del flujo es una copia de la capacidad original. El algoritmo además registra la traza de cada aumento (las aristas del camino y la cantidad empujada), información que usa el validador V5 y que ningún otro componente necesita.")

# ------------------------------------------------------------------ 3
H1("3. Corrección y complejidad")
H2("3.1 Corrección y certificado")
P("El invariante del ciclo es que f es factible después de cada aumento: la cantidad empujada es el mínimo de las capacidades residuales del camino, de modo que ninguna residual queda negativa, y actualizar la arista y su inversa en la misma cantidad preserva la conservación. Con capacidades enteras cada aumento suma al menos una unidad y el valor está acotado por la capacidad del corte formado solo por la fuente, así que el algoritmo termina. Al terminar no existe camino de aumento, el conjunto S de vértices alcanzables desde s en la red residual contiene a s y no a t, todas las aristas que salen de S están saturadas y todas las que entran tienen flujo cero, de donde el valor del flujo es igual a la capacidad del corte (S, T). Como todo flujo factible vale a lo sumo lo que cualquier corte (dualidad débil), la igualdad prueba a la vez que el flujo es máximo y que el corte es mínimo, y esa es la razón por la que el par flujo-corte funciona como certificado de optimalidad que otra persona puede verificar sin repetir el algoritmo.")
H2("3.2 Complejidad")
P("Cada búsqueda BFS cuesta O(V + E). Un aumento hace crítica al menos una arista residual (la de capacidad igual al cuello de botella), la distancia de s a cada vértice no decrece entre aumentos y una arista residual solo puede volver a ser crítica después de que su distancia crezca, de modo que cada una de las a lo sumo 2m aristas residuales es crítica del orden de V/2 veces; por eso el número de aumentos es O(V·E) y el tiempo total es O(V·E²) (Cormen et al., 2022; Edmonds y Karp, 1972), independiente del valor del flujo. Ford-Fulkerson con DFS, en cambio, cuesta O(E·f) con f el flujo máximo, que no está acotado por una función de V y E. Estas son cotas de peor caso; la implementación cuenta aumentos y aristas examinadas para medir el comportamiento observado sin depender de la máquina, y esa distinción entre peor caso y rendimiento observado es la que se retoma en la sección 7.")

# ------------------------------------------------------------------ 4
H1("4. Diseño del agente")
P("El agente cierra el ciclo proponer, ejecutar, verificar y corregir con cinco componentes. El **generador** es programático y no usa un modelo de lenguaje dentro del bucle: propone diez hipótesis iniciales (H1 a H10), que incluyen invariantes del algoritmo (factibilidad, certificado, coincidencia con NetworkX, camino más corto), afirmaciones que podían ser falsas (unicidad del corte mínimo, que Edmonds-Karp nunca usa más aumentos que Ford-Fulkerson, el orden de 2c aumentos de H9) y una sin validador disponible (H8, tiempo O(V·E²) en cualquier equipo), y refina las rechazadas en la iteración siguiente. El **ejecutor** corre cada comprobación en un subproceso de Python en modo aislado, con directorio temporal, entorno mínimo y tiempo máximo, y además límites de CPU y memoria en Linux y macOS; es aislamiento de proceso y no un contenedor, y en Windows solo existe el tiempo máximo. El **evaluador** aplica los validadores del apartado 5. El **registro** deja cada evento en un archivo JSONL con marca de tiempo. El **juicio humano** queda en la bitácora: decidir qué hipótesis vale la pena, cómo clasificar un hallazgo y qué conclusión está respaldada es del equipo.")
P("Con la semilla 2026 el ciclo termina en dos iteraciones, con el criterio de parada de no tener hipótesis rechazadas con refinamiento pendiente o llegar a tres iteraciones. En la primera iteración se aceptan H1 a H5 y H10, se rechazan H6, H7 y H9 con contraejemplo y H8 queda sin evidencia; en la segunda se aceptan H6b (el valor de todo corte mínimo es único, aunque el corte no lo sea) y H7b (Edmonds-Karp usa a lo sumo n·m aumentos). H9 merece mención aparte porque no la formuló el equipo sino el asistente de IA al escribir el banco de instancias: afirmaba que en la red clásica de cuatro vértices Ford-Fulkerson con DFS necesita del orden de 2c aumentos, y al ejecutarla se obtuvieron 4 aumentos para c = 10, 100 y 1000, porque el número de aumentos de un DFS depende del orden en que recorre la adyacencia. Es un caso real de una afirmación plausible que solo la ejecución refutó (bitácora, hallazgo HAL-5).")

# ------------------------------------------------------------------ 5
H1("5. Validadores y resultados")
P("Los validadores no importan el algoritmo auditado; reciben un informe neutro con las aristas, la fuente, el sumidero y lo que el algoritmo afirma. La Tabla 1 resume qué comprueba cada uno y, sobre todo, qué no puede probar.")
caption(1, "Validadores del agente")
table(["Id", "Comprueba", "No prueba"], [
    ["V1 factibilidad", "Un flujo por arista, 0 ≤ f ≤ c, conservación en vértices internos, valor igual al flujo neto de s y de t", "Que el flujo sea máximo"],
    ["V2 certificado", "Corte con s dentro y t fuera cuya capacidad es igual al valor del flujo (más V1)", "Que el algoritmo sea Edmonds-Karp"],
    ["V3 cota", "Aumentos ≤ n·m", "Casi nada en la práctica: la cota es holgada y ningún mutante ni Ford-Fulkerson la supera"],
    ["V4 referencia", "El valor coincide con el de NetworkX (implementación independiente)", "Corrección del corte ni de los flujos por arista"],
    ["V5 camino corto", "Reproduce la traza: cada camino es válido, es más corto en la red residual de ese momento, empuja el cuello de botella; no queda camino al final y el flujo reproducido coincide", "Corrección del flujo (rechaza a Ford-Fulkerson con DFS aunque sea correcto, por diseño)"],
], widths=[1.1, 3.3, 2.1])
P("Con el algoritmo correcto los cinco validadores aceptan las 72 instancias del banco (12 escritas a mano para casos límite y 60 aleatorias de 4 a 12 vértices, semilla 2026), y la prueba con Hypothesis, con 300 ejemplos por propiedad y generación determinista, no encuentra contraejemplos en su dominio. Se ejecutan 63 pruebas en total: casos normales, mínimos, límite, inválidos y adversos, salidas alteradas que cada validador debe rechazar, mutantes y comparaciones diferenciales (la matriz completa de cobertura está en el Anexo A).")

# ------------------------------------------------------------------ 6
H1("6. Matriz de detección")
P("Se sembraron ocho errores en Edmonds-Karp y su extracción de corte (marcados en el código), de los cuales tres son sutiles (M1, M3 y M6), y se añadió una variante equivalente. Se llama verdadero positivo al mutante con error que es rechazado, falso negativo al que sobrevive, y falso positivo al algoritmo correcto o a una variante equivalente que es rechazado. La Tabla 2 muestra en cuántas de las 72 instancias rechaza cada validador a cada mutante.")
mat = json.load(open(R + "experiments/results/matriz_deteccion.json", encoding="utf-8"))["matriz"]["filas"]
desc = {"M1": "sin aristas inversas", "M2": "cuello de botella máximo (max en vez de min)", "M3": "cuello sin la última arista (sutil)",
        "M4": "corte con capacidades originales", "M5": "no actualiza la inversa", "M6": "adyacencia truncada (sutil)",
        "M7": "DFS en vez de BFS", "M8": "valor = último aumento", "M9": "BFS con adyacencia inversa (equivalente)"}
rows = []
for k in ["M1","M2","M3","M4","M5","M6","M7","M8","M9"]:
    m = mat[k]["matriz"]; rows.append([f"{k} {desc[k]}"] + [m[v] for v in ("V1_flujo","V2_corte","V3_cota","V4_networkx","V5_camino_corto")])
m = mat["control (correcto)"]["matriz"]; rows.append(["Control: algoritmo correcto"] + [m[v] for v in ("V1_flujo","V2_corte","V3_cota","V4_networkx","V5_camino_corto")])
caption(2, "Instancias (de 72) que cada validador rechaza")
table(["Mutante", "V1", "V2", "V3", "V4", "V5"], rows, widths=[3.0, 0.7, 0.7, 0.7, 0.7, 0.7])
P("Los ocho mutantes con error son verdaderos positivos, el control no tiene falsos positivos y la variante M9 no es rechazada, como corresponde a un algoritmo que sigue siendo Edmonds-Karp. El **hallazgo instructivo** es M7. Hasta el 1 de diciembre, con los validadores V1 a V4, era un falso negativo: un DFS devuelve flujos factibles y máximos, de modo que ni el certificado ni NetworkX pueden distinguirlo, y la cota V3 tampoco, porque Ford-Fulkerson con 6 118 aumentos queda muy por debajo de n·m. La diferencia entre M7 y Edmonds-Karp no está en la salida sino en el método, y solo un validador que mire la traza la ve; V5 lo rechaza en 18 instancias. Los otros dos resultados que conviene leer con cuidado son M1, que solo se revela con una instancia construida a propósito (requiere_inversa), y M8, que no lo ve V5 porque su traza es correcta y solo el valor declarado es erróneo, lo que ilustra que ningún validador cubre todo y que la fuerza está en combinarlos.")

# ------------------------------------------------------------------ 7
H1("7. Estudio experimental y límites")
P("La medición compara Edmonds-Karp con Ford-Fulkerson sobre tres familias (aleatoria con unas 3n aristas y capacidades de 1 a 100; estructurada por capas con ancho 4 y capacidades de 1 a 100; y de capacidades grandes, aleatoria con capacidades hasta 10 000, que se llama así y no adversaria porque no es el peor caso teórico), cuatro tamaños (n = 50, 100, 200 y 400), cinco repeticiones por combinación y semilla 2026, para 120 corridas; cada corrida fue validada (V1, V2, V4 y, para Edmonds-Karp, V5) antes de registrar su tiempo. Se reportan la mediana y el rango intercuartil de los segundos, y dos contadores que no dependen de la máquina, los aumentos y las aristas examinadas.")
rs = list(csv.DictReader(open(R + "experiments/results/medicion_resumen.csv", encoding="utf-8")))
def pick(f, a, n_):
    return next(r for r in rs if r["familia"] == f and r["algoritmo"] == a and int(r["n"]) in n_)
rows = []
for fam, ns in (("aleatoria", {400}), ("estructurada", {398}), ("adversaria", {400})):
    e, f = pick(fam, "edmonds_karp", ns), pick(fam, "ford_fulkerson", ns)
    fam_n = "capacidades grandes" if fam == "adversaria" else fam
    fmt = lambda x: f"{float(x):.4f}".replace(".", ",")
    rows.append([fam_n, e["n"], e["mediana_aumentos"], fmt(e["mediana_segundos"]), f["mediana_aumentos"], fmt(f["mediana_segundos"]),
                 fmt(f["rango_intercuartil"])])
caption(3, "Edmonds-Karp (EK) y Ford-Fulkerson (FF) con los tamaños más grandes (mediana de 5 repeticiones, Linux)")
table(["Familia", "n", "Aumentos EK", "Segundos EK", "Aumentos FF", "Segundos FF", "RIC segundos FF"], rows, widths=[1.5,0.5,0.9,0.9,0.9,0.9,1.0])
note("RIC = rango intercuartil. Fuente: experiments/results/medicion_resumen.csv. Los aumentos y las aristas examinadas son idénticos en la corrida del equipo en Windows; los segundos difieren (Ford-Fulkerson con capacidades grandes, 3,2 s en esa máquina).")
figure(R + "experiments/results/tiempo_vs_n.png", 1, "Tiempo de ejecución según el tamaño y la familia (escala logarítmica)", width=6.5)
P("Lo que sí se observa es lo siguiente. Con capacidades grandes el número de aumentos de Ford-Fulkerson crece con el tamaño (102, 600, 4 703 y 6 118 aumentos para n = 50, 100, 200 y 400) mientras que el de Edmonds-Karp se mantiene en alrededor de 10 o menos, y el tiempo de Ford-Fulkerson llega a unos 1,7 s frente a menos de un milisegundo. En la familia aleatoria con capacidades de hasta 100 la diferencia es de un orden de magnitud en los aumentos, y en la estructurada por capas es pequeña (116 frente a 146 aumentos), de modo que la ventaja de Edmonds-Karp depende de la familia de instancias y no es uniforme. Esto concuerda con la distinción teórica entre una cota que no depende de f y otra que sí, aunque no la demuestra.")
P("Lo que estos datos **no permiten concluir** es igualmente importante. No se puede inferir una cota asintótica ni la forma de la curva con cuatro tamaños, una sola instancia por repetición y la dispersión observada (el rango intercuartil de Ford-Fulkerson con capacidades grandes es del mismo orden que su mediana); no se puede extrapolar a otros lenguajes, otros equipos ni redes de millones de aristas; no se midió el peor caso de ninguno de los dos algoritmos; y los segundos de una máquina no son comparables con los de otra, como muestra la corrida de Windows. Tampoco se puede concluir que Edmonds-Karp sea siempre más rápido, porque en la familia por capas ambos quedaron cerca. Lo único reproducible entre equipos son los contadores.")

# ------------------------------------------------------------------ 8
H1("8. Análisis crítico (Unidad 5)")
P("La Unidad 5 propone leer cualquier sistema de búsqueda automática de algoritmos separando el mecanismo de generación, el evaluador que decide qué sobrevive y la evidencia independiente de que el resultado es correcto, con el principio de que la IA puede ampliar el espacio de búsqueda mientras que la demostración, el certificado, la evaluación reproducible y el juicio del investigador determinan qué se acepta (Guía consolidada, 2026, sección 6.15). Aplicado a este agente, el ejercicio arroja cinco lecturas.")
P("**El generador.** Es pequeño y está fijado por nosotros: diez hipótesis escritas de antemano y dos refinamientos. No descubre algoritmos como lo hacen sistemas que buscan programas con modelos de lenguaje y evaluadores sistemáticos (Romera-Paredes et al., 2023; Novikov et al., 2025), así que ningún resultado de este trabajo debe leerse como descubrimiento; lo que muestra es un ciclo de auditoría y no una búsqueda. El único origen no programático fue H9, una afirmación del asistente que el ciclo refutó, y ese episodio es la ilustración más clara de que una propuesta plausible no es evidencia hasta que se ejecuta.")
P("**El evaluador.** Es el componente decisivo, tal como la guía advierte para FunSearch, donde una función objetivo mal especificada puede seleccionar lo equivocado. Nuestro evaluador tiene dos defectos conocidos. V3 es casi vacío, porque su cota es tan holgada que ni Ford-Fulkerson la rebasa, y V5 mide adherencia a la especificación de Edmonds-Karp y no corrección: rechaza a Ford-Fulkerson con DFS, que es correcto. Quien lea que M7 fue detectado debe leer también que fue detectado por un validador que define como defecto lo que no lo es en términos de resultado.")
P("**El certificado.** El par flujo-corte es la parte más sólida del diseño, porque la dualidad débil lo vuelve verificable por cualquiera en tiempo lineal sin confiar en el algoritmo, y por eso cumple el papel que la guía asigna a un mecanismo que mantiene la corrección aunque la propuesta sea inexacta, igual que la búsqueda de corrección en un índice aprendido (Kraska et al., 2018). Su límite es el que muestra M7: certifica la respuesta, no el método ni el rendimiento.")
P("**El posible sobreajuste.** Los mutantes los escribimos nosotros, el banco tiene 72 instancias y V5 se diseñó después de ver que M7 sobrevivía; es razonable temer que los validadores solo atrapen los errores que imaginamos. Se mitigó de tres formas: M9 comprueba que V5 no exige un orden de desempate concreto, las propiedades con Hypothesis lo prueban en redes que nadie escribió a mano, y la lista de errores no detectados se mantiene visible (por ejemplo, ningún mutante ataca la lectura de entradas). Aun así, la tasa de detección de 8 de 8 es una medida contra nuestros mutantes y no contra los errores que tendría otra persona. La crítica de Neri a la afirmación de optimalidad de AlphaDev ofrece la analogía pertinente: una afirmación de que algo no existe o no falla depende del espacio de búsqueda y del modelo de costo, y refinar su alcance no invalida el resto del trabajo (Neri, 2023; Guía consolidada, 2026, sección 6.11), de modo que lo que decimos es que no encontramos errores de esas clases en ese banco.")
P("**El juicio humano.** Las decisiones que no se delegaron fueron elegir el núcleo, decidir que M7 era un hallazgo y no un fallo del agente, aceptar V5 con su límite declarado, clasificar H9 como afirmación refutada y fijar qué se concluye de la medición. El uso de IA se declara en nivel ámbar para la estructuración del código y como tutor, y cada cifra de este informe se tomó de archivos de resultados guardados y no de la memoria del asistente.")

# ------------------------------------------------------------------ 9
H1("9. Limitaciones y conclusiones respaldadas")
P("Las limitaciones son las siguientes: el banco es pequeño (72 instancias, las aleatorias de hasta 12 vértices) y la medición llega a 400 vértices; el ejecutor aísla procesos pero no es un contenedor y en Windows solo limita el tiempo; los validadores comprueban salidas de instancias y no demuestran la corrección del algoritmo; V5 se escribió con conocimiento de M7; la hipótesis H8 no tiene validador porque una cota de peor caso no se establece con tiempos; y las conclusiones sobre tiempos valen para las máquinas y familias medidas.")
P("Las conclusiones que los datos respaldan son tres. Primera, que combinar un certificado de optimalidad verificable (flujo máximo igual a corte mínimo) con una referencia independiente y una comprobación de la traza detectó los ocho errores sembrados sin rechazar al algoritmo correcto ni a una variante equivalente. Segunda, que un certificado de salida por sí solo no basta para auditar el método, como muestra M7, y que el rendimiento observado en una familia de instancias no sustituye a la cota de peor caso. Tercera, que en las familias medidas Edmonds-Karp usó muchos menos aumentos que Ford-Fulkerson cuando las capacidades eran grandes y casi los mismos en redes por capas. Cualquier afirmación más general que estas necesita más instancias, otros equipos y, en el caso de la corrección, una demostración.")

# ------------------------------------------------------------------ referencias
H1("Referencias")
refs = [
 "Cormen, T. H., Leiserson, C. E., Rivest, R. L. y Stein, C. (2022). *Introduction to algorithms* (4.ª ed.). MIT Press.",
 "Edmonds, J. y Karp, R. M. (1972). Theoretical improvements in algorithmic efficiency for network flow problems. *Journal of the ACM, 19*(2), 248-264.",
 "Ford, L. R., Jr. y Fulkerson, D. R. (1956). Maximal flow through a network. *Canadian Journal of Mathematics, 8*, 399-404. https://doi.org/10.4153/CJM-1956-045-5",
 "Guía consolidada de Algoritmos, Unidades 3, 4 y 5. (2026, noviembre). Maestría en Tecnologías de la Información, UNEG.",
 "Hypothesis. (s. f.). *Hypothesis documentation*. https://hypothesis.readthedocs.io/",
 "Kraska, T., Beutel, A., Chi, E. H., Dean, J. y Polyzotis, N. (2018). *The case for learned index structures* (arXiv:1712.01208). https://arxiv.org/abs/1712.01208",
 "NetworkX. (s. f.). *NetworkX documentation (stable)*. https://networkx.org/documentation/stable/",
 "Neri, C. (2023). *Shorter and faster than Sort3AlphaDev* (arXiv:2307.14503). https://arxiv.org/abs/2307.14503",
 "Novikov, A. et al. (2025). *AlphaEvolve: A coding agent for scientific and algorithmic discovery* (arXiv:2506.13131). https://arxiv.org/abs/2506.13131",
 "pytest. (s. f.). *pytest documentation*. https://docs.pytest.org/",
 "Romera-Paredes, B. et al. (2023). Mathematical discoveries from program search with large language models. *Nature*. https://www.nature.com/articles/s41586-023-06924-6",
]
for r in refs:
    p = doc.add_paragraph(); p.paragraph_format.left_indent = Inches(0.5); p.paragraph_format.first_line_indent = Inches(-0.5)
    p.paragraph_format.space_after = Pt(3)
    parts = r.split("*")
    for i, part in enumerate(parts):
        if part: rr = p.add_run(part); rr.italic = (i % 2 == 1); rr.font.size = Pt(10)
note("Las referencias de Edmonds y Karp (1972) y de Ford y Fulkerson (1956) se comprobaron contra la bibliografía del Journal of the ACM y contra la página del artículo en Cambridge Core. Las de Kraska, Neri, Romera-Paredes y Novikov provienen de la lista de recursos verificables de la guía consolidada y están citadas por lo que la guía resume de ellas. El equipo debe confirmar que consultó cada fuente y la edición y el capítulo de Cormen et al. antes de entregar.")

# ------------------------------------------------------------------ anexos
doc.add_page_break()
H1("Anexo A. Matriz mínima de cobertura de pruebas")
cov = [
 ["Normal", "CLRS vale 23 con corte de capacidad 23; ejemplo del apéndice A.1 de la guía vale 5 con corte {s}; los cinco validadores aceptan el algoritmo correcto", "test_algoritmos, test_validators, test_properties"],
 ["Límite", "Aristas paralelas y antiparalelas; capacidades de 10^9; resultado determinista; banco con cuello final, dos cortes mínimos y capacidades enormes", "test_algoritmos; agent/bank.py"],
 ["Vacía o mínima", "Red de 2 vértices sin aristas; una sola arista; sumidero inalcanzable; capacidades cero", "test_algoritmos"],
 ["Inválida", "Lazos, vértices fuera de rango, capacidades negativas, no enteras o booleanas, menos de 2 vértices, fuente igual al sumidero", "test_algoritmos (ValueError)"],
 ["Adversa", "Red clásica de H9 (4 aumentos para c = 10, 100 y 1000); salidas y trazas alteradas que cada validador debe rechazar (4 o más por validador)", "test_algoritmos, test_validators"],
 ["Mutante sutil", "M1, M3 y M6 detectados; M7 solo por V5", "test_mutants"],
 ["Equivalente", "M9 no es rechazado por ningún validador", "test_mutants"],
 ["Diferencial", "NetworkX contra Edmonds-Karp; Edmonds-Karp contra Ford-Fulkerson; orden de aristas; dualidad débil con Hypothesis (300 ejemplos)", "test_properties"],
 ["Agente", "Al menos 2 iteraciones; rechaza H6, H7 y H9; H8 sin evidencia; registro JSONL", "test_agent"],
]
caption("A1", "Cobertura de pruebas (63 pruebas)")
table(["Tipo de caso", "Qué se prueba", "Dónde"], cov, widths=[1.1, 4.2, 1.3], size=8.5)
H1("Anexo B. Comandos, semillas y entorno")
P("Desde un clon limpio y en cualquier sistema operativo: `git checkout v1.0-final` y `python run_all.py`. Por partes: `python -m pytest -q` (pruebas), `python -m agent.run_agent` (ciclo del agente), `python -m agent.matrix` (matriz), `python experiments/medicion_preliminar.py --seed 2026` (medición) y `python experiments/graficas.py` (gráficas).".replace("`", ""), indent=False)
env = json.load(open(R + "experiments/results/ambiente.json", encoding="utf-8"))
table(["Elemento", "Valor"], [
 ["Semilla", "2026 (banco, agente, medición); Hypothesis con derandomize=True y 300 ejemplos"],
 ["Python y sistema de la corrida", f"{env['python']}; {env['sistema']}; {env['nucleos_logicos']} núcleos lógicos; commit de la corrida {env['commit']}"],
 ["Dependencias fijadas", "networkx 3.7, hypothesis 6.170.14, pytest 9.1.1, matplotlib 3.11.2, numpy 2.5.3"],
 ["Tamaños y repeticiones", "n = 50, 100, 200, 400; 5 repeticiones; 3 familias; 120 corridas"],
 ["Segunda corrida", "Windows PowerShell 5.1 (corrida del equipo del 1 de diciembre): 33 pruebas aprobadas con la versión anterior; contadores idénticos"],
], widths=[1.8, 4.8])
H1("Anexo C. Declaración de uso de IA")
P("Nivel ámbar: estructuración del código y tutor para entender la actividad (Claude, Anthropic). Disponibilidad A, B, C o D: [el equipo debe completarla]. El detalle por uso y su semáforo está en logs/registro_ia.md; las decisiones y la interpretación de resultados son del equipo y están en la bitácora consolidada.", indent=False)
figure(R + "experiments/results/aumentos_vs_n.png", "C1", "Caminos de aumento según el tamaño y la familia (escala logarítmica)", width=6.5)

out = R + "report/informe_tecnico.docx"
import os; os.makedirs(os.path.dirname(out), exist_ok=True)
doc.save(out); print("ok")
