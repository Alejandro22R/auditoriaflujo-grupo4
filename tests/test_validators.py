"""Cada validador: una prueba positiva y al menos cuatro negativas (salidas alteradas)."""

import copy

import pytest

from tests.helpers import clrs_report
from validators.complexity_validator import validate_augmentation_bound
from validators.cut_validator import validate_cut_certificate
from validators.flow_validator import validate_flow
from validators.reference import validate_against_reference
from validators.shortest_path_validator import validate_shortest_paths


def altered(**changes):
    r = copy.deepcopy(clrs_report())
    for k, v in changes.items():
        setattr(r, k, v)
    return r


# ------------------------------------------------------------------ V1 flujo
def test_v1_acepta_flujo_correcto():
    assert clrs_report().value == 23
    assert validate_flow(clrs_report()) == []


def _flows_with(index, delta):
    f = list(clrs_report().flows)
    f[index] += delta
    return f


@pytest.mark.parametrize("nombre,r", [
    ("flujo mayor que la capacidad", lambda: altered(flows=_flows_with(0, 50))),
    ("flujo negativo", lambda: altered(flows=_flows_with(0, -100))),
    ("conservación rota en un vértice interno", lambda: altered(flows=_flows_with(4, 1))),
    ("valor declarado distinto del flujo neto", lambda: altered(value=24)),
    ("valor negativo", lambda: altered(value=-23)),
    ("cantidad de flujos distinta de las aristas", lambda: altered(flows=[0, 0])),
])
def test_v1_rechaza_salidas_alteradas(nombre, r):
    assert validate_flow(r()) != [], nombre


# ------------------------------------------------------------------ V2 corte
def test_v2_acepta_certificado_correcto():
    assert validate_cut_certificate(clrs_report()) == []


@pytest.mark.parametrize("nombre,r", [
    ("sin corte", lambda: altered(cut_side=None)),
    ("la fuente fuera del corte", lambda: altered(cut_side={1, 2})),
    ("el sumidero dentro del corte", lambda: altered(cut_side={0, 1, 2, 3, 4, 5})),
    ("corte que no es mínimo (capacidad mayor al flujo)", lambda: altered(cut_side={0})),
    ("flujo no máximo con el mismo corte", lambda: altered(flows=[0] * 10, value=0)),
])
def test_v2_rechaza_salidas_alteradas(nombre, r):
    assert validate_cut_certificate(r()) != [], nombre


# ------------------------------------------------------------------ V3 cota
def test_v3_acepta_cantidad_normal_de_aumentos():
    assert validate_augmentation_bound(clrs_report()) == []


@pytest.mark.parametrize("nombre,r", [
    ("aumentos por encima de n*m", lambda: altered(augmentations=6 * 10 + 1)),
    ("no reporta aumentos", lambda: altered(augmentations=None)),
    ("aumentos enormes", lambda: altered(augmentations=10**9)),
    ("un aumento más que la cota", lambda: altered(augmentations=60 + 1)),
])
def test_v3_rechaza_salidas_alteradas(nombre, r):
    assert validate_augmentation_bound(r()) != [], nombre


# ------------------------------------------------------------------ V4 referencia
def test_v4_acepta_valor_igual_a_networkx():
    assert validate_against_reference(clrs_report()) == []


@pytest.mark.parametrize("valor", [22, 24, 0, 10**6])
def test_v4_rechaza_valores_distintos(valor):
    assert validate_against_reference(altered(value=valor)) != []


# ------------------------------------------------------------------ V5 camino más corto
def _trace_with(mutate):
    t = [(list(p), b) for p, b in clrs_report().trace]
    mutate(t)
    return t


def test_v5_acepta_la_traza_correcta():
    assert len(clrs_report().trace) > 0
    assert validate_shortest_paths(clrs_report()) == []


@pytest.mark.parametrize("nombre,r", [
    ("sin traza", lambda: altered(trace=None)),
    ("traza vacía (el flujo declarado no se reproduce)", lambda: altered(trace=[])),
    ("cantidad distinta del cuello de botella", lambda: altered(trace=_trace_with(lambda t: t.__setitem__(0, (t[0][0], t[0][1] + 1))))),
    ("camino con una arista inexistente", lambda: altered(trace=_trace_with(lambda t: t.__setitem__(0, ([99], 1))))),
    ("camino más largo que el más corto", lambda: altered(trace=[([0, 4, 2 * 6 + 0], 1)] + clrs_report().trace[1:])),
    ("se omite el último aumento", lambda: altered(trace=clrs_report().trace[:-1])),
])
def test_v5_rechaza_trazas_alteradas(nombre, r):
    assert validate_shortest_paths(r()) != [], nombre
