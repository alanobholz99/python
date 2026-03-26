def entrada():
    while True:
        numero = input("ingrese numero de 12 digitos: ")
        if not numero.isdigit()  or len(numero) != 12:
            continue
        
        impar = 0
        par = 0
        total = 0
        for i in range(len(numero)):
            digito = int(numero[i])

            if (i + 1) % 2 == 1:
                impar += digito
            else:
                par += digito

        total = (par * 3) + impar

        dv = 0
        dv = (10 - (total % 10)) % 10
        print(dv)
        seguir = input("si dese cortar responda si de lo cointrario no: ")    
        if seguir == "si":
            
            
            break
        else:
            print("ingrese los 12 digitos")

if __name__== "__main__":
    entrada()


