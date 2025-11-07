print("")
print("Bienvenido a la panaderia de Don Pancho")
print("precio del pan = $300\n")

continuar = True
descuento = 0
precioPan= 300


while continuar:
    numPanes = int(input("Cuantos panes desea comprar: "))
    if (numPanes > 20):
        descuento = (precioPan*numPanes)*(10/100)
        continuar = False
    elif(numPanes > 50):
        descuento = (precioPan*numPanes)*(20/100)
        continuar = False
    elif(numPanes <= 20 and numPanes >0):
        descuento = 0
        continuar = False
    elif(numPanes < 0):
        print("Opcion Invalida")
        continuar = True
    else:
        print("Ingrese una cantidad validad")
        continuar = True
    
    precioTotal = (precioPan*numPanes) - descuento

print("\n-----------Total-------------")
print(f"El precio total es de ${precioTotal}\n")


"""
numPanes = int(input("Cuantos panes desea comprar: "))
if (numPanes > 20):
    descuento = (precioPan*numPanes)*(10/100)
    precioTotal = (precioPan*numPanes) - descuento
    
    print("\n-----------Total-------------")
    print(f"El precio total es de ${precioTotal}\n")

elif(numPanes > 50):
    descuento = (precioPan*numPanes)*(20/100)
    precioTotal = (precioPan*numPanes) - descuento
    
    print("\n-----------Total-------------")
    print(f"El precio total es de ${precioTotal}\n")
    
elif(numPanes < 0):
    print("Opcion Invalida")
"""


