import tkinter as tk
from tkinter import messagebox
from abc import ABC, abstractmethod
import logging


#estudiantes

#Salvador Garavito Mora
#Juan Felipe Rodriguez Miranda
#Jaime Yesid Fuentes Morantes
#Jesus Ivan Tibaduiza Duarte

#Grupo 157




logging.basicConfig(
    filename="software_fj.log",
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

COLOR_BG = "#F8F9FA"
COLOR_PANEL = "#B0C4DE"
COLOR_BTN = "#6c63ff"
COLOR_TEXT = "Black"

# =========================
# LÓGICA DE SERVICIOS
# =========================
usuario_correcto = "admin"
contrasena_correcta = "1234"


# Verificamos el login
def verificar_login():
    usuario = entry_usuario.get()
    contrasena = entry_contrasena.get()

    if usuario == usuario_correcto and contrasena == contrasena_correcta:
        logging.info(f"Login exitoso: usuario '{usuario}'")
        messagebox.showinfo("Login", "Welcome!")
        ventana_login.destroy()
        if __name__ == "__main__":
            root = tk.Tk()
            app = App(root)
            root.mainloop()
            logging.info("Login exitoso")
        return


    else:
        logging.warning(f"Login fallido: usuario '{usuario}'")
        messagebox.showerror("Error", "Usuario o contraseña incorrectos, intente nuevamente")


class Servicio(ABC):
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def calcular_costo(self, valor): pass


class ReservaSala(Servicio):
    def calcular_costo(self, horas, descuento=0, con_iva=False):
        base = horas * 5000
        base -= base * (descuento / 100)
        if con_iva:
            base *= 1.19
        logging.info("Reserva añadida con exito")
        return base


class AlquilerEquipo(Servicio):
    def calcular_costo(self, dias, descuento=0, con_iva=False):
        base = dias * 20000
        base -= base * (descuento / 100)
        if con_iva:
            base *= 1.19
        logging.info("Reserva añadida con exito")
        return base


class Asesoria(Servicio):
    def calcular_costo(self, horas, descuento=0, con_iva=False):
        base = horas * 30000
        base -= base * (descuento / 100)
        if con_iva:
            base *= 1.19
        logging.info("Reserva añadida con exito")
        return base


# =========================
# CLASE CLIENTE
# =========================
class Cliente:
    def __init__(self, nombre, email):
        self.nombre = nombre
        self.email = email

    def __str__(self):
        return f"👤 {self.nombre} | 📧 {self.email}"


# =========================
# APP PRINCIPAL
# =========================
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Software FJ - Gestión Total")
        self.root.geometry("950x600")
        self.root.configure(bg="#f4f7f6")
        self.clientes = []
        self.indice_seleccionado = None

        # --- PANEL IZQUIERDO: CLIENTES ---
        self.frame_cli = tk.LabelFrame(root, text=" Gestión de Clientes ", bg=COLOR_PANEL, padx=15, pady=15,
                                       font=("Arial", 10, "bold"))
        self.frame_cli.pack(side="left", padx=20, pady=20, fill="both", expand=True)

        tk.Label(self.frame_cli, text="Nombre:", bg=COLOR_PANEL).pack(anchor="w")
        self.ent_nom = tk.Entry(self.frame_cli, font=("Arial", 11))
        self.ent_nom.pack(fill="x", pady=5)

        tk.Label(self.frame_cli, text="Email:", bg=COLOR_PANEL).pack(anchor="w")
        self.ent_mail = tk.Entry(self.frame_cli, font=("Arial", 11))
        self.ent_mail.pack(fill="x", pady=5)

        # Botonera CRUD
        btn_f = tk.Frame(self.frame_cli, bg=COLOR_PANEL)
        btn_f.pack(pady=10)
        tk.Button(btn_f, text="➕ Agregar", bg="#28a745", fg="white", width=10, command=self.agregar_cli).grid(row=0,
                                                                                                              column=0,
                                                                                                              padx=2)
        tk.Button(btn_f, text="📂 Cargar", bg="#17a2b8", fg="white", width=10, command=self.cargar_cli).grid(row=0,
                                                                                                            column=1,
                                                                                                            padx=2)
        tk.Button(btn_f, text="🔄 Modificar", bg="#ffc107", width=10, command=self.modificar_cli).grid(row=1, column=0,
                                                                                                      padx=2, pady=5)
        tk.Button(btn_f, text="🗑️ Eliminar", bg="#dc3545", fg="white", width=10, command=self.eliminar_cli).grid(row=1,
                                                                                                                 column=1,
                                                                                                                 padx=2,
                                                                                                                 pady=5)

        self.lista = tk.Listbox(self.frame_cli, font=("Consolas", 10), height=12)
        self.lista.pack(fill="both", expand=True, pady=10)

        # --- PANEL DERECHO: CALCULADORA ---
        self.frame_serv = tk.LabelFrame(root, text=" Calculadora de Servicios ", bg=COLOR_PANEL, padx=15, pady=15,
                                        font=("Arial", 10, "bold"))
        self.frame_serv.pack(side="right", padx=20, pady=20, fill="y")

        tk.Label(self.frame_serv, text="Tipo de Servicio:", bg=COLOR_PANEL).pack(anchor="w")
        self.serv_var = tk.StringVar(value="Sala")
        self.menu_serv = tk.OptionMenu(self.frame_serv, self.serv_var, "Sala", "Equipo", "Asesoria")
        self.menu_serv.pack(pady=10, fill="x")

        tk.Label(self.frame_serv,
                 text="Cantidad (Hrs/Días) \n (Los servicios de sala y asesoria se calculan SOLO por horas \n el equipo SOLO por días):",
                 bg=COLOR_PANEL).pack(anchor="w")
        self.ent_cant = tk.Entry(self.frame_serv, font=("Arial", 14), justify="center", width=15)
        self.ent_cant.pack(pady=5)
        tk.Label(self.frame_serv, text="Descuento (%):", bg=COLOR_PANEL).pack(anchor="w")
        self.ent_desc = tk.Entry(self.frame_serv, font=("Arial", 14), justify="center", width=15)
        self.ent_desc.insert(0, "0")
        self.ent_desc.pack(pady=5)

        self.var_iva = tk.BooleanVar()
        tk.Checkbutton(self.frame_serv, text="Aplicar IVA (19%)",
                       variable=self.var_iva, bg=COLOR_PANEL).pack(pady=5)
        self.lbl_res = tk.Label(self.frame_serv, text="$0", font=("Arial", 22, "bold"), fg="#6f42c1", bg="white")
        self.lbl_res.pack(pady=40)

        tk.Button(self.frame_serv, text="⚡ CALCULAR COSTO", bg="#6f42c1", fg="white", font=("Arial", 10, "bold"),
                  height=2, command=self.calcular).pack(fill="x")

    # --- MÉTODOS CLIENTES ---
    # agregamos un nuevo cliente
    def agregar_cli(self):
        if self.ent_nom.get() and self.ent_mail.get():
            self.clientes.append(Cliente(self.ent_nom.get(), self.ent_mail.get()))
            self.actualizar_lista()
            self.limpiar_campos()
            logging.info(f"Cliente agregado: {self.ent_nom.get()} | {self.ent_mail.get()}")
        else:
            logging.warning("Intento de agregar cliente con campos vacíos")
            messagebox.showwarning("Error", "Llena todos los campos")

    # funcion para cargar el cliente seleccionado, se muestra el nombre y correo.
    def cargar_cli(self):
        try:
            self.indice_seleccionado = self.lista.curselection()[0]
            c = self.clientes[self.indice_seleccionado]
            self.ent_nom.delete(0, tk.END)
            self.ent_nom.insert(0, c.nombre)
            self.ent_mail.delete(0, tk.END)
            self.ent_mail.insert(0, c.email)
            logging.info("Cliente añadido con exito")
        except IndexError:
            messagebox.showwarning("Atención", "Selecciona un cliente")

    # modificar cliente ya existente
    def modificar_cli(self):
        if self.indice_seleccionado is not None:
            self.clientes[self.indice_seleccionado].nombre = self.ent_nom.get()
            self.clientes[self.indice_seleccionado].email = self.ent_mail.get()
            self.actualizar_lista()
            self.limpiar_campos()
            self.indice_seleccionado = None
            logging.info(f"Cliente modificado en índice {self.indice_seleccionado}")
            messagebox.showinfo("OK", "Cliente actualizado")
        else:
            logging.warning("Intento de modificar sin cliente cargado")
            messagebox.showwarning("Error", "Carga un cliente primero")

    # eliminar cliente.
    def eliminar_cli(self):
        try:
            idx = self.lista.curselection()[0]

            cliente_eliminado = self.clientes.pop(idx)

            self.actualizar_lista()
            self.limpiar_campos()

            logging.info(f"Cliente eliminado: {cliente_eliminado}")

        except IndexError:
            logging.warning("Intento de eliminar sin seleccionar cliente")
            messagebox.showwarning("Error", "Selecciona cliente a eliminar")

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        for c in self.clientes: self.lista.insert(tk.END, str(c))

    def limpiar_campos(self):
        self.ent_nom.delete(0, tk.END)
        self.ent_mail.delete(0, tk.END)

    # Calculadora del valor total
    def calcular(self):
        try:
            # 1. Obtener datos de la UI

            tipo = self.serv_var.get()

            cantidad = float(self.ent_cant.get())

            try:
                descuento = float(self.ent_desc.get())

            except ValueError:
                descuento = 0.0

            con_iva = self.var_iva.get()

            # 2. Instanciar el servicio correcto según la selección
            if tipo == "Sala":
                servicio = ReservaSala("Sala de Juntas")
            elif tipo == "Equipo":
                servicio = AlquilerEquipo("Equipos de Cómputo")
            else:
                servicio = Asesoria("Asesoría Técnica")

            # 3. Calcular y mostrar
            descuento = float(self.ent_desc.get())
            con_iva = self.var_iva.get()
            total = servicio.calcular_costo(cantidad, descuento, con_iva)
            self.lbl_res.config(text=f"${total:,.0f}")  # Formato con comas para miles
            logging.info(
                f"Cálculo exitoso | Servicio: {tipo} | Cantidad: {cantidad} | Descuento: {descuento}% | IVA: {con_iva} | Total: ${total:,.0f}")

        except ValueError as e:
            logging.error(f"Error de valor en calcular: {e}")
            messagebox.showerror("Error de datos", "Por favor ingresa un número válido en cantidad")
        except Exception as e:
            logging.error(f"Error inesperado en calcular: {e}")
            messagebox.showerror("Error", str(e))


# Ventana del login
ventana_login = tk.Tk()
ventana_login.title("Login")
ventana_login.geometry("240x300")
ventana_login.resizable(False, False)

frame_login = tk.Frame(ventana_login, bg=COLOR_PANEL, padx=20, pady=20)
frame_login.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(frame_login, text="INICIAR SESIÓN",
         bg=COLOR_PANEL, fg="black",
         font=("Segoe UI", 16, "bold")).pack(pady=(0, 15))

tk.Label(frame_login, text="Usuario",
         bg=COLOR_PANEL, fg="black",
         font=("Segoe UI", 10)).pack(anchor="w")

entry_usuario = tk.Entry(frame_login,
                         font=("Segoe UI", 11),
                         bg="#1e1e2f",
                         fg="white",
                         insertbackground="white",
                         relief="flat",
                         width=25)
entry_usuario.pack(pady=5, ipady=5)

tk.Label(frame_login, text="Contraseña",
         bg=COLOR_PANEL, fg="black",
         font=("Segoe UI", 10)).pack(anchor="w", pady=(10, 0))

entry_contrasena = tk.Entry(frame_login,
                            font=("Segoe UI", 11),
                            bg="#1e1e2f",
                            fg="white",
                            insertbackground="white",
                            relief="flat",
                            show="*",
                            width=25)
entry_contrasena.pack(pady=5, ipady=5)

tk.Button(frame_login,
          text="Ingresar",
          bg=COLOR_BTN,
          fg="white",
          font=("Segoe UI", 11, "bold"),
          relief="flat",
          cursor="hand2",
          command=verificar_login).pack(fill="x", pady=15, ipady=5)

ventana_login.mainloop()
