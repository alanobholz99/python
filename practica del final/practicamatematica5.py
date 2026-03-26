def entrada():
    numero = input("ingrese un numero de 8 digitos: ")

    if not numero.isdigit() or len(numero) != 8:
        return
    
    impar = 0
    par = 0
    for i in range(len(numero)):
        digito = int(numero[i])
        if (i + 1) % 2 == 1:
            impar += digito
        else:
            par += digito


    print(impar)
    print(par)

if __name__=="__main__":
    entrada()       
