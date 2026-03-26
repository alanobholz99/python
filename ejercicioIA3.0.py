import  json
from collections import Counter


def cargar_productos():

    productos = [

    ]

    while True:
        cantidad = int(input("ingresa la cantidad: "))
        if cantidad:
            break
        else:
            print("ingresar cantidad: ")

    for i in range(cantidad):
        while True:
            try:
                nombre = input("ingresar el nombre: ")
                if nombre:
                    break
                else:
                    print("ingresar nombre: ")
            except ValueError:
                print("ingresar nombre: ")
        while True:
            try:
                categoria = input("ingresar categoria: ")
                if categoria:
                    break
                else:
                    print("ingresar categoria: ")
            except ValueError:
                print("ingresar categoria: ")
        while True:
            try:
                precio = int(input("ingresar el precio: "))
                if precio:
                    break
                else:
                    print("ingresar precio: ")
            except ValueError:
                print("ingresar precio: ")
        while True:
            try:
                stock = int(input("ingresdar stock: "))
                if stock:
                    break
                else:
                    print("ingresar stock: ")
            except ValueError:
                print("ingresar stock: ")


        producto = {
        "nombre":nombre,
        "categoria":categoria,
        "precio": precio,
        "stock":stock
        }   


        productos.append(producto)


    return productos

def guardar_json(productos, )