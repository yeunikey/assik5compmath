import numpy as np

def trapezoidal_rule(f, a, b, n):
    h = (b - a) / n
    s = f(a) + f(b)
    
    for i in range(1, n):
        s += 2 * f(a + i * h)
        
    return (h / 2) * s

func = lambda x: np.sin(x)
res = trapezoidal_rule(func, 0, np.pi / 2, 10)
print(f"Trapezoidal: {res:.5f}")