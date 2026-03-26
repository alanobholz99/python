from collections import Counter
def cargar_productos():
    productos = []

    while True:
        cantidad = int(input("ingresar cantidad de productos a cargar: "))
        if cantidad:
            break
        else:
            print("ingrese cantidad de productos: ")

    for i in range(cantidad):
        while True:
            try:
                nombre = input("ingresa los nombres de los productos: ")
                if nombre:
                    break
                else:
                    print("ingresa los nombres de los productos: ")
            except ValueError:
                print("Ingrese los nombres de los productos: ")
        while True:
            try:
                categoria = input("ingresa la categoria: ")
                if categoria:
                    break
                else:
                    print("ingresa la categoria: ")
            except ValueError:
                print("Ingrese la categoria: ")
        while True:
            try:
                precio = float(input("ingresa el precio: "))
                if precio > 0:
                    break
                else:
                    print("ingresa el precio: ")
            except ValueError:
                print("Ingrese el precio: ")
        while True:
            try:
                stock = int(input("ingresa el stock: "))
                if stock >= 0:
                    break
                else:
                    print("ingresa el stock: ")
            except ValueError:
                print("Ingrese el stock: ")

        producto = {
            "nombre":nombre,
            "categoria": categoria,
            "precio": precio,
            "stock":stock
        }
        
        
        productos.append(producto)
        

    return productos



def calcular_estadisticas(productos):

    total = 0
    for est in productos:
        total += est["precio"] * est["stock"]

    mayor_precio = max(productos,  key=lambda est : est["precio"])
    menor_precio = min(productos,  key=lambda est : est["precio"])

    promedio = 0
    promedio = total / len(productos)

    cant = Counter(est["categoria"] for est in productos )

    todo = {
        "total":total,
        "mayor_precio":mayor_precio,
        "menor_precio":menor_precio,
        "promedio":promedio,
        "cant":cant
        
    }
    return todo

if __name__=="__main__":
    productos = cargar_productos()
    est = calcular_estadisticas(productos)

    print("\n______Resultado_______")
    print("total del iventario: ",est["total"])
    print("Productos con mayor precio: ",est["mayor_precio"])
    print("Producto con menor precio ", est["menor_precio"])
    print("Precio promedio: ", est["promedio"])
    print("cantidad de productos por categoria: ",est["cant"])