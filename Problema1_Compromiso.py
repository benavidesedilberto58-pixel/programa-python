def clasificar_compromiso(duracion_segundos: float, num_clics: int) -> str:
    """
    Calcula el nivel de compromiso de una sesión según su duración en segundos
    y el número de clics realizados.
    """
    if duracion_segundos > 180 and num_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or num_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(sesiones: list) -> None:
    """
    Recorre la matriz de sesiones y muestra el ID del cliente y su nivel
    de compromiso calculado.
    """
    print("=" * 45)
    print("INFORME DE COMPROMISO DE SESIONES")
    print("=" * 45)
    print(f"{'ID Cliente':<15} {'Nivel de Compromiso':<20}")
    print("-" * 45)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} {nivel:<20}")

    print("=" * 45)


def main() -> None:
    # Formato por fila: [ID del Cliente, Duración (segundos), Número de clics]
    sesiones_clientes = [
        ["CLI-001", 240, 14],  # Alto (>180s y >8 clics)
        ["CLI-002", 45, 10],   # Bajo (<60s)
        ["CLI-003", 150, 2],   # Bajo (<3 clics)
        ["CLI-004", 120, 6],   # Medio (otros casos)
        ["CLI-005", 180, 9],   # Medio (duración no es >180)
        ["CLI-006", 210, 8],   # Medio (clics no es >8)
    ]

    generar_informe_compromiso(sesiones_clientes)


if __name__ == "__main__":
    main()