# =============================================================
# 3.1 Importaciones y constantes
# =============================================================
import tkinter as tk
from tkinter import ttk, messagebox     # ttk trae el Combobox; messagebox, los avisos

#programas disponibles para el registro de estudiantes
PROGRAMAS = ["Ingeniería Industrial", "Ingeniería en sistemas","Tecnólogo en Desarrollo de Software", "Ingeniería Electrónica", "Trabajo Social", "Tecnólogo Agroambiental", "Tecnología en Alimentos"]
estudiantes = []


#definición de funciones
def limpiar():
    entrada_id.delete(0, tk.END)
    entrada_nombre.delete(0, tk.END)
    combo_programa.set("")
    spin_semestre.delete(0, tk.END)
    spin_semestre.insert(0, "1")
    entrada_id.focus()


def registrar():
    identificacion = entrada_id.get().strip()
    nombre = entrada_nombre.get().strip()
    programa = combo_programa.get()
    semestre = spin_semestre.get()

#------ VALIDACIONES: Si una falla, se avisa y se sale de la función --------------------------
    if not identificacion.isdigit() or not (6 <= len(identificacion) <= 10): # type: ignore
        messagebox.showerror("Error", "la identificacion debe tener entre 6 y 10 dígitos.")
        return
    
    for estudiante in estudiantes:
            if estudiante[0]== identificacion: # type: ignore
                messagebox.showerror("Error","esa identificación ya esta registrada")
                return
    if nombre == "" or not nombre.replace(" ", "").isalpha():
        messagebox.showerror("Error", "El nombre solo puede tener letras y no puede estar vacío.")
        return
    if programa == "":
        messagebox.showerror("Error", "Debe elegir un programa.")
        return
    try:
        semestre = int(semestre)
    except ValueError:
        messagebox.showerror("Error", "El semestre debe ser un número.")
        return
    if semestre < 1 or semestre > 10:
        messagebox.showerror("Error", "El semestre debe estar entre 1 y 10.")
        return

#---- validacción, identificacion y como se ve en pantalla ------------------
    estudiantes.append((identificacion, nombre, programa, semestre))    
    tabla.insert("","end", values=(identificacion, nombre, programa, semestre))
    etiqueta_total.config(text=f"estudiantes registrados: {len(estudiantes)}")
    limpiar()

#---interfaz, Nombre, medidas y color 
ventana = tk.Tk()
ventana.title("REGISTRO DE ESTUDIANTES")
ventana.geometry("640x480")
ventana.configure(bg="#F0FFFF") #color de fondo celeste


# ====================================
# widgets de la interfaz
# ====================================
#ventana de identificación (numero)
tk.Label(ventana, text="Identificación:").grid(row=0, column=0, padx=10, pady=5, sticky="e")#ventana de informacion (identificación del usuario)
entrada_id = tk.Entry(ventana, width=25)
entrada_id.grid(row=0, column=1, padx=10, pady=5, sticky="w")

#ventana de nombre (texto)
tk.Label(ventana, text="Nombre:").grid(row=1, column=0, padx=10, pady=5, sticky="e")#ventana de informacion (nombre del usuario)
entrada_nombre = tk.Entry(ventana, width=25)
entrada_nombre.grid(row=1, column=1, padx=10, pady=5, sticky="w")

#ventana de programa (lista desplegable)
tk.Label(ventana, text="Programa:").grid(row=2, column=0, padx=10, pady=5, sticky="e")#ventana despegable
combo_programa = ttk.Combobox(ventana, values=PROGRAMAS, state="readonly", width=23)
combo_programa.grid(row=2, column=1, padx=10, pady=5, sticky="w")

#ventana de semestre (numero)
tk.Label(ventana, text="Semestre:").grid(row=3, column=0, padx=10, pady=5, sticky="e")# flechas para indicar el semestre que esta cursando 
spin_semestre = tk.Spinbox(ventana, from_=1, to=10, width=5)
spin_semestre.grid(row=3, column=1, padx=10, pady=5, sticky="w")

#botones de registrar y limpiar
tk.Button(ventana, text="Registrar", command=registrar).grid(row=4, column=0, pady=10)
tk.Button(ventana, text="Limpiar", command=limpiar).grid(row=4, column=1, pady=10, sticky="w")

#columnas de la tabla y tabla
columnas = ("identificacion", "nombre", "programa", "semestre")
tabla = ttk.Treeview(ventana, columns=columnas, show="headings", height=8)
tabla.heading("identificacion", text="ID")
tabla.heading("nombre", text="Nombre")
tabla.heading("programa", text="Programa")
tabla.heading("semestre", text="Semestre")
tabla.column("identificacion", width=80)
tabla.column("nombre", width=200)
tabla.column("programa", width=200)
tabla.column("semestre", width=80)
tabla.grid(row=6, column=0, columnspan=2, padx=10, pady=5)  

#etiqueta que muestra el total de estudiantes registrados
etiqueta_total = tk.Label(ventana, text="Estudiantes registrados: 0", bg="#F0FFFF")
etiqueta_total.grid(row=7, column=0, columnspan=2, padx=10, pady=5, sticky="w")



#inicia el bucle de eventos de la interfaz
ventana.mainloop()