size = float(input("Ingrese el tamano del tornillo"))

if 3 > size >= 1:
    print("Es pequeno")
elif size >= 3 and size < 5:
    print("Es mediano")
elif size >= 5 and size < 6.5:
    print("Es grande")
elif size >= 6.5 and size < 8.5:
    print("Es muy grande")
elif size >= 8.5:
    print("El tornillo es gigante")