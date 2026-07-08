import csv

print("---IMPORTANDO DATOS DESDE CSV---")
inventario_cargado = []

try:
    with open("reporte_inventario.csv", mode="r") as archivo:
        lector = csv.reader(archivo) 
    
        for fila in lector:
            print(f"Cargando equipo: {fila[1]} (Serie:{fila[0]})")
            inventario_cargado.append(fila)
    print(f"Se importaron {len(inventario_cargado)} equipos a Phyton")
    
except FileNotFoundError:
    print("Error: No se encuentra el archivo")
