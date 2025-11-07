print("Restaurante “El Sabor Colombiano”")

menu = 12000
costoBebida = 0
precioTotal = 0
precioIVA = 0

print(f"Menu del dia ${menu}")

while True:
    bebida = input("¿Desea una bebida? (si / no): ").lower()
    if (bebida == "si"):
        costoBebida = 3000
        precioTotal = menu + costoBebida
        precioIVA = precioTotal + (precioTotal*(8/100))
        
    elif(bebida == "no"):
        costoBebida = 0
        precioTotal = menu + costoBebida
        precioIVA = precioTotal + (precioTotal*(8/100))
    else:
        print("Dato invalido")
        continue
    
    print(f"El precio a pagar con iva es {precioIVA}")
    break