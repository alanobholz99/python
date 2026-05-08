import json
from collections import Counter

def leer_clientes(archivo="clientes.json" ):
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            clientes = json.load(f)
            return clientes
    except FileNotFoundError:
        return[]

def guardar_clientes(clientes, archivo="clientes.json"):
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(clientes, f, indent=4, ensure_ascii=False)
    return clientes

def cargar_clientes(clientes):
    

    while True:
        cantidad = int(input("ingresar la cantidad de clientes: "))
        if cantidad > 0:
            break
        else:
            print("ingrese la cantidad de clientes: ")
    for i in range(cantidad):
        while True:
            try:
                nombre = input("ingresar nombre: ")
                if nombre:
                    break
                else:
                    print("ingresar nombre: ")
            except ValueError:
                print("ingresar nombre: ")
        while True:
            try:
                edad = int(input("ingresar edad: "))
                if edad > 0:
                    break
                else:
                    print("ingresar edad: ")
            except ValueError:
                print("ingresar edad: ")

        while True:
            try:
                gasto = float(input("ingresar gasto: "))
                if gasto > 0:
                    break
                else:
                    print("ingresar gasto: ")
            except ValueError:
                print("ingrear gasto :")

        existe = False
        for p in clientes:
            if p["nombre"] == nombre:
                p["gasto"] += gasto
                existe = True
                break
        if not existe: 

            cliente = {
                "nombre": nombre,
                "edad":edad,
                "gasto":gasto
            }

            clientes.append(cliente)


    return clientes

def estadisticas_clientes(clientes):

    total = 0
    for est in clientes:
        total +=  est["gasto"]
        
        
    
    maximo = max(clientes, key=lambda est: est["gasto"])

    minimo = min(clientes, key=lambda est: est["gasto"])


    promedio = 0
    promedio = total / len(clientes)

    resultado = {
        "total": total,
        "maximo": maximo,
        "minimo": minimo,
        "promedio": promedio
    }

    return resultado



if __name__=="__main__":
    clientes = leer_clientes()
    cargar_clientes(clientes)
    guardar_clientes(clientes)
    
    x = estadisticas_clientes(clientes)

    print("\n_____resultado________")
    print("total gasto", x["total"])
    print("maximo", x["maximo"])
    print("minimo", x["minimo"])
    print("promedio", x["promedio"])

