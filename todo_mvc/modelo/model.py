
#   MODEL — Estructura de datos: Lista Enlazada

class Nodo:
    """
    Representa un nodo dentro de la lista enlazada.
    Cada nodo almacena una tarea con su descripción y estado.
    """
    def __init__(self, descripcion: str):
        self.descripcion = descripcion   # datos: texto de la tarea
        self.estado      = "pendiente"   # estado: 'pendiente' | 'completada'
        self.siguiente   = None          # puntero al siguiente nodo

# Es la lista enlazada completa.
# Controla todos los nodos: insertar, eliminar,
# buscar y recorrer. No sabe nada de la interfaz.
class TaskModel:
    """
    Lista enlazada simple que gestiona las tareas.
    Contiene toda la lógica de datos: insertar, eliminar, buscar y recorrer.
    """

    def __init__(self):
        self.cabeza = None   # puntero al primer nodo de la lista

    # ─── AGREGAR TAREA ─────────────────────────────────────────
    def agregar_al_final(self, descripcion: str) -> None:
        """Recorre hasta el último nodo y enlaza el nuevo al final."""
        nuevo = Nodo(descripcion)
        if self.cabeza is None:                       # lista vacía
            self.cabeza = nuevo
            return
        actual = self.cabeza
        while actual.siguiente is not None:           # llegar al último nodo
            actual = actual.siguiente
        actual.siguiente = nuevo

    def agregar_al_inicio(self, descripcion: str) -> None:
        """El nuevo nodo apunta a la cabeza actual y se convierte en la nueva cabeza."""
        nuevo = Nodo(descripcion)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo

    # ─── MARCAR COMO COMPLETADA ────────────────────────────────
    def marcar_completada(self, descripcion: str) -> bool:
        """Recorre la lista buscando la tarea y cambia su estado."""
        actual = self.cabeza
        while actual is not None:
            if actual.descripcion.lower() == descripcion.lower():
                actual.estado = "completada"
                return True
            actual = actual.siguiente
        return False

    # ─── ELIMINAR TAREA ────────────────────────────────────────
    def eliminar(self, descripcion: str) -> bool:
        """
        Elimina un nodo de la lista.
        Casos: lista vacía | eliminar cabeza | eliminar nodo intermedio/final.
        """
        if self.cabeza is None:
            return False

        # Caso: el nodo a eliminar es la cabeza
        if self.cabeza.descripcion.lower() == descripcion.lower():
            self.cabeza = self.cabeza.siguiente
            return True

        # Caso: buscar en el resto de la lista
        anterior = self.cabeza
        actual   = self.cabeza.siguiente
        while actual is not None:
            if actual.descripcion.lower() == descripcion.lower():
                anterior.siguiente = actual.siguiente   # salta el nodo eliminado
                return True
            anterior = actual
            actual   = actual.siguiente
        return False

    # ─── OBTENER TODAS LAS TAREAS ──────────────────────────────
    def obtener_todas(self) -> list:
        """Recorre la lista completa y devuelve lista de tuplas (descripcion, estado)."""
        resultado = []
        actual = self.cabeza
        while actual is not None:
            resultado.append((actual.descripcion, actual.estado))
            actual = actual.siguiente
        return resultado

    # ─── ESTADÍSTICAS ──────────────────────────────────────────
    def get_stats(self) -> dict:
        """Devuelve conteo de tareas totales, pendientes y completadas."""
        tareas     = self.obtener_todas()
        total      = len(tareas)
        completadas = sum(1 for _, e in tareas if e == "completada")
        return {
            "total":       total,
            "pendientes":  total - completadas,
            "completadas": completadas,
        }

    def esta_vacia(self) -> bool:
        return self.cabeza is None
