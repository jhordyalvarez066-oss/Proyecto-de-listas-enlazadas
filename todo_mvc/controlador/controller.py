# controller.py

#   CONTROLLER — Lógica que conecta Model y View

class Controller:
    def __init__(self, model, view):
        self.model = model
        self.view  = view
        #se agrega por posicion
        # Enlazar los eventos de la View con los métodos del Controller
        self.view.on_agregar_final  = self.handle_agregar_final
        self.view.on_agregar_inicio = self.handle_agregar_inicio
        self.view.on_marcar         = self.handle_marcar_completada
        self.view.on_eliminar       = self.handle_eliminar

        # Mostrar estado inicial
        self.update_view()

    #  responden a eventos de la View 
    def handle_agregar_final(self):

        """Obtiene el texto, lo envía al model y refresca la view."""
        desc = self.view.get_entry_text() #entrada de texto
        if not desc:
            self.view.show_warning("Campo vacío", "Escribe la descripción de la tarea.")
            return
        self.model.agregar_al_final(desc)
        self.view.clear_entry()
        self.update_view()

    def handle_agregar_inicio(self):
        """Agrega la tarea al inicio de la lista enlazada."""
        desc = self.view.get_entry_text()
        if not desc:
            self.view.show_warning("Campo vacío", "Escribe la descripción de la tarea.")
            return
        self.model.agregar_al_inicio(desc)
        self.view.clear_entry()
        self.update_view()

    def handle_marcar_completada(self):
        """Busca la tarea en el model y la marca como completada."""
        desc = self.view.get_entry_text()
        if not desc:
            self.view.show_warning("Campo vacío", "Escribe la tarea que deseas marcar.")
            return
        exito = self.model.marcar_completada(desc)
        if exito:
            self.view.clear_entry()
            self.update_view()
        else:
            self.view.show_error("No encontrada", f'No existe la tarea:\n"{desc}"')

    def handle_eliminar(self):
        """Pide confirmación a la View y elimina la tarea del Model."""
        desc = self.view.get_entry_text()
        if not desc:
            self.view.show_warning("Campo vacío", "Escribe la tarea que deseas eliminar.")
            return
        confirmado = self.view.ask_confirm("Confirmar", f'¿Eliminar la tarea?\n\n"{desc}"')
        if confirmado:
            exito = self.model.eliminar(desc)
            if exito:
                self.view.clear_entry()
                self.update_view()
            else:
                self.view.show_error("No encontrada", f'No existe la tarea:\n"{desc}"')

    # ─── UPDATE VIEW ───────────────────────────────
    def update_view(self):
        """Consulta el Model y envía los datos actualizados a la View."""
        tareas = self.model.obtener_todas()
        stats  = self.model.get_stats()
        self.view.update_task_list(tareas)
        self.view.update_stats(stats)
