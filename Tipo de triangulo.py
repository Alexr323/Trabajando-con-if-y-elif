while True:
    a = float(input("Ingresa la primera longitud: "))
    b = float(input("Ingresa la segunda longitud: "))
    c = float(input("Ingresa la tercera longitud: "))
    if a + b > c and a + c > b and b + c > a:
        if a == b == c:
            print("Triángulo equilátero.")
        elif a == b or a == c or b == c:
            print("Triángulo isósceles.")
        else:
            print("Triángulo escaleno.")
    else:
        print("No se puede formar un triángulo.")
