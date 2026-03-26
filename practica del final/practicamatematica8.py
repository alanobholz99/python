def entrada():
    while True:
        numero  = input("ingresa un digito de 13 digitos: ")

        if not numero.isdigit() or len(numero) != 13:
            continue

        
        par = 0
        impar = 0
        
        for i in range(12):
            digito = int(numero[i])
            if  (i + 1) % 2 == 1:
                impar += digito
            else:
                par += digito
        total = (par * 3) + impar
        dv = (10 - (total % 10)) % 10

        ultimo = int(numero[12])

        if dv == ultimo:
            print("correcto")
            
        else:
            print("incorrecto")



if __name__=="__main__":
    entrada() 