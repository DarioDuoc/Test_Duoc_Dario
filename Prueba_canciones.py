# ========================
# Menu
# ========================
def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1.Agregar canción")
    print("2.Buscar canción")
    print("3.Eliminar canción")
    print("4.Actualizar favoritas")
    print("5.Mostrar canciones")
    print("6.Salir")
    print("=====================================")


# ========================
# Elegir opcion
# ========================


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


# ========================
# Validaciones
# ========================


def validar_titulo(titulo):
    return len(titulo.strip()) > 0


def validar_duracion(duracion):
    return duracion > 0


def validar_reproducciones(reproducciones):
    return reproducciones >= 0


# ========================
# Agregar canciones
# ========================


def agregar_cancion(lista_canciones):

    # Pedir Titulo

    titulo = input("ingrese el titulo: ").strip()
    if not validar_titulo(titulo):
        print("Error, el titulo no puede contener espacioes en blanco")
        return

    # Pedir duracion

    try:
        duracion = int(input("ingrese la duracion de la cancion: "))
    except ValueError:
        print("Error, ingrese un valor entero")
        return

    if not validar_duracion(duracion):
        print("Error, la duración debe ser mayor que cero")
        return

    # Pedir reproducciones

    try:
        reproducciones = int(
            input("ingrese la cantidad de reproducciones de la cancion: ")
        )
    except ValueError:
        print("Error, ingrese un valor numerico entero")
        return

    if not validar_reproducciones(reproducciones):
        print("Error, ingrese un valor mayor o igual a 0")
        return

    cancion = {
        "titulo": titulo,
        "duracion": duracion,
        "reproducciones": reproducciones,
        "favorita": False,
    }

    lista_canciones.append(cancion)
    print("se a agregado la cancion con exito")


# ========================
# Buscar cancion
# ========================


def buscar_cancion(lista_canciones, titulo_buscado):
    for i in range(len(lista_canciones)):
        if lista_canciones[i]["titulo"] == titulo_buscado:
            return i
    return -1


# ========================
# Actualizar favoritas
# ========================


def actualizar_favoritas(lista_canciones):
    for i in range(len(lista_canciones)):
        if lista_canciones[i]["reproducciones"] >= 100:
            lista_canciones[i]["estado"] = "FAVORITA"
            lista_canciones[i]["favorita"] = True
        else:
            lista_canciones[i]["estado"] = "NO FAVORITA"
            lista_canciones[i]["favorita"] = False


# ========================
# Mostrar canciones
# ========================


def mostrar_canciones(lista_canciones):
    actualizar_favoritas(lista_canciones)
    print("=== LISTA DE CANCIONES ===")
    for i in range(len(lista_canciones)):
        print(f"Titulo: {lista_canciones[i]["titulo"]}")
        print(f"Duracion: {lista_canciones[i]["duracion"]}")
        print(f"Reproducciones: {lista_canciones[i]["reproducciones"]}")
        print(f"Estado: {lista_canciones[i]["estado"]}")
        print("*************************************************")


# ========================
# Programa Principal
# ========================


def main():
    canciones = []
    while True:
        menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_cancion(canciones)

        elif opcion == 2:
            titulo = input("ingrese el titulo de la cancion a buscar: ")
            pos = buscar_cancion(canciones, titulo)
            if pos != -1:
                print(f"cancion encontrada en la posicion {pos}")
                print(f"Titulo: {canciones[pos]["titulo"]}")
                print(f"Duracion: {canciones[pos]["duracion"]}")
                print(f"Reproducciones: {canciones[pos]["reproducciones"]}")
            else:
                print(f"no se a encontrado la cancion {titulo}")

        elif opcion == 3:
            titulo = input("ingrese el titulo de la cancion a eliminar: ")
            pos = buscar_cancion(canciones, titulo)
            if pos != -1:
                canciones.pop(pos)
                print(f"la cancion {titulo} fue eliminada")
            else:
                print(f"La canción '{titulo}' no se encuentra registrada.")

        elif opcion == 4:
            actualizar_favoritas(canciones)

        elif opcion == 5:
            mostrar_canciones(canciones)

        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            break


main()
