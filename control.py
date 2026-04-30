nota = float(input("Ingrese su nota: "))

if nota > 10:
    print("Nota erronea")
elif nota >= 9:
    print("Excelente")
elif nota >= 8:
    print("Sobresaliente")
elif nota >= 6:
    print("Aceptable")
elif nota >= 0:
    print("Insuficiente")
else: 
    print("nota erronea")