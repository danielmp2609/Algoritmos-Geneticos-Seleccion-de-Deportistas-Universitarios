import tkinter as tk
from tkinter import ttk

class VistaConfiguracion:
    def __init__(self, master, app_principal):
        self.frame = tk.Frame(master, bg="#0b0f19")
        self.app = app_principal

        f_reg = tk.LabelFrame(self.frame, text=" Reclutamiento de Alumnos (Parámetros Completos) ", fg="white", bg="#1e293b", bd=0, highlightbackground="#334155", highlightthickness=1, padx=15, pady=15)
        f_reg.pack(fill=tk.BOTH, expand=True, padx=40, pady=20)

        f_reg.columnconfigure(1, weight=1)

        tk.Label(f_reg, text="Nombre Completo:", fg="#cbd5e1", bg="#1e293b", font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w", pady=4)
        self.ent_nombre = tk.Entry(f_reg, bg="#0f172a", fg="white", bd=0, highlightbackground="#475569", highlightthickness=1, font=("Segoe UI", 10))
        self.ent_nombre.grid(row=0, column=1, sticky="ew", padx=10, pady=4)

        tk.Label(f_reg, text="Posición en Campo:", fg="#cbd5e1", bg="#1e293b", font=("Segoe UI", 10)).grid(row=1, column=0, sticky="w", pady=4)
        self.cmb_pos = ttk.Combobox(f_reg, values=["Armador", "Central", "Líbero", "Punta"], state="readonly", font=("Segoe UI", 10))
        self.cmb_pos.set("Punta")
        self.cmb_pos.grid(row=1, column=1, sticky="w", padx=10, pady=4)

        self.sliders = {}
        habilidades = [
            ("Velocidad", 2), ("Resistencia", 3), 
            ("Ofensiva", 4), ("Defensa", 5), 
            ("Trabajo Equipo", 6), ("Experiencia", 7)
        ]

        for hab, fila in habilidades:
            tk.Label(f_reg, text=f"{hab} (1-100):", fg="#cbd5e1", bg="#1e293b", font=("Segoe UI", 10)).grid(row=fila, column=0, sticky="w", pady=2)
            slider = tk.Scale(f_reg, from_=1, to_=100, orient=tk.HORIZONTAL, bg="#1e293b", fg="white", highlightthickness=0, bd=0, width=10)
            slider.set(75)
            slider.grid(row=fila, column=1, sticky="ew", padx=10, pady=2)
            self.sliders[hab.lower().replace(" ", "_")] = slider

        btn_g = tk.Button(f_reg, text="💾 Insertar Estudiante en Lista Enlazada", command=self.guardar, bg="#2563eb", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", pady=6, cursor="hand2")
        btn_g.grid(row=8, column=0, columnspan=2, pady=(15, 0), sticky="ew")

    def guardar(self):
        nom = self.ent_nombre.get().strip()
        pos = self.cmb_pos.get()
        if nom:
            self.app.agregar_jugador_sistema(
                nom, pos,
                self.sliders["velocidad"].get(),
                self.sliders["resistencia"].get(),
                self.sliders["ofensiva"].get(),
                self.sliders["defensa"].get(),
                self.sliders["trabajo_equipo"].get(),
                self.sliders["experiencia"].get()
            )
            self.ent_nombre.delete(0, tk.END)