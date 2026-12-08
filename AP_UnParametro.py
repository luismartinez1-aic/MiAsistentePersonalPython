# Un Parámetro

def pedir_numero(mensaje):
    """Solicita un número y comprueba que sea válido."""

    dato = input(mensaje)

    while not dato.replace(".", "", 1).isdigit():
        print("Error: introduce un número válido.")
        dato = input(mensaje)

    return float(dato)


def pedir_entero(mensaje):
    """Solicita un número entero positivo o cero."""

    dato = input(mensaje)

    while not dato.isdigit():
        print("Error: introduce un número entero válido.")
        dato = input(mensaje)

    return int(dato)


if __name__ == "__main__":
    print("Número:", pedir_numero("Introduce un número: "))
    print("Entero:", pedir_entero("Introduce un entero: "))
