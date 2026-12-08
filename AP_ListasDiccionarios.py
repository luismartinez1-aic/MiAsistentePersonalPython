# Listas y diccionarios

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


if __name__ == "__main__":
    contactos = [
        {"nombre": "Ana", "telefono": "111111111", "email": "ana@ejemplo.com"},
        {"nombre": "Luis", "telefono": "222222222", "email": "luis@ejemplo.com"},
        {"nombre": "Carlos", "telefono": "333333333", "email": "carlos@ejemplo.com"}
    ]

    mostrar_contactos(contactos)

    nombre = input("Nombre que deseas buscar: ")
    resultado = buscar_contacto(contactos, nombre)

    if resultado:
        print("contacto encontrado:", resultado)
    else:
        print("contacto no encontrado.")

