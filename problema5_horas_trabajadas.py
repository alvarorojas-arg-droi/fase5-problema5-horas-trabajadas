"""
Fase 5 - Evaluacion Final POA
Problema 5: Horas trabajadas por un equipo durante la semana.
Autor: Alvaro Enrique Rojas Gutierrez
Grupo: 213022A_2204
"""


def calcular_total_y_clasificar(horas_diarias):
    """Calcula el total semanal y clasifica la jornada laboral."""
    total_semanal = sum(horas_diarias)

    if total_semanal > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_semanal, clasificacion


def mostrar_informe(matriz_horas):
    """Recorre la matriz y muestra el informe de cada recurso."""
    print("=" * 66)
    print("INFORME SEMANAL DE HORAS TRABAJADAS")
    print("=" * 66)
    print(f"{'Recurso':<20}{'Total semanal':>16}{'Clasificacion':>24}")
    print("-" * 66)

    for registro in matriz_horas:
        nombre = registro[0]
        horas_diarias = registro[1:]
        total, clasificacion = calcular_total_y_clasificar(horas_diarias)
        print(f"{nombre:<20}{total:>13.1f} h{clasificacion:>24}")

    print("=" * 66)


def main():
    """Funcion principal: define la matriz y genera el informe."""
    matriz_horas = [
        ["Andrea", 8, 8, 8, 8, 8],
        ["Brayan", 9, 8, 9, 8, 8],
        ["Carlos", 7.5, 8, 8, 7.5, 8],
        ["Diana", 10, 9, 8, 8, 7],
    ]

    mostrar_informe(matriz_horas)


if __name__ == "__main__":
    main()
