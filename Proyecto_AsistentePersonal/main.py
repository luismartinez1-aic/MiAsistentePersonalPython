import funciones


def mostrar_menu():
    """Muestra el menú principal."""
    print("=" * 45)
    print("         MI ASISTENTE PERSONAL")
    print("=" * 45)
    print("1. Gestión de compras")
    print("2. Gestión económica")
    print("3. Conversores")
    print("4. Agenda de contactos")
    print("5. Gestión de productos")
    print("6. Utilidades matemáticas")
    print("7. Análisis de información")
    print("8. Salir")


def ejecutar_programa():
    """Controla el funcionamiento del asistente."""

    funciones.saludar()
    funciones.mostrar_informacion()
    while True:
        mostrar_menu()

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            funciones.menu_compras()

        elif opcion == "2":
            funciones.menu_economia()

        elif opcion == "3":
            funciones.menu_conversores()

        elif opcion == "4":
            funciones.menu_contactos()

        elif opcion == "5":
            funciones.menu_productos()

        elif opcion == "6":
            funciones.menu_matematicas()

        elif opcion == "7":
            funciones.menu_analisis()

        elif opcion == "8":
            print("¡Hasta pronto!")
            break

        else:
            print("Error: selecciona una opción del 1 al 8.")


# Inicio del programa
if __name__ == "__main__":
    ejecutar_programa()
