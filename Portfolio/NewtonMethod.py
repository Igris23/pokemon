import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import root

def f1(x):
    return x**2 - x - 1

def df1(x):
    return 2*x - 1

def f2(x):
    return x**3 - x**2 - 2*x + 1

def df2(x):
    return 3*x**2 - 2*x - 2

def newton_method(f, df, x0, tol=1e-6, nmax=100):
    n = 1
    while n <= nmax:
        if abs(df(x0)) <= 1e-12:
            print("Mathematical error: derivative too small.")
            return x0, n
        x1 = x0 - f(x0) / df(x0)
        if abs(f(x1)) <= tol:
            return x1, n
        x0 = x1
        n += 1
    print("Warning: Exceeded maximum number of iterations.")
    return x0, n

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

root1_f1, iter1_f1 = newton_method(f1, df1, 2)
root2_f1, iter2_f1 = newton_method(f1, df1, -1)


root1_f2, iter1_f2 = newton_method(f2, df2, -1.5)
root2_f2, iter2_f2 = newton_method(f2, df2, 0.5)
root3_f2, iter3_f2 = newton_method(f2, df2, 1.5)

sol_f1 = root(f1, 1.5)
sol_f2 = root(f2, 1.5)

print("\nRoots found by Newton-Raphson Method:")
print(f"f1 Root 1: {root1_f1} after {iter1_f1} iterations")
print(f"f1 Root 2: {root2_f1} after {iter2_f1} iterations")
print(f"f2 Root 1: {root1_f2} after {iter1_f2} iterations")
print(f"f2 Root 2: {root2_f2} after {iter2_f2} iterations")
print(f"f2 Root 3: {root3_f2} after {iter3_f2} iterations")

print("\nRoots found by SciPy:")
print("f1:", sol_f1.x)
print("f2:", sol_f2.x)
