
import tkinter as tk
from vista.view             import View
from controlador.controller import Controller
from modelo.model           import TaskModel as Model


def main():
    root = tk.Tk()

    model      = Model()
    view       = View(root)
    controller = Controller(model, view)

    root.mainloop()


if __name__ == "__main__":
    main()