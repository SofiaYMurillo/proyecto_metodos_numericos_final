class Newton:

    def __init__(self, funcion, derivada, x0, tolerancia, max_iter):
        self.funcion = funcion
        self.derivada = derivada
        self.x0 = x0
        self.tolerancia = tolerancia
        self.max_iter = max_iter
        self.iteraciones = []

    def ejecutar(self):

        x = self.x0

        for n in range(1, self.max_iter + 1):

            f_x = self.funcion(x)
            df_x = self.derivada(x)

            if df_x == 0:
                raise ZeroDivisionError("Derivada igual a cero.")

            x_nuevo = x - f_x / df_x
            error = abs(x_nuevo - x)

            self.iteraciones.append((n, x, f_x, df_x, error))

            if error < self.tolerancia:
                return x_nuevo

            x = x_nuevo

        raise ValueError("No convergió.")