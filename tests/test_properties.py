"""Pruebas basadas en propiedades (Hypothesis) y prueba diferencial contra NetworkX.

Condiciones: capacidades enteras de 0 a 12, hasta 9 vértices y 30 aristas (se permiten
paralelas y antiparalelas, se descartan lazos); fuente 0 y sumidero n-1. No se afirma nada
sobre redes grandes: el límite de tamaño es parte de la condición de la prueba.
"""

from hypothesis import given, settings, strategies as st

from agent.bank import build
from algorithms.maxflow import edmonds_karp, ford_fulkerson, min_cut
from validators.complexity_validator import validate_augmentation_bound
from validators.cut_validator import validate_cut_certificate
from validators.flow_validator import validate_flow
from validators.reference import validate_against_reference
from validators.report import make_report
from validators.shortest_path_validator import validate_shortest_paths

SETTINGS = dict(max_examples=300, derandomize=True, deadline=None)


@st.composite
def networks(draw):
    n = draw(st.integers(2, 9))
    edge = st.tuples(st.integers(0, n - 1), st.integers(0, n - 1), st.integers(0, 12))
    edges = [e for e in draw(st.lists(edge, max_size=30)) if e[0] != e[1]]
    return n, edges


@settings(**SETTINGS)
@given(networks())
def test_todos_los_validadores_aceptan_edmonds_karp(built):
    n, edges = built
    net = build(n, edges)
    result = edmonds_karp(net, 0, n - 1)
    report = make_report(net, 0, n - 1, result, min_cut(net, 0))
    assert validate_flow(report) == []
    assert validate_cut_certificate(report) == []
    assert validate_augmentation_bound(report) == []
    assert validate_against_reference(report) == []   # diferencial contra NetworkX
    assert validate_shortest_paths(report) == []      # cada aumento es un camino más corto


@settings(**SETTINGS)
@given(networks())
def test_diferencial_ford_fulkerson_y_edmonds_karp(built):
    n, edges = built
    net = build(n, edges)
    assert ford_fulkerson(net, 0, n - 1).value == edmonds_karp(net, 0, n - 1).value


@settings(**SETTINGS)
@given(networks(), st.randoms(use_true_random=False))
def test_valor_independiente_del_orden_de_las_aristas(built, rnd):
    n, edges = built
    shuffled = list(edges)
    rnd.shuffle(shuffled)
    assert edmonds_karp(build(n, shuffled), 0, n - 1).value == edmonds_karp(build(n, edges), 0, n - 1).value


@settings(**SETTINGS)
@given(networks())
def test_dualidad_debil_ningun_corte_baja_del_flujo(built):
    """Todo corte s-t arbitrario tiene capacidad >= flujo máximo."""
    n, edges = built
    net = build(n, edges)
    value = edmonds_karp(net, 0, n - 1).value
    others = list(range(1, n - 1))
    for mask in range(1 << len(others)):
        side = {0} | {v for i, v in enumerate(others) if mask >> i & 1}
        cap = sum(c for u, v, c in edges if u in side and v not in side)
        assert cap >= value
