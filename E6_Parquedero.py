print("Parqueadero “RapidCar”\n")

precio = 0

while True:
    horas = int(input("Ingrese el numero de horas: "))
    
    if(horas > 0 and horas < 5): 
        precio = 2000 * horas
    elif(horas >= 5):
        precio = (2000 * horas) + 5000 
    else:
        print("Ingrese el numero de horas validos")
        continue
    
    print(f"El valor a pagar es: {precio}")
    break

