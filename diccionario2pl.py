articulos = []
precios = []
while True:
    articulo = input("ingrese el articulo: ")
    if articulo == "FIN":
        break
    articulos.append(articulo)
    precios.append(input("ingrese el precio: "))

cesta={
    "Articulos": articulos,
    "Precios": precios
}

print(cesta)  