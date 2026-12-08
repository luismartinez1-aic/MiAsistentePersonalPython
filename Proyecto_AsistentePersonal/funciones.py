# Inicio 

def saludar():
    print("Bienvenido a Mi Asistente Personal")


def mostrar_informacion():
    print("Aplicación desarrollada en Python.")
    print("Proyecto de la unidad UD02.")

# Validaciones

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


# 1. Gestión de compras

def calcular_compra(precio, cantidad, iva=21):
    """Calcula subtotal, IVA y total de una compra."""
    subtotal = precio * cantidad
    importe_iva = subtotal * iva / 100
    total = subtotal + importe_iva

    return subtotal, importe_iva, total


def calcular_descuento(precio, descuento):
    """Aplica un descuento opcional."""
    return precio - (precio * descuento / 100)


def es_numero_valido(texto):
    """Comprueba si un texto representa un número positivo válido."""
    texto = texto.replace(",", ".").strip()
    if texto.count(".") > 1 or texto == "" or texto == ".":
        return False
    return texto.replace(".", "", 1).isdigit()


def menu_compras():
    print("--- Gestión de compras ---")

    precio = pedir_numero("Precio del producto (€): ")
    if precio < 0:
        print("Error: el precio no puede ser negativo.")
        return

    cantidad = pedir_entero("Cantidad: ")
    if cantidad <= 0:
        print("Error: la cantidad debe ser mayor que cero.")
        return

    descuento = pedir_numero("Descuento (%, 0 si no hay): ")
    if descuento < 0 or descuento > 100:
        print("Error: el descuento debe estar entre 0 y 100.")
        return

    entrada_iva = input("IVA (%, pulsa Enter para 21% por defecto): ").strip()

    precio_con_descuento = calcular_descuento(precio * cantidad, descuento)

    if entrada_iva == "":
        subtotal, importe_iva, total = calcular_compra(precio_con_descuento, 1)
    else:
        if not es_numero_valido(entrada_iva):
            print("Error: debes introducir un número válido para el IVA.")
            return

        iva = float(entrada_iva.replace(",", "."))
        if iva < 0 or iva > 100:
            print("Error: el IVA debe estar entre 0 y 100.")
            return

        subtotal, importe_iva, total = calcular_compra(precio_con_descuento, 1, iva)

    print(f"Subtotal (con descuento): {subtotal:.2f} €")
    print(f"IVA aplicado: {importe_iva:.2f} €")
    print(f"TOTAL A PAGAR: {total:.2f} €")




# 2. Gestión económica

def sumar_gastos(*gastos):
    """Suma una cantidad variable de gastos."""

    return sum(gastos)


def repartir_cuenta(total, personas):
    """Reparte una cuenta entre varias personas."""

    if total < 0 or personas <= 0:
        raise ValueError("Datos incorrectos.")

    return total / personas



def menu_economia():

    print("--- Gestión económica ---")

    presupuesto = pedir_numero("Presupuesto disponible: ")
    cantidad = pedir_entero("Número de gastos: ")

    if presupuesto < 0:
        print("Presupuesto incorrecto.")
        return

    gastos = []

    for i in range(cantidad):

        gasto = pedir_numero(f"Gasto {i + 1}: ")

        if gasto < 0:
            print("El gasto no puede ser negativo.")
            return

        gastos.append(gasto)

    total_gastos = sumar_gastos(*gastos)
    restante = presupuesto - total_gastos

    print(f"Total gastado: {total_gastos:.2f} €")
    print(f"Presupuesto restante: {restante:.2f} €")

    total = pedir_numero("Importe de la cuenta: ")
    personas = pedir_entero("Número de personas: ")

    if total < 0 or personas == 0:
        print("Datos incorrectos.")
        return

    print(f"Cada persona paga: {repartir_cuenta(total, personas):.2f} €")




# 3. Conversores


def menu_conversores():

    print("--- Conversores ---")
    print("1. Celsius a Fahrenheit")
    print("2. Fahrenheit a Celsius")
    print("3. Horas a minutos")
    print("4. Kilómetros a millas")

    opcion = input("Selecciona una conversión: ")

    if opcion not in ["1", "2", "3", "4"]:
        print("Opción incorrecta.")
        return

    valor = pedir_numero("Introduce el valor: ")

    if opcion == "1":
        resultado = valor * 9 / 5 + 32
        print(f"Resultado: {resultado:.2f} °F")

    elif opcion == "2":
        resultado = (valor - 32) * 5 / 9
        print(f"Resultado: {resultado:.2f} °C")

    elif opcion == "3":
        resultado = valor * 60
        print(f"Resultado: {resultado:.2f} minutos")

    elif opcion == "4":
        resultado = valor * 0.621371
        print(f"Resultado: {resultado:.2f} millas")



# 4. Agenda de contactos

contactos = []

def mostrar_contactos(contactos):
    for contacto in contactos:
        print(
            "Nombre:", contacto["nombre"],
            "- tlf:", contacto["telefono"],
            "- email:", contacto["email"]
        )


def buscar_contacto(contactos, nombre):
    for contacto in contactos:
        if contacto["nombre"].lower() == nombre.lower():
            return contacto

    return None

