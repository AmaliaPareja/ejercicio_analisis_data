notas = [4, 3, 2.8, 4.8, 1]

def calcular_promedio(notas):
    sumatoria = 0
    for nota in notas:
        sumatoria += nota
    promedio = sumatoria/len(notas)
    return promedio

def calcular_nota_maxima(notas):
    nota_max = notas[0]
    for i in range (len(notas)):
        if notas[i] > nota_max:
            nota_max = notas[i]
    return nota_max

def calcular_nota_minima(notas):
    nota_min = notas[0]
    for nota in notas:
        if nota < nota_min:
            nota_min = nota
    return nota_min  

def clasificar_nota(notas):
    notas-clasificacion = []
    for i in range(len(notas)):
        if notas[i] >= 4.5:
            notas_clasificacion.append("Excelente")
        elif notas[i] >= 4:
            notas_clasificacion.append("Sobresaliente")
        elif notas[i] >= 3:
             notas_clasificacion.append("Aceptable")
        else:
            notas[i] 
            notas_clasificacion.append("Insuficiente")
    return notas_clasificacion       


promedio = calcular_promedio(notas)
print("Promedio de notas:", promedio)
nota_max = calcular_nota_maxima(notas)
print("La nota maxima es", nota_max)
nota_min = calcular_nota_minima(notas)
print("La nota minima es", nota_min)
notas_clasificacion = clasificar_nota(notas)
print("Clasificacion de notas:",notas_clasificacion)