class FalsaPosicion:

    def __init__(self, funcion, a, b, tolerancia, max_iter):
        self.funcion = funcion
        self.a = a
        self.b = b
        self.tolerancia = tolerancia
        self.max_iter = max_iter
        self.iteraciones = []

    def ejecutar(self):

        if self.funcion(self.a) * self.funcion(self.b) >= 0:
            raise ValueError("El intervalo no contiene raíz.")

        a = self.a
        b = self.b
        c_anterior = a

        for n in range(1, self.max_iter + 1):

            denominador = self.funcion(b) - self.funcion(a)
            if denominador == 0:
                raise ZeroDivisionError("División por cero.")

            c = b - (self.funcion(b) * (b - a)) / denominador
            f_c = self.funcion(c)

            error = abs(c - c_anterior)

            self.iteraciones.append((n, a, b, c, f_c, error))

            if abs(f_c) < self.tolerancia or error < self.tolerancia:
                return c

            if self.funcion(a) * f_c < 0:
                b = c
            else:
                a = c

            c_anterior = c

        raise ValueError("No convergió.")