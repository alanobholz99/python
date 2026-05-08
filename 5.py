def cargar_edades ():
    estudiantes=[]
    
    for i in range(5):
        while True:
            try:
                altura = float(input("ingresar la altura de 5 personas: "))
                if altura:
                    break
                else:
                    print("error!")
            except ValueError:
                print("ingresar las alturas: ")
        estudiantes.append(altura)

    return estudiantes

def calcular(estudiantes):

    promedio = sum(estudiantes) / 5
    print(promedio)
    return promedio

def comparar(promedio):
    menores = 0
    mayores = 0

    for i in range(len(estudiantes)):
        if promedio > estudiantes[i]:
            menores += 1
            print("los menores del promedio",  estudiantes[i])
            print(menores)
        elif promedio < estudiantes[i]:
            mayores += 1
            print("los mayores del promedio", estudiantes[i])
            print(mayores)
        else:
            print("iguales", estudiantes[i])


if __name__=="__main__":
    estudiantes = cargar_edades()
    promedio = calcular(estudiantes)
    comparar(promedio)




   # maximo = max(estudiantes, key=lambda i:i)
    # print("la altura maxima es " ,maximo)
    # minimo = min(estudiantes, key=lambda i:i)
    # print("la altura minima es", minimo)