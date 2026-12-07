"""Banco de mutantes: cada uno debe ser rechazado por algún validador, salvo el equivalente
documentado (M7); el algoritmo correcto no debe ser rechazado nunca (sin falsos positivos)."""

from agent.matrix import classify, detection_matrix

MATRIX = detection_matrix(2026)
CLASS = classify(MATRIX)


def test_el_algoritmo_correcto_no_es_rechazado():
    assert CLASS["falso_positivo"] is False


def test_hay_al_menos_seis_mutantes_y_ocho_se_detectan():
    assert len(MATRIX["filas"]) - 1 >= 6
    assert set(CLASS["verdaderos_positivos"]) == {"M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8"}


def test_m7_solo_lo_detecta_el_validador_de_camino_corto():
    """M7 (DFS en vez de BFS) devuelve flujos correctos: V1 a V4 no pueden rechazarlo.
    V5 lo rechaza porque verifica adherencia a la especificación de Edmonds-Karp."""
    m = MATRIX["filas"]["M7"]["matriz"]
    assert m["V5_camino_corto"] > 0
    assert all(v == 0 for k, v in m.items() if k != "V5_camino_corto")


def test_mutante_equivalente_m9_sobrevive_y_queda_documentado():
    """M9 solo cambia el desempate entre caminos igual de cortos: es Edmonds-Karp correcto.
    Que ningún validador lo rechace comprueba que V5 no exige un orden concreto (sin sobreajuste)."""
    assert CLASS["equivalentes_aceptados"] == ["M9"]
    assert CLASS["falsos_negativos"] == []
    assert not any(MATRIX["filas"]["M9"]["matriz"].values())


def test_errores_sutiles_son_detectados():
    for m in ("M3", "M6", "M1"):
        assert MATRIX["filas"][m]["detectado"]


def test_m1_solo_lo_revela_una_instancia_que_necesita_aristas_inversas():
    assert MATRIX["filas"]["M1"]["instancias_que_lo_rechazan"] == 1
