def entrada():
    while True:
    
        numero = input("ingresar un numerto de 10 digitos: ")
        if not numero.isdigit() or len(numero) != 10:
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

        total = (impar * 3) + par

        
        
        terminar = input("si desea terminar pone: si")
        if terminar == "si":
            print(total)
            break
        else:
            print("vuelve a ingresar")

if __name__ == "__main__":
    entrada()
        
