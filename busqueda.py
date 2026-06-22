def sumar(): #Definir una funcion
    #Aqui empieza el codigo de la funcion
    print ("El resultado es", 5+5)

sumar() #Llamar a la funcion

def restar(num1, num2):
    resultado = num1 - num2
    print ("El resultado es", resultado)

restar(10, 5) #Llamar a la funcion con argumentos

#Crear una función que reciba un valor y lo agregue a una lista
lista = []

def agregar_valor(valor):
    lista.append(valor) #append agregar el ultimo elemento a la lista

agregar_valor("Alejandro")
agregar_valor("Python")

print(lista)


concesionario = [
    {"marca": "Toyota", "modelo": "Corolla", "precio": 110},
    {"marca": "Mazda", "modelo": "CX-3", "precio": 90},
    {"marca": "Renault", "modelo":"Logan", "precio": 80},
    {}
]

def buscar_vehiculo(lista_carros, marca_busqueda):
    for carro in lista_carros:
        if carro["marca"].lower() == marca_busqueda.lower():
            return carro
    return None

carro = input("Ingrese la marca a buscar: ")
resultado = buscar_vehiculo(concesionario, carro)

if resultado != None:
    print(f"Vehículo encontrado: {resultado['marca']}, Modelo: {resultado['modelo']}")
else:
    print("Vehículo no encontrado")
    