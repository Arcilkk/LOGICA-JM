def celcius_fahrenheit(celcius):
    resultado = (celcius * 9/5) + 32
    return resultado

def celcius_kelvin(celcius):
    resultado = celcius + 273.15
    return resultado

celcius = int(input("Ingrese la cantidad de grados Celsius: "))
pregunta = int(input("Ingrese la opcion que quiere usar, 1. Celsius a Fahrenheit o 2. Celsius a Kelvin: "))

if pregunta == 1:
    resultado_operacion = celcius_fahrenheit(celcius)
elif pregunta == 2:
    resultado_operacion = celcius_kelvin(celcius)
else:
    print("Opcion no valida")

print(resultado_operacion)