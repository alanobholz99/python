def obtener_personas():
    personas = []



    cantidad = int(input("Ingrese cuantas personas desea cargar: "))

    for i in range(cantidad):
        
        
        while True:
            nombre = input("ingrese nombre: ")
            if nombre:
                break
            else:
                print("ingresa un nombre, no puede estar vacio: ")

        
        
        
        while True:
            try:
                edad = int(input("Ingrese su edad: "))
                if  0 < edad <120:
                    break
                else:
                    print("es incorrecto, debe ser entre 0 y 119")
            except ValueError:
                print("debe ingresar un numero valido")
        
        persona = {
            "nombre":nombre,
            "edad":edad
            }

        
        
        
        personas.append(persona)


            
    return(personas)




    

if __name__=="__main__":
   nuevo = obtener_personas()
   print(nuevo)