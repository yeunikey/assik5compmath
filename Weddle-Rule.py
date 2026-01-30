import numpy as np

def weddles_rule(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)

    s = 0
    for i in range(0, n, 6):
        val = y[i] + 5*y[i+1] + y[i+2] + 6*y[i+3] + y[i+4] + 5*y[i+5] + y[i+6]
        s += val
        
    return (3 * h / 10) * s

func = lambda x: np.log(x)
res = weddles_rule(func, 4, 5.2, 6)
print(f"Weddle: {res:.5f}")