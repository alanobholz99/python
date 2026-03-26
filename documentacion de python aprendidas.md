U**SAR CustomTkinter → LO MÁS PARECIDO A CSS Y MODERNO**



**Si querés que la app se vea como Windows 11 / Material Design, esta es la mejor opción.**



**Sí permite:**



**colores modernos**



**bordes redondeados**



**dark/light mode**



**widgets más lindos**



**Se instala así:**



**pip install customtkinter**





**Ejemplo:**



**import customtkinter as ctk**



**ctk.set\_appearance\_mode("dark")**

**ctk.set\_default\_color\_theme("blue")**



**ventana = ctk.CTk()**

**ventana.geometry("500x450")**



**boton = ctk.CTkButton(ventana, text="Cargar", fg\_color="#3b82f6", corner\_radius=10)**

**boton.pack(pady=10)**



**ventana.mainloop()**





**Esto sí se parece MUCHO a trabajar con CSS.**



# *ejemplo de como lo aplique en la app:*

<b>Vamos a tomar tu misma app y la vamos a transformar a CustomTkinter, que es la opción 2 (la más moderna y parecida a CSS).</b>



<b>Te voy a dar:</b>



<b>Cómo instalar CustomTkinter</b>



<b>Cómo modificar tu código</b>



<b>El código completo ya convertido</b>



<b>✅ 1. INSTALAR CUSTOMTKINTER</b>



<b>En tu terminal (CMD):</b>



<b>pip install customtkinter</b>



<b>✅ 2. CAMBIOS IMPORTANTES RESPECTO A TKINTER</b>

<b>Con CustomTkinter:</b>



<b>La ventana es CTk()</b>



<b>Los botones se crean con CTkButton</b>



<b>Las entradas con CTkEntry</b>



<b>Los labels con CTkLabel</b>



<b>El Listbox no existe → se usa un CTkTextbox o CTkScrollableFrame</b>



<b>Yo voy a usar CTkTextbox porque es simple y muy parecido visualmente.</b>



<b>🎨 3. TU APP COMPLETA SIENDO CUSTOMTKINTER (YA LISTA PARA USAR)</b>



<b>Este código reemplaza al anterior.</b>

<b>Solo pegalo en tu archivo app\_estudiantes.py.</b>



<b>import customtkinter as ctk</b>

<b>from tkinter import simpledialog, messagebox</b>





<b># -------------------- LÓGICA --------------------</b>

<b>def obtener\_estudiantes():</b>

<b>    cantidad = simpledialog.askinteger("Cantidad", "Ingrese la cantidad de estudiantes:")</b>



<b>    if cantidad is None:</b>

<b>        return \[]</b>



<b>    nuevos = \[]</b>



<b>    for i in range(cantidad):</b>

<b>        nombre = simpledialog.askstring("Nombre", f"Ingrese el nombre del estudiante {i+1}:")</b>

<b>        apellido = simpledialog.askstring("Apellido", f"Ingrese el apellido del estudiante {i+1}:")</b>

<b>        edad = simpledialog.askstring("Edad", f"Ingrese la edad del estudiante {i+1}:")</b>



<b>        estudiante = {</b>

<b>            "nombre": nombre,</b>

<b>            "apellido": apellido,</b>

<b>            "edad": edad</b>

<b>        }</b>



<b>        nuevos.append(estudiante)</b>



<b>    return nuevos</b>





<b>def borrar\_estudiante(estudiantes, texto):</b>

<b>    # No hay listbox en CustomTkinter → se borra por número</b>

<b>    num = simpledialog.askinteger("Borrar", "Ingrese el número del estudiante a borrar:")</b>



<b>    if num is None:</b>

<b>        return</b>



<b>    if 1 <= num <= len(estudiantes):</b>

<b>        eliminado = estudiantes.pop(num - 1)</b>

<b>        messagebox.showinfo("Eliminado", f"Estudiante eliminado:\\n{eliminado}")</b>

<b>        mostrar(estudiantes, texto)</b>

<b>    else:</b>

<b>        messagebox.showwarning("Error", "Número inválido")</b>





<b>def mostrar(estudiantes, texto):</b>

<b>    texto.delete("0.0", ctk.END)</b>



<b>    for i, est in enumerate(estudiantes, start=1):</b>

<b>        texto.insert(ctk.END, f"{i}. {est\['nombre']} {est\['apellido']} - {est\['edad']} años\\n")</b>





<b># -------------------- INTERFAZ CON CUSTOMTKINTER --------------------</b>

<b>def app():</b>

<b>    estudiantes = \[]</b>



<b>    ctk.set\_appearance\_mode("dark")  # "light" o "dark"</b>

<b>    ctk.set\_default\_color\_theme("blue")</b>



<b>    ventana = ctk.CTk()</b>

<b>    ventana.title("Gestor de Estudiantes")</b>

<b>    ventana.geometry("500x450")</b>



<b>    texto = ctk.CTkTextbox(ventana, width=450, height=250, corner\_radius=10)</b>

<b>    texto.pack(pady=15)</b>



<b>    frame = ctk.CTkFrame(ventana)</b>

<b>    frame.pack(pady=10)</b>



<b>    btn\_cargar = ctk.CTkButton(frame, text="Cargar", width=100, </b>

<b>                               command=lambda: (estudiantes.extend(obtener\_estudiantes()),</b>

<b>                                                mostrar(estudiantes, texto)))</b>

<b>    btn\_cargar.grid(row=0, column=0, padx=5)</b>



<b>    btn\_borrar = ctk.CTkButton(frame, text="Borrar", width=100,</b>

<b>                               command=lambda: borrar\_estudiante(estudiantes, texto))</b>

<b>    btn\_borrar.grid(row=0, column=1, padx=5)</b>



<b>    btn\_mostrar = ctk.CTkButton(frame, text="Mostrar", width=100,</b>

<b>                                command=lambda: mostrar(estudiantes, texto))</b>

<b>    btn\_mostrar.grid(row=0, column=2, padx=5)</b>



<b>    btn\_salir = ctk.CTkButton(ventana, text="Salir", width=120, fg\_color="#ff3b30",</b>

<b>                              command=ventana.destroy)</b>

<b>    btn\_salir.pack(pady=10)</b>



<b>    ventana.mainloop()</b>





<b># Ejecutar app</b>

<b>if \_\_name\_\_ == "\_\_main\_\_":</b>

<b>    app()</b>

