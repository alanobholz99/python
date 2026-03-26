def entrada():
    numero = input("ingrese un numero de 8 digitos: ")

    if not numero.isdigit() or len(numero) != 8:
        return
    
    total = 0
    for i in range(7):
        digito = int(numero[i])
        total += digito
    
    
    ultimo = numero[7]

    print(total)
    print(ultimo)

    

if __name__=="__main__":
    entrada()