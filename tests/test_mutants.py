"""Banco de mutantes: cada uno debe ser rechazado por algún validador, salvo el equivalente
documentado (M7); el algoritmo correcto no debe ser rechazado nunca (sin falsos positivos)."""

from agent.matrix import classify, detection_matrix

MATRIX = detection_matrix(2026)
CLASS = classify(MATRIX)


def test_el_algoritmo_correcto_no_es_rechazado():
    assert CLASS["falso_positivo_en_control"] is False


def test_hay_al_menos_seis_mutantes_y_siete_se_detectan():
    assert len(MATRIX["filas"]) - 1 >= 6
    assert set(CLASS["verdaderos_positivos"]) == {"M1", "M2", "M3", "M4", "M5", "M6", "M8"}


def test_mutante_equivalente_sobrevive_y_queda_documentado():
    """M7 (DFS en vez de BFS) devuelve flujos correctos: los validadores de corrección no
    pueden rechazarlo. Es un falso negativo esperado, no un error de los validadores."""
    assert CLASS["falsos_negativos"] == ["M7"]


def test_errores_sutiles_son_detectados():
    for m in ("M3", "M6", "M1"):
        assert MATRIX["filas"][m]["detectado"]


def test_m1_solo_lo_revela_una_instancia_que_necesita_aristas_inversas():
    assert MATRIX["filas"]["M1"]["instancias_que_lo_rechazan"] == 1
