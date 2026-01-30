import numpy as np

def simpson_38(f, a, b, n):
    h = (b - a) / n
    s = f(a) + f(b)
    
    for i in range(1, n):
        k = a + i * h
        if i % 3 == 0:
            s += 2 * f(k)
        else:
            s += 3 * f(k)

    return (3 * h / 8) * s

func = lambda x: 1 / (1 + x ** 2)
res = simpson_38(func, 0, 6, 6)
print(f"Simpson 3/8: {res:.5f}")