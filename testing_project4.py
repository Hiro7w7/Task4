import tkinter as tk
from tkinter import messagebox
from abc import ABC, abstractmethod


# =========================
# LÓGICA DE SERVICIOS
# =========================
usuario_correcto = "admin"
contrasena_correcta = "1234"

# Verificamo el login
def verificar_login():
    usuario = entry_usuario.get()
    contrasena = entry_contrasena.get()

    if usuario == usuario_correcto and contrasena == contrasena_correcta:
        messagebox.showinfo("Login", "Welcome!")
        ventana_login.destroy()
        if __name__ == "__main__":
            root = tk.Tk()
            app = App(root)
            root.mainloop()
        return


    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos, intente nuevamente")


class Servicio(ABC):
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def calcular_costo(self, valor): pass


class ReservaSala(Servicio):
    def calcular_costo(self, horas): return horas * 5000


class AlquilerEquipo(Servicio):
    def calcular_costo(self, dias): return dias * 20000


class Asesoria(Servicio):
    def calcular_costo(self, horas): return horas * 30000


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
        self.frame_cli = tk.LabelFrame(root, text=" Gestión de Clientes ", bg="white", padx=15, pady=15,
                                       font=("Arial", 10, "bold"))
        self.frame_cli.pack(side="left", padx=20, pady=20, fill="both", expand=True)

        tk.Label(self.frame_cli, text="Nombre:", bg="white").pack(anchor="w")
        self.ent_nom = tk.Entry(self.frame_cli, font=("Arial", 11))
        self.ent_nom.pack(fill="x", pady=5)

        tk.Label(self.frame_cli, text="Email:", bg="white").pack(anchor="w")
        self.ent_mail = tk.Entry(self.frame_cli, font=("Arial", 11))
        self.ent_mail.pack(fill="x", pady=5)

        # Botonera CRUD
        btn_f = tk.Frame(self.frame_cli, bg="white")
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
        self.frame_serv = tk.LabelFrame(root, text=" Calculadora de Servicios ", bg="white", padx=15, pady=15,
                                        font=("Arial", 10, "bold"))
        self.frame_serv.pack(side="right", padx=20, pady=20, fill="y")

        tk.Label(self.frame_serv, text="Tipo de Servicio:", bg="white").pack(anchor="w")
        self.serv_var = tk.StringVar(value="Sala")
        self.menu_serv = tk.OptionMenu(self.frame_serv, self.serv_var, "Sala", "Equipo", "Asesoria")
        self.menu_serv.pack(pady=10, fill="x")

        tk.Label(self.frame_serv,
                 text="Cantidad (Hrs/Días) \n (Los servicios de sala y asesoria se calculan SOLO por horas):",
                 bg="white").pack(anchor="w")
        self.ent_cant = tk.Entry(self.frame_serv, font=("Arial", 14), justify="center", width=15)
        self.ent_cant.pack(pady=5)

        self.lbl_res = tk.Label(self.frame_serv, text="$0", font=("Arial", 22, "bold"), fg="#6f42c1", bg="white")
        self.lbl_res.pack(pady=40)

        tk.Button(self.frame_serv, text="⚡ CALCULAR COSTO", bg="#6f42c1", fg="white", font=("Arial", 10, "bold"),
                  height=2, command=self.calcular).pack(fill="x")

    # --- MÉTODOS CLIENTES ---
    def agregar_cli(self):
        if self.ent_nom.get() and self.ent_mail.get():
            self.clientes.append(Cliente(self.ent_nom.get(), self.ent_mail.get()))
            self.actualizar_lista()
            self.limpiar_campos()
        else:
            messagebox.showwarning("Error", "Llena todos los campos")

    def cargar_cli(self):
        try:
            self.indice_seleccionado = self.lista.curselection()[0]
            c = self.clientes[self.indice_seleccionado]
            self.ent_nom.delete(0, tk.END)
            self.ent_nom.insert(0, c.nombre)
            self.ent_mail.delete(0, tk.END)
            self.ent_mail.insert(0, c.email)
        except:
            messagebox.showwarning("Atención", "Selecciona un cliente")

    def modificar_cli(self):
        if self.indice_seleccionado is not None:
            self.clientes[self.indice_seleccionado].nombre = self.ent_nom.get()
            self.clientes[self.indice_seleccionado].email = self.ent_mail.get()
            self.actualizar_lista()
            self.limpiar_campos()
            self.indice_seleccionado = None
            messagebox.showinfo("OK", "Cliente actualizado")
        else:
            messagebox.showwarning("Error", "Carga un cliente primero")

    def eliminar_cli(self):
        try:
            idx = self.lista.curselection()[0]
            self.clientes.pop(idx)
            self.actualizar_lista()
            self.limpiar_campos()
        except:
            messagebox.showwarning("Error", "Selecciona cliente a eliminar")

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        for c in self.clientes: self.lista.insert(tk.END, str(c))

    def limpiar_campos(self):
        self.ent_nom.delete(0, tk.END)
        self.ent_mail.delete(0, tk.END)

    # Calculadora
    def calcular(self):
        try:
            # 1. Obtener datos de la UI
            tipo = self.serv_var.get()
            cantidad = float(self.ent_cant.get())
            # 2. Instanciar el servicio correcto según la selección
            if tipo == "Sala":
                servicio = ReservaSala("Sala de Juntas")
            elif tipo == "Equipo":
                servicio = AlquilerEquipo("Equipos de Cómputo")
            else:
                servicio = Asesoria("Asesoría Técnica")

            # 3. Calcular y mostrar
            total = servicio.calcular_costo(cantidad)
            self.lbl_res.config(text=f"${total:,.0f}")  # Formato con comas para miles

        except ValueError:
            messagebox.showerror("Error de datos", "Por favor ingresa un número válido en cantidad")
        except Exception as e:
            messagebox.showerror("Error", str(e))

# Ventana del login
ventana_login = tk.Tk()
ventana_login.title("Login")
ventana_login.geometry("300x200")
ventana_login.config(bg="lightblue")

# labels
label_usuario = tk.Label(ventana_login, text="User", bg="lightblue")
label_usuario.pack(pady=5)

entry_usuario = tk.Entry(ventana_login)
entry_usuario.pack(pady=5)

label_contrasena = tk.Label(ventana_login, text="Password", bg="lightblue")
label_contrasena.pack(pady=5)

entry_contrasena = tk.Entry(ventana_login, show="*")
entry_contrasena.pack(pady=5)

# Botón de login
boton_login = tk.Button(ventana_login, text="Login", command=verificar_login)
boton_login.pack(pady=15)

label_credenciales = tk.Label(ventana_login, text="User/pass: admin/1234", bg="lightblue")
label_credenciales.pack(pady=5)


ventana_login.mainloop()
