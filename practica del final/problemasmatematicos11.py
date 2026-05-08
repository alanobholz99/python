import os
import json

def leer(archivo="numros.json"):
    if not os.path.exists(archivo):
        return[]
    
    if os.path.getsize(archivo) == 0:
        return[]
    

    with open(archivo, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar(numeros, archivo = "numeros.json"):
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(numeros,f,  indent=4, ensure_ascii=False)



def primer(numero):
    total = 0
    par = 0
    impar = 0
    for i in range(12):
        digito = int(numero[i])
        if (1 + i) % 2 == 1:
            impar += digito
        else:
            par += digito
    
    total = par * 3
    ultimo = total + impar

    return ultimo




def comparacion(numero):

    dv = int(numero[12])

    if primer(numero) == dv:
        
        return True
    else:
        
        return False

    

def main():
    numeros = leer()

    while True:
        cantidad = int(input("ingresa la cantidad que quires ingresar: "))
        for i in range(cantidad):
            while True:
                numero = input("ingresar un numero de 13 digitos: ").lower()
                if numero.isdigit() or len(numero) == 13:
                    numeros.append(numero)
                    break

        correcto = 0
        incorrecto = 0
        for i in numeros:
            if comparacion(i):
                print("correcto")
            else:
                print("incorrecto")
        guardar(numeros)

def menu():

    print("n\_____Menu_________")
    print("1_ cargar datos")
    print("2_mostrar")
    print("3_guardar y salir")


    opcion = input("ingrese la opcion que quiere: ")

    if opcion == "1":
        numeros = leer()
        main(numeros)
    elif opcion == "2":
        x = main(numeros)
        print(x)
    elif opcion == "3":
        numeros = guardar()
        print("guardado")






if __name__=="__main__":
    menu()

