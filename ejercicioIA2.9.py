from collections import Counter 
# sirve para crear un diccionario el cuente
def cargar_empleados():
    empleados = []


   

    while True:
        cantidad = int(input("Ingrese la cantidad de empleados"))
        if cantidad:
            break
        else:
            print("ingrese la cantidad")

    
    for i in range(cantidad):

        while True:
            try:
                nombre = input("ingrese el nombre")
                if nombre:
                    break
                else:
                    print("ingresa el nombre")
            except ValueError:
                print("ingresa el nombre")

            
        while True:
            try:
                puesto = input("ingresa el puesto")
                if puesto:
                    break
                else:
                    print("ingresar el puesto")
            except ValueError:
                print("ingresar el puesto")

        while True:
            try:
                salario = float(input("ingresar el salario"))
                if salario > 0:
                    break
                else:
                    print("ingresar salario")
            except ValueError:
                print("ingresar salario")

            
        empleado = {
                "nombre": nombre,
                "puesto": puesto,
                "salario": salario
            }

        empleados.append(empleado)

    return empleados



def calcular_estadisticas(empleados):

    salario_total = 0
    for est in empleados:
        salario_total += est["salario"]

    maximo_salario = max(empleados, key=lambda  est: est["salario"] )

    menor_salario = min(empleados, key=lambda est: est["salario"])

    promedio = 0
    for est in empleados:
        promedio += est["salario"] / len(empleados)

    postura = Counter(est["puesto"] for est in empleados) 

    resultado = {
        "salario_total":salario_total,
        "maximo_salario":maximo_salario,
         "menor_salario": menor_salario,
         "promedio": promedio,
         "postura":postura      
               
                }


    return resultado


if __name__=="__main__":
    empleados = cargar_empleados()
    estat = calcular_estadisticas(empleados)

    print("\n_____Resultado_______" )
    print("Salario total: ",estat["salario_total"])
    print("Maximo Salario: ",estat["maximo_salario"])
    print("Menor Salario: ", estat["menor_salario"])
    print("Pormedio: ", estat["promedio"])
    print("Cantidad por puesto:  ", estat["postura"])