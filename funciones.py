import datos
from datos import gastos, categorias

#FUNCION AUXILIAR 1

def pedir_fecha():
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
        
        return mes_consulta, año_consulta

#FUNCION AUXILIAR 2

def pedir_id():
    while True:
        try:
            id_busqueda = int(input("Ingresa el ID del gasto: "))
            if id_busqueda <= 0:
                raise ValueError("El id no puede ser un numero igual o menor a 0.")
        except ValueError as e:
            print(e)
            continue
        
        return id_busqueda


#FUNCION AUXILIAR 3

def busqueda_por_id(id_busqueda):
        for gasto in gastos:
            if gasto["id"] == id_busqueda:        
                return gasto
        return None

#FUNCION AUXILIAR 4

def pedir_categoria():
    while True:
        try:
            categoria = input("Ingresa la categoria: ").lower()
            if categoria == "":
                raise ValueError("No puedes dejar este campo vacio.")

        except ValueError as e:
            print(e)
            continue
        
        if validar_categoria(categoria):
            return categoria
        else:
            print("Categoria invalida, vuelve a intentar.")
            continue

#FUNCION AUXILIAR 5

def validar_categoria(categoria):
    for categoria_lista in categorias:
        if categoria_lista == categoria:
            return True
    return False



#FUNCIONES CRUD BASICO

def añadir_gasto():
    while True:
        try:
            nombre = input("Ingresa en lo q vas a gastar: ").lower()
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
        
        #CATEGORIA
        categoria = pedir_categoria()

        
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

        categoria = categoria.lower()
        nombre = nombre.lower()
        
        gasto = {"id": datos.id_unico,"categoria": categoria, "nombre": nombre, "precio": precio, "mes": mes, "año": año}
        datos.id_unico += 1
        datos.gastos.append(gasto)
        print("Gasto guardado correctamente.")
        break


def mostrar_gasto():
    while True:
        print("¿Que tipo de busqueda\n1) Por categoria.\n2) Por fecha.")
        try:
            opcion_de_busqueda = int(input("Ingresa el tipo de busqueda: "))
            if (opcion_de_busqueda < 1 or opcion_de_busqueda > 2):
                raise ValueError("Ingresa una opcion valida")
        except ValueError as e:
            print(e)
            continue

        if opcion_de_busqueda == 1:
            categoria = pedir_categoria()
            
            encontrado = False
            total_gastado = 0
            for gasto in gastos:
                if gasto["categoria"] == categoria:
                    print(gasto)
                    encontrado = True
                    
                    total_gastado += gasto["precio"]
            print(f"El total gastado fue de: ${total_gastado}")

        elif opcion_de_busqueda == 2:
            mes_consulta, año_consulta = pedir_fecha()

            encontrado = False
            total_gastado = 0
            for gasto in gastos:
                if gasto["mes"] == mes_consulta and gasto["año"] == año_consulta:
                    print(gasto)
                    encontrado = True
                    
                    total_gastado += gasto["precio"]
            print(f"El total gastado fue de: ${total_gastado}")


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

        mes_consulta, año_consulta = pedir_fecha()

        encontrado_fecha = False
        for gasto in gastos:
            if (gasto["mes"] == mes_consulta and gasto["año"] == año_consulta):
                print(gasto)
                encontrado_fecha = True

        if not encontrado_fecha:
            print("Nada encontrado")
            continue
        
        id_busqueda = pedir_id()
        
        gasto_encontrado = busqueda_por_id(id_busqueda)
        
        if gasto_encontrado:
            datos.gastos.remove(gasto_encontrado)
            print("Gasto eliminado correctamente.")
            break
        else:
            print("Id no encontrado.")
            break


def editar_gasto():
    while True:

        mes_consulta, año_consulta = pedir_fecha()

        encontrado_fecha = False
        for gasto in gastos:
            if gasto["mes"] == mes_consulta and gasto["año"] == año_consulta:
                print(gasto)
                encontrado_fecha = True

        if not encontrado_fecha:
            print("Nada encontrado")
            continue

        id_busqueda = pedir_id()

        gasto_encontrado = busqueda_por_id(id_busqueda)

        if gasto_encontrado:
            print("Campos a editar:")
            print("1) Nombre\n2) Precio\n3) Categoria\n4) Mes\n5) Año\n6) Ninguna, salir")

            while True:
                try:
                    opcion_editar = int(input("Elige el campo a editar: "))
                    if opcion_editar < 1 or opcion_editar > 6:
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

                        gasto_encontrado["nombre"] = nombre_nuevo
                        print("Nombre cambiado correctamente.")
                        break
                    continue

                elif opcion_editar == 2:
                    while True:
                        try:
                            precio_nuevo = int(input("Ingresa el nuevo precio: "))
                            if precio_nuevo <= 0:
                                raise ValueError("No puedes poner numeros iguales o menores a 0.")
                        except ValueError as e:
                            print(e)
                            continue

                        gasto_encontrado["precio"] = precio_nuevo
                        print("Precio cambiado correctamente.")
                        break
                    continue
                    
                elif opcion_editar == 3:
                    categoria = pedir_categoria()
                    gasto_encontrado["categoria"] = categoria
                    continue

                elif opcion_editar == 4:
                    while True:
                        try:
                            mes_nuevo = int(input("Ingresa el nuevo mes: "))
                            if mes_nuevo < 1 or mes_nuevo > 12:
                                raise ValueError("Ingresa un mes real del 1 - 12.")
                        except ValueError as e:
                            print(e)
                            continue

                        gasto_encontrado["mes"] = mes_nuevo
                        print("Mes cambiado correctamente.")
                        break
                    continue

                elif opcion_editar == 5:
                    while True:
                        try:
                            año_nuevo = int(input("Ingresa el nuevo año: "))
                            if año_nuevo < 2000 or año_nuevo > 2100:
                                raise ValueError("Ingresa un año realista.")
                        except ValueError as e:
                            print(e)
                            continue

                        gasto_encontrado["año"] = año_nuevo
                        print("Año cambiado correctamente.")
                        break
                    continue

                elif opcion_editar == 6:
                    print("Volviendo al menu...")
                    return

        else:
            print("Id no encontrado.")
            continue