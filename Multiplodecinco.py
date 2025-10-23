while True:
    entrada = input("Ingresa un número: ")
    numero = int(entrada)
    if numero % 5 == 0:
        print("Es múltiplo de 5.")
    elif numero % 5 != 0:
        print("No es múltiplo de 5.")
