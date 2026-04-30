personas = {
    "Nombre" : ["Jonier", "Ana", "Luis", "Sofia", "Juan", "Alfredo"],
    "Edad" : [32, 30, 25, 40, 20, 36],
    "Profesion":["Ing", "Admin", "Cont", "Med", "Arg", "Ing"],
    "Ciudad": ["Bogota", "funza", "Mosquera", "Manizales", "Pereira", "Medellin"],
 }

for i in range(len(personas["Nombre"])):
    print(personas["Nombre"][i], personas["Edad"][i], personas["Profesion"][i], personas["Ciudad"][i])