while True:
    numero = int(input("Ingrese un número: "))
    if numero == 0:
        print("Programa finalizado.")
        break
    if numero % 2 == 0:
        print("El número es par\n")
    elif numero % 2 != 0:
        print("El número es impar.")
