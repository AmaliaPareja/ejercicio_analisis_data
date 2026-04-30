list_personas = [["Mazda", Rojo, "ss"],
                ["Andrea", 35, "Docente"],
                ["Johana", 37, "Ingeniera"],
                ["Pedro", 50, "Medico"],]

cant_filas = len(list_personas)
cant_col = len(list_personas[0])

for i in range(cant_filas):
    for j in range(cant_col):
        print(list_personas[i][j])
    print("-------------")
                
