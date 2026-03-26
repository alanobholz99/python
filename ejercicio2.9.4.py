# import json

# def leer_(archivo="ventas.json"):
#     try:
#         with open(archivo, "r", encoding="utf-8") as f:
#             ventas = json.load(f)
#             return ventas
#     except FileNotFoundError:
#         return[]
    
# def (ventas, archivo="ventas.json"):
#     with open(archivo, "w", encoding="utf-8") as f:
#         json.dump(ventas, f, indent=4,ensure_ascii= False )
    

# def cargar_ventas(ventas):

#     while True:
#         try:
#             cantidad = int(input("ingrese la cantidad de productos: "))
#             if cantidad:
#                 break
#             else:
#                 print("ingrese la cantidad: ")
#         except ValueError:
#             print("ingrese cantidad de productos: ")
#     for i in range(cantidad):

#         while True:
#             try:
#                 producto = input("ingrese el producto: ")
#                 if producto:
#                     break
#                 else:
#                     print("ingrese el producto: ")
#             except ValueError:
#                 print("ingrese el producto")
#         while True:
#             try:
#                 stock = int(input("ingresar cantidad: "))
#                 if stock > 0:
#                     break
#                 else:
#                     print("ingrese la cantidad: ")
#             except ValueError:
#                 print("introduce la cantidad")
#         while True:
#             try:
#                 precio_unitario = float(input("ingresa el precio unitario: "))
#                 if precio_unitario > 0:
#                     break
#                 else:
#                     print("ingresar precio: ")
#             except ValueError:
#                 print("ingresar precio: ")
            
#         existe = False
#         for i in ventas:
#             if i["producto"] == producto:
#                 i["stock"] += stock
#                 existe = True
#                 break
#         if not existe:
#             venta = {
#                     "producto": producto,
#                     "stock": stock,
#                     "precio_unitario": precio_unitario
#                 }

            
#             ventas.append(venta)
                    
#     return ventas
# def estadisticas_ventas(ventas):
    
#     total = 0
#     for i in ventas:
#         total += i["stock"] * i["precio_unitario"]

#     venta_maxima = max(ventas, key=lambda i: i["stock"] * i["precio_unitario"])
#     venta_minima = min(ventas, Key=lambda i: i["stock"] * i["precio_unitario"])

#     promedio = 0
#     promedio += total / len(ventas)

#     resultado = {
#         "total":total,
#         "venta_maxima": venta_maxima,
#         "venta_minima": venta_minima,
#         "promedio": promedio
#     }

#     return resultado

# if __name__=="__main__":
#     ventas = leer_ventas()
#     cargar_ventas(ventas)
#     guardar_ventas(ventas)

#     x = estadisticas_ventas(ventas)

#     print("\n_______resultado_______")
#     print("total de la venta: ", x["total"])
#     print("venta maxima: ", x["venta_maxima"])
#     print("venta minima: ", x["venta_minima"])
#     print("promedio: ", x["promedio"])