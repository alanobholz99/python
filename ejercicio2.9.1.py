from collections import Counter
def cargar_productos():
    productos = []


    while True:
            cantidad = int(input("Ingresar la cantidad de productos: "))
            if cantidad:
                break
            else:
                print("ingresar la cantidad: ")
            
    for i in range(cantidad):

            
            
        while True: 
            try:
                nombre = input("Indicar nombre: ")
                if nombre:
                    break
                else:
                    print("Indicar nombre: ")
            except ValueError:
                print("Ingresar nombre: ")
        while True:
            try:
                precio = int(input("ingresar precio: "))
                if precio:
                    break
                else:
                    print("ingresar predcio: ")
            except ValueError:
                print("ingresar precio")
        while True:
            try:
                cantidad = int(input("ingresar cantidad: "))
                if cantidad:
                    break
                else:
                    print("ingresar cantidad: ")
            except ValueError:
                print("ingresra cantiadad")

        producto ={
                 "nombre":nombre,
                 "precio":precio,
                 "cantidad":cantidad
             }                   
            
        productos.append(producto)


    return productos

def estadisticas_productos(productos):

    cantotal = 0
    for est in productos:
        cantotal += est["cantidad"] * est["precio"]

    venta_mas_cara = max(productos, key=lambda est: est["precio"])
    venta_mas_barata = min(productos, key=lambda est: est["precio"])

    
    promedio_ventas = cantotal / len(productos)

    puesto = Counter(est["nombre"] for est in productos)


    resultado = {
        "cantotal":cantotal,
        "venta_mas_cara": venta_mas_cara,
        "venta_mas_barata": venta_mas_barata,
        "promedio_ventas": promedio_ventas,
        "puesto": puesto
    }




    return resultado




if __name__=="__main__":

    productos = cargar_productos()
    est = estadisticas_productos(productos)
    print("\n_______resultado_______")
    print("total", est["cantotal"])
    print("venta mas cara", est["venta_mas_cara"])
    print("venta mas barata", est["venta_mas_barata"])
    print("promedi", est["promedio_ventas"])
    print("puesto", est["puesto"])