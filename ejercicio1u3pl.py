Asignaturas =["Matemáticas", "Física", "Química", "Historia", "Lenguaje", "Programación"]
notas = []

for i in range(len(Asignaturas)):
    notas.append(float(input("Ingresa la nota: " + Asignaturas[i]+": ")))

print("--------------")
for i in range(len(notas)):
    print(Asignaturas[i], notas[i])