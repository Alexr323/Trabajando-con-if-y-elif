while True:
    temp = float(input("Ingresa la temperatura en °C: "))

    if temp < 0:
        print("Hace mucho frío.")
    elif 0 <= temp <= 20:
        print("Clima fresco.")
    elif 21 <= temp <= 30:
        print("Clima agradable.")
    else:
        print("Hace mucho calor.")
