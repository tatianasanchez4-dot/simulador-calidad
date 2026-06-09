# simulador.py - Lógica principal del simulador de gestión de calidad

from normas import NORMAS_DISPONIBLES, NIVELES_MADUREZ


def evaluar_clausulas(norma: str, puntuaciones: dict) -> dict:
    """
    Evalúa las puntuaciones de cada cláusula de una norma ISO.

    Args:
        norma: Nombre de la norma (ej. 'ISO 9001:2015')
        puntuaciones: Diccionario {cláusula: puntuación 0-5}

    Returns:
        Diccionario con resultados por cláusula
    """
    if norma not in NORMAS_DISPONIBLES:
        raise ValueError(f"Norma '{norma}' no está soportada.")

    clausulas = NORMAS_DISPONIBLES[norma]
    resultados = {}

    for clave, descripcion in clausulas.items():
        puntuacion = puntuaciones.get(clave, 0)
        if not 0 <= puntuacion <= 5:
            raise ValueError(f"Puntuación inválida para cláusula {clave}: {puntuacion}. Debe estar entre 0 y 5.")
        resultados[clave] = {
            "descripcion": descripcion,
            "puntuacion": puntuacion,
            "nivel": NIVELES_MADUREZ[puntuacion],
        }

    return resultados


def calcular_indice_madurez(resultados: dict) -> float:
    """
    Calcula el índice de madurez promedio del sistema de gestión.

    Args:
        resultados: Salida de evaluar_clausulas()

    Returns:
        Índice de madurez entre 0.0 y 5.0
    """
    if not resultados:
        return 0.0
    total = sum(v["puntuacion"] for v in resultados.values())
    return round(total / len(resultados), 2)


def identificar_no_conformidades(resultados: dict, umbral: int = 2) -> list:
    """
    Identifica cláusulas con puntuación por debajo del umbral (no conformidades).

    Args:
        resultados: Salida de evaluar_clausulas()
        umbral: Puntuación mínima aceptable (por defecto 2)

    Returns:
        Lista de cláusulas con no conformidad
    """
    return [
        {"clausula": k, "descripcion": v["descripcion"], "puntuacion": v["puntuacion"]}
        for k, v in resultados.items()
        if v["puntuacion"] < umbral
    ]
