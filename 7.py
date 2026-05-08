def vector():
    lista = []

    for i in range(8):
        while True:
            numeros = int(input("ingresar numero: "))
            if numeros:
                break
            else:
                print("error")
        
        lista.append(numeros)
        

    return lista

def calcula(lista):
    
    total = 0
    for i in lista:
        total += i
    print(total)

    return lista
    
    
def mayores(lista) :
    mayores_36 =[]
    mayores_50=[]
    for i in range(len(lista)):
        if 36 < lista[i] < 50:
            mayores_36.append (lista[i])
            print("los mayores de 36: ", lista[i])
        elif 50 < lista[i]:
            print("los mayores a 50", lista[i])

    return mayores_36 , mayores_50

if __name__=="__main__":
    lista = vector()
    calcula(lista)
    mayores_36 , mayores_50 = mayores(lista)