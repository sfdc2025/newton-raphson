# ejemplo_2_raiz_multiple.py
# Ejemplo 2: Falla por raíz múltiple
# f(x) = (x - 1)^3

def f_multiple(x):
    return (x - 1)**3

def f_prime_multiple(x):
    return 3 * (x - 1)**2

def f_double_prime_multiple(x):
    return 6 * (x - 1)

def newton_con_criterio(x0, tol=1e-10, max_iter=10):
    print("Iter 0: x0 = {:.10f}".format(x0))
    for i in range(max_iter):
        fx = f_multiple(x0)
        fpx = f_prime_multiple(x0)
        f_doble = f_double_prime_multiple(x0)
        
        # Criterio de convergencia: |f*f'' / (f')^2|
        criterio = abs((fx * f_doble) / (fpx**2))
        print("Iter {}: criterio = {:.4f}".format(i+1, criterio), end="")
        
        if criterio < 1:
            print(" (CONVERGE)")
        else:
            print(" (NO CONVERGE)")
        
        x1 = x0 - fx / fpx
        print("  x = {:.10f}, error = {:.2e}".format(x1, abs(x1-x0)))
        x0 = x1

if __name__ == "__main__":
    print("=" * 50)
    print("Ejemplo 2: Raiz multiple")
    print("f(x) = (x - 1)^3")
    print("=" * 50)
    
    x0 = 1.5
    newton_con_criterio(x0)
    
    print("\n" + "=" * 50)
    print("El metodo NO converge en raices multiples")
    print("El criterio tiende a 1 y la convergencia se vuelve lineal")
    print("=" * 50)