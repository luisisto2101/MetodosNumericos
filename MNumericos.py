import tkinter as tk
import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
from sympy import symbols, expand

# ---------------- CONFIGURACIÓN ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- CLASE PRINCIPAL ----------------

class InterpoladorPro(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Calculadora Profesional de Interpolación")
        self.geometry("1300x750")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ---------- PANEL IZQUIERDO ----------

        self.sidebar = ctk.CTkFrame(self, width=320)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="MÉTODOS\nNUMÉRICOS",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        self.logo.pack(pady=20)

        self.lbl_puntos = ctk.CTkLabel(
            self.sidebar,
            text="Ingrese los puntos:"
        )
        self.lbl_puntos.pack()

        self.entry_puntos = ctk.CTkEntry(
            self.sidebar,
            width=280,
            placeholder_text="0,1;1,3;2,2"
        )
        self.entry_puntos.pack(pady=10)
        self.entry_puntos.insert(0, "0,1;1,3;2,2")

        self.lbl_eval = ctk.CTkLabel(
            self.sidebar,
            text="Evaluar P(x)"
        )
        self.lbl_eval.pack(pady=(15, 0))

        self.entry_eval = ctk.CTkEntry(
            self.sidebar,
            width=150,
            placeholder_text="Ejemplo: 1.5"
        )
        self.entry_eval.pack(pady=5)

        self.btn = ctk.CTkButton(
            self.sidebar,
            text="Calcular y Graficar",
            command=self.ejecutar_analisis
        )
        self.btn.pack(pady=20)

        self.textbox = ctk.CTkTextbox(
            self.sidebar,
            width=290,
            height=420
        )
        self.textbox.pack(padx=10, pady=10)

        self.textbox.insert(
            "0.0",
            "Resultados detallados aparecerán aquí..."
        )

        # ---------- PANEL DERECHO ----------

        self.right_panel = ctk.CTkFrame(self)
        self.right_panel.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=10,
            pady=10
        )

        self.lbl_grafica = ctk.CTkLabel(
            self.right_panel,
            text="Visualización del Polinomio",
            font=ctk.CTkFont(size=20, weight="bold")
        )

        self.lbl_grafica.pack(pady=10)

        self.canvas_widget = None

    # ---------- LAGRANGE ----------

    def lagrange(self, x_pts, y_pts, x):

        n = len(x_pts)
        suma = 0

        for i in range(n):

            li = 1

            for j in range(n):

                if i != j:
                    li *= (
                        (x - x_pts[j])
                        /
                        (x_pts[i] - x_pts[j])
                    )

            suma += li * y_pts[i]

        return suma

    # ---------- POLINOMIO ----------

    def obtener_polinomio(self, x_pts, y_pts):

        x = symbols('x')

        polinomio = 0

        for i in range(len(x_pts)):

            termino = y_pts[i]

            for j in range(len(x_pts)):

                if i != j:

                    termino *= (
                        (x - x_pts[j])
                        /
                        (x_pts[i] - x_pts[j])
                    )

            polinomio += termino

        return expand(polinomio)

    # ---------- PROCESO PRINCIPAL ----------

    def ejecutar_analisis(self):

        try:

            texto = self.entry_puntos.get().strip()

            if texto == "":
                raise ValueError(
                    "Debe ingresar al menos un punto."
                )

            puntos = [
                p.strip()
                for p in texto.split(";")
                if p.strip()
            ]

            x_pts = []
            y_pts = []

            for punto in puntos:

                datos = punto.split(",")

                if len(datos) != 2:
                    raise ValueError(
                        f"Formato incorrecto: {punto}"
                    )

                x = float(datos[0])
                y = float(datos[1])

                x_pts.append(x)
                y_pts.append(y)

            if len(set(x_pts)) != len(x_pts):
                raise ValueError(
                    "Existen valores X repetidos."
                )

            if len(x_pts) < 2:
                raise ValueError(
                    "Ingrese mínimo dos puntos."
                )

            # Polinomio

            polinomio = self.obtener_polinomio(
                x_pts,
                y_pts
            )

            # Curva

            xmin = min(x_pts)
            xmax = max(x_pts)

            margen = (
                (xmax - xmin) * 0.2
                if xmax != xmin
                else 1
            )

            x_curve = np.linspace(
                xmin - margen,
                xmax + margen,
                500
            )

            y_curve = [
                self.lagrange(
                    x_pts,
                    y_pts,
                    valor
                )
                for valor in x_curve
            ]

            # Mostrar resultados

            self.textbox.delete(
                "0.0",
                "end"
            )

            self.textbox.insert(
                "end",
                "========== INTERPOLACIÓN ==========\n\n"
            )

            self.textbox.insert(
                "end",
                f"Puntos ingresados: {len(x_pts)}\n"
            )

            self.textbox.insert(
                "end",
                f"Grado del polinomio: {len(x_pts)-1}\n\n"
            )

            self.textbox.insert(
                "end",
                "PUNTOS:\n"
            )

            for x, y in zip(x_pts, y_pts):
                self.textbox.insert(
                    "end",
                    f"({x}, {y})\n"
                )

            self.textbox.insert(
                "end",
                "\nPOLINOMIO OBTENIDO:\n\n"
            )

            self.textbox.insert(
                "end",
                str(polinomio)
            )

            # Evaluación

            valor_evaluar = self.entry_eval.get().strip()

            if valor_evaluar:

                valor = float(valor_evaluar)

                x = symbols('x')

                resultado = polinomio.subs(
                    x,
                    valor
                )

                self.textbox.insert(
                    "end",
                    f"\n\nP({valor}) = {float(resultado):.6f}"
                )

            # Tabla

            self.textbox.insert(
                "end",
                "\n\nTABLA DE VALORES\n"
            )

            self.textbox.insert(
                "end",
                "----------------------\n"
            )

            for valor in np.linspace(
                xmin,
                xmax,
                10
            ):

                resultado = self.lagrange(
                    x_pts,
                    y_pts,
                    valor
                )

                self.textbox.insert(
                    "end",
                    f"x={valor:.2f} -> {resultado:.4f}\n"
                )

            self.mostrar_grafica(
                x_pts,
                y_pts,
                x_curve,
                y_curve
            )

        except Exception as e:

            self.textbox.delete(
                "0.0",
                "end"
            )

            self.textbox.insert(
                "end",
                f"ERROR:\n\n{str(e)}"
            )

    # ---------- GRÁFICA ----------

    def mostrar_grafica(
            self,
            x_pts,
            y_pts,
            x_curve,
            y_curve
    ):

        if self.canvas_widget:
            self.canvas_widget.destroy()

        fig, ax = plt.subplots(
            figsize=(8, 5),
            dpi=100
        )

        fig.patch.set_facecolor("#1a1a1a")
        ax.set_facecolor("#1a1a1a")

        ax.plot(
            x_curve,
            y_curve,
            linewidth=3,
            label="Interpolación"
        )

        ax.scatter(
            x_pts,
            y_pts,
            s=120,
            zorder=5,
            edgecolors="white",
            label="Datos"
        )

        ax.set_title(
            "Polinomio de Interpolación",
            color="white"
        )

        ax.set_xlabel(
            "X",
            color="white"
        )

        ax.set_ylabel(
            "Y",
            color="white"
        )

        ax.tick_params(colors="white")

        for spine in ax.spines.values():
            spine.set_color("white")

        ax.grid(True, linestyle="--", alpha=0.4)

        ax.legend()

        canvas = FigureCanvasTkAgg(
            fig,
            master=self.right_panel
        )

        canvas.draw()

        self.canvas_widget = canvas.get_tk_widget()

        self.canvas_widget.pack(
            fill="both",
            expand=True
        )

# ---------------- EJECUCIÓN ----------------

if __name__ == "__main__":
    app = InterpoladorPro()
    app.mainloop()