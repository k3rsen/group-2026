import math
def complex_roots(z, n):
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n <= 0:
        raise ValueError("n должно быть больше нуля")
    if z == 0:
        return [0j] * n
    r = abs(z)
    phi = math.atan2(z.imag, z.real)
    roots = []
    for k in range(n):
        angle = (phi + 2 * math.pi * k) / n
        x = r ** (1 / n) * math.cos(angle)
        y = r ** (1 / n) * math.sin(angle)
        roots.append(complex(x, y))
    return roots