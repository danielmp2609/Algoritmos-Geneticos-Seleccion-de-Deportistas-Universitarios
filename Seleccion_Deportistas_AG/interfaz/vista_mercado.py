import tkinter as tk

class VistaMercadoJugadores:
    def __init__(self, master, app_principal):
        self.frame = tk.Frame(master, bg="#0b0f19")
        self.app = app_principal
        
        lbl_info = tk.Label(self.frame, text="👥 BASE DE DATOS COMPLETA DE ASPIRANTES (MEMORIA DINÁMICA)", fg="white", bg="#0b0f19", font=("Segoe UI", 12, "bold"))
        lbl_info.pack(anchor="w", padx=40, pady=(20, 10))

        self.canvas_scroll = tk.Canvas(self.frame, bg="#0b0f19", highlightthickness=0)
        self.scrollbar = tk.Scrollbar(self.frame, orient="vertical", command=self.canvas_scroll.yview)
        self.scroll_content = tk.Frame(self.canvas_scroll, bg="#0b0f19")

        self.scroll_content.bind(
            "<Configure>",
            lambda e: self.canvas_scroll.configure(scrollregion=self.canvas_scroll.bbox("all"))
        )
        self.canvas_scroll.create_window((0, 0), window=self.scroll_content, anchor="nw")
        self.canvas_scroll.configure(yscrollcommand=self.scrollbar.set)

        self.scrollbar.pack(side="right", fill="y")
        self.canvas_scroll.pack(side="left", fill="both", expand=True, padx=40)

    def refrescar_mercado(self):
        for w in self.scroll_content.winfo_children():
            w.destroy()

        jugadores = self.app.banco_jugadores.a_lista_python()
        
        for idx, j in enumerate(jugadores):
            r = idx // 3
            c = idx % 3

            card = tk.Frame(self.scroll_content, bg="#1e293b", highlightbackground="#334155", highlightthickness=1, padx=12, pady=12)
            card.grid(row=r, column=c, padx=10, pady=10, sticky="nsew")

            tk.Label(card, text=j.nombre, fg="#f8fafc", bg="#1e293b", font=("Segoe UI", 11, "bold")).pack(anchor="w")
            tk.Label(card, text=f"Rol: {j.posicion}", fg="#f59e0b", bg="#1e293b", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 4))
            
            stats = (
                f"Velocidad: {j.velocidad}  | Resistencia: {j.resistencia}\n"
                f"Ofensiva: {j.ofensiva}   | Defensa: {j.defensa}\n"
                f"T. Equipo: {j.trabajo_equipo} | Experiencia: {j.experiencia}\n"
                f"➔ Rendimiento Medio: {int(j.obtener_promedio_habilidades())} pts"
            )
            tk.Label(card, text=stats, fg="#94a3b8", bg="#1e293b", font=("Consolas", 8), justify=tk.LEFT).pack(anchor="w", pady=2)

            btn_del = tk.Button(card, text="🗑️ Eliminar de la Lista Enlazada", command=lambda id_j=j.id: self.eliminar_click(id_j), bg="#ef4444", fg="white", font=("Segoe UI", 8, "bold"), relief="flat", cursor="hand2")
            btn_del.pack(fill=tk.X, pady=(6, 0))

    def eliminar_click(self, id_j):
        self.app.banco_jugadores.eliminar(id_j)
        self.app.txt_logs.log(f">> [MEMORIA]: Nodo ID #{id_j} eliminado de la estructura lineal.")
        self.refrescar_mercado()