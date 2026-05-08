def carga():
    vector1 = []

    
    for i in range(4):
        valor = None
        while  valor is None:
            try:
                cantidad = int(input("ingresar los 4 digitos: "))
                if cantidad > 0:
                    valor = cantidad
                else:
                    print("porfavor ingresar")
            except ValueError:
                print("ingresar dato: ")
        vector1.append(cantidad)
    return vector1



def carga2():
    vector2 = []

    for i in range(4):
        rt = None
        while rt is None:
            try:
                numero = int(input("ingresar los 4 numeros"))
                if numero > 0:
                    rt = numero
                else:
                    print("ingresar los numeros: ")
            except ValueError:
                print("ingresar los numeros: ")
        vector2.append(numero)
    return vector2


def calcular(vector1, vector2):
    resultado = []
    suma = 0
    for i in range(len(vector1)):
        suma = vector1[i] + vector2[i]
        resultado.append(suma)
        
    return resultado



if __name__=="__main__":
    vector1 = carga()
    vector2 = carga2()
    print(calcular(vector1, vector2))
    

    