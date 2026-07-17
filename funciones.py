import datos
from datos import gastos

def añadir_gasto():
    while True:
        try:
            nombre = input("Ingresa en lo q vas a gastar: ")
            if nombre == "":
                raise ValueError("No puedes seguir sin llenar este espacio.")
        except ValueError as e:
            print(e)
            continue

        try:
            precio = int(input("Ingresa el precio de lo q vas a gastar: "))
            if precio <= 0:
                raise ValueError("No puedes ingresar un valor igual o menor a 0.")
        except ValueError as e:
            print(e)
            continue

        try:
            mes = int(input("Ingresa el mes en el q realizaste la compra (1-12): "))
            if (mes < 1 or mes > 12):
                raise ValueError("Ingresa un mes valido.")
        except ValueError as e:
            print(e)
            continue

        try:
            año = int(input("Ingresa el año: "))
            if (año < 2000 or año > 2100):
                raise ValueError("Ingresa un año realista.")
        except ValueError as e:
            print(e)
            continue

        gasto = {"id": datos.id_unico, "nombre": nombre, "precio": precio, "mes": mes, "año": año}
        datos.id_unico += 1
        datos.gastos.append(gasto)
        print("Gasto guardado correctamente.")
        break


def mostrar_gastos():
    while True:
        try:
            año_consulta = int(input("Ingresa el año a mostar: "))
            if (año_consulta < 2000 or año_consulta > 2100):
                raise ValueError("Ingresa un año realista.")
        except ValueError as e:
            print(e)
            continue

        try:
            mes_consulta = int(input("Ingresa el mes del año que deseas ver: "))
            if (mes_consulta < 1 or mes_consulta > 12):         
                raise ValueError("Ingresa un mes valido.")
        except ValueError as e:
            print(e)
            continue

        encontrado = False
        total_mes = 0
        for gasto in gastos:
            if gasto["mes"] == mes_consulta and gasto["año"] == año_consulta:
                print(gasto)
                encontrado = True
                
                total_mes += gasto["precio"]
        print(f"El total gastado durante el mes fue de: ${total_mes}")

        if not encontrado:
            print("Nada encontrado")
        try:
            seguir_ono = input("Volver a buscar? S/N: ").capitalize()
            if seguir_ono == "":
                raise ValueError("No puedes seguir sin llenar este espacio.")
        except ValueError as e:
            print(e)
            continue
        if seguir_ono == "S":
            print("...")
        elif seguir_ono == "N":
            print("oki")
            break


def eliminar_gasto():
    while True:
        try:
            año_consulta = int(input("Ingresa el año a mostar: "))
            if (año_consulta < 2000 or año_consulta > 2100):
                raise ValueError("Ingresa un año realista.")
        except ValueError as e:
            print(e)
            continue

        try:
            mes_consulta = int(input("Ingresa el mes del año que deseas ver: "))
            if (mes_consulta < 1 or mes_consulta > 12):         
                raise ValueError("Ingresa un mes valido.")
        except ValueError as e:
            print(e)
            continue

        encontrado_fecha = False
        for gasto in gastos:
            if (gasto["mes"] == mes_consulta and gasto["año"] == año_consulta):
                print(gasto)
                encontrado_fecha = True

        if not encontrado_fecha:
            print("Nada encontrado")
            continue

        try:
            id_eliminar = int(input("Ingresa el id del gasto a eliminar: "))
            if (id_eliminar <= 0):
                raise ValueError("El id no puede ser un numero igual o menor a 0.")
        except ValueError as e:
            print(e)
            continue

        encontrado = False
        gasto_eliminar = None
        for gasto in gastos:
            if gasto["id"] == id_eliminar:
                gasto_eliminar = gasto
                encontrado = True
        if encontrado:
            datos.gastos.remove(gasto_eliminar)
            print("Gasto eliminado correctamente.")
            break
        else:
            print("Id no encontrado.")
            break


def editar_gastos():
    while True:
        try:
            año_consulta = int(input("Ingresa el año a mostar: "))
            if (año_consulta < 2000 or año_consulta > 2100):
                raise ValueError("Ingresa un año realista.")
        except ValueError as e:
            print(e)
            continue

        try:
            mes_consulta = int(input("Ingresa el mes del año que deseas ver: "))
            if (mes_consulta < 1 or mes_consulta > 12):         
                raise ValueError("Ingresa un mes valido.")
        except ValueError as e:
            print(e)
            continue

        encontrado_fecha = False
        for gasto in gastos:
            if (gasto["mes"] == mes_consulta and gasto["año"] == año_consulta):
                print(gasto)
                encontrado_fecha = True

        if not encontrado_fecha:
            print("Nada encontrado")
            continue

        try:
            id_editar = int(input("Ingresa el id del gasto a editar: "))
            if (id_editar <= 0):
                raise ValueError("El id no puede ser un numero igual o menor a 0.")
        except ValueError as e:
            print(e)
            continue

        encontrado = False
        gasto_editar = None
        for gasto in gastos:
            if gasto["id"] == id_editar:
                gasto_editar = gasto
                encontrado = True
        if encontrado:
            print("Campos a editar:")
            print("1) Nombre\n2) Precio\n3) Mes\n4) Año\n5) Ninguna, salir")
            while True:
                try:
                    opcion_editar = int(input("Elige el campo a editar: "))
                    if (opcion_editar < 1 or opcion_editar > 5):
                        raise ValueError("Elige una opcion valida dentro de las dadas.")
                except ValueError as e:
                    print(e)
                    continue

                if opcion_editar == 1:
                    while True:
                        try:
                            nombre_nuevo = input("Ingresa el nuevo nombre: ")
                            if nombre_nuevo == "":
                                raise ValueError("No puedes dejar este campo vacio")
                        except ValueError as e:
                            print(e)
                            continue
                    
                        gasto_editar["nombre"] = nombre_nuevo
                        print("Nombre cambiado correctamente.")
                        break

                elif opcion_editar == 2:
                    while True:
                        try:
                            precio_nuevo = int(input("Ingresa el nuevo precio: "))
                            if precio_nuevo == "":
                                raise ValueError("No puedes dejar este campo vacio")
                        except ValueError as e:
                            print(e)
                            continue
                    
                        gasto_editar["precio"] = precio_nuevo
                        print("Precio cambiado correctamente.")
                        break

                elif opcion_editar == 3:
                    while True:
                        try:
                            mes_nuevo = int(input("Ingresa el nuevo mes: "))
                            if (mes_nuevo < 1 or mes_nuevo > 12):
                                raise ValueError("Ingresa un mes real del 1 - 12.")
                        except ValueError as e:
                            print(e)
                            continue
                    
                        gasto_editar["mes"] = mes_nuevo
                        print("Mes cambiado correctamente.")
                        break

                elif opcion_editar == 4:
                    while True:
                        try:
                            año_nuevo = int(input("Ingresa el nuevo año: "))
                            if (año_nuevo < 2000 or año_nuevo > 2100):
                                raise ValueError("Ingresa un año realista.")
                        except ValueError as e:
                            print(e)
                            continue
                    
                        gasto_editar["año"] = año_nuevo
                        print("Año cambiado correctamente.")
                        break

                elif opcion_editar == 5:
                    print("Volviendo al menu...")
                    break
        if not encontrado:
            print("Id no encontrado.")
            break