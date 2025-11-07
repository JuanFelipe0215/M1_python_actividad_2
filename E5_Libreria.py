print("Librería “El Saber”")

costoLibro = 25000


while True:
    print("1. Estudiante\n2. No es estudiante")
    option = int(input("Ingrese una opcion: "))
    if(option == 1):
        total = costoLibro * 0.85
        
        cupon = input("¿Tiene un cupon? s/n").lower()
        
        if (cupon == "s"):
            codCupon = input("Ingrese el cupon: ").upper()
            if(codCupon == "LIBRO10"):
                total = total * 0.90
                print(f"El costo total a pagar es de ${total}")
        else:
            print(f"El costo total a pagar es de ${total}")
        
    elif(option == 2):
        print(f"El costo total a pagar es de ${costoLibro}")
    
    else:
        print("Ingrese una opcion valida")
