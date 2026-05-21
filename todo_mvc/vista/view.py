# filepath: todo_mvc/vista/view.py

import tkinter as tk
from tkinter import messagebox

class View:
    def __init__(self, master):
        self.master = master
        master.title("Lista de Tareas")
        master.geometry("400x500")

        # Callbacks(argumento) que asigna el Controller
        self.on_agregar_final  = None
        self.on_agregar_inicio = None
        self.on_marcar         = None
        self.on_eliminar       = None

        self._build_ui() #(construir una interfaz)

    def _build_ui(self):

        # ── Entrada de texto ──────────────────────
        tk.Label(self.master, text="Tarea:").pack(pady=(10,0))

        self.entry = tk.Entry(self.master, width=40)
        self.entry.pack(pady=5)

        # ── Botones ───────────────────────────────
        tk.Button(self.master, text="Agregar al Final",
                  command=lambda: self._dispatch(self.on_agregar_final)).pack(pady=2)

        tk.Button(self.master, text="Agregar al Inicio",
                  command=lambda: self._dispatch(self.on_agregar_inicio)).pack(pady=2)

        tk.Button(self.master, text="Marcar como Completada",
                  command=lambda: self._dispatch(self.on_marcar)).pack(pady=2)

        tk.Button(self.master, text="Eliminar Tarea",
                  command=lambda: self._dispatch(self.on_eliminar)).pack(pady=2)

        # ── Lista de tareas ───────────────────────
        tk.Label(self.master, text="Tareas:").pack(pady=(10,0))

        self.listbox = tk.Listbox(self.master, width=50, height=15)
        self.listbox.pack(pady=5)

    # ── Métodos públicos llamados por el Controller ──
    def get_entry_text(self):
        return self.entry.get().strip()

    def clear_entry(self):
        self.entry.delete(0, tk.END)

    def update_task_list(self, tareas):
        self.listbox.delete(0, tk.END)
        for desc, estado in tareas:
            self.listbox.insert(tk.END, f"[{estado}] {desc}")

    def update_stats(self, stats):
        pass  # sin barra de stats para mantenerlo simple

    def show_warning(self, titulo, mensaje):
        messagebox.showwarning(titulo, mensaje)

    def show_error(self, titulo, mensaje):
        messagebox.showerror(titulo, mensaje)

    def ask_confirm(self, titulo, mensaje):
        return messagebox.askyesno(titulo, mensaje)

    def _dispatch(self, callback):
        if callback:
            callback()
