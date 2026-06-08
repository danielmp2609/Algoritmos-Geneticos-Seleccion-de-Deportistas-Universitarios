import tkinter as tk
from interfaz.componentes import ConsolaEvolutiva
from interfaz.vista_config import VistaConfiguracion
from interfaz.vista_mercado import VistaMercadoJugadores
from interfaz.vista_cancha import VistaCanchaInteractiva
from estructuras.lista_deportistas import ListaDeportistas
from algoritmo.deportista import Deportista
from algoritmo.genetico import AlgoritmoGeneticoHanoiVoleibol

class DashboardPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title("SISTEMA DE PLANIFICACIÓN DE VOLEIBOL - IA CECAR")
        self.root.state("zoomed")
        self.root.configure(bg="#0b0f19")

        self.contador_generaciones = 0
        self.conteo_estancamiento = 0
        self.ultimo_fitness_maximo = 0.0
        self.alineacion_actual = [0, 0, 0, 0, 0, 0]
        self.id_counter = 1

        self.banco_jugadores = ListaDeportistas()
        self._inicializar_banco_datos()

        self.ag = AlgoritmoGeneticoHanoiVoleibol(self.banco_jugadores, 40, 0.85, 0.12)
        self.ag.generar_poblacion_inicial()
        self.ag.historial_fitness = []

        self._disenar_entorno_visual()
        
        self.vista_cancha.pintar_escenario(self.alineacion_actual)
        self.cambiar_vista(self.vista_cancha.frame)

    def _disenar_entorno_visual(self):
        top_bar = tk.Frame(self.root, bg="#111827", height=50, highlightbackground="#1f2937", highlightthickness=1)
        top_bar.pack(fill=tk.X)
        top_bar.pack_propagate(False)
        
        tk.Label(top_bar, text="CECAR • OPTIMIZACIÓN EVOLUTIVA DE RECLUTAMIENTO", fg="#3b82f6", bg="#111827", font=("Segoe UI", 11, "bold")).pack(side=tk.LEFT, padx=20)
        self.lbl_score = tk.Label(top_bar, text="PUNTUACIÓN DEL EQUIPO: 0.00 / 100 PTS", fg="#34d399", bg="#111827", font=("Consolas", 11, "bold"))
        self.lbl_score.pack(side=tk.RIGHT, padx=20)

        body = tk.Frame(self.root, bg="#0b0f19")
        body.pack(fill=tk.BOTH, expand=True)

        sidebar = tk.Frame(body, bg="#111827", width=230, highlightbackground="#1f2937", highlightthickness=1)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)

        def btn_menu(texto, comando, color_f="#1f2937"):
            return tk.Button(sidebar, text=texto, command=comando, bg=color_f, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", activebackground="#2563eb", activeforeground="white", pady=8, cursor="hand2")

        btn_menu("🏟️ Pizarra de Cancha", lambda: self.cambiar_vista(self.vista_cancha.frame)).pack(fill=tk.X, padx=10, pady=3)
        btn_menu("➕ Registrar Alumno", lambda: self.cambiar_vista(self.vista_config.frame)).pack(fill=tk.X, padx=10, pady=3)
        btn_menu("👥 Ver Banco Completo", lambda: self.abrir_banco_completo()).pack(fill=tk.X, padx=10, pady=3)
        
        f_params = tk.LabelFrame(sidebar, text=" Calibración de IA ", fg="#64748b", bg="#111827", font=("Segoe UI", 8, "bold"), bd=0, highlightbackground="#1f2937", highlightthickness=1, padx=5, pady=5)
        f_params.pack(fill=tk.X, padx=10, pady=10)

        self.e_pob = self._crear_campo_sidebar(f_params, "Población (N):", "40")
        self.e_cru = self._crear_campo_sidebar(f_params, "Tasa Cruce:", "0.85")
        self.e_mut = self._crear_campo_sidebar(f_params, "Tasa Mutación:", "0.12")

        self.btn_evolucionar = tk.Button(sidebar, text="⚡ Ejecutar IA (Evolucionar)", command=self.ejecutar_ia, bg="#2563eb", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", activebackground="#1d4ed8", activeforeground="white", pady=10, cursor="hand2")
        self.btn_evolucionar.pack(fill=tk.X, padx=10, pady=5)

        self.lbl_contador_gen = tk.Label(sidebar, text="Generación actual: 0", fg="#94a3b8", bg="#111827", font=("Segoe UI", 9, "bold"))
        self.lbl_contador_gen.pack(fill=tk.X, pady=5)

        self.btn_reiniciar = tk.Button(sidebar, text="🔄 Reiniciar Todo", command=self.reiniciar_aplicacion, bg="#ef4444", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", activebackground="#dc2626", activeforeground="white", pady=6, cursor="hand2")
        self.btn_reiniciar.pack(fill=tk.X, padx=10, pady=10)

        self.workspace = tk.Frame(body, bg="#0b0f19")
        self.workspace.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15, pady=15)

        self.vista_config = VistaConfiguracion(self.workspace, self)
        self.vista_mercado = VistaMercadoJugadores(self.workspace, self)
        self.vista_cancha = VistaCanchaInteractiva(self.workspace, self)

        self.txt_logs = ConsolaEvolutiva(self.root)
        self.txt_logs.frame.pack(fill=tk.X, side=tk.BOTTOM, padx=15, pady=(0, 15))

    def _crear_campo_sidebar(self, master, text_lbl, default_val):
        tk.Label(master, text=text_lbl, fg="#94a3b8", bg="#111827", font=("Segoe UI", 8)).pack(anchor="w", padx=2)
        e = tk.Entry(master, bg="#0f172a", fg="white", bd=0, highlightbackground="#334155", highlightthickness=1, font=("Consolas", 9, "bold"), justify=tk.CENTER)
        e.insert(0, default_val)
        e.pack(fill=tk.X, pady=(2, 6), padx=2)
        return e

    def cambiar_vista(self, frame_destino):
        self.vista_config.frame.pack_forget()
        self.vista_mercado.frame.pack_forget()
        self.vista_cancha.frame.pack_forget()
        frame_destino.pack(fill=tk.BOTH, expand=True)

    def abrir_banco_completo(self):
        self.vista_mercado.refrescar_mercado()
        self.cambiar_vista(self.vista_mercado.frame)

    def agregar_jugador_sistema(self, nombre, posicion, vel, res, atq, dfn, te, ex):
        d = Deportista(self.id_counter, nombre, posicion, vel, res, atq, dfn, te, ex)
        self.banco_jugadores.insertar_final(d)
        self.id_counter += 1
        self.txt_logs.log_formateado("puntuacion", f">> [REGISTRO]: {nombre} ({posicion}) insertado en memoria lineal.\n")

    def ejecutar_ia(self):
        if self.banco_jugadores.total_elementos < 6:
            self.txt_logs.log_formateado("alerta", ">> [ERROR]: Estructura insuficiente para operar.\n")
            return

        pob = int(self.e_pob.get())
        cru = float(self.e_cru.get())
        mut = float(self.e_mut.get())

        self.ag.tam_poblacion = pob
        self.ag.tasa_cruzamiento = cru
        self.ag.tasa_mutacion = mut

        alineacion_limpia = [id_j for id_j in self.alineacion_actual if id_j != 0]
        if len(alineacion_limpia) == 6:
            self.ag.poblacion[0] = alineacion_limpia.copy()

        fitness_base_clic = self.ag.calcular_fitness(self.alineacion_actual)
        hubo_cambio = False
        ciclos_en_este_clic = 0
        limite_busqueda_automatica = 50 

        while not hubo_cambio and ciclos_en_este_clic < limite_busqueda_automatica:
            self.ag.avanzar_generacion_base()
            self.contador_generaciones += 1
            ciclos_en_este_clic += 1

            posible_mejor_cromosoma = self.ag.obtener_mejor_individuo()
            nuevo_fitness = self.ag.calcular_fitness(posible_mejor_cromosoma)

            if nuevo_fitness > fitness_base_clic:
                self.alineacion_actual = posible_mejor_cromosoma
                current_fit = nuevo_fitness
                hubo_cambio = True

        if not hubo_cambio:
            self.alineacion_actual = self.ag.obtener_mejor_individuo()
            current_fit = self.ag.calcular_fitness(self.alineacion_actual)

        if current_fit == self.ultimo_fitness_maximo:
            self.conteo_estancamiento += 1
        else:
            self.conteo_estancamiento = 0
            self.ultimo_fitness_maximo = current_fit

        self.lbl_contador_gen.config(text=f"Generación actual: {self.contador_generaciones}", fg="#22d3ee")

        if self.conteo_estancamiento >= 4 or current_fit >= 99.5:
            self.btn_evolucionar.config(state=tk.DISABLED, text="🏆 ¡EQUIPO ÓPTIMO!", bg="#065f46")
            self.lbl_contador_gen.config(text=f"Convergencia en Gen #{self.contador_generaciones}", fg="#10b981")
            
            self.txt_logs.log_formateado("titulo", f"\n======================================================\n")
            self.txt_logs.log_formateado("titulo", f" 🎉 CONVERGENCIA ABSOLUTA EN GENERACIÓN {self.contador_generaciones} \n")
            self.txt_logs.log_formateado("titulo", f"======================================================\n")

        if self.ag.datos_ultimo_cruce:
            d = self.ag.datos_ultimo_cruce
            self.txt_logs.log_formateado("titulo", f"🧬 OPERADOR DE CRUZAMIENTO (GENERACIÓN {self.contador_generaciones})\n")
            self.txt_logs.log_formateado("puntuacion", "------------------------------------------------------\n")
            
            self.txt_logs.log_formateado("subtitulo", "  Cromosoma Padre 1 : ")
            self.txt_logs.log_formateado("cromosoma", f"{d['padre1']}")
            self.txt_logs.log_formateado("puntuacion", " ➔ ")
            self.txt_logs.log_formateado("fitness", f"Fitness: {d['fit_p1']} pts\n")

            self.txt_logs.log_formateado("subtitulo", "  Cromosoma Padre 2 : ")
            self.txt_logs.log_formateado("cromosoma", f"{d['padre2']}")
            self.txt_logs.log_formateado("puntuacion", " ➔ ")
            self.txt_logs.log_formateado("fitness", f"Fitness: {d['fit_p2']} pts\n")
            
            self.txt_logs.log_formateado("puntuacion", "  Punto de Quiebre  : ")
            self.txt_logs.log_formateado("subtitulo", f"Índice {d['punto']}\n")
            
            self.txt_logs.log_formateado("puntuacion", "  Hijo 1 (Filtrado) : ")
            self.txt_logs.log_formateado("cromosoma", f"{d['hijo1_neto']}\n")
            
            self.txt_logs.log_formateado("puntuacion", "  • Omitidos por simetría: ")
            self.txt_logs.log_formateado("alerta", f"{ciclos_en_este_clic} ciclos estáticos en segundo plano.\n")
            self.txt_logs.log_formateado("puntuacion", "------------------------------------------------------\n\n")

        self.actualizar_puntuacion_pantalla()
        self.vista_cancha.pintar_escenario(self.alineacion_actual)

    def sobreescribir_alineacion_manual(self, index_titular, id_entrante):
        if id_entrante in self.alineacion_actual:
            self.txt_logs.log_formateado("alerta", ">> [PIZARRA]: Movimiento denegado. Alumno en juego.\n")
            return

        id_saliente = self.alineacion_actual[index_titular]
        nombre_entrante = self.banco_jugadores.buscar_por_id(id_entrante).nombre

        if id_saliente != 0:
            nombre_saliente = self.banco_jugadores.buscar_por_id(id_saliente).nombre
            self.txt_logs.log_formateado("puntuacion", f">> Intercambio: Sale {nombre_saliente} ➔ Entra {nombre_entrante}\n")
        else:
            self.txt_logs.log_formateado("puntuacion", f">> Posicionado: {nombre_entrante}\n")

        self.alineacion_actual[index_titular] = id_entrante
        
        self.conteo_estancamiento = 0
        self.btn_evolucionar.config(state=tk.NORMAL, text="⚡ Ejecutar IA (Evolucionar)", bg="#2563eb")

        self.actualizar_puntuacion_pantalla()
        self.vista_cancha.pintar_escenario(self.alineacion_actual)

    def reiniciar_aplicacion(self):
        self.alineacion_actual = [0, 0, 0, 0, 0, 0]
        self.contador_generaciones = 0
        self.conteo_estancamiento = 0
        self.ultimo_fitness_maximo = 0.0
        
        if self.ag:
            self.ag.historial_fitness = []
            self.ag.generar_poblacion_inicial()
            
        self.lbl_score.config(text="PUNTUACIÓN DEL EQUIPO: 0.00 / 100 PTS")
        self.lbl_contador_gen.config(text="Generación actual: 0", fg="#94a3b8")
        self.btn_evolucionar.config(state=tk.NORMAL, text="⚡ Ejecutar IA (Evolucionar)", bg="#2563eb")
        
        self.txt_logs.limpiar()
        self.txt_logs.log_formateado("titulo", "═══ RESET GENERAL DE VARIABLES COMPLETO ═══\n")
        self.vista_cancha.pintar_escenario(self.alineacion_actual)

    def actualizar_puntuacion_pantalla(self):
        if sum(self.alineacion_actual) == 0:
            self.lbl_score.config(text="PUNTUACIÓN DEL EQUIPO: 0.00 / 100 PTS")
            return

        score = self.ag.calcular_fitness(self.alineacion_actual)
        self.lbl_score.config(text=f"PUNTUACIÓN DEL EQUIPO: {score:.2f} / 100 PTS")
        
        if hasattr(self.ag, 'historial_fitness'):
            self.ag.historial_fitness.append(score)

    def _inicializar_banco_datos(self):
        base = [
            ("Mateo Restrepo", "Armador", 88, 82, 70, 85, 90, 80),
            ("Santiago Gaviria", "Central", 72, 95, 92, 80, 84, 75),
            ("Carlos Bermudez", "Líbero", 85, 80, 35, 96, 92, 88),
            ("Andrés Palacios", "Punta", 90, 84, 86, 75, 80, 70),
            ("Juan Diego Castro", "Central", 68, 90, 85, 88, 78, 82),
            ("Esteban Andrade", "Armador", 82, 76, 74, 82, 85, 75),
            ("Javier Sanabria", "Líbero", 78, 85, 40, 91, 88, 80),
            ("Kevin Medina", "Punta", 92, 80, 94, 65, 82, 85),
            ("Felipe Villalobos", "Punta", 80, 88, 82, 78, 80, 68),
            ("Sebastián Cardona", "Central", 74, 92, 88, 85, 80, 78),
            ("Isaac Benavides", "Armador", 84, 75, 72, 80, 92, 65),
            ("David Campuzano", "Líbero", 90, 82, 30, 95, 86, 84),
            ("Alejandro Murillo", "Central", 70, 94, 90, 82, 85, 80),
            ("Nicolás Hurtado", "Punta", 86, 82, 89, 70, 78, 72),
            ("Jerónimo Posada", "Armador", 80, 78, 68, 84, 88, 70),
            ("Samuel Espitia", "Líbero", 82, 84, 38, 93, 90, 76),
            ("Miguel Ángel Tobón", "Punta", 91, 85, 87, 72, 82, 84),
            ("Tomas Arango", "Central", 75, 89, 84, 86, 74, 78),
            ("Julian Barrientos", "Armador", 85, 80, 75, 78, 94, 82),
            ("Camilo Quintero", "Punta", 83, 86, 85, 74, 80, 78)
        ]
        for n, p, v, r, a, d, te, ex in base:
            dep = Deportista(self.id_counter, n, p, v, r, a, d, te, ex)
            self.banco_jugadores.insertar_final(dep)
            self.id_counter += 1