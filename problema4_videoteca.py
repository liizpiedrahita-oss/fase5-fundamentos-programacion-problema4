# Fase 5 - Evaluación Final POA
# Fundamentos de Programación - UNAD
# Problema 4: Videoteca digital

def contar_titulos_populares(catalogo, calificacion_minima, anio_limite):
    """
    Cuenta los títulos que cumplen simultáneamente con:
    - Calificación mayor o igual a la mínima.
    - Año de lanzamiento mayor o igual al año límite.
    """
    total_cumplen = 0

    for titulo in catalogo:
        anio = titulo[1]
        calificacion = titulo[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            total_cumplen += 1

    return total_cumplen


def mostrar_catalogo(catalogo):
    """Muestra los datos registrados en la matriz."""
    print("\nCATÁLOGO DE LA VIDEOTECA")
    print("-" * 67)
    print("{:<25} {:<10} {:<15} {:<15}".format(
        "Título", "Año", "Calificación", "Género"))
    print("-" * 67)

    for titulo in catalogo:
        print("{:<25} {:<10} {:<15} {:<15}".format(
            titulo[0], titulo[1], titulo[2], titulo[3]))


def main():
    # Matriz con 10 títulos: [Título, Año, Calificación, Género]
    catalogo = [
        ["Oppenheimer", 2023, 8.9, "Drama"],
        ["Interestelar", 2014, 8.7, "Ciencia ficción"],
        ["Dune: Parte Dos", 2024, 8.5, "Ciencia ficción"],
        ["Spider-Man: No Way Home", 2021, 8.2, "Acción"],
        ["El origen", 2010, 8.8, "Suspenso"],
        ["Top Gun: Maverick", 2022, 8.3, "Acción"],
        ["Barbie", 2023, 7.0, "Comedia"],
        ["Joker", 2019, 8.4, "Drama"],
        ["Everything Everywhere", 2022, 7.8, "Aventura"],
        ["Avatar: The Way of Water", 2022, 7.6, "Ciencia ficción"]
    ]

    calificacion_minima = 8.0
    anio_limite = 2020

    mostrar_catalogo(catalogo)

    total = contar_titulos_populares(
        catalogo, calificacion_minima, anio_limite
    )

    print("\nCRITERIOS DE SELECCIÓN")
    print("Calificación mínima:", calificacion_minima)
    print("Año límite:", anio_limite)
    print("\nRESULTADO")
    print("Cantidad de títulos que cumplen ambos criterios:", total)


if __name__ == "__main__":
    main()
