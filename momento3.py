import csv

asistentes = []
cupo = 20

while True:

    print("----- EVENTO VIP -----")
    print("1. Registrar persona")
    print("2. Ver lista")
    print("3. Editar nombre")
    print("4. Eliminar persona")
    print("5. Estadísticas")
    print("6. Generar reporte")
    print("7. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        if len(asistentes) == cupo:
            print("No hay cupos disponibles.")
        else:
            nombre = input("Ingrese el nombre: ")

            if nombre in asistentes:
                print("La persona ya está registrada.")
            else:
                asistentes.append(nombre)
                print("Persona registrada correctamente.")

    elif opcion == "2":

        if len(asistentes) == 0:
            print("No hay personas registradas.")
        else:
            print("Lista de asistentes:")
            for i in range(len(asistentes)):
                print(i + 1, "-", asistentes[i])

    elif opcion == "3":

        try:
            for i in range(len(asistentes)):
                print(i + 1, "-", asistentes[i])

            pos = int(input("Número de la persona a editar: ")) - 1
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
                print(i + 1, "-", asistentes[i])

            pos = int(input("Número de la persona a eliminar: ")) - 1
            asistentes.pop(pos)
            print("Persona eliminada.")

        except:
            print("Dato incorrecto.")

    elif opcion == "5":

        print("\n----- ESTADÍSTICAS -----")
        print("Personas registradas:", len(asistentes))
        print("Cupos disponibles:", cupo - len(asistentes))

    elif opcion == "6":

        archivo = open("reporte_asistentes.csv", "w", newline="")

        escritor = csv.writer(archivo)

        escritor.writerow(["Número", "Nombre"])

        for i in range(len(asistentes)):
            escritor.writerow([i + 1, asistentes[i]])

        archivo.close()

        print("Reporte generado correctamente.")

    elif opcion == "7":

        print("Gracias por usar el programa.")
        break

    else:

        print("Opción no válida.")