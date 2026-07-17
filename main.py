import funciones

def main():
    while True:
        print("==========( MENU )=========")
        print("Administrador personal de gastos.")
        print("1) Añadir gasto nuevo\n2) Mostrar gasto\n3) Eliminar gasto\n4) Editar gastos\n5) Salir")
        try:
            opcion = int(input("Elige una opcion (1-5): "))
            if (opcion < 1 or opcion > 5):
                raise ValueError("Opcion no valida")
        except ValueError as e:
            print(e)
            continue

        if opcion == 1:
            print("==========( Nuevo Gasto )=========")
            funciones.añadir_gasto()
        elif opcion == 2:
            print("==========( Gastos )=========")
            funciones.mostrar_gastos()
        elif opcion == 3:
            print("==========( Eliminando )=========")
            funciones.eliminar_gasto()
        elif opcion == 4:
            print("==========( Editando )=========")
            funciones.editar_gastos()
        elif opcion == 5:
            print("Saliendo...")
            break

if __name__ == "__main__":
    main()