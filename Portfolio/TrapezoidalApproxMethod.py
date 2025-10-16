import numpy as np
import matplotlib.pyplot as plt

def f1(x):
    return x / (x**2 + 1)

def f2(x):
    return np.exp(x)

def trapezoidal_approximation(f, a, b, N):
    h = (b - a) / N
    x = np.linspace(a, b, N+1)
    y = f(x)
    return (h/2) * (y[0] + 2*np.sum(y[1:-1]) + y[-1])

x = np.linspace(0, 5, 400)
plt.plot(x, f1(x), label='f1(x) = x / (x^2 + 1)')
plt.axhline(0, color='black')
plt.legend()
plt.title('Plot of f1(x)')
plt.grid(True)
plt.show()

plt.plot(x, f2(x), label='f2(x) = e^x', color='green')
plt.axhline(0, color='black')
plt.legend()
plt.title('Plot of f2(x)')
plt.grid(True)
plt.show()

def analytical_f1(a, b):
    return 0.5 * np.log(1 + b**2) - 0.5 * np.log(1 + a**2)

def analytical_f2(a, b):
    return np.exp(b) - np.exp(a)

a, b = 0, 5
Ns = [10, 30, 50, 100, 500]

print("\nResults for Trapezoidal Approximation:")

for N in Ns:
    approx1 = trapezoidal_approximation(f1, a, b, N)
    approx2 = trapezoidal_approximation(f2, a, b, N)
    true1 = analytical_f1(a, b)
    true2 = analytical_f2(a, b)
    error1 = abs(approx1 - true1)
    error2 = abs(approx2 - true2)
    print(f"\nN = {N}")
    print(f"f1 Approx: {approx1:.8f}, True: {true1:.8f}, Error: {error1:.8e}")
    print(f"f2 Approx: {approx2:.8f}, True: {true2:.8f}, Error: {error2:.8e}")
