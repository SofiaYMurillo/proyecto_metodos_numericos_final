class PuntoFijo:

    def __init__(self, g, x0, tolerancia, max_iter):
        self.g = g
        self.x0 = x0
        self.tolerancia = tolerancia
        self.max_iter = max_iter
        self.iteraciones = []

    def ejecutar(self):

        x = self.x0

        for n in range(1, self.max_iter + 1):

            x_nuevo = self.g(x)
            error = abs(x_nuevo - x)

            self.iteraciones.append((n, x, x_nuevo, error))

            if error < self.tolerancia:
                return x_nuevo

            x = x_nuevo

        raise ValueError("No convergió.")