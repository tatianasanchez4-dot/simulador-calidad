# tests/test_simulador.py

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from simulador import evaluar_clausulas, calcular_indice_madurez, identificar_no_conformidades


PUNTUACIONES_EJEMPLO = {"4": 3, "5": 4, "6": 2, "7": 5, "8": 3, "9": 4, "10": 2}


def test_evaluar_clausulas_retorna_todas_las_clausulas():
    resultados = evaluar_clausulas("ISO 9001:2015", PUNTUACIONES_EJEMPLO)
    assert len(resultados) == 7


def test_evaluar_clausulas_norma_invalida():
    with pytest.raises(ValueError):
        evaluar_clausulas("ISO 9999:2099", PUNTUACIONES_EJEMPLO)


def test_evaluar_clausulas_puntuacion_invalida():
    with pytest.raises(ValueError):
        evaluar_clausulas("ISO 9001:2015", {"4": 6})


def test_calcular_indice_madurez():
    resultados = evaluar_clausulas("ISO 9001:2015", PUNTUACIONES_EJEMPLO)
    indice = calcular_indice_madurez(resultados)
    assert 0.0 <= indice <= 5.0
    assert indice == round(sum(PUNTUACIONES_EJEMPLO.values()) / len(PUNTUACIONES_EJEMPLO), 2)


def test_calcular_indice_madurez_vacio():
    assert calcular_indice_madurez({}) == 0.0


def test_identificar_no_conformidades():
    resultados = evaluar_clausulas("ISO 9001:2015", PUNTUACIONES_EJEMPLO)
    nc = identificar_no_conformidades(resultados, umbral=3)
    clausulas_nc = [item["clausula"] for item in nc]
    assert "6" in clausulas_nc
    assert "10" in clausulas_nc


def test_sin_no_conformidades():
    puntuaciones_altas = {k: 5 for k in PUNTUACIONES_EJEMPLO}
    resultados = evaluar_clausulas("ISO 9001:2015", puntuaciones_altas)
    assert identificar_no_conformidades(resultados) == []


# --- Pruebas para reporte.py ---

from reporte import generar_reporte


def test_reporte_contiene_nombre_norma():
    resultados = evaluar_clausulas("ISO 9001:2015", PUNTUACIONES_EJEMPLO)
    reporte = generar_reporte("ISO 9001:2015", resultados)
    assert "ISO 9001:2015" in reporte


def test_reporte_contiene_indice_madurez():
    resultados = evaluar_clausulas("ISO 9001:2015", PUNTUACIONES_EJEMPLO)
    reporte = generar_reporte("ISO 9001:2015", resultados)
    assert "ÍNDICE DE MADUREZ" in reporte


def test_reporte_detecta_no_conformidades():
    puntuaciones_bajas = {k: 1 for k in PUNTUACIONES_EJEMPLO}
    resultados = evaluar_clausulas("ISO 9001:2015", puntuaciones_bajas)
    reporte = generar_reporte("ISO 9001:2015", resultados)
    assert "NO CONFORMIDADES" in reporte


def test_reporte_sin_no_conformidades():
    puntuaciones_altas = {k: 5 for k in PUNTUACIONES_EJEMPLO}
    resultados = evaluar_clausulas("ISO 9001:2015", puntuaciones_altas)
    reporte = generar_reporte("ISO 9001:2015", resultados)
    assert "No se detectaron no conformidades" in reporte
