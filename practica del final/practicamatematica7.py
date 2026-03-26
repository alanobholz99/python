def entrada():
    numero = input("ingresa nuymero de 12 digitos: ")

    if not numero.isdigit() or len(numero) != 12:
        return
    
    par = 0
    impar = 0

    for i in range(len(numero)):
        digito = int(numero[i])
        if (i + 1) % 2 == 1:
            impar += digito
        else:
            par += digito
    

    total = (par * 3) + impar

    dv = (10 - (total % 10)) % 10
    print(dv)
if __name__=="__main__":
    entrada() 
