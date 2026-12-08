# Varios Parámetros

def calcular_compra(precio, cantidad, iva=21):
    """Calcula subtotal, IVA y total de una compra."""

    subtotal = precio * cantidad
    importe_iva = subtotal * iva / 100
    total = subtotal + importe_iva

    return subtotal, importe_iva, total


def repartir_cuenta(total, personas):
    """Reparte una cuenta entre varias personas."""

    if total < 0 or personas <= 0:
        raise ValueError("Datos incorrectos.")

    return total / personas


if __name__ == "__main__":
    print(calcular_compra(10, 2, 21))
    print(repartir_cuenta(60, 3))
