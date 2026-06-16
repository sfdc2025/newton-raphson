# ejemplo_1_newton_raphson.py
# Ejemplo 1: Convergencia exitosa
# f(x) = sin(x) * exp(-x) + 1

import math

def f(x):
    return math.sin(x) * math.exp(-x) + 1

def f_prime(x):
    return math.exp(-x) * (math.cos(x) - math.sin(x))

def newton_raphson(x0, tol=1e-10, max_iter=100):
    print("Iter 0: x = {:.10f}".format(x0))
    for i in range(max_iter):
        x1 = x0 - f(x0) / f_prime(x0)
        error = abs(x1 - x0)
        print("Iter {}: x = {:.10f}, Error = {:.2e}".format(i+1, x1, error))
        if error < tol:
            return x1, i+1
        x0 = x1
    return x0, max_iter

if __name__ == "__main__":
    print("=" * 50)
    print("Ejemplo 1: Metodo de Newton-Raphson")
    print("f(x) = sin(x) * exp(-x) + 1")
    print("=" * 50)
    
    x0 = -3.0
    raiz, iteraciones = newton_raphson(x0)
    
    print("\n" + "=" * 50)
    print("Resultado final:")
    print("Raiz: {:.10f}".format(raiz))
    print("Iteraciones: {}".format(iteraciones))
    print("=" * 50)