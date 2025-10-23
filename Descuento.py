while True:
    entrada = input("Ingresa tu edad: ")
    edad = int(entrada)
    if edad > 60:
        print("Tienes descuento del 50%.")
    elif edad <= 60:
        print("No tienes descuento.")
