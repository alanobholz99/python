import json
import os
from collections import Counter

def leer_ventas(archivo = "ventas.json"):
    if not os.path.exists(archivo):
        return []
    if os.path.getsize(archivo) == 0:
        return []
    with open(archivo, "r", encoding="utf-8") as f:
        ventas = json.load(f)
        return ventas
    
    
def guardar_ventas(ventas, archivo="ventas.json"):
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(ventas, f, indent=4, ensure_ascii=False)
    

def cargar_ventas(ventas):
    while True:
        try:
            cantidad = int(input("ingresar la cantidad de productos: "))
            if cantidad > 0:
                break
        except ValueError:
            print("ingresar la cantidad: ")

    for _ in range(cantidad):
        while True:
            try:
                producto = input("ingresar nombre: ")
                if producto:
                    break
                else:
                    print("ingresar nombre: ")
            except ValueError:
                print("ingresar nombre: ")
        while True:
            try:
                stock = int(input("ingresar la cantidad: "))
                if stock > 0:
                    break
                else:
                    print("ingresar cantidad: ")
            except ValueError:
                print("ingresar la cantidad: ")
        while True:
            try:
                precio = float(input("ingresar el precio: "))
                if precio > 0:
                    break
                else:
                    print("ingresar precio: ")
            except ValueError:
                print("ingresar precio: ")
        
        existe = False
        for p in ventas:
            if p["producto"] == producto:
                p["stock"] += stock
                existe = True
                break
        
        if not existe:

            ventas.append({
            "producto": producto,
            "stock": stock,
            "precio": precio
            })   
    return ventas
            
    
    

def estadicticas_ventas(ventas):
    if not ventas:
        print("no hay cargadas")
        return None
    
    
    total = 0
    for i in ventas:
        total += i["stock"] * i["precio"]

    venta_maxima = max(ventas, key=lambda i: i["precio"] * i["stock"])  
    venta_minima = min (ventas, key=lambda i: i["precio"] * i["stock"])


    promedio = 0
    promedio = total / len(ventas)

    product_distinto = Counter(p["producto"] for p in ventas)


    resultado = {
        "total" : total,
        "venta_maxima": venta_maxima,
        "venta_minima": venta_minima,
        "promedio": promedio,
        "product_distinto": product_distinto
    }

    return resultado


if __name__=="__main__":
    ventas = leer_ventas("ventas.json")
    cargar_ventas(ventas)
    guardar_ventas(ventas)

    x = estadicticas_ventas(ventas)
    if x:
        print("\n_____resultado_________")
        print("total de ventas: ", x["total"])
        print("venta maxima: ", x["venta_maxima"])
        print("venta minima: ", x["venta_minima"])
        print("promediod: ", x["promedio"])
        print("diferentes productos: ", x["product_distinto"])