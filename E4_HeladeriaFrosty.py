print("Heladería “Frosty” ")

print("--------Sabores--------")
print("chocolate - $4000")
print("vainilla - $3500")
print("topping - $1000")

precio = 0
precioAdd = 0

while True:
    sabor = input("Ingrese el sabor del helado: ").lower()
    
    if (sabor == "chocolate" or sabor == "vainilla"):
        if(sabor == "chocolate"):
            precio = 4000
        else:
            precio = 3500
        
        topping = input("Desea agregar un topping (s/n)").lower()
        if(topping == "s"):
            precioAdd += 1000
        break
    else:
        print("Ingrese un helado disponible")
        continue

total = precio + precioAdd

print(f"Su sabor de helado es {sabor}, el precio total a pagar es: ${total}")