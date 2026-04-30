notas = [
    ["Ana" 4, 3.8, 3.9],
    ["Jonier" 4.8, 4.8, 5],
    ["Luz" 3.5, 3.8, 3],
    ["Javier" 2.5, 3.8, 2]
]

sumatoria_salon = 0
for fil in range(4):
    sumatoria_est = 0
    for col in range(1, 4):
        sumatoria_est = sumatoria_est + notas [fil][col]
        sumatoria_salon = sumatoria_salon + notas [fil][col]
    


        