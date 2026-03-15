import tkinter as tk
from tkinter import messagebox, ttk

class AppGaraje(tk.Tk):
    def __init__(self, servicio):
        super().__init__()
        self.servicio = servicio
        self.title("Sistema de Registro de Garaje")
        self.geometry("600x600") # Tamaño de la ventana
        
        # Configuracion colores de fondo de la ventana principal
        self.configure(bg="#f0f0f0") # Un gris muy claro

        # Configuracion Estilos
        self.style = ttk.Style()
        self.style.theme_use('clam') # Usar un tema base más moderno que el predeterminado
        
        # Estilo para Etiquetas (Labels)
        self.style.configure("TLabel", background="#f0f0f0", font=("Helvetica", 11), foreground="#333")
        
        # Estilo para Botones (TButton)
        self.style.configure("TButton", 
                             font=("Helvetica", 10, "bold"), 
                             background="#4a7abc", # Azul moderno
                             foreground="white",
                             padding=8,
                             relief="flat")
        self.style.map("TButton", background=[('active', '#3a6196')]) # Color al pasar el cursor
        
        # Estilo para la Tabla (Treeview)
        self.style.configure("Treeview", 
                             font=("Helvetica", 10),
                             rowheight=30, # Filas más altas
                             background="white",
                             fieldbackground="white")
        self.style.configure("Treeview.Heading", 
                             font=("Helvetica", 10, "bold"),
                             background="#d3d3d3", # Gris claro para cabeceras
                             foreground="#333")

        # Componentes de la Interfaz
        self._crear_widgets()

    def _crear_widgets(self):
        # Contenedor Principal con márgenes
        main_frame = tk.Frame(self, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)

        # Título de la Sección
        lbl_titulo = ttk.Label(main_frame, text="REGISTRO DE VEHÍCULO", font=("Helvetica", 14, "bold"), anchor="center")
        lbl_titulo.pack(pady=(0, 20), fill=tk.X)

        # Formulario
        form_frame = tk.Frame(main_frame, bg="#f0f0f0")
        form_frame.pack(fill=tk.X)

        ttk.Label(form_frame, text="Placa:").pack(anchor="w")
        self.entry_placa = ttk.Entry(form_frame, font=("Helvetica", 10))
        self.entry_placa.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(form_frame, text="Marca:").pack(anchor="w")
        self.entry_marca = ttk.Entry(form_frame, font=("Helvetica", 10))
        self.entry_marca.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(form_frame, text="Propietario:").pack(anchor="w")
        self.entry_propietario = ttk.Entry(form_frame, font=("Helvetica", 10))
        self.entry_propietario.pack(fill=tk.X, pady=(0, 20))

        # Botones
        btn_frame = tk.Frame(main_frame, bg="#f0f0f0")
        btn_frame.pack(fill=tk.X)
        
        self.btn_agregar = ttk.Button(btn_frame, text="Agregar Vehículo", command=self._agregar)
        self.btn_agregar.pack(side=tk.LEFT, padx=(0, 10), expand=True, fill=tk.X)
        
        self.btn_limpiar = ttk.Button(btn_frame, text="Limpiar Campos", command=self._limpiar_campos)
        self.btn_limpiar.pack(side=tk.LEFT, expand=True, fill=tk.X)

        # Separador visual
        ttk.Separator(main_frame, orient='horizontal').pack(fill='x', pady=25)

        # Sección de Lista
        lbl_lista = ttk.Label(main_frame, text="VEHÍCULOS REGISTRADOS", font=("Helvetica", 12, "bold"), anchor="center")
        lbl_lista.pack(pady=(0, 10), fill=tk.X)

        # Tabla (Treeview) con Scrollbar
        tabla_frame = tk.Frame(main_frame)
        tabla_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(tabla_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.tabla = ttk.Treeview(tabla_frame, 
                                 columns=("Placa", "Marca", "Propietario"), 
                                 show='headings', 
                                 yscrollcommand=scrollbar.set)
        
        self.tabla.heading("Placa", text="Placa")
        self.tabla.heading("Marca", text="Marca")
        self.tabla.heading("Propietario", text="Propietario")
        self.tabla.column("Placa", width=100, anchor="center")
        self.tabla.column("Marca", width=150, anchor="center")
        self.tabla.column("Propietario", width=200)
        
        self.tabla.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.tabla.yview)

    def _agregar(self):
        p = self.entry_placa.get()
        m = self.entry_marca.get()
        prop = self.entry_propietario.get()

        if self.servicio.registrar_vehiculo(p, m, prop):
            self._actualizar_tabla()
            self._limpiar_campos()
            messagebox.showinfo("Éxito", "Vehículo registrado correctamente")
        else:
            messagebox.showwarning("Error", "Todos los campos son obligatorios")

    def _limpiar_campos(self):
        self.entry_placa.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_propietario.delete(0, tk.END)

    def _actualizar_tabla(self):
        # Limpiar tabla actual
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        # Insertar datos desde el servicio
        for v in self.servicio.obtener_todos():
            self.tabla.insert("", tk.END, values=(v.placa, v.marca, v.propietario))