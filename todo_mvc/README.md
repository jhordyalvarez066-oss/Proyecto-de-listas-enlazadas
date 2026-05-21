# Lista de Tareas — Lista Enlazada (MVC)

Proyecto para principiantes que implementa una **lista enlazada simple**
aplicando el patrón de arquitectura **MVC** (Model - View - Controller).

---

## Estructura del Proyecto

```
todo_mvc/
├── main.py          # Punto de entrada — inicializa MVC y arranca la app
├── model.py         # Lógica de datos: Nodo + Lista Enlazada
├── view.py          # Interfaz gráfica con Tkinter
├── controller.py    # Conecta Model y View, maneja los eventos
├── requirements.txt # Dependencias
└── README.md        # Este archivo
```

---

## Patrón MVC

| Archivo | Rol | Responsabilidad |
|---|---|---|
| `model.py` | **Model** | Nodo, lista enlazada, operaciones de datos |
| `view.py` | **View** | Widgets Tkinter, mostrar datos, capturar eventos |
| `controller.py` | **Controller** | Recibe eventos de la View, actualiza el Model y refresca la View |
| `main.py` | **Entry Point** | Crea las tres capas y arranca el loop |

---

## Estructura del Nodo

```python
class Nodo:
    descripcion  # str  — texto de la tarea
    estado       # str  — 'pendiente' | 'completada'
    siguiente    # Nodo — puntero al siguiente nodo
```

---

## Funcionalidades

- ➕ **Agregar al Final** — inserta un nuevo nodo al final de la lista
- ⬆ **Agregar al Inicio** — inserta un nuevo nodo como cabeza de la lista
- ✔ **Marcar como Completada** — busca la tarea y cambia su estado
- ✖ **Eliminar Tarea** — busca y desenlaza el nodo de la lista
- 📋 **Mostrar Todas** — recorre la lista y muestra cada tarea con su estado

---

## Cómo ejecutar

```bash
# Requiere Python 3.x (tkinter incluido en Windows)
python main.py
```
