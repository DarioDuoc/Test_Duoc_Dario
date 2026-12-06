# =====================
# Menu
# =====================


def ver_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar mascota")
    print("2. Buscar mascota")
    print("3. Eliminar mascota")
    print("4. Actualizar estado")
    print("5. Mostrar mascotas")
    print("6. Salir")
    print("=====================================")


# =====================
# Opciones
# =====================


def leer_opcion():
    while True:
        try:
            opcion = int(input("ingrese una opcion: "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Error, ingrese una opcion acorde al menu")
        except ValueError:
            print("Error, ingrese un numero entero acorde al menu")


# =====================
# Validaciones
# =====================


def validar_nombre(nombre):
    return len(nombre.strip()) > 0


def validar_edad(edad):
    return edad > 0


def validar_peso(peso):
    return peso > 0


# =====================
# Agregar mascotas
# =====================


def agregar_mascotas(lista_mascotas):
    # Pedir nombre
    nombre = input("ingrese el nombre de la mascota: ").strip()
    if not validar_nombre(nombre):
        print("Error, el nombre no debe contener espacios")
        return

    # Pedir edad

    try:
        edad = int(input("ingrese la edad de la mascota: "))
    except ValueError:
        print("Error, debe ingresar un valor numerico")
        return

    if not validar_edad(edad):
        print("Error, la edad debe ser un número entero mayor que cero")
        return

    # Pedir peso

    try:
        peso = float(input("ingrese el peso de la mascota: "))
    except ValueError:
        print("Error, debe ingresar un valor numerico")
        return

    if not validar_peso(peso):
        print("Error, el peso debe ser un número decimal mayor que cero")
        return

    mascota = {"nombre": nombre, "edad": edad, "peso": peso, "adoptado": False}
    lista_mascotas.append(mascota)

    print("se a registrado la mascota con exito")


# =====================
# Buscar mascota
# =====================


def buscar_mascota(mascota_buscada, lista_mascotas):
    for i in range(len(lista_mascotas)):
        if lista_mascotas[i]["nombre"] == mascota_buscada:
            return i
    return -1


# =====================
# Actualizar esatdo
# =====================


def actualizar_estado(lista_mascotas):
    for i in range(len(lista_mascotas)):
        if lista_mascotas[i]["peso"] <= 15.0:
            lista_mascotas[i]["adoptado"] = True
            lista_mascotas[i]["estado"] = "ADOPTADO"
        else:
            lista_mascotas[i]["adoptado"] = False
            lista_mascotas[i]["estado"] = "EN ADOPCION "


# =====================
# Mostrar mascotas
# =====================


def mostrar_mascotas(lista_mascotas):
    actualizar_estado(lista_mascotas)

    print("=== LISTA DE MASCOTAS ===")
    for i in range(len(lista_mascotas)):
        print("********************************************")
        print(f"Nombre: {lista_mascotas[i]["nombre"]}")
        print(f"Edad: {lista_mascotas[i]["edad"]}")
        print(f"Peso: {lista_mascotas[i]["peso"]}")
        print(f"Estado: {lista_mascotas[i]["estado"]}")
        print("********************************************")


# =====================
# Menu Principal
# =====================


def main():
    mascotas = []
    while True:
        ver_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_mascotas(mascotas)
        elif opcion == 2:
            nombre_mascota = input("ingrese el nombre de la mascota: ")
            pos = buscar_mascota(nombre_mascota, mascotas)
            if pos != -1:
                print(f"mascota {nombre_mascota} en la posicion {pos}")
                print(f"Nombre: {mascotas[pos]["nombre"]}")
                print(f"Edad: {mascotas[pos]["edad"]}")
                print(f"Peso: {mascotas[pos]["peso"]}")
            else:
                print(f"mascota {nombre_mascota} no fue encontrada")
        elif opcion == 3:
            mascota_eliminada = input("ingrese el nombre de la mascota a eliminar: ")
            pos = buscar_mascota(mascota_eliminada, mascotas)
            if pos != -1:
                mascotas.pop(pos)
                print(f"la mascota {mascota_eliminada} fue eliminada con exito")
            else:
                print(f"la mascota {mascota_eliminada} no se encuentra registrada")
        elif opcion == 4:
            actualizar_estado(mascotas)
        elif opcion == 5:
            mostrar_mascotas(mascotas)
        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            break


main()
