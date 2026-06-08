import tkinter as tk
from interfaz.dashboard import DashboardPrincipal

if __name__ == "__main__":
    root = tk.Tk()
    app = DashboardPrincipal(root)
    root.mainloop()