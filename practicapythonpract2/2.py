def cargar():
    alumnos = []

    while True:
        cantidad = int(input( "ingresar cantidad de alumnos: "))
        if cantidad:
            break
        else:
            print("ingresar alumnos: ")
    for i in range(cantidad):
        while True:
            nombre = input("ingresar nombre: ")
            if nombre:
                break
            else:
                print("ingresar nombre")
        while True:
            nota = int(input("ingresar la nota"))
            if nota:
                break
            else:
                print("ingrear la nota")
    
        alumnos.append({   
            "nombre":nombre, 
            "nota":nota})

    return alumnos

def calcular(alumnos):
    
    
    for i in alumnos:
        if i["nota"] >= 7:
            return("nota mayor de 7 aprobado")
            
        elif i["nota"] <= 7:
            return("nota menor de 7 despaprobado")
    


if __name__=="__main__":
    alumnos = cargar()
    x = calcular(alumnos)
    print(x)