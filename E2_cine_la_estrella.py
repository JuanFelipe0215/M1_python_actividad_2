print("\n---Bienvenido al Cine 'La Estrella'---\n")

continuar = True
precio = 0

while continuar:
    print("1. Ingresar")
    print("2. Salir")
    
    opcion= int(input("Ingrese una opcion: "))
    print("")
    
    if(opcion == 1):
        while True:
            edad = int(input("Ingrese la edad porfavor: "))
            
            if (edad < 5 and edad > 0):
                precio = 0
                print("Entrada Gratis")
            elif(edad >= 5 and edad <= 11):
                precio = 5000
            elif(edad >= 12 and edad <= 59):
                precio = 8000
            elif(edad >= 60):
                precio = 4000
            else:
                print("La edad no es valida")
                continue
            
            print(f"El precio a pagar es de ${precio}")
            break
    else:
        continuar= False
    
