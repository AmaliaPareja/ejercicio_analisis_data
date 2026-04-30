import pandas as pd
#Transformar una lista en serie de pandas
carros = ['Chevrolet','Mazda','Kia','Renault']
serie_carros = pd.Series(carros)
print(serie_carros)

#Acceder a los elementos de una serie
productos=['Lentejas','Arroz','Frijol','Papa','Yuca']
serie_productos=pd.Series(productos)
inicial=serie_productos[0]
final=serie_productos[4]
print('El producto inicial es ',inicial,'El producto final es ',final)

import pandas as pd
lista_asignaturas = ["mate", 'fisica', "Program", "Biologia", "Quimica"]
lista_indices = ["A", "B", "C", "D", "E"]
serie_asignaturas = pd.Series(index= lista_asignaturas, data= lista_indices)
print(serie_asignaturas)

#otro ejercicio
import pandas as pd
lista_valores = [120, 150, 90, 200]
lista_indices = ("Sem 1", "Sem2", "Sem3",'Sem4')
series_data =pd.Series(lista_valores, lista_indices)
print(series_data)
#Ventas Totales
ventas_totales = series_data.sum()
print("ventas_totales", ventas_totales)

#PROMEDIO DE VENTAS
prom_ventas = int(series_data.mean())
print("promedio ventas:", prom_ventas)

#MAYOR Y MENOR VENTA
mayor_venta = series_data.max()
menor_venta = series_data.min()
print("Mayor venta:", mayor_venta, "| Menor venta: ",menor_venta)

#Semanas con mayor y menor venta
Semana_mayor = series_data.idxmax()
Semana_menor = series_data.idxmax()
print("Semana mayor venta:", Semana_mayor, "| Semana menor venta: ",Semana_menor)

serie_aumentada = (series_data * 1.1).astype(int)
print("Serie aumentada")
print(serie_aumentada)

#dataframes
import pandas as pd
data = {
    "Nombre" : ["Ana", "Luis", "Carlos"],
    "Edad": [25, 30, 28],
    "Ciudad": ["Bogota", "Medellin", "Cali"]
}
df_data = pd.DataFrame(data)
print('---------')
print(df_data)



    






