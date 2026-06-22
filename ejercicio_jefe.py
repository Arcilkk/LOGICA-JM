ataques = [
    
    ["Normal", 10],
    ["Especial", 15],
    ["Especial", 8],
    ["Normal", -5],      
    ["Especial"],       
    ["Normal", 20]
]

salud_jefe = 100
energia = 50

for ataque in ataques:
    try:
        tipo = ataque[0]
        dano = ataque[1]

    except (IndexError, TypeError):
        print("Ataque fallido")
        continue

    if dano <= 0:
        continue

    if tipo == "Especial":
        if energia >= 20:
            salud_jefe -= dano * 2
            energia -= 20
        else:
            print("Sin energía")
            continue
    else:
        
        salud_jefe -= dano

    
    if salud_jefe <= 0:
        print("¡Jefe Derrotado!")
        break

if salud_jefe > 0:
    print("El jefe sobrevive")

print(f"Salud final del jefe: {salud_jefe}")
print(f"Energía restante: {energia}")