import tkinter as tk
from tkinter import messagebox

# Funciones
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campos()

def guardar_valores():
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()

    if var_genero.get() == 1:
        genero = "Masculino"
    elif var_genero.get() == 2:
        genero = "Femenino"
    else:
        genero = "No especificado"

    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad}\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}"
    )

    with open("302024Datos.txt", "a") as archivo:
        archivo.write(datos + "\n\n")

    messagebox.showinfo("Guardado", "Los datos han sido guardados exitosamente.\n\n" + datos)
    limpiar_campos()

# Ventana principal
ventana = tk.Tk()
ventana.geometry("400x400")
ventana.title("Formulario de Datos Personales")

var_genero = tk.IntVar()

# Widgets con grid (alineados en filas y columnas)
lbNombre = tk.Label(ventana, text="Nombres:")
lbNombre.grid(row=0, column=0, padx=10, pady=5, sticky="e")
tbNombre = tk.Entry(ventana)
tbNombre.grid(row=0, column=1, padx=10, pady=5)

lbApellidos = tk.Label(ventana, text="Apellidos:")
lbApellidos.grid(row=1, column=0, padx=10, pady=5, sticky="e")
tbApellidos = tk.Entry(ventana)
tbApellidos.grid(row=1, column=1, padx=10, pady=5)

lbTelefono = tk.Label(ventana, text="Telefono:")
lbTelefono.grid(row=2, column=0, padx=10, pady=5, sticky="e")
tbTelefono = tk.Entry(ventana)
tbTelefono.grid(row=2, column=1, padx=10, pady=5)

lbEdad = tk.Label(ventana, text="Edad:")
lbEdad.grid(row=3, column=0, padx=10, pady=5, sticky="e")
tbEdad = tk.Entry(ventana)
tbEdad.grid(row=3, column=1, padx=10, pady=5)

lbEstatura = tk.Label(ventana, text="Estatura (m):")
lbEstatura.grid(row=4, column=0, padx=10, pady=5, sticky="e")
tbEstatura = tk.Entry(ventana)
tbEstatura.grid(row=4, column=1, padx=10, pady=5)

lbGenero = tk.Label(ventana, text="Genero:")
lbGenero.grid(row=5, column=0, padx=10, pady=5, sticky="e")

rbHombre = tk.Radiobutton(ventana, text="Masculino", variable=var_genero, value=1)
rbHombre.grid(row=5, column=1, sticky="w")

rbMujer = tk.Radiobutton(ventana, text="Femenino", variable=var_genero, value=2)
rbMujer.grid(row=6, column=1, sticky="w")

btnBorrar = tk.Button(ventana, text="Borrar valores", command=borrar_fun)
btnBorrar.grid(row=7, column=0, padx=10, pady=15)

btnGuardar = tk.Button(ventana, text="Guardar valores", command=guardar_valores)
btnGuardar.grid(row=7, column=1, padx=10, pady=15)

ventana.mainloop()
