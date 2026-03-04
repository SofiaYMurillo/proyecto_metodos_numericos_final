import numpy as np


# -------------------------
# EJERCICIO 1 - BISECCIÓN
# -------------------------

def funcion_biseccion(x: float) -> float:
    return 2.5 + 0.8 * x**2 - 3.2 * x + np.log(x + 1)


# -------------------------
# EJERCICIO 2 - FALSA POSICIÓN
# -------------------------

def funcion_falsa_posicion(x: float) -> float:
    return x**3 - 6 * x**2 + 11 * x - 6.5


# -------------------------
# EJERCICIO 3 - PUNTO FIJO
# -------------------------

def g_punto_fijo(x: float) -> float:
    return 0.5 * np.cos(x) + 1.5


def derivada_g_punto_fijo(x: float) -> float:
    return -0.5 * np.sin(x)


# -------------------------
# EJERCICIO 4 - NEWTON
# -------------------------

def funcion_newton(x: float) -> float:
    return x**3 - 8 * x**2 + 20 * x - 16


def derivada_newton(x: float) -> float:
    return 3 * x**2 - 16 * x + 20

def derivada_prueba(x):
    return 3*x**2 - 1
# -------------------------
# EJERCICIO 5 - SECANTE
# -------------------------

def funcion_secante(x: float) -> float:
    return x * np.exp(-x / 2) - 0.3