import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import root

def f1(x):
    return x**2 - x - 1

def f2(x):
    return x**3 - x**2 - 2*x + 1

def bisection_method(f, a, b, tol=1e-6, nmax=100):
    if f(a) * f(b) >= 0:
        print("Bisection method fails: f(a) and f(b) must have opposite signs.")
        return None

    n = 1
    while n <= nmax:
        c = (a + b) / 2
        if abs(f(c)) <= tol or (b - a)/2 < tol:
            return c, n
        n += 1
        if np.sign(f(c)) == np.sign(f(a)):
            a = c
        else:
            b = c
    print("Warning: Exceeded maximum number of iterations.")
    return c, n

x = np.linspace(-3, 3, 400)
plt.plot(x, f1(x), label='f1(x) = x^2 - x - 1')
plt.axhline(0, color='black')
plt.legend()
plt.title('Plot of f1(x)')
plt.grid(True)
plt.show()

plt.plot(x, f2(x), label='f2(x) = x^3 - x^2 - 2x + 1', color='green')
plt.axhline(0, color='black')
plt.legend()
plt.title('Plot of f2(x)')
plt.grid(True)
plt.show()

root1_f1, iter1_f1 = bisection_method(f1, 1, 2)
root2_f1, iter2_f1 = bisection_method(f1, -2, 0)


root1_f2, iter1_f2 = bisection_method(f2, -2, -1)
root2_f2, iter2_f2 = bisection_method(f2, 0, 1)
root3_f2, iter3_f2 = bisection_method(f2, 1, 2)


sol_f1 = root(f1, 1.5)
sol_f2 = root(f2, 1.5)

print("\nRoots found by Bisection Method:")
print(f"f1 Root 1: {root1_f1} after {iter1_f1} iterations")
print(f"f1 Root 2: {root2_f1} after {iter2_f1} iterations")
print(f"f2 Root 1: {root1_f2} after {iter1_f2} iterations")
print(f"f2 Root 2: {root2_f2} after {iter2_f2} iterations")
print(f"f2 Root 3: {root3_f2} after {iter3_f2} iterations")

print("\nRoots found by SciPy:")
print("f1:", sol_f1.x)
print("f2:", sol_f2.x)
