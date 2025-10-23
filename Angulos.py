while True:
    angulo = int(input("Ingresa el valor del ángulo en grados: "))

    if angulo < 90:
        print("Ángulo agudo.")
    elif angulo == 90:
        print("Ángulo recto.")
    elif 90 < angulo < 180:
        print("Ángulo obtuso.")
    elif angulo == 180:
        print("Ángulo llano.")
