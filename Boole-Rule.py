import numpy as np

def booles_rule(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    
    s = 0
    for i in range(0, n, 4):
        s += (7 * y[i] + 32 * y[i+1] + 12 * y[i+2] + 32 * y[i+3] + 7 * y[i+4])
        
    return (2 * h / 45) * s

func = lambda x: 1 / (1 + x ** 2)
res = booles_rule(func, 0, 6, 4)
print(f"Boole: {res:.5f}")