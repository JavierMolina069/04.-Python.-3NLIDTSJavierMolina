import tkinter as tk
from tkinter import messagebox
import re
import mysql.connector

# conexion a mysql
def conectar_bd():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password="1234",  
            database="programacion_avanzada"
        )
        return conexion
    except mysql.connector.Error as err:
        messagebox.showerror("Error BD", f"No se pudo conectar a la base de datos:\n{err}")
        return None


def es_texto_valido(texto):
    return bool(re.match(r"^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$", texto))

def es_numero_entero(numero):
    return numero.isdigit()

def es_decimal_valido(numero):
    try:
        float(numero)
        return True
    except ValueError:
        return False

def validar_nombre(event):
    valor = tbNombre.get().strip()
    if valor and not es_texto_valido(valor):
        messagebox.showerror("Error", "El campo 'Nombres' solo acepta letras y espacios.")
        tbNombre.delete(0, tk.END)
        tbNombre.focus_set()

def validar_apellido(event):
    valor = tbApellidos.get().strip()
    if valor and not es_texto_valido(valor):
        messagebox.showerror("Error", "El campo 'Apellidos' solo acepta letras y espacios.")
        tbApellidos.delete(0, tk.END)
        tbApellidos.focus_set()

def validar_telefono(event):
    valor = tbTelefono.get().strip()
    if valor:
        if not es_numero_entero(valor):
            messagebox.showerror("Error", "El campo 'Teléfono' solo acepta números.")
            tbTelefono.delete(0, tk.END)
            tbTelefono.focus_set()
        elif len(valor) != 10:
            messagebox.showerror("Error", "El campo 'Teléfono' debe tener 10 dígitos.")
            tbTelefono.delete(0, tk.END)
            tbTelefono.focus_set()

def validar_edad(event):
    valor = tbEdad.get().strip()
    if valor and not es_numero_entero(valor):
        messagebox.showerror("Error", "El campo 'Edad' solo acepta números enteros.")
        tbEdad.delete(0, tk.END)
        tbEdad.focus_set()

def validar_estatura(event):
    valor = tbEstatura.get().strip()
    if valor and not es_decimal_valido(valor):
        messagebox.showerror("Error", "El campo 'Estatura' solo acepta números decimales (ejemplo: 1.75).")
        tbEstatura.delete(0, tk.END)
        tbEstatura.focus_set()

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
    nombres = tbNombre.get().strip()
    apellidos = tbApellidos.get().strip()
    edad = tbEdad.get().strip()
    estatura = tbEstatura.get().strip()
    telefono = tbTelefono.get().strip()

    if not all([nombres, apellidos, edad, estatura, telefono]):
        messagebox.showerror("Error", "Todos los campos deben estar llenos.")
        return

    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"
    else:
        messagebox.showerror("Error", "Seleccione un género.")
        return

    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad}\n"
        f"Estatura: {estatura}\n"
        f"Teléfono: {telefono}\n"
        f"Género: {genero}"
    )

    # Guardar en archivo de textoo
    with open("302024Datos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n\n")

    # Guardar en base de datos mysql workbenchh
    conexion = conectar_bd()
    if conexion:
        try:
            cursor = conexion.cursor()
            insert_query = """
                INSERT INTO usuarios (nombre, apellidos, telefono, estatura, edad, genero)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            valores = (nombres, apellidos, telefono, float(estatura), int(edad), genero)
            cursor.execute(insert_query, valores)
            conexion.commit()
            cursor.close()
            conexion.close()
            messagebox.showinfo("Éxito", "✅ Datos guardados correctamente en el archivo txt y la base de datos.\n\n" + datos)
            limpiar_campos()
        except mysql.connector.Error as err:
            messagebox.showerror("Error BD", f"No se pudo insertar el registro:\n{err}")


ventana = tk.Tk()
ventana.geometry("400x460")
ventana.title("Formulario de Datos Personales")

var_genero = tk.IntVar()


lbNombre = tk.Label(ventana, text="Nombres:")
lbNombre.grid(row=0, column=0, padx=10, pady=5, sticky="e")
tbNombre = tk.Entry(ventana)
tbNombre.grid(row=0, column=1, padx=10, pady=5)
tbNombre.bind("<FocusOut>", validar_nombre)

lbApellidos = tk.Label(ventana, text="Apellidos:")
lbApellidos.grid(row=1, column=0, padx=10, pady=5, sticky="e")
tbApellidos = tk.Entry(ventana)
tbApellidos.grid(row=1, column=1, padx=10, pady=5)
tbApellidos.bind("<FocusOut>", validar_apellido)

lbTelefono = tk.Label(ventana, text="Teléfono:")
lbTelefono.grid(row=2, column=0, padx=10, pady=5, sticky="e")
tbTelefono = tk.Entry(ventana)
tbTelefono.grid(row=2, column=1, padx=10, pady=5)
tbTelefono.bind("<FocusOut>", validar_telefono)

lbEdad = tk.Label(ventana, text="Edad:")
lbEdad.grid(row=3, column=0, padx=10, pady=5, sticky="e")
tbEdad = tk.Entry(ventana)
tbEdad.grid(row=3, column=1, padx=10, pady=5)
tbEdad.bind("<FocusOut>", validar_edad)

lbEstatura = tk.Label(ventana, text="Estatura (m):")
lbEstatura.grid(row=4, column=0, padx=10, pady=5, sticky="e")
tbEstatura = tk.Entry(ventana)
tbEstatura.grid(row=4, column=1, padx=10, pady=5)
tbEstatura.bind("<FocusOut>", validar_estatura)

lbGenero = tk.Label(ventana, text="Género:")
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
