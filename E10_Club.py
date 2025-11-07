print("Club “Noche Estelar”\n")

edad = int(input("Ingresa tu edad: "))
documento  = input("Tiene documento (si/no): ").lower()

if (edad >= 18):
    if(documento == "si"):
        print("Puede Ingresar")
    else:
        print("Debe presentar documento")
else:
    print("Entrada denegada")