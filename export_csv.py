import csv

print("Exportando datos a CSV...")

equipos = [
    {"serie": "SN001", "marca": "Dell", "estado": "Operativo"},
    {"serie": "SN002", "marca": "Lenovo", "estado": "En Mantenimiento"},
]

with open("reporte_inventario.csv", mode="w", newline="") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow(["Numero Serie", "Marca", "Estado Actual"])
    
    for equipo in equipos:
        escritor.writerow([equipo["serie"], equipo["marca"], equipo["estado"]])
        
print("Archivo generado con exito")