import tkinter as tk
from tkinter import ttk


class Formulario:

    def __init__(self):
        self.ventana = None
        self.entry_usuario = None
        self.entry_password = None
        self.entry_nombre = None
        self.label_mensaje = None

    def iniciar_ventana(self):
        self.ventana = tk.Tk()
        self.ventana.title("Formulario")
        self.ventana.geometry("500x600")
        self.ventana.config(bg="lightblue")

        return self.ventana

    def crear_componentes(self):

        # Titulo login
        titulo_login = tk.Label(
            self.ventana,
            text="Inicio de Sesión",
            bg="lightblue",
            font=("Arial", 14)
        )
        titulo_login.pack(pady=10)

        # Usuario
        label_usuario = tk.Label(
            self.ventana,
            text="Usuario:",
            bg="lightblue"
        )
        label_usuario.pack()

        self.entry_usuario = tk.Entry(self.ventana)
        self.entry_usuario.pack()

        # Contraseña
        label_password = tk.Label(
            self.ventana,
            text="Contraseña:",
            bg="lightblue"
        )
        label_password.pack()

        self.entry_password = tk.Entry(self.ventana, show="*")
        self.entry_password.pack()

        # Recordar sesión
        recordar = tk.Checkbutton(
            self.ventana,
            text="Recordar sesión",
            bg="lightblue"
        )
        recordar.pack(pady=5)

        # Botón login
        boton_ingresar = tk.Button(
            self.ventana,
            text="Ingresar",
            command=self.ingresar
        )
        boton_ingresar.pack(pady=10)

        # Separador
        separador = tk.Label(
            self.ventana,
            text="--------------------------",
            bg="lightblue"
        )
        separador.pack(pady=10)

        # Titulo registro
        titulo_registro = tk.Label(
            self.ventana,
            text="Registro Cliente",
            bg="lightblue",
            font=("Arial", 14)
        )
        titulo_registro.pack()

        # Nombre
        label_nombre = tk.Label(
            self.ventana,
            text="Nombre completo:",
            bg="lightblue"
        )
        label_nombre.pack()

        self.entry_nombre = tk.Entry(self.ventana)
        self.entry_nombre.pack()

        # Tipo documento
        label_documento = tk.Label(
            self.ventana,
            text="Tipo de documento:",
            bg="lightblue"
        )
        label_documento.pack()

        combo_documento = ttk.Combobox(
            self.ventana,
            values=["Cedula", "TI", "Pasaporte"]
        )
        combo_documento.pack()

        # Género
        label_genero = tk.Label(
            self.ventana,
            text="Genero:",
            bg="lightblue"
        )
        label_genero.pack()

        radio1 = tk.Radiobutton(
            self.ventana,
            text="Masculino",
            value=1,
            bg="lightblue"
        )
        radio1.pack()

        radio2 = tk.Radiobutton(
            self.ventana,
            text="Femenino",
            value=2,
            bg="lightblue"
        )
        radio2.pack()

        # Observaciones
        label_observacion = tk.Label(
            self.ventana,
            text="Observaciones:",
            bg="lightblue"
        )
        label_observacion.pack()

        texto = tk.Text(self.ventana, height=4, width=30)
        texto.pack()

        # Botón registrar
        boton_registrar = tk.Button(
            self.ventana,
            text="Registrar",
            command=self.registrar
        )
        boton_registrar.pack(pady=10)

        # Mensaje
        self.label_mensaje = tk.Label(
            self.ventana,
            text="",
            bg="lightblue",
            fg="red"
        )
        self.label_mensaje.pack(pady=10)

    def ingresar(self):
        usuario = self.entry_usuario.get()
        password = self.entry_password.get()

        if usuario == "" or password == "":
            self.label_mensaje.config(text="Faltan datos del login")
        else:
            self.label_mensaje.config(text="Login correcto")

    def registrar(self):
        nombre = self.entry_nombre.get()

        if nombre == "":
            self.label_mensaje.config(text="Debe escribir el nombre")
        else:
            self.label_mensaje.config(text="Cliente registrado")