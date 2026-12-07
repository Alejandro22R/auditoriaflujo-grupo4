"""Pruebas directas del algoritmo: casos normales, límite, mínimos, inválidos y adversos.

Los valores esperados se calcularon a mano (CLRS: 23; ejemplo del apéndice A.1 de la guía: 5).
"""

import pytest

from agent.bank import build, CLRS
from algorithms.maxflow import FlowNetwork, edmonds_karp, ford_fulkerson, min_cut


# ------------------------------------------------------------------ normales
def test_red_de_clrs_vale_23():
    net = build(6, CLRS)
    assert edmonds_karp(net, 0, 5).value == 23
    assert min_cut(net, 0).capacity == 23


def test_ejemplo_del_apendice_a1_vale_5_con_corte_solo_fuente():
    # s=0, a=1, b=2, t=3: s->a 3, s->b 2, a->b 1, a->t 2, b->t 3
    net = build(4, [(0, 1, 3), (0, 2, 2), (1, 2, 1), (1, 3, 2), (2, 3, 3)])
    assert edmonds_karp(net, 0, 3).value == 5
    cut = min_cut(net, 0)
    assert cut.source_side == {0} and cut.capacity == 5


# ------------------------------------------------------------------ mínimos y vacíos
def test_red_minima_sin_aristas():
    net = FlowNetwork(2)
    r = edmonds_karp(net, 0, 1)
    assert (r.value, r.augmentations, r.flows) == (0, 0, [])


def test_una_sola_arista():
    assert edmonds_karp(build(2, [(0, 1, 9)]), 0, 1).value == 9


def test_sumidero_inalcanzable():
    assert edmonds_karp(build(4, [(0, 1, 5), (2, 3, 5)]), 0, 3).value == 0


def test_capacidades_cero():
    assert edmonds_karp(build(3, [(0, 1, 0), (1, 2, 7)]), 0, 2).value == 0


# ------------------------------------------------------------------ límite
def test_aristas_paralelas_y_antiparalelas():
    assert edmonds_karp(build(3, [(0, 1, 3), (0, 1, 4), (1, 2, 5)]), 0, 2).value == 5
    assert edmonds_karp(build(3, [(0, 1, 6), (1, 0, 2), (1, 2, 5)]), 0, 2).value == 5


def test_capacidades_enormes_sin_desbordar():
    net = build(4, [(0, 1, 10**9), (0, 2, 10**9), (1, 2, 1), (1, 3, 10**9), (2, 3, 10**9)])
    assert edmonds_karp(net, 0, 3).value == 2 * 10**9


def test_resultado_determinista():
    a = edmonds_karp(build(6, CLRS), 0, 5)
    b = edmonds_karp(build(6, CLRS), 0, 5)
    assert (a.value, a.flows, a.trace) == (b.value, b.flows, b.trace)


# ------------------------------------------------------------------ adverso
@pytest.mark.parametrize("c", [10, 100, 1000])
def test_red_clasica_con_este_orden_de_aristas_no_es_adversa_para_dfs(c):
    """Caso H9 del agente: la afirmación «Ford-Fulkerson usa del orden de 2c aumentos» es falsa
    con este orden de inserción (4 aumentos, independiente de c). El peor caso depende del
    orden en que DFS recorre la adyacencia; Edmonds-Karp usa 2 aumentos por construcción (BFS)."""
    net = build(4, [(0, 1, c), (0, 2, c), (1, 2, 1), (1, 3, c), (2, 3, c)])
    assert ford_fulkerson(net, 0, 3).augmentations == 4
    assert edmonds_karp(net, 0, 3).augmentations == 2


# ------------------------------------------------------------------ inválidas
@pytest.mark.parametrize("u,v,c", [(0, 0, 1), (0, 5, 1), (-1, 1, 1), (0, 1, -3), (0, 1, 1.5), (0, 1, True)])
def test_aristas_invalidas_se_rechazan(u, v, c):
    with pytest.raises(ValueError):
        FlowNetwork(3).add_edge(u, v, c)


def test_red_con_menos_de_dos_vertices():
    with pytest.raises(ValueError):
        FlowNetwork(1)


@pytest.mark.parametrize("s,t", [(0, 0), (0, 9), (-1, 2)])
def test_fuente_y_sumidero_invalidos(s, t):
    with pytest.raises(ValueError):
        edmonds_karp(build(3, [(0, 1, 1), (1, 2, 1)]), s, t)
