while True:
    salario = float(input("Ingresa tu salario mensual: "))

    if salario < 10000:
        impuesto = 0
    elif 10000 <= salario <= 30000:
        impuesto = 0.10
    else:
        impuesto = 0.20

    monto_impuesto = salario * impuesto
    print(f"Impuesto a pagar: {monto_impuesto}")