def menu_contactos():

    print("--- Agenda de contactos ---")
    print("1. Añadir contacto")
    print("2. Buscar contacto")
    print("3. Mostrar contactos ordenados")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":

        nombre = input("Nombre: ").strip()
        telefono = input("Teléfono: ").strip()
        email = input("Correo electrónico: ").strip()

        if not nombre or not telefono or not email:
            print("Todos los campos son obligatorios.")
            return

        contactos.append({
            "nombre": nombre,
            "telefono": telefono,
            "email": email
        })

        print("Contacto guardado correctamente.")

    elif opcion == "2":

        nombre = input("Nombre que deseas buscar: ").strip().lower()

        encontrado = buscar_contacto(contactos, nombre)
        if encontrado:
            print(
            "Nombre:", encontrado["nombre"],
            "- tlf:", encontrado["telefono"],
            "- email:", encontrado["email"]
        )
        else:
            print("Contacto no encontrado")

    elif opcion == "3":

        ordenados = sorted(
            contactos,
            key=lambda contacto: contacto["nombre"].lower()
        )

        mostrar_contactos(ordenados)

    else:
        print("Opción incorrecta.")


# 5. Gestión de productos

productos = []


def menu_productos():

    print("--- Gestión de productos ---")
    print("1. Registrar producto")
    print("2. Buscar producto")
    print("3. Mostrar existencias")
    print("4. Modificar existencias")
    print("5. Volver al menú principal")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":

        nombre = input("Nombre del producto: ").strip()

        if nombre == "":
            print("Error: el nombre no puede estar vacío.")
            return

        precio = pedir_numero("Precio del producto: ")
        stock = pedir_entero("Cantidad de existencias: ")

        if precio < 0:
            print("Error: el precio no puede ser negativo.")
            return

        productos.append({
            "nombre": nombre,
            "precio": precio,
            "stock": stock
        })

        print("Producto registrado correctamente.")

    elif opcion == "2":

        nombre = input("Nombre del producto: ").strip().lower()

        encontrado = False

        for producto in productos:

            if nombre in producto["nombre"].lower():

                print("Producto encontrado:")
                print("Nombre:", producto["nombre"])
                print("Precio:", producto["precio"], "€")
                print("Existencias:", producto["stock"])

                encontrado = True

        if encontrado == False:
            print("Producto no encontrado.")

    elif opcion == "3":

        if len(productos) == 0:

            print("No hay productos registrados.")

        else:

            print("Lista de productos")

            for producto in productos:

                print("----------------------")
                print("Nombre:", producto["nombre"])
                print("Precio:", producto["precio"], "€")
                print("Stock:", producto["stock"])

    elif opcion == "4":

        nombre = input("Producto que deseas modificar: ").strip().lower()

        encontrado = False

        for producto in productos:

            if producto["nombre"].lower() == nombre:

                cantidad = pedir_entero("Introduce las nuevas existencias: ")

                producto["stock"] = cantidad

                print("Existencias actualizadas correctamente.")
                encontrado = True
                break

        if encontrado == False:
            print("Producto no encontrado.")

    elif opcion == "5":

        print("Volviendo al menú principal...")

    else:

        print("Opción incorrecta. Selecciona del 1 al 5.")



# 6. Utilidades matemáticas

def factorial(n):
    """Calcula el factorial mediante recursividad."""

    if n < 0:
        raise ValueError("No existe factorial de negativos.")

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


def fibonacci(n):
    """Calcula el término n de Fibonacci."""

    if n < 0:
        raise ValueError("Introduce un número positivo.")

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


def mcd(a, b):
    """Calcula el máximo común divisor."""

    while b != 0:
        a, b = b, a % b

    return abs(a)



def menu_matematicas():

    print("--- Utilidades matemáticas ---")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Máximo común divisor")

    opcion = input("Selecciona una opción: ")

    if opcion not in ["1", "2", "3"]:
        print("Opción incorrecta.")
        return

    if opcion == "1":

        n = pedir_entero("Introduce un número: ")
        print("Factorial:", factorial(n))

    elif opcion == "2":

        n = pedir_entero("Posición de Fibonacci: ")
        print("Resultado:", fibonacci(n))

    elif opcion == "3":

        a = pedir_entero("Primer número: ")
        b = pedir_entero("Segundo número: ")

        print("MCD:", mcd(a, b))



# 7. Análisis de Información

def calcular_estadisticas(numeros):
    """Devuelve varios resultados."""

    if not numeros:
        raise ValueError("La lista está vacía.")

    media = sum(numeros) / len(numeros)
    mayor = max(numeros)
    menor = min(numeros)

    return media, mayor, menor



def menu_analisis():

    print("--- Análisis de Información ---")

    cantidad = pedir_entero("¿Cuántos números quieres introducir? ")

    if cantidad == 0:
        print("Debes introducir al menos un número.")
        return

    numeros = []

    for i in range(cantidad):

        numero = pedir_numero(f"Número {i + 1}: ")
        numeros.append(numero)

    media, mayor, menor = calcular_estadisticas(numeros)

    print(f"Media: {media:.2f}")
    print(f"Mayor: {mayor}")
    print(f"Menor: {menor}")

    ordenados = sorted(numeros, key=lambda x: x)

    print("Lista ordenada:", ordenados)

    limite = pedir_numero("Mostrar números mayores que: ")

    filtrados = list(filter(lambda x: x > limite, numeros))

    print("Números filtrados:", filtrados)

