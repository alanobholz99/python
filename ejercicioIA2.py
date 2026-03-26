def cargar_estudiantes():
    estudiantes = []

    while True:
        try:
            cantidad = int(input("ingresar la cantidad de estudiantes"))
            if cantidad:
                break
            else:
                print("ingresar estudiantes")
        except ValueError:
            print("ingresar un numero")
    for i in range(cantidad):

        while True:
            nombre = input("ingresar nombre")
            if nombre:
                break
            else:
                print("ingresar nombre")

        while True:
            try:
                nota = float(input("ingresar la nota"))
                if 0 <= nota < 10:
                    break
                else:
                    print("ingresar la nota")
            except ValueError:
                print("ingresar el numero de la nota")

        estudiante = {
            "nombre":nombre,
            "nota":nota
        }

        estudiantes.append(estudiante)


    return estudiantes


def lista_estudiantes(estudiantes):

    #lo que hago aca es iniciar sum_nota en 0 y despues suma toda la cantidad de notas y despuesw las divide en los estudiantes
    sum_nota = 0
    for est in estudiantes:
        sum_nota = sum_nota + est["nota"] 
    promedio = sum_nota / len(estudiantes)
    
    #nota maxima

    max_est = max(estudiantes, key=lambda est: est["nota"])


    #nota minima
    min_est = min(estudiantes, key=lambda est: est["nota"])


    #devuelve cuantos son aprobados y cuantos desaprobados
    aprobados = 0
    desaprobados = 0

    for est in estudiantes:
        if est["nota"] >= 6:
           aprobados = aprobados + 1
        else:
            desaprobados = desaprobados + 1

    
    resultado = {
        "promedio":promedio,
        "max_nota":max_est["nota"],
        "max_estudiante":max_est["nombre"],
        "min_nota":min_est["nota"],
        "min_estudiante":min_est["nombre"],
        "aprobados":aprobados,
        "desaprobados":desaprobados

    }

    return resultado

if __name__=="__main__":
    estudiantes = cargar_estudiantes()
    estadisticas = lista_estudiantes(estudiantes)
    print("\n --RESULTADO--")
    print("promedio", estadisticas["promedio"])
    print("Nota Maxima", estadisticas["max_nota"], "estudiante", estadisticas["max_estudiante"])
    print("Nota Minima", estadisticas["min_nota"], "estudiante", estadisticas["min_estudiante"])
    print("aprobados", estadisticas["aprobados"])
    print("desprobados", estadisticas["desaprobados"])


  