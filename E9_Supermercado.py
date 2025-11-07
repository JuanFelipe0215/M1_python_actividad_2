print("Supermercado “AhorroMax”\n")

costoProducto = 2000
descuento = 0
total = 0


cantidad = int(input("Ingrese la cantidad de productos a comprar: "))

if (cantidad >= 30):
    descuento = (costoProducto * cantidad) *0.15
elif (cantidad >= 10):
    descuento  = (costoProducto * cantidad) *0.10
    

total = (costoProducto * cantidad) - descuento

if(total <=50000):
    total += 5000
else:
    total += 0

print(f"El valor total a pagar es de {total: .0f}")
