def cargar_numero():
    numeros = []


    while True:
        cantidad = int(input("ingresar la cantidad de veces que deseas ingresar: "))
        if cantidad:
            break
        elif cantidad == 0:
            print("hasta luego")
            break
    for i in  range(cantidad):
        while True:
            x = int(input("ingresar eje x: "))
            if x:
                break
            elif x == 0:
                print("ingresar numero del eje x: ")
        while True:
            y = int(input("ingresar el eje y: "))
            if y:
                break
            elif y == 0:
                print("ingresar el numero de y: ")
        
        numero = {
                "x":x,
                "y":y
        }

        numeros.append(numero)

    return numeros

def calcular(numeros):

    for est in numeros:
        if est["x"] > 0 and est["y"] > 0:
            print("pertenece primer cuadrante")
        elif est["x"] < 0 and est["y"] < 0:
            print("pertenece al tercer cuadrante")
        elif est["x"] < 0 and est["y"] > 0:
            print("pertenece al segundo cuadrante")
        else:
            print("pertenece cuarto cuadrante")


    return numeros

if __name__=="__main__":
    numeros = cargar_numero()
    x = calcular(numeros)