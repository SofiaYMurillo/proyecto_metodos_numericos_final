import math

def crear_funcion(expresion):

    def f(x):
        return eval(expresion, {"x": x, "math": math})

    return f