nombre = ["Jonier","Ana","Maria", "Javier",]
profesiones = ["Ing.Electronico", "Abogado","Medico", "Ing. mecanico"]

tamano = len(nombre)
iterar = 0
while iterar < tamano:
    print(nombre[iterar], profesiones[iterar])
    iterar += 1

print("---------")
for i in range(tamano):
    print(nombre[i], profesiones[i])