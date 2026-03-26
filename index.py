
def obtener_estudiantes():
    estudiantes = []

    cantidad = int(input("ingrese la cantidad de estudiantes: "))

    for i in range(cantidad):
        nombre = input("nombre: ")
        apellido = input("apellido: ")
        edad  = input("edad: ")


        estudiante = {
            "nombre" : nombre,
            "apellido" : apellido,
            "edad" : edad
}
    

        estudiantes.append(estudiante)

    return estudiantes

def borrar_estudiante(estudiantes):
    num = int(input("selecciona cual desea borrar: "))
    if 1 <= num <= len(estudiantes):
        delete = estudiantes.pop(num -1)
        print(f"el usuario eliminado es {delete}")
    return estudiantes

def mostrar(estudiantes):
    for i,est in enumerate(estudiantes, start=1):
        print(f"{i}.\n{est['nombre: ']} \n{est['apellido: ']} \n{est['edad: ']}")


    return estudiantes 
def principal():
    estudiantes = []
    
    seguir = "s"

    while seguir == "s":
        print("\n====MENU=====")
        print("1-Cargar estudiantes")
        print("2-borrar")
        print("3-Mostrar")
        print("4-salir")


        opcion = input("elije una opcion: ")


        if opcion == "1":
            nuevo = obtener_estudiantes()
            estudiantes.extend(nuevo)
        elif opcion == "2":
            borrar_estudiante(estudiantes)
        elif opcion == "3":
            mostrar(estudiantes)
        elif opcion == "4":
            print("hasta luego")
            seguir = input("ingresar s/n: ")






if __name__ == "__main__":
    principal()