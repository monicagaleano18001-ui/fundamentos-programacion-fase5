"""
Fase 5 - Evaluación Final POA (Problema 1)
Curso: Fundamentos de Programación (213022) - UNAD
Evalúa el nivel de compromiso de cada sesión de cliente a partir de
[ID del Cliente, Duración de la sesión (en segundos), Número de clics].
"""


def clasificar_compromiso(duracion_seg: float, num_clics: int) -> str:
    """
    Calcula la clasificación de compromiso según duración y número de clics:
    - 'Alto' si duracion_seg > 180 y num_clics > 8
    - 'Bajo' si duracion_seg < 60 o num_clics < 3
    - 'Medio' en cualquier otro caso
    """
    if duracion_seg > 180 and num_clics > 8:
        return "Alto"
    elif duracion_seg < 60 or num_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe_compromiso(matriz_sesiones: list) -> None:
    """Muestra un informe con el ID del cliente y su clasificación final."""
    print("=" * 48)
    print("INFORME DE COMPROMISO POR SESIÓN DE CLIENTE")
    print("=" * 48)
    print(f"{'ID del Cliente':<22} {'Compromiso':<18}")
    print("-" * 48)

    for sesion in matriz_sesiones:
        id_cliente = str(sesion[0])
        duracion_seg = float(sesion[1])
        num_clics = int(sesion[2])

        nivel = clasificar_compromiso(duracion_seg, num_clics)
        print(f"{id_cliente:<22} {nivel:<18}")

    print("=" * 48)


def main() -> None:
    # Matriz con 6 sesiones (>= 5): [ID del Cliente, Duración (s), Número de clics]
    sesiones_clientes = [
        ["CLI-101", 240, 14],
        ["CLI-102", 45, 6],
        ["CLI-103", 150, 7],
        ["CLI-104", 195, 2],
        ["CLI-105", 210, 8],
        ["CLI-106", 320, 12],
    ]

    mostrar_informe_compromiso(sesiones_clientes)


if __name__ == "__main__":
    main()
