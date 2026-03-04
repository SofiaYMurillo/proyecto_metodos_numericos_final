import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import math

from metodos.biseccion import Biseccion
from metodos.falsa_posicion import FalsaPosicion
from metodos.newton import Newton
from metodos.secante import Secante
from metodos.punto_fijo import PuntoFijo


class App:

    def __init__(self, root):

        self.root = root
        self.root.title("Proyecto Métodos Numéricos")
        self.root.geometry("1200x700")

        # ---------------- INPUTS ----------------

        frame_inputs = tk.Frame(root)
        frame_inputs.pack(pady=10)

        tk.Label(frame_inputs, text="Función f(x) o g(x):").grid(row=0, column=0)
        self.entry_funcion = tk.Entry(frame_inputs, width=30)
        self.entry_funcion.grid(row=0, column=1)

        tk.Label(frame_inputs, text="a / x0:").grid(row=1, column=0)
        self.entry_a = tk.Entry(frame_inputs)
        self.entry_a.grid(row=1, column=1)

        tk.Label(frame_inputs, text="b / x1:").grid(row=2, column=0)
        self.entry_b = tk.Entry(frame_inputs)
        self.entry_b.grid(row=2, column=1)

        tk.Label(frame_inputs, text="Tolerancia:").grid(row=3, column=0)
        self.entry_tol = tk.Entry(frame_inputs)
        self.entry_tol.grid(row=3, column=1)

        tk.Label(frame_inputs, text="Máx Iter:").grid(row=4, column=0)
        self.entry_iter = tk.Entry(frame_inputs)
        self.entry_iter.grid(row=4, column=1)

        self.combo_metodo = ttk.Combobox(
            frame_inputs,
            values=["Biseccion", "FalsaPosicion",
                    "Newton", "Secante", "PuntoFijo"]
        )
        self.combo_metodo.grid(row=5, column=0, columnspan=2)
        self.combo_metodo.current(0)

        tk.Button(frame_inputs, text="Calcular",
                  command=self.calcular).grid(row=6, column=0, columnspan=2, pady=5)

        self.label_resultado = tk.Label(root, text="", font=("Arial", 12))
        self.label_resultado.pack()

        # ---------------- ZONA CENTRAL ----------------

        self.frame_central = tk.Frame(root)
        self.frame_central.pack(fill="both", expand=True)

        self.frame_graficas = tk.Frame(self.frame_central)
        self.frame_graficas.pack(side=tk.LEFT, fill="both", expand=True)

        self.frame_tabla = tk.Frame(self.frame_central)
        self.frame_tabla.pack(side=tk.RIGHT, fill="both", expand=True)

    # ==========================================================

    def calcular(self):

        try:
            funcion_str = self.entry_funcion.get()
            metodo_nombre = self.combo_metodo.get()

            a = float(self.entry_a.get())
            b = float(self.entry_b.get())
            tol = float(self.entry_tol.get())
            max_iter = int(self.entry_iter.get())

            def funcion(x):
                return eval(funcion_str)

            # ---------------- MÉTODO ----------------

            if metodo_nombre == "Biseccion":
                metodo = Biseccion(funcion, a, b, tol, max_iter)

            elif metodo_nombre == "FalsaPosicion":
                metodo = FalsaPosicion(funcion, a, b, tol, max_iter)

            elif metodo_nombre == "Newton":
                metodo = Newton(funcion, a, tol, max_iter)

            elif metodo_nombre == "Secante":
                metodo = Secante(funcion, a, b, tol, max_iter)

            elif metodo_nombre == "PuntoFijo":
                metodo = PuntoFijo(funcion, a, tol, max_iter)

            raiz = metodo.ejecutar()

            self.label_resultado.config(
                text=f"Raíz aproximada: {round(raiz, 8)}"
            )

            self.graficar(funcion, metodo, raiz, metodo_nombre)
            self.mostrar_tabla(metodo)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ==========================================================

    def graficar(self, funcion, metodo, raiz, metodo_nombre):

        for widget in self.frame_graficas.winfo_children():
            widget.destroy()

        # Rango dinámico
        rango = 5
        x = np.linspace(raiz - rango, raiz + rango, 400)

        # ----------- FUNCIÓN -----------

        fig1 = plt.Figure(figsize=(5, 4))
        ax1 = fig1.add_subplot(111)

        y = [funcion(i) for i in x]

        ax1.plot(x, y, label="f(x)")
        ax1.axhline(0)
        ax1.scatter(raiz, funcion(raiz))
        ax1.set_title("Gráfica de la función")
        ax1.grid(True)
        ax1.legend()

        canvas1 = FigureCanvasTkAgg(fig1, master=self.frame_graficas)
        canvas1.draw()
        canvas1.get_tk_widget().pack(side=tk.LEFT, fill="both", expand=True)
        fig1.tight_layout()

        # ----------- ERROR -----------

        fig2 = plt.Figure(figsize=(5, 4))
        ax2 = fig2.add_subplot(111)

        errores = [fila[-1] for fila in metodo.iteraciones]
        iteraciones = [fila[0] for fila in metodo.iteraciones]

        ax2.plot(iteraciones, errores)
        ax2.set_title("Error vs Iteración")
        ax2.set_xlabel("Iteración")
        ax2.set_ylabel("Error")
        ax2.grid(True)

        canvas2 = FigureCanvasTkAgg(fig2, master=self.frame_graficas)
        canvas2.draw()
        canvas2.get_tk_widget().pack(side=tk.RIGHT, fill="both", expand=True)
        fig2.tight_layout()

        # ----------- PUNTO FIJO EXTRA -----------

        if metodo_nombre == "PuntoFijo":

            fig3 = plt.Figure(figsize=(5, 4))
            ax3 = fig3.add_subplot(111)

            g_vals = [funcion(i) for i in x]

            ax3.plot(x, g_vals, label="g(x)")
            ax3.plot(x, x, label="y = x")
            ax3.scatter(raiz, raiz)

            ax3.set_title("Análisis Punto Fijo")
            ax3.legend()
            ax3.grid(True)

            canvas3 = FigureCanvasTkAgg(fig3, master=self.frame_graficas)
            canvas3.draw()
            canvas3.get_tk_widget().pack(side=tk.BOTTOM, fill="both", expand=True)
            fig3.tight_layout()
    # ==========================================================

    def mostrar_tabla(self, metodo):

        for widget in self.frame_tabla.winfo_children():
            widget.destroy()

        columnas = ("Iteración", "Error")

        tree = ttk.Treeview(self.frame_tabla, columns=columnas, show="headings")

        for col in columnas:
            tree.heading(col, text=col)

        for fila in metodo.iteraciones:
            tree.insert("", tk.END, values=(fila[0], round(fila[-1], 8)))

        tree.pack(fill="both", expand=True)


# ==========================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()