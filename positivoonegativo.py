while True:
    numero = float(input("Ingrese un número: "))
    if numero > 0:
        print("El número es positivo.\n")
    elif numero < 0:
        print("El número es negativo.\n")
    else:
        print("El número es cero.\n")
        break 