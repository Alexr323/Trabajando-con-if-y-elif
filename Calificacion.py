while True:
    entrada = input("Ingresa la calificación") 
    calificacion = int(entrada)
    if calificacion >= 60:
        print("Aprobaste.")
    elif calificacion < 60:
        print("Reprobaste.")
