def carga_alturas():
    alturas = []
    for i in range(5):
        while  True:
            alt = float(input("ingresar altura de las personas: "))
            if alt:
                break
            else:
                print("error")
    alturas.append(alt)
    return alturas

def calcular(alturas):
    total = 0
    for i in alturas:
        total += i
    promedio = 5 / total
    
    print(promedio)
    
if __name__=="__main__":
    alturas = carga_alturas()
    calcular(alturas)