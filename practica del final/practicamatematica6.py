def entrada():
    numero = input("ingrese un numnero de 10 digitos: ")

    if not numero.isdigit() or len(numero) != 10:
        
        return
    

    impar = 0
    par = 0

    for i in range(len(numero)):
        digito = int(numero[i])
        if (i + 1) % 2 == 1:
            impar += digito
        else:
            par += digito
    
    total = (impar * 3) + par

    print(total)

if __name__=="__main__":
    entrada()
    
