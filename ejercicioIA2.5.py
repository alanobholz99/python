def cargar_ventas():
    ventas = []


    while True:
        cantidad = int(input("Ingresa la cantidad de productos: "))
        if cantidad:
            break
        else:
            print("Porfavor ingrese la cantidad: ")

    for i in range(cantidad):

        while True:
            try:
                producto = input("Ingresa el producto: ")
                if producto:
                    break
                else:
                    print("ingrese el producto: ")
            except ValueError:
                print("Ingresar si o si el nombre del producto: ")

        while True:
            try:
                cantidad_productos = int(input("Ingrese la cantidad: "))
                if cantidad_productos > 0:
                    break
                else:
                    print("ingrese la cantidad: ")
            except ValueError:
                print("ingrese la cantidad: ")

        while True:
            try:
                precio_unitario = float(input("ingrese precio unitario "))
                if precio_unitario > 0:
                    break
                else:
                    print("Ingrese el precio unitario")

            except ValueError:
                print("Ingrese el precio unitario")
        
        
            
        venta = {
                "producto":producto,
                "cantidad_productos": cantidad_productos,
                "precio_unitario":precio_unitario
            }

        ventas.append(venta)

    return ventas


def calcular_estadisticas(ventas):

    total_ventas = 0
    for est in ventas:
        total_ventas += est["cantidad_productos"] * est["precio_unitario"] 
        
    
    venta_mas_cara = max(ventas, key=lambda est: est["precio_unitario"])

    venta_mas_barata = min(ventas, key=lambda est: est["precio_unitario"])

    promedio_ventas = 0
    for est in ventas:
        promedio_ventas += est["precio_unitario"]  
    promedio_ventas = promedio_ventas /  len(ventas) 

    cantidad_tota_productos = 0
    for est in ventas:
        cantidad_tota_productos += est["cantidad_productos"]
        
    



    resultado = {
        "total_ventas":total_ventas,
        "venta_mas_cara": venta_mas_cara,
        "venta_mas_barata":venta_mas_barata,
        "promedio_ventas":promedio_ventas,
        "cantidad_tota_productos":cantidad_tota_productos
    }    

    return resultado



if __name__=="__main__":
    ventas = cargar_ventas()
    estat = calcular_estadisticas(ventas)

    print("\n____resultado_____")
    print("total facturado: ", estat["total_ventas"])
    print("venta mas cara: ", estat["venta_mas_cara"])
    print("venta mas barata: ", estat["venta_mas_barata"])
    print("promedio de ventas: ", estat["promedio_ventas"])
    print("cantidad total de productos", estat["cantidad_tota_productos"])