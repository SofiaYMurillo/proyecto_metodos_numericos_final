class Secante:

    def __init__(self, funcion, x0, x1, tolerancia, max_iter):
        self.funcion = funcion
        self.x0 = x0
        self.x1 = x1
        self.tolerancia = tolerancia
        self.max_iter = max_iter
        self.iteraciones = []

    def ejecutar(self):

        x0 = self.x0
        x1 = self.x1

        for n in range(1, self.max_iter + 1):

            denominador = self.funcion(x1) - self.funcion(x0)
            if denominador == 0:
                raise ZeroDivisionError("División por cero.")

            x2 = x1 - self.funcion(x1) * (x1 - x0) / denominador
            error = abs(x2 - x1)

            self.iteraciones.append((n, x0, x1, x2, error))

            if error < self.tolerancia:
                return x2

            x0 = x1
            x1 = x2

        raise ValueError("No convergió.")