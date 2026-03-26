from collections import Counter
def cargar_alumnos():
    alumnos = []
    while True:
        cantidad = int(input("Ingresar la cantidad de alumnos que son: "))
        if cantidad:
            break
        else:
            print("ingrese la cantidad: ")

    for i in range(cantidad):
        while True:
            try:
                nombre = input("ingrese el nombre del alumno: ")
                if nombre:
                    break
                else:
                    print("ingrese el nombre: ")
            except ValueError:
                print("ingrese el nombre: ")


        while True:
            try:
                curso = input("ingrese el nombre del curso: ")
                if curso:
                    break
                else:
                    print("ingrese el curso: ")
            except ValueError:
                print("ingrese el curso: ")

        while True:
            try:
                asistencias = int(input("ingrese el nombre del asistencias: "))
                if 20 >= asistencias >= 0:
                    break
                else:
                    print("ingrese la asistencias: ")
            except ValueError:
                print("ingrese la asistencias: ")


        alumno = {
                "nombre":nombre,
                "curso":curso,
                "asistencias":asistencias

            }

        alumnos.append(alumno)

    return alumnos
    
def calcular_estadisticas(alumnos):
    total_asistencias = 0
    for est in alumnos:
        total_asistencias += est["asistencias"]

    mas_asistenicas = max(alumnos, key=lambda est: est["asistencias"])
    menos_asistenicas = min(alumnos, key=lambda est: est["asistencias"])


    promedio = 0
    for est in alumnos:
        promedio = total_asistencias/ len(alumnos)

    alum_x_curso = Counter(est["curso"] for est in alumnos)

    mostrar = {
        "total_asistencias":total_asistencias,
        "mas_asistencias":mas_asistenicas,
        "menos_asistencias":menos_asistenicas,
        "promedio":promedio,
        "alum_x_curso":alum_x_curso
        }

    return mostrar


if __name__=="__main__":
    alumnos = cargar_alumnos()
    st = calcular_estadisticas(alumnos)

    print("\n_____resultado_______")
    print("total de asistencias:", st["total_asistencias"])
    print("Alumno con mas asistenicias:",st["mas_asistencias"])
    print("alumno con menos asistencias: ", st["menos_asistencias"])
    print("promedio", st["promedio"])
    print("cantidad de alumnos por curso: ",st["alum_x_curso"])
