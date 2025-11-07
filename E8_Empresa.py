print("Empresa “TecnoPlus”")

notaLogi= 0
notaTec = 0
notaFinal = 0

while True:
    notaTec = float(input("Ingresa la nota de la prueba tecnica: "))
    notaLogi = float(input("Ingresa la nota de la prueba logica: "))
    
    if (notaTec>= 0.0 and notaTec <= 5.0) and (notaLogi>= 0.0 and notaLogi <= 5.0):
        
        notaFinal = (notaTec * 0.7) + (notaLogi * 0.3)
        
        if(notaFinal >= 3):
            print("Aprobado")
        elif(2 <= notaFinal < 3):
            print("Revisión")
        elif(notaFinal < 2):
            print("Reprobado")
        
        break
    else:
        print("Las notas estan fuera de rango, ingreselas en el rango que es")
        continue