import json
import os


def leer_alumnos(archivo="alumnos.json"):
    if not os.path.exists(archivo):
        return[]
    if os.path.getsize(archivo) == 0:
        return[]
    
    with open(archivo, "r", encoding="utf-8") as f:
        return json.load(f)
    
def guardar_alumnos(alumnos, archivo="alumnos.json"):
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(alumnos, f, indent=4, ensure_ascii=False)


def cargar_clientes(alumnos):
    while True:
        try:
            cantidad_de_alumnos = int(input("cuantos alumnos son: "))
            if cantidad_de_alumnos:
                break
            else:
                print("ingresa la cantidad de alumnos")
            
        except ValueError:
            print("ingre la cantidad de alumnos: ")

    for i in  range(cantidad_de_alumnos):

        while True:
            try:
                nombre = input("ingrese su nombre y apellido: ")
                if nombre:
                    break
                else:
                    print("ingrese su nombre y apellido: ")
            except ValueError:
                print("ingrese la cantidad: ")
        while True:
            try:
                edad = int(input("ingrese la edad: "))
                if edad > 0:
                    break
                else:
                    print("ingrese la edas")
            except ValueError:
                print("ingrese la edad")
        while True:
            try:
                nota = int(input("ingrese la nota: "))
                if 1< nota < 10:
                    break
                else:
                    print("ingrese su nota: ")
            except ValueError:
                print("ingrese su nota: ")

        existe  = False
        for p in alumnos:
            if p["nombre"] == nombre:
                p["nota"] += nota
                existe = True
                break

        if not existe:  

            alumno = {
                "nombre": nombre,
                "edad": edad,
                "nota": nota
                }
            alumnos.append(alumno)

    return alumnos

def estadisticas_alumnos(alumnos):

    
    cantidad = len(alumnos)

    maxima_nota = max(alumnos, key=lambda i:i["nota"])

    minima_nota = min(alumnos, key=lambda i:i["nota"])

    promedio = 0
    promedio += cantidad / len(alumnos)

    
    resultado = {
        "cantidad": cantidad,
        "maxima_nota": maxima_nota,
        "minima_nota": minima_nota,
        "promedio": promedio

    }

    return resultado
    
def buscar_alumno(alumnos):
    if not alumnos:
        print("no hay alumnos")
        return
    
    nombre = input("ingresa el nombre que desea buscar: ").lower().strip()

    for est in alumnos:
        if est["nombre"] == nombre:
            print("el nombre es", est["nombre"])
            print("lanota es", est["nota"])
            print("la edad es", est["edad"])
            return
        
    print("alumno no encontrado")

def borrar_alumno(alumnos):
    if not alumnos:
        print("no hay alumno que elimninar")
        return
    
    nombre = input("ingresa el nombre del alumno a eliminar: ").lower().strip()

    for i, est in enumerate(alumnos):
        if est["nombre"] == nombre:
            print("alumno encontrado")
            print(alumnos)

            confirmar = input("si desea eliminar ponag  si de lo contrario no: ").lower().strip()
            if confirmar == "si":
                alumnos.pop(i)
                print("alumno eliminado")
            else:
                print("cancelado")
            return
    print( "alumno no encontrado"
    )


def menu():
    
    alumnos = leer_alumnos()


    while True:
        print("\n_______Menu_________")
        print("1)Para cargar alumnos ")
        print("2)ver estadisticas")
        print("3)guardar alumnos")
        print("4)buscar alumno")
        print("5)borrar alumno")
        print("6)Salir")

        opcion = input("ingresa el numero ")
    
        if opcion  == "1":
            cargar_clientes(alumnos)
        elif opcion == "2":
            x = estadisticas_alumnos(alumnos)
            if x:
                print(x)
            else:
                print("no hay alumnos cargados")
        elif opcion == "3":
            guardar_alumnos(alumnos)
        elif opcion == "4":
            buscar_alumno(alumnos)
        elif opcion == "5":
            borrar_alumno(alumnos)
        elif opcion == "6":
            guardar_alumnos(alumnos)
            break

    
if __name__=="__main__":
    menu()
