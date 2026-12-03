import math


def Faktorijel(n):
    rezultat = 1
    for i in range(2, n + 1):
        rezultat *= i
    return rezultat


def TaylorSin(x, N):
    return sum((-1) ** k * x ** (2 * k + 1) / Faktorijel(2 * k + 1) for k in range(N))


for x in [0, math.pi / 6, math.pi / 2, 2.0, math.pi]:
    print(f"x = {x:.4f}")
    for N in [1, 3, 5, 10]:
        t = TaylorSin(x, N)
        print(f"  N = {N:2d}: {t: .10f}   greška = {abs(t - math.sin(x)):.2e}")
    print(f"  math.sin: {math.sin(x): .10f}")
