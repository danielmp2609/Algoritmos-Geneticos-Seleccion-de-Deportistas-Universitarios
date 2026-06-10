import tkinter as tk
import math

class VistaGraficosAvanzados:
    def __init__(self, master, app_principal):
        self.frame = tk.Frame(master, bg="#0b0f19")
        self.app = app_principal

        lbl_titulo = tk.Label(
            self.frame, text="📊 PANEL DE CONTROL ESTADÍSTICO - ALGORITMO GENÉTICO",
            fg="#22d3ee", bg="#0b0f19", font=("Arial", 14, "bold"), anchor="w"
        )
        lbl_titulo.pack(fill=tk.X, padx=20, pady=(15, 2))

        lbl_sub = tk.Label(
            self.frame, text="Métricas analíticas en tiempo real de la población e indicadores físicos del cromosoma óptimo.",
            fg="#94a3b8", bg="#0b0f19", font=("Arial", 10, "italic"), anchor="w"
        )
        lbl_sub.pack(fill=tk.X, padx=20, pady=(0, 15))

        self.grid_container = tk.Frame(self.frame, bg="#0b0f19")
        self.grid_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=5)

        self.grid_container.columnconfigure(0, weight=1)
        self.grid_container.columnconfigure(1, weight=1)
        self.grid_container.rowconfigure(0, weight=1)
        self.grid_container.rowconfigure(1, weight=1)

        self.font_titulo_grafico = ("Arial", 11, "bold")
        self.font_ejes = ("Arial", 10, "bold")
        self.font_valores = ("Arial", 10, "bold")

        self.f_dist = tk.LabelFrame(self.grid_container, text=" 📉 Distribución de Aptitud (Fitness) en la Población ", fg="#ffffff", bg="#1e293b", font=self.font_titulo_grafico, bd=1, relief="solid")
        self.f_dist.grid(row=0, column=0, padx=12, pady=12, sticky="nsew")
        self.canvas_dist = tk.Canvas(self.f_dist, bg="#020617", highlightthickness=0)
        self.canvas_dist.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        self.f_radar = tk.LabelFrame(self.grid_container, text=" 🕸️ Balance Táctico y Físico del Equipo Titular ", fg="#ffffff", bg="#1e293b", font=self.font_titulo_grafico, bd=1, relief="solid")
        self.f_radar.grid(row=0, column=1, padx=12, pady=12, sticky="nsew")
        self.canvas_radar = tk.Canvas(self.f_radar, bg="#020617", highlightthickness=0)
        self.canvas_radar.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        self.f_disp = tk.LabelFrame(self.grid_container, text=" 🌌 Mapeo de Aptitud de Todos los Cromosomas ", fg="#ffffff", bg="#1e293b", font=self.font_titulo_grafico, bd=1, relief="solid")
        self.f_disp.grid(row=1, column=0, padx=12, pady=12, sticky="nsew")
        self.canvas_disp = tk.Canvas(self.f_disp, bg="#020617", highlightthickness=0)
        self.canvas_disp.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        self.f_roles = tk.LabelFrame(self.grid_container, text=" 📊 Promedio de Habilidades según el Rol en el Banco ", fg="#ffffff", bg="#1e293b", font=self.font_titulo_grafico, bd=1, relief="solid")
        self.f_roles.grid(row=1, column=1, padx=12, pady=12, sticky="nsew")
        self.canvas_roles = tk.Canvas(self.f_roles, bg="#020617", highlightthickness=0)
        self.canvas_roles.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

    def refrescar_graficos(self):
        self._dibujar_distribucion_fitness()
        self._dibujar_radar_atributos()
        self._dibujar_dispersion_poblacion()
        self._dibujar_barras_roles()

    def _dibujar_distribucion_fitness(self):
        self.canvas_dist.delete("all")
        w, h = self.canvas_dist.winfo_width(), self.canvas_dist.winfo_height()
        if w < 50: w, h = 540, 240

        poblacion = self.app.ag.poblacion
        if not poblacion: return

        scores = [self.app.ag.calcular_fitness(ind) for ind in poblacion]
        conteos = [0, 0, 0, 0]
        for s in scores:
            if s < 25: conteos[0] += 1
            elif s < 50: conteos[1] += 1
            elif s < 75: conteos[2] += 1
            else: conteos[3] += 1

        rangos = ["0 - 25\n[Malo]", "25 - 50\n[Regular]", "50 - 75\n[Aceptable]", "75 - 100\n[Excelente]"]
        colores = ["#ef4444", "#f59e0b", "#3b82f6", "#10b981"]
        margin_b, margin_l = 50, 50
        max_c = max(conteos) if max(conteos) > 0 else 1
        
        self.canvas_dist.create_line(margin_l, 15, margin_l, h - margin_b, fill="#475569", width=2)
        self.canvas_dist.create_line(margin_l, h - margin_b, w - 20, h - margin_b, fill="#475569", width=2)

        for i in range(4):
            val_y = int((max_c / 3) * i)
            y_pos = (h - margin_b) - (val_y / max_c * (h - margin_b - 45))
            self.canvas_dist.create_line(margin_l, y_pos, w - 20, y_pos, fill="#334155", dash=(2, 4))
            self.canvas_dist.create_text(margin_l - 22, y_pos, text=str(val_y), fill="#94a3b8", font=self.font_ejes)

        ancho_barra = (w - margin_l - 30) / 4
        for i in range(4):
            x0 = margin_l + (i * ancho_barra) + 20
            x1 = margin_l + ((i + 1) * ancho_barra) - 20
            alto = (conteos[i] / max_c) * (h - margin_b - 45)
            y0, y1 = h - margin_b - alto, h - margin_b

            if conteos[i] > 0:
                self.canvas_dist.create_rectangle(x0, y0, x1, y1, fill=colores[i], outline="#ffffff", width=1)
                self.canvas_dist.create_text((x0+x1)/2, y0 - 14, text=f"{conteos[i]} Chroms", fill="#ffffff", font=self.font_valores)
            
            self.canvas_dist.create_text((x0+x1)/2, h - margin_b + 20, text=rangos[i], fill="#cbd5e1", font=self.font_ejes, justify=tk.CENTER)

    def _dibujar_radar_atributos(self):
        self.canvas_radar.delete("all")
        w, h = self.canvas_radar.winfo_width(), self.canvas_radar.winfo_height()
        if w < 50: w, h = 540, 240

        cx, cy = w / 2, h / 2 - 5
        radio_max = min(cx, cy) - 45
        jugadores = [self.app.banco_jugadores.buscar_por_id(id_j) for id_j in self.app.alineacion_actual if id_j and id_j != 0]
        
        stats = {"ATAQUE": 0, "DEFENSA": 0, "VELOCIDAD": 0, "RESISTENCIA": 0}
        if jugadores:
            stats["ATAQUE"] = sum(j.ofensiva for j in jugadores) / len(jugadores)
            stats["DEFENSA"] = sum(j.defensa for j in jugadores) / len(jugadores)
            stats["VELOCIDAD"] = sum(j.velocidad for j in jugadores) / len(jugadores)
            stats["RESISTENCIA"] = sum(j.resistencia for j in jugadores) / len(jugadores)

        claves = list(stats.keys())
        angulos = [i * (2 * math.pi / 4) - math.pi/2 for i in range(4)]

        for nivel in [25, 50, 75, 100]:
            r_n = (nivel / 100.0) * radio_max
            puntos = [(cx + r_n * math.cos(a), cy + r_n * math.sin(a)) for a in angulos]
            for i in range(4):
                self.canvas_radar.create_line(puntos[i][0], puntos[i][1], puntos[(i+1)%4][0], puntos[(i+1)%4][1], fill="#334155", width=1)
            self.canvas_radar.create_text(cx + 10, cy - r_n, text=f"{nivel}%", fill="#64748b", font=("Arial", 9))

        for idx, angle in enumerate(angulos):
            fx = cx + radio_max * math.cos(angle)
            fy = cy + radio_max * math.sin(angle)
            self.canvas_radar.create_line(cx, cy, fx, fy, fill="#475569", width=1)
            
            desp_x = 45 * math.cos(angle)
            desp_y = 22 * math.sin(angle)
            self.canvas_radar.create_text(fx + desp_x, fy + desp_y, text=claves[idx], fill="#38bdf8", font=self.font_ejes)

        puntos_j = [(cx + ((stats[claves[i]]/100.0)*radio_max)*math.cos(angulos[i]), cy + ((stats[claves[i]]/100.0)*radio_max)*math.sin(angulos[i])) for i in range(4)]
        for i in range(4):
            self.canvas_radar.create_line(puntos_j[i][0], puntos_j[i][1], puntos_j[(i+1)%4][0], puntos_j[(i+1)%4][1], fill="#22d3ee", width=3)
            self.canvas_radar.create_oval(puntos_j[i][0]-5, puntos_j[i][1]-5, puntos_j[i][0]+5, puntos_j[i][1]+5, fill="#f59e0b", outline="#ffffff", width=1)

    def _dibujar_dispersion_poblacion(self):
        self.canvas_disp.delete("all")
        w, h = self.canvas_disp.winfo_width(), self.canvas_disp.winfo_height()
        if w < 50: w, h = 540, 240

        poblacion = self.app.ag.poblacion
        if not poblacion: return

        margin_b, margin_l = 50, 55
        
        self.canvas_disp.create_line(margin_l, 15, margin_l, h - margin_b, fill="#475569", width=2)
        self.canvas_disp.create_line(margin_l, h - margin_b, w - 20, h - margin_b, fill="#475569", width=2)
        
        self.canvas_disp.create_text(w / 2 + 15, h - 16, text="Índice Posicional del Cromosoma (Población)", fill="#cbd5e1", font=self.font_ejes)
        self.canvas_disp.create_text(16, h / 2, text="Aptitud (Pts)", fill="#cbd5e1", font=self.font_ejes, angle=90)

        for f_linea in [25, 50, 75, 100]:
            y_linea = (h - margin_b) - (f_linea / 100.0 * (h - margin_b - 40))
            self.canvas_disp.create_line(margin_l, y_linea, w - 20, y_linea, fill="#232d3f", dash=(1, 4))
            self.canvas_disp.create_text(margin_l - 22, y_linea, text=f"{f_linea}", fill="#64748b", font=self.font_ejes)

        paso_x = (w - margin_l - 35) / len(poblacion)
        for idx, ind in enumerate(poblacion):
            fit = self.app.ag.calcular_fitness(ind)
            cx = margin_l + (idx * paso_x) + 10
            cy = (h - margin_b) - (fit / 100.0 * (h - margin_b - 40))
            
            color_nodo = "#10b981" if fit >= 80 else "#3b82f6" if fit >= 50 else "#ef4444"
            self.canvas_disp.create_oval(cx-4, cy-4, cx+4, cy+4, fill=color_nodo, outline="#ffffff", width=1)

    def _dibujar_barras_roles(self):
        self.canvas_roles.delete("all")
        w, h = self.canvas_roles.winfo_width(), self.canvas_roles.winfo_height()
        if w < 50: w, h = 540, 240

        todos = self.app.banco_jugadores.a_lista_python()
        roles = ["Punta", "Central", "Líbero", "Armador"]
        promedios = [0.0, 0.0, 0.0, 0.0]

        for idx, rol in enumerate(roles):
            filtrados = [j.obtener_promedio_habilidades() for j in todos if j.posicion.lower().strip() == rol.lower()]
            if filtrados:
                promedios[idx] = sum(filtrados) / len(filtrados)

        margin_b, margin_l = 50, 55
        self.canvas_roles.create_line(margin_l, 15, margin_l, h - margin_b, fill="#475569", width=2)
        self.canvas_roles.create_line(margin_l, h - margin_b, w - 20, h - margin_b, fill="#475569", width=2)

        for f_val in [25, 50, 75, 100]:
            y_val = (h - margin_b) - (f_val / 100.0 * (h - margin_b - 40))
            self.canvas_roles.create_line(margin_l, y_val, w - 20, y_val, fill="#232d3f", dash=(2, 4))
            self.canvas_roles.create_text(margin_l - 22, y_val, text=f"{f_val}%", fill="#64748b", font=self.font_ejes)

        ancho_barra = (w - margin_l - 30) / 4
        for i in range(4):
            x0 = margin_l + (i * ancho_barra) + 25
            x1 = margin_l + ((i + 1) * ancho_barra) - 25
            alto = (promedios[i] / 100.0) * (h - margin_b - 40)
            y0, y1 = h - margin_b - alto, h - margin_b

            self.canvas_roles.create_rectangle(x0, y0, x1, y1, fill="#a855f7", outline="#ffffff", width=1)
            self.canvas_roles.create_text((x0+x1)/2, y0 - 14, text=f"{promedios[i]:.1f}%", fill="#ffffff", font=self.font_valores)
            self.canvas_roles.create_text((x0+x1)/2, h - margin_b + 20, text=roles[i], fill="#cbd5e1", font=self.font_ejes)