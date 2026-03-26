def cargar_productos():
    productos = []

    while True:
        try:
            cantidad = int(input("ingresa la cantidad de productos: "))
            if cantidad:
                break
            else: 
                print("Ingresar un numero: ")
        except ValueError:
            print("debe ingresar un numero: ")

    for i in range(cantidad):

        while True:
            nombre = input("Ingresar nombre del producto: ")
            if nombre:
                break
            else:
                print("ingresar el producto: ")

        while True:
            try:
                precio = float(input("ingresar el precio: "))
                if precio:
                    break
                else:
                    print("ingresar el precio del producto: ")
            except ValueError:
                print("Ingresar uncar ter valido: ")

        while True:
            stock = int(input("ingresar el stock: "))
            if stock > 0:
                break
            else:
                print("ingresar el stock: ")



        producto = {
            "nombre":nombre,
            "precio": precio,
            "stock": stock
            }   


        productos.append(producto)
    
    return (productos)

if __name__=="__main__":
    nuevo = cargar_productos()
    print(nuevo)
