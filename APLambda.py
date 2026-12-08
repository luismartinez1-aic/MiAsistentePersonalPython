
# Funciones Lambda

def menu_analisis():

    print("--- Análisis de Información ---")

    cantidad = 10

    if cantidad == 0:
        print("Debes introducir al menos un número.")
        return

    numeros = []

    for i in range(cantidad):

        numero = i + 2
        numeros.append(numero)

    media = sum(numeros) / len(numeros)
    mayor = max(numeros)
    menor = min(numeros)

    print(f"Media: {media:.2f}")
    print(f"Mayor: {mayor}")
    print(f"Menor: {menor}")

    # sorted() con lambda
    ordenados = sorted(numeros, key=lambda x: x)

    print("Lista ordenada:", ordenados)

    limite = 5

    # filter() con lambda
    filtrados = list(filter(lambda x: x > limite, numeros))

    print("Números filtrados:", filtrados)


if __name__ == "__main__":
    menu_analisis()
