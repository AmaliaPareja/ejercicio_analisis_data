L1 = float(input("Ingrese primer lado: "))
L2 = float(input("Ingrese segundo lado: "))
L3 = float(input("Ingrese tercer lado: "))

if L1 == L2 and L2 == L3:
    print("Equilatero")
elif L1 or L2 == L3 or L1 == L3:
    print("Isosceles")
else:
    print("Escaleno")