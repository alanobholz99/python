def cargar_sueldo():
    sueldos=[]

    for i in range(8):
        while True:
            turnos = input("ingresar el turno:mañana o tarde: ").lower()
            if turnos:
                break
            else:
                print("Error!")
        while True:
            sueldo = float(input("ingresar sueldo: "))
            if sueldo:
                break
            else:
                print("error!")

        SL = {
            "turnos":turnos,
            "sueldo":sueldo

        }

        sueldos.append(SL)

    return sueldos

if __name__=="__main__":
    sueldos = cargar_sueldo()
    print(sueldos)

