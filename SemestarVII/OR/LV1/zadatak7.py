import math


class Funkcija(object):
    def __init__(self, funkcija, interval, korak):
        a, b = interval
        if a >= b:
            raise ValueError("Interval mora biti oblika (a, b) gdje je a < b.")
        if korak <= 0:
            raise ValueError("Korak diskretizacije mora biti pozitivan.")
        self.funkcija = funkcija
        self.interval = (a, b)
        self.korak = korak
        n = int(math.floor((b - a) / korak + 1e-9))
        self.x = [a + k * korak for k in range(n + 1)]
        if b - self.x[-1] > 1e-12:
            self.x.append(b)
        self.y = [funkcija(t) for t in self.x]

    def f(self, x):
        a, b = self.interval
        if x < a or x > b:
            raise ValueError(f"x = {x} je izvan intervala [{a}, {b}].")
        i = min(int((x - a) / self.korak), len(self.x) - 2)
        x0, x1 = self.x[i], self.x[i + 1]
        y0, y1 = self.y[i], self.y[i + 1]
        if math.isclose(x, x0):
            return y0
        if math.isclose(x, x1):
            return y1
        return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

    def df(self, x, h=0.001):
        return (self.funkcija(x + h) - self.funkcija(x - h)) / (2 * h)


F = Funkcija(math.sin, (0, 2 * math.pi), 0.5)
print("Uzorci x:", [round(t, 3) for t in F.x])

for x in [0, 0.5, 1.0, 0.75, 1.2, 2 * math.pi]:
    print(f"f({x:.4f}) = {F.f(x): .6f}   (tačno sin = {math.sin(x): .6f})")

for x in [0, math.pi / 4, math.pi / 2, 3.0]:
    print(f"df({x:.4f}) = {F.df(x): .6f}   (tačno cos = {math.cos(x): .6f})")

G = Funkcija(lambda t: t ** 2, (-1, 3), 0.25)
print(f"\nG: x^2 na [-1, 3], korak 0.25")
print(f"G.f(1.1) = {G.f(1.1):.6f}  (tačno {1.1 ** 2:.6f})")
print(f"G.df(1.1) = {G.df(1.1):.6f}  (tačno {2 * 1.1:.6f})")
