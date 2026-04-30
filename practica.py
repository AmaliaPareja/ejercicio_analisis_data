user = "Amy"
password = "123"

user_ingresado = input("ingrese su usuario")
password_ingresado = input("Ingrese su contrasena")

if user_ingresado == user:
    if password_ingresado == password:
        print("Accesso concedido")
    else:
        print("Accesso denegado")


    


