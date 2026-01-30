import numpy as np

def simpson_13(f, a, b, n):
    h = (b - a) / n
    s = f(a) + f(b)

    for i in range(1, n):
        k = a + i * h
        if i % 2 == 0:
            s += 2 * f(k)
        else:
            s += 4 * f(k)
            
    return (h / 3) * s

func = lambda x: np.sqrt(x)
res = simpson_13(func, 0, 8, 4)
print(f"Simpson 1/3: {res:.5f}")