listas = [1, 2, 3]

listas.append(4)
print(listas)

listas.pop()
print(listas)

listas.pop(1)
print("Imprimiendo el resultado del pop de la lista:", listas)

listas.insert(1, 5)
print("Imprimiendo el resultado del insert de la lista:", listas)

tuplas = (1, 2, 3)
print("Esto es una tupla:", tuplas)

diccionarios = {
    "id": 1,
    "nombre": "Alejandro",
}

print("Esto imprimiendo el valor de una llave", diccionarios["nombre"])
diccionarios["apellido"] = "Arcila" #Agregar un dato nuevo al diccionario
print("Esto es el diccionario con el nuevo dato agregado:", diccionarios)

diccionarios["nombre"] = "Juan" #Modificar un dato del diccionario
print("Esto es el diccionario con el dato modificado:", diccionarios)

del diccionarios["apellido"] #Eliminar un dato del diccionario
print("Esto es el diccionario con el dato eliminado:", diccionarios)

estudiante= {
    "nombre": "Alejandro",
    "apellido": "Arcila",
    "edad": 17,
    "aprobado": True,
    "nota" : 4.5,
    "materias": ["Programacion", "Logica", "Metodologia"]
}

print(estudiante)
print("Imprimiendo el valor de una llave del diccionario:", estudiante["nombre"][1])
print("Imprimiendo las materias", estudiante["materias"])
estudiante["asistencia"]={
    "Clase1":[0 , 1 , 1],
    "Clase2":[1 , 1 , 1]
}
print("Imprimiendo un diccionario dentro de otro diccionario:", estudiante)

for key, value in estudiante.items():
    print(f"Esta es la llave:",key)
    print(f"Este es el valor:,{value} de la llave {key}")

print("Llaves del diccionario", estudiante.keys()) #Lista con las Llaves
print("Valores del diccionario", estudiante.values()) #Lista con los Valores

for i in estudiante.values():
    print(f"Este es el valor: {i}")