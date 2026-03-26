import os
import json
def leer_libros(archivo="libros.json"):
    if not os.path.exists(archivo):
        return []
    if os.path.getsize(archivo) == 0:
        return []
    
    with open(archivo, "r", encoding="utf-8") as f:
        return json.load(f)
    
def guardar_libros(libros, archivo="libros.json"):

    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(libros, f, indent=4, ensure_ascii=False)

def cargar_libros(libros):
    while True:
        cantidad = int(input("ingresa la cantidad de libros a ingresar: "))
        if cantidad:
            break
        else:
            print("ingresar cantidad")
    for i in range(cantidad):

        while True:
            try:
                titulo = input("ingresar el nombre del libro: ")
                if titulo:
                    break
                else:
                    print("ingresar el nombre del libro")
            except ValueError:
                print("ingresa el nombre del libro: ")

        while True:
            try:
                autor = input("ingresar el nombre del autor: ")
                if autor:
                    break
                else:
                    print("ingresar el nombre del autor: ")
            except ValueError:
                print("ingresa el nombre del autor: ")

        while True:
            try:
                copias = int(input("ingresa la cantidad de copias"))
                if copias > 0:
                    break
                else:
                    print("ingresa la cantidad de copias: ")
            except ValueError:
                print("debe ingresar la cantidad de copias maoy a a 0: ")

        while True:
            try:
                precio = int(input("ingresar el valor del libro: "))
                if precio > 0:
                    break
                else:
                    print("ingresar el valor del libro: ")
            except ValueError:
                print("debe ingresar el valor del precio mayor a cero: ")

        existe = False
        for i in libros:
            if i["titulo"] == titulo:
                i["copias"] += copias
                existe = True
                break

        if not existe:

            libro={
                "titulo": titulo,
                "autor": autor,
                "precio": precio,
                "copias": copias
            }

            libros.append(libro)

    return libros


def estadisticas_biblioteca(libros):

    total_inventario = 0
    for est in libros:
        total_inventario = est["copias"] * est["precio"]

    libro_mas_caro = max(libros, key=lambda est: est["precio"])

    libro_mas_copias = max(libros, key=lambda est: est["copias"])

    total_libros =  len(libros)

    resultado = {
        "total_inventario": total_inventario,
        "libro_mas_caro" : libro_mas_caro,
        "libro_mas_copias" : libro_mas_copias,
        "total_libros" : total_libros
    }

    return resultado

def buscar_libro(libros):
    if not libros:
        print("no se encontró ningun libros")
        return
    
    buscar = input("ingresa el nombre de lo que queres buscar: ").lower()
    for i in libros:
        if i["titulo"] == buscar:
            print(i)
            return
        


def eliminar_libro(libros):

    if not libros:
        print("no hay libro para borrar")
        return
    

    nombre = input("ingrese nombre del autor a eliminar: ").lower()
    for i, est in enumerate(libros):
        if est["titulo"] == nombre:
            print("libro enontrado")
            print(est)

        confirmar = input("ingrese si desea confirmar la eliminacion: ").lower()
            
        if confirmar == "si":
            libros.pop(i)
            print("libro eliminado")
        else:
            print("libro no eliminado")
            return
        
def vender_libro(libros):
    if not libros:
        print("no se encontaroon libros que se vendieron")
        return
    vendido = input("ingresa el libroq ue se vendió")
    
    for est in (libros):
        if est["titulo"] == vendido:
            est["copias"] -= 1
            print(est)
            return
def menu():
    libros = leer_libros()

    while True:
        print("\n_______Menu________ ")
        print("1-agregar libros")
        print("2-guardar libros")
        print("3-ver estadisticas")
        print("4-borrar libros")
        print("5- buscar")
        print("6-vendio")
        print("7- salir")

        elegir = int(input("elige la opcion que quieras"))
        if  elegir == 1:
            cargar_libros(libros)
        elif elegir == 2:
            guardar_libros(libros)
            print("\nresultado")
            print(libros)
        elif elegir == 3:
            x = estadisticas_biblioteca(libros)
            print(x)

        elif elegir == 4:
            eliminar_libro(libros)
        elif elegir ==  5:
            buscar_libro(libros)
        elif elegir == 6:
            vender_libro(libros)
        elif elegir == 7:
            print("hata luego")
            guardar_libros(libros)
            break


if __name__=="__main__":
    menu() 



    