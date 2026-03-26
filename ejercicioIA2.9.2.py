from collections import Counter
def cargar_productos():
    productos = []



    while True:
        try:
            cantidad = int(input("ingresa la cantidad de productos: "))

            if cantidad:
                break
            else:
                print("ingresa la cantidad: ")
        except ValueError:
            print("ingrese la cantridad: ")

    for i in range(cantidad):
        while True:
            try:
                nombre = input("ingresar nombre del producto: ").lower()
                if nombre:
                    break
                else:
                    print("ingresar nombre")
            except ValueError:
                print("ingresar producto")
        while True:
            
            try:
                stock = int(input("ingresar cantidad: "))
                if stock > 0:
                    break
                else:
                    print("ingresar cantidad: ")
            except ValueError:
                print("ingresar cantidad: ")
        while True:
            
            try:
                precio = int(input("ingresar precio: "))
                if precio > 0:
                    break
                else:
                    print("ingresar precio: ")
            except ValueError:
                print("ingresar precio: ")
        
        existe = False
        for i in productos:
            if i["nombre"] == nombre:
                i["stock"] += stock
                existe = True
                break



        if not existe:

            producto = {
            "nombre":nombre,
            "stock": stock,
            "precio":precio
            }

            productos.append(producto)

    return productos


def estadistica_cargart(productos):

    

    total = 0
    for est in productos:
        total += est["precio"] * est["stock"]

    cantmax =  max(productos, key=lambda est: est["stock"] * est["precio"])
    cantmin = min(productos, key=lambda est: est["stock"] * est["precio"])

    promedio = 0
    promedio = total / len(productos)

    tipos = Counter(est["nombre"] for est in productos)

    resultado = {
        "total": total,
        "cantmax": cantmax,
        "cantmin": cantmin,
        "promedio": promedio,
        "tipos": tipos
    }

    return resultado



if __name__=="__main__":
    productos = cargar_productos()
    x = estadistica_cargart(productos)

    print("\n _____Resultado_____ ")
    print("cantidad total", x["total"])
    print("venta de mayor valor", x["cantmax"])
    print("venta minima", x["cantmin"])
    print("promedio", x["promedio"])
    print("puestos", x["tipos"])