# main.py - Punto de entrada del simulador

from normas import NORMAS_DISPONIBLES
from simulador import evaluar_clausulas
from reporte import generar_reporte


def solicitar_puntuaciones(clausulas: dict) -> dict:
    """Solicita al usuario la puntuación para cada cláusula."""
    puntuaciones = {}
    print("\nIngresa la puntuación de cada cláusula (0 = Inexistente, 5 = Optimizado):\n")
    for clave, descripcion in clausulas.items():
        while True:
            try:
                valor = int(input(f"  Cláusula {clave} — {descripcion}: "))
                if 0 <= valor <= 5:
                    puntuaciones[clave] = valor
                    break
                else:
                    print("  Por favor ingresa un valor entre 0 y 5.")
            except ValueError:
                print("  Entrada inválida. Ingresa un número entero.")
    return puntuaciones


def seleccionar_norma() -> str:
    """Muestra las normas disponibles y devuelve la seleccionada."""
    normas = list(NORMAS_DISPONIBLES.keys())
    print("\n=== SIMULADOR DE GESTIÓN DE LA CALIDAD ===\n")
    print("Normas disponibles:")
    for i, norma in enumerate(normas, 1):
        print(f"  {i}. {norma}")

    while True:
        try:
            opcion = int(input("\nSelecciona una norma (número): "))
            if 1 <= opcion <= len(normas):
                return normas[opcion - 1]
            else:
                print(f"  Elige entre 1 y {len(normas)}.")
        except ValueError:
            print("  Entrada inválida.")


def main():
    norma = seleccionar_norma()
    clausulas = NORMAS_DISPONIBLES[norma]
    puntuaciones = solicitar_puntuaciones(clausulas)
    resultados = evaluar_clausulas(norma, puntuaciones)
    reporte = generar_reporte(norma, resultados)
    print("\n" + reporte)


if __name__ == "__main__":
    main()
