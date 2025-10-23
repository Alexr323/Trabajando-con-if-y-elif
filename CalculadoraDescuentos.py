while True:
    precio = float(input("Ingresa el precio del producto: "))

    if precio < 50:
        descuento = 0
    elif 50 <= precio <= 100:
        descuento = 0.05
    else:
        descuento = 0.10

    total = precio * (1 - descuento)
    print(f"Precio con descuento: {total}")
