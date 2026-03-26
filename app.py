import customtkinter as ctk
from tkinter import simpledialog, messagebox


# -------------------- LÓGICA --------------------
def obtener_estudiantes():
    cantidad = simpledialog.askinteger("Cantidad", "Ingrese la cantidad de estudiantes:")

    if cantidad is None:
        return []

    nuevos = []

    for i in range(cantidad):
        nombre = simpledialog.askstring("Nombre", f"Ingrese el nombre del estudiante {i+1}:")
        apellido = simpledialog.askstring("Apellido", f"Ingrese el apellido del estudiante {i+1}:")
        edad = simpledialog.askstring("Edad", f"Ingrese la edad del estudiante {i+1}:")

        estudiante = {
            "nombre": nombre,
            "apellido": apellido,
            "edad": edad
        }

        nuevos.append(estudiante)

    return nuevos


def borrar_estudiante(estudiantes, texto):
    # No hay listbox en CustomTkinter → se borra por número
    num = simpledialog.askinteger("Borrar", "Ingrese el número del estudiante a borrar:")

    if num is None:
        return

    if 1 <= num <= len(estudiantes):
        eliminado = estudiantes.pop(num - 1)
        messagebox.showinfo("Eliminado", f"Estudiante eliminado:\n{eliminado}")
        mostrar(estudiantes, texto)
    else:
        messagebox.showwarning("Error", "Número inválido")


def mostrar(estudiantes, texto):
    texto.delete("0.0", ctk.END)

    for i, est in enumerate(estudiantes, start=1):
        texto.insert(ctk.END, f"{i}. {est['nombre']} {est['apellido']} - {est['edad']} años\n")

# -------------------- INTERFAZ --------------------
def app():
    estudiantes = []

    ctk.set_appearance_mode("dark")  # "light" o "dark"
    ctk.set_default_color_theme("blue")

    ventana = ctk.CTk()
    ventana.title("Gestor de Estudiantes")
    ventana.geometry("500x450")

    texto = ctk.CTkTextbox(ventana, width=450, height=250, corner_radius=10)
    texto.pack(pady=15)

    frame = ctk.CTkFrame(ventana)
    frame.pack(pady=10)

    btn_cargar = ctk.CTkButton(frame, text="Cargar", width=100, 
                               command=lambda: (estudiantes.extend(obtener_estudiantes()),
                                                mostrar(estudiantes, texto)))
    btn_cargar.grid(row=0, column=0, padx=5)

    btn_borrar = ctk.CTkButton(frame, text="Borrar", width=100,
                               command=lambda: borrar_estudiante(estudiantes, texto))
    btn_borrar.grid(row=0, column=1, padx=5)

    btn_mostrar = ctk.CTkButton(frame, text="Mostrar", width=100,
                                command=lambda: mostrar(estudiantes, texto))
    btn_mostrar.grid(row=0, column=2, padx=5)

    btn_salir = ctk.CTkButton(ventana, text="Salir", width=120, fg_color="#ff3b30",
                              command=ventana.destroy)
    btn_salir.pack(pady=10)

    ventana.mainloop()


# Ejecutar app
if __name__ == "__main__":
    app()
