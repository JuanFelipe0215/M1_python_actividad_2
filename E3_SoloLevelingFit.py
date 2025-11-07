print("Gimnasio “Solo Leveling Fit” — Motivación + Bono \n")

continuar = True
bono = 0

while continuar:
    
    diasEntrenados = int(input("Ingrese los dias que ha entrenado esta semana: "))
    
    if (diasEntrenados >= 4):
        bono += 1
        print(f"!Excelente disciplina¡ has ganado {bono} de energia")
        continuar = False
    elif(diasEntrenados >= 2 and diasEntrenados <= 3):
        print("Bien, pero puedes dar más")
        continuar = False
    elif(diasEntrenados == 0 or diasEntrenados==1):
        print("No aflojes, tú puedes mejorar")
        continuar = False
    else:
        print("Ingresa un total de dias validos")
    