import json
import os

def leer(archivo="numeros.json"):
    if not os.path.exists (archivo):
        return[]
    if os.path.getsize(archivo) == 0:
        return[]
    with open(archivo, "r", encoding="utf-8" ) as f:
        return json.load(f)
def guardar(numeros, arhcivo="numeros.json"):
    with open(arhcivo,"w", encoding="utf-8") as f:
        json.dump(numeros,f , indent=4, ensure_ascii=False)

 


def calcula_dv(numero):
    
    
    par = 0
    impar = 0
    for i in range(12):
        digito = int(numero[i])
        if (i + 1) % 2 == 1:
            impar += digito
        else:
            par += digito
    
    total = (par * 3) + impar
    dv = (10 - (total % 10)) % 10
    return dv



def comparacion(numero):

    num = int(numero[12])
    if calcula_dv(numero) == num:
        
    
        return True
    else:
        return False

   


def main():
    

    
    numeros = leer()
    
    while True:
        
        cantidad = int(input("ingrese la cantidad  de codigos que quiera ingresar: "))
        for i in range(cantidad):
            while True:
                
                    numero = input("ingresar codigo de 13 digitos: ")
                    if numero.isdigit() and len(numero) == 13:
                        numeros.append(numero)
                        break
        correcto = 0
        incorrectos = 0
        porcentaje = 0
        for i in numeros:
            if comparacion(i):
                print(f"{i}, correcto")
                correcto += 1

            else:
                print(f"{i}, incorrecto")
                incorrectos += 1
        if len(numeros) > 0:
            porcentaje = (correcto / len(numeros)) * 100
        print(correcto, "corectos")
        print(incorrectos, "incorrectos")
        print(porcentaje, "porcentaje de correctos")
        guardar(numeros)
        seguir = input("ingresar si para seguir: ")
        if seguir == "si":
            print("puede seguir")
        else:
            break

        

if __name__=="__main__":
    main()
    


