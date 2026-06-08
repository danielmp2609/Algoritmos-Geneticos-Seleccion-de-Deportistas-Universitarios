import tkinter as tk
from tkinter import scrolledtext

class ConsolaEvolutiva:
    def __init__(self, master):
        self.frame = tk.Frame(master, bg="#0f172a", highlightbackground="#1e293b", highlightthickness=1)
        
        lbl = tk.Label(self.frame, text="📟 TRAZABILIDAD GENÉTICA DEL INGENIERO", fg="#38bdf8", bg="#0f172a", font=("Segoe UI", 9, "bold"))
        lbl.pack(anchor="w", padx=12, pady=(6, 2))
        
        self.txt = scrolledtext.ScrolledText(
            self.frame, bg="#020617", fg="#94a3b8", 
            font=("Consolas", 10), bd=0, highlightthickness=0, height=14,
            padx=10, pady=10
        )
        self.txt.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Usamos nombres de parámetros completos para evitar conflictos en Tkinter
        self.txt.tag_config("titulo", foreground="#38bdf8", font=("Consolas", 11, "bold"))
        self.txt.tag_config("subtitulo", foreground="#f59e0b", font=("Consolas", 10, "bold"))
        self.txt.tag_config("cromosoma", foreground="#10b981", font=("Consolas", 11, "bold"))
        self.txt.tag_config("fitness", foreground="#22d3ee", font=("Consolas", 10, "bold"))
        self.txt.tag_config("puntuacion", foreground="#64748b", font=("Consolas", 10))
        self.txt.tag_config("alerta", foreground="#f43f5e", font=("Consolas", 10, "italic"))

    def log_formateado(self, tipo_tag, texto):
        self.txt.insert(tk.END, texto, tipo_tag)
        self.txt.see(tk.END)

    def limpiar(self):
        self.txt.delete("1.0", tk.END)