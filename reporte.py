# reporte.py - Generación de reportes de evaluación

from simulador import calcular_indice_madurez, identificar_no_conformidades


def generar_reporte(norma: str, resultados: dict) -> str:
    """
    Genera un reporte en texto plano con los resultados de la evaluación.

    Args:
        norma: Nombre de la norma evaluada
        resultados: Salida de evaluar_clausulas()

    Returns:
        Reporte como cadena de texto
    """
    indice = calcular_indice_madurez(resultados)
    no_conformidades = identificar_no_conformidades(resultados)

    lineas = [
        f"{'=' * 50}",
        f"  REPORTE DE EVALUACIÓN — {norma}",
        f"{'=' * 50}",
        "",
        "RESULTADOS POR CLÁUSULA:",
    ]

    for clave, datos in resultados.items():
        lineas.append(
            f"  Cláusula {clave}: {datos['descripcion']}"
            f" — {datos['puntuacion']}/5 ({datos['nivel']})"
        )

    lineas += [
        "",
        f"ÍNDICE DE MADUREZ: {indice} / 5.0",
        "",
    ]

    if no_conformidades:
        lineas.append("NO CONFORMIDADES DETECTADAS:")
        for nc in no_conformidades:
            lineas.append(f"  ⚠ Cláusula {nc['clausula']}: {nc['descripcion']} ({nc['puntuacion']}/5)")
    else:
        lineas.append("✓ No se detectaron no conformidades.")

    lineas.append(f"\n{'=' * 50}")
    return "\n".join(lineas)
