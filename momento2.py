asistentes = []
cupo = 20

while True:

    print("----- EVENTO VIP -----")
    print("1. Registrar persona")
    print("2. Ver lista")
    print("3. Editar nombre")
    print("4. Eliminar persona")
    print("5. Estadísticas")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        if len(asistentes) == cupo:
            print("No hay cupos.")
        else:
            nombre = input("Nombre: ")

            if nombre in asistentes:
                print("La persona ya está registrada.")
            else:
                asistentes.append(nombre)
                print("Persona registrada.")

    elif opcion == "2":

        if len(asistentes) == 0:
            print("No hay personas registradas.")
        else:
            print("Lista de asistentes:")
            for i in range(len(asistentes)):
                print(i, "-", asistentes[i])

    elif opcion == "3":

        try:
            for i in range(len(asistentes)):
                print(i, "-", asistentes[i])

            pos = int(input("Número a editar: "))
            nuevo = input("Nuevo nombre: ")

            if nuevo in asistentes:
                print("Ese nombre ya existe.")
            else:
                asistentes[pos] = nuevo
                print("Nombre actualizado.")

        except:
            print("Dato incorrecto.")

    elif opcion == "4":

        try:
            for i in range(len(asistentes)):
                print(i, "-", asistentes[i])

            pos = int(input("Número a eliminar: "))
            asistentes.pop(pos)
            print("Persona eliminada.")

        except:
            print("Dato incorrecto.")

    elif opcion == "5":

        print("Personas registradas:", len(asistentes))
        print("Cupos disponibles:", cupo - len(asistentes))

    elif opcion == "6":
        print("Hasta luego.")
        break

    else:
        print("Opción incorrecta.")