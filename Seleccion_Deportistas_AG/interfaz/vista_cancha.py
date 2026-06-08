import tkinter as tk

class VistaCanchaInteractiva:
    def __init__(self, master, app_principal):
        self.frame = tk.Frame(master, bg="#0b0f19")
        self.app = app_principal
        
        self.jugador_seleccionado_id = None
        self.widget_arrastrándose = None

        self.frame_izquierda = tk.Frame(self.frame, bg="#0b0f19", width=220)
        self.frame_izquierda.pack(side=tk.LEFT, fill=tk.Y, padx=(10, 5), pady=15)
        self.frame_izquierda.pack_propagate(False)

        self.frame_metricas_globales = tk.LabelFrame(
            self.frame_izquierda, text=" 📊 Balance Físico Colectivo ", 
            fg="#f1f5f9", bg="#111827", bd=0, highlightbackground="#1f2937", 
            highlightthickness=1, padx=10, pady=10
        )
        self.frame_metricas_globales.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.lbl_stats_globales = tk.Label(self.frame_metricas_globales, text="", fg="#94a3b8", bg="#111827", font=("Segoe UI", 9, "italic"), justify=tk.LEFT)
        self.lbl_stats_globales.pack(fill=tk.X, pady=5)

        self.frame_grafica = tk.LabelFrame(
            self.frame_izquierda, text=" 📈 Convergencia Genética ", 
            fg="#f1f5f9", bg="#111827", bd=0, highlightbackground="#1f2937", 
            highlightthickness=1, height=180
        )
        self.frame_grafica.pack(fill=tk.X, side=tk.BOTTOM)
        self.frame_grafica.pack_propagate(False)

        self.canvas_grafica = tk.Canvas(self.frame_grafica, bg="#020617", highlightthickness=0)
        self.canvas_grafica.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # --- PANEL CENTRAL: LA CANCHA ---
        frame_cancha_container = tk.Frame(self.frame, bg="#0b0f19")
        frame_cancha_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=15)

        self.canvas_cancha = tk.Canvas(frame_cancha_container, width=380, height=480, bg="#1e3a8a", highlightthickness=0)
        self.canvas_cancha.pack(expand=True)

        # --- PANEL DERECHO: SUPLENTES ---
        self.frame_banco_wrapper = tk.LabelFrame(
            self.frame, text=" 🔁 Categorías de Suplentes ", 
            fg="#f1f5f9", bg="#111827", bd=0, highlightbackground="#1f2937", 
            highlightthickness=1, padx=5, pady=5, width=310
        )
        self.frame_banco_wrapper.pack(side=tk.RIGHT, fill=tk.Y, padx=(5, 10), pady=15)
        self.frame_banco_wrapper.pack_propagate(False)

        self.canvas_suplentes = tk.Canvas(self.frame_banco_wrapper, bg="#111827", highlightthickness=0)
        self.scrollbar_suplentes = tk.Scrollbar(self.frame_banco_wrapper, orient="vertical", command=self.canvas_suplentes.yview)
        self.frame_lista_suplentes = tk.Frame(self.canvas_suplentes, bg="#111827")

        self.frame_lista_suplentes.bind(
            "<Configure>",
            lambda e: self.canvas_suplentes.configure(scrollregion=self.canvas_suplentes.bbox("all"))
        )
        self.canvas_suplentes.create_window((0, 0), window=self.frame_lista_suplentes, anchor="nw", width=280)
        self.canvas_suplentes.configure(yscrollcommand=self.scrollbar_suplentes.set)

        self.scrollbar_suplentes.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas_suplentes.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.canvas_suplentes.bind_all("<MouseWheel>", self._procesar_scroll_rueda)

    def _procesar_scroll_rueda(self, event):
        if event.delta:
            self.canvas_suplentes.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def pintar_escenario(self, lista_titulares_ids):
        self.canvas_cancha.delete("all")
        
        # Perímetro
        self.canvas_cancha.create_rectangle(15, 45, 365, 465, outline="#ffffff", width=2)
        self.canvas_cancha.create_rectangle(10, 15, 370, 45, fill="#f59e0b", outline="#d97706", width=1)
        self.canvas_cancha.create_text(190, 30, text="════════ RED / MALLA REGLAMENTARIA ════════", fill="#000000", font=("Segoe UI", 7, "bold"))
        self.canvas_cancha.create_line(15, 185, 365, 185, fill="#ffffff", width=2, dash=(6, 4))
        
        self.canvas_cancha.create_text(190, 110, text="ZONA DE ATAQUE", fill="#1d4ed8", font=("Segoe UI", 8, "bold"))
        self.canvas_cancha.create_text(190, 320, text="ZONA DE DEFENSA (ZAGUERO)", fill="#172554", font=("Segoe UI", 8, "bold"))

        posiciones = [
            {"x": 25,  "y": 65,  "rol": "PUNTA (Posición 4)"},
            {"x": 145, "y": 95,  "rol": "CENTRAL (Posición 3)"},
            {"x": 265, "y": 65,  "rol": "OPUESTO (Posición 2)"},
            {"x": 25,  "y": 245, "rol": "ZAGUERO IZQ (Posición 5)"},
            {"x": 145, "y": 275, "rol": "LÍBERO (Posición 6)"},
            {"x": 265, "y": 245, "rol": "ZAGUERO DER (Posición 1)"}
        ]

        for idx, pos in enumerate(posiciones):
            id_j = lista_titulares_ids[idx] if idx < len(lista_titulares_ids) else None
            if id_j and id_j != 0:
                j = self.app.banco_jugadores.buscar_por_id(id_j)
                if j: self._dibujar_tarjeta_nativa(pos["x"], pos["y"], pos["rol"], j, idx)
                else: self._dibujar_tarjeta_vacia(pos["x"], pos["y"], pos["rol"], idx)
            else:
                self._dibujar_tarjeta_vacia(pos["x"], pos["y"], pos["rol"], idx)

        self._cargar_suplentes_por_roles(lista_titulares_ids)
        self._actualizar_panel_metricas_izquierdo(lista_titulares_ids)
        self._dibujar_grafica_convergencia()

    def _dibujar_tarjeta_nativa(self, x, y, rol, jugador, index_titular):
        color_borde = "#f59e0b" if "LÍBERO" in rol else "#10b981"
        self.canvas_cancha.create_rectangle(x, y, x + 110, y + 85, fill="#0f172a", outline=color_borde, width=2)
        
        self.canvas_cancha.create_text(x + 5, y + 12, text=rol, fill="#60a5fa", font=("Segoe UI", 7, "bold"), anchor="w")
        self.canvas_cancha.create_text(x + 5, y + 28, text=jugador.nombre, fill="#f8fafc", font=("Segoe UI", 8, "bold"), anchor="w")
        
        l1 = f"{jugador.posicion}"
        l2 = f"Atq:{jugador.ofensiva} | Def:{jugador.defensa}"
        l3 = f"Aptitud:{int(jugador.obtener_promedio_habilidades())} pts"
        
        self.canvas_cancha.create_text(x + 5, y + 46, text=l1, fill="#94a3b8", font=("Consolas", 7), anchor="w")
        self.canvas_cancha.create_text(x + 5, y + 59, text=l2, fill="#34d399", font=("Consolas", 7), anchor="w")
        self.canvas_cancha.create_text(x + 5, y + 73, text=l3, fill="#22d3ee", font=("Consolas", 7), anchor="w")

        zona_click = self.canvas_cancha.create_rectangle(x, y, x + 110, y + 85, fill="", outline="")
        self.canvas_cancha.tag_bind(zona_click, "<Button-1>", lambda e, idx=index_titular: self.procesar_soltado_mouse(idx))

    def _dibujar_tarjeta_vacia(self, x, y, rol, index_titular):
        self.canvas_cancha.create_rectangle(x, y, x + 110, y + 85, fill="#111827", outline="#334155", width=1, dash=(4,2))
        self.canvas_cancha.create_text(x + 5, y + 15, text=rol, fill="#475569", font=("Segoe UI", 7, "bold"), anchor="w")
        self.canvas_cancha.create_text(x + 5, y + 45, text="[ VACÍO ]", fill="#64748b", font=("Segoe UI", 8, "italic"), anchor="w")
        
        zona_click = self.canvas_cancha.create_rectangle(x, y, x + 110, y + 85, fill="", outline="")
        self.canvas_cancha.tag_bind(zona_click, "<Button-1>", lambda e, idx=index_titular: self.procesar_soltado_mouse(idx))

    def _dibujar_grafica_convergencia(self):
        self.canvas_grafica.delete("all")
        historial = []
        if self.app.ag and hasattr(self.app.ag, 'historial_fitness'):
            historial = self.app.ag.historial_fitness

        if len(historial) < 2:
            self.canvas_grafica.create_text(100, 80, text="Esperando ciclos de\nevolución de la IA...", fill="#475569", font=("Segoe UI", 8, "italic"), justify=tk.CENTER)
            return

        w_canvas = 190
        h_canvas = 140
        max_f = max(historial)
        min_f = min(historial)
        rango = (max_f - min_f) if (max_f - min_f) > 0 else 1

        puntos = []
        paso_x = w_canvas / (len(historial) - 1)
        
        for idx, fit in enumerate(historial):
            x = 5 + (idx * paso_x)
            y = h_canvas - 10 - ((fit - min_f) / rango * (h_canvas - 30))
            puntos.append((x, y))

        for i in range(len(puntos) - 1):
            self.canvas_grafica.create_line(puntos[i][0], puntos[i][1], puntos[i+1][0], puntos[i+1][1], fill="#10b981", width=2)
        
        self.canvas_grafica.create_oval(puntos[-1][0]-2.5, puntos[-1][1]-2.5, puntos[-1][0]+2.5, puntos[-1][1]+2.5, fill="#f59e0b", outline="")
        self.canvas_grafica.create_text(w_canvas - 35, h_canvas - 12, text=f"Fit: {historial[-1]:.1f}", fill="#f8fafc", font=("Consolas", 8, "bold"))

    def _cargar_suplentes_por_roles(self, lista_titulares_ids):
        for w in self.frame_lista_suplentes.winfo_children():
            w.destroy()

        todos_jugadores = self.app.banco_jugadores.a_lista_python()
        roles_orden = ["Punta", "Central", "Líbero", "Armador"]
        
        for rol in roles_orden:
            filtrados = [j for j in todos_jugadores if j.posicion.lower().strip() == rol.lower() and j.id not in lista_titulares_ids]
            if not filtrados: continue

            lbl_header = tk.Label(self.frame_lista_suplentes, text=f"🔹 {rol.upper()}S", fg="#60a5fa", bg="#111827", font=("Segoe UI", 9, "bold"), anchor="w")
            lbl_header.pack(fill=tk.X, pady=(6, 2), padx=5)

            for j in filtrados:
                info_banco = f"🏃 {j.nombre}\n A:{j.ofensiva} D:{j.defensa} V:{j.velocidad} R:{j.resistencia}"
                lbl_item = tk.Label(self.frame_lista_suplentes, text=info_banco, fg="#f8fafc", bg="#1e293b", font=("Segoe UI", 8), anchor="w", justify=tk.LEFT, cursor="hand2", padx=8, pady=6, highlightbackground="#334155", highlightthickness=1)
                lbl_item.pack(fill=tk.X, pady=2, padx=10)

                lbl_item.bind("<Enter>", lambda e, w=lbl_item: w.config(bg="#334155", fg="#22d3ee"))
                lbl_item.bind("<Leave>", lambda e, w=lbl_item: w.config(bg="#1e293b", fg="#f8fafc"))
                lbl_item.bind("<ButtonPress-1>", lambda e, id_jugador=j.id: self.iniciar_arrastre(id_jugador))

    def iniciar_arrastre(self, id_jugador):
        self.jugador_seleccionado_id = id_jugador
        if self.widget_arrastrándose is not None:
            try: self.widget_arrastrándose.destroy()
            except: pass
            self.widget_arrastrándose = None
        
        self.widget_arrastrándose = tk.Label(self.frame.winfo_toplevel(), text="🔄 Selección de Suplente activa. Haga CLIC sobre la posición de la cancha para confirmar el cambio.", bg="#f59e0b", fg="#000000", font=("Segoe UI", 9, "bold"), padx=15, pady=6)
        self.widget_arrastrándose.pack(side=tk.BOTTOM, fill=tk.X, padx=20, pady=5)

    def procesar_soltado_mouse(self, index_titular):
        if self.widget_arrastrándose is not None:
            try: self.widget_arrastrándose.destroy()
            except: pass
            self.widget_arrastrándose = None

        if self.jugador_seleccionado_id is not None:
            id_entrante = self.jugador_seleccionado_id
            self.jugador_seleccionado_id = None
            self.app.sobreescribir_alineacion_manual(index_titular, id_entrante)

    def _actualizar_panel_metricas_izquierdo(self, lista_titulares_ids):
        jugadores = [self.app.banco_jugadores.buscar_por_id(id_j) for id_j in lista_titulares_ids if id_j and id_j != 0]
        if not jugadores:
            self.lbl_stats_globales.config(text="Cancha Vacía.\nAsigne jugadores para\ncalcular promedios.", fg="#64748b", bg="#111827", font=("Segoe UI", 9, "italic"))
            return
        
        avg_atq = sum(j.ofensiva for j in jugadores) / len(jugadores)
        avg_def = sum(j.defensa for j in jugadores) / len(jugadores)
        avg_vel = sum(j.velocidad for j in jugadores) / len(jugadores)
        avg_res = sum(j.resistencia for j in jugadores) / len(jugadores)
        
        formato = (
            f"⚡ DESEMPEÑO TITULAR:\n\n"
            f"⚔️ Ataque Grupal:\n  {avg_atq:.1f} / 100\n\n"
            f"🛡️ Defensa Grupal:\n  {avg_def:.1f} / 100\n\n"
            f"🏃 Velocidad Media:\n  {avg_vel:.1f} / 100\n\n"
            f"🫁 Resistencia:\n  {avg_res:.1f} / 100\n\n"
            f"----------------------\n"
            f"📋 Roles Cubiertos:\n"
        )
        
        posiciones_activas = {j.posicion for j in jugadores}
        for pos in ["Armador", "Central", "Líbero", "Punta"]:
            icono = "✅" if pos in posiciones_activas else "❌"
            formato += f"  {icono} {pos}\n"
            
        self.lbl_stats_globales.config(text=formato, fg="#e2e8f0", bg="#111827", font=("Consolas", 9), justify=tk.LEFT)

    def finalizar_arrastre(self, event): pass
    def movimiento_arrastre(self, event): pass