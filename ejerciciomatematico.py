def calcular_dv(codigo):
    suma_impares = 0
    suma_pares = 0

    for i in range(12):
        digito = int(codigo[i])

        if i % 2 == 0:      # posiciones 1,3,5... (índices 0,2,4...)
            suma_impares += digito
        else:
            suma_pares += digito

    total = suma_impares + (suma_pares * 3)
    resto = total % 10
    dv = (10 - resto) % 10

    return dv


def main():
    codigo = input("Ingresá un código EAN-13: ")

    if not codigo.isdigit() or len(codigo) != 13:
        print("Error: debe ingresar exactamente 13 dígitos numéricos.")
        return

    dv_calculado = calcular_dv(codigo)
    dv_ingresado = int(codigo[12])

    print("Dígito verificador calculado:", dv_calculado)

    if dv_calculado == dv_ingresado:
        print("El código EAN-13 es CORRECTO.")
    else:
        print("El código EAN-13 es INCORRECTO.")


if __name__ == "__main__":
    main()
