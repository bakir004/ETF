import math as m
import numpy as np
import matplotlib.pyplot as plt

from zadatak1 import NR

N = 100
EPS = 1e-8


def lokalni_ekstremi(df, a, b, korak=1e-3):
    xs = np.arange(a, b + korak, korak)
    ekstremi = []
    for x1, x2 in zip(xs[:-1], xs[1:]):
        if df(x1) == 0:
            ekstremi.append(x1)
        elif df(x1) * df(x2) < 0:
            lo, hi = x1, x2
            for _ in range(60):
                s = (lo + hi) / 2
                if df(lo) * df(s) <= 0:
                    hi = s
                else:
                    lo = s
            ekstremi.append((lo + hi) / 2)
    return ekstremi


def vrsta(ddf, x):
    if ddf(x) > 0:
        return "minimum"
    if ddf(x) < 0:
        return "maksimum"
    return "?"


funkcije = [
    {
        "naslov": r"$f(x)=3x^2-1$",
        "f": lambda x: 3 * x ** 2 - 1,
        "df": lambda x: 6 * x,
        "ddf": lambda x: 6 + 0 * x,
        "x0": [1, 10],
        "opseg": (-3, 3),
        "ylim": None,
        "fajl": "funkcija1.png",
    },
    {
        "naslov": r"$f(x)=-(16x^2-24x+5)e^{-x}$",
        "f": lambda x: -(16 * x ** 2 - 24 * x + 5) * np.exp(-x),
        "df": lambda x: (16 * x ** 2 - 56 * x + 29) * np.exp(-x),
        "ddf": lambda x: (-16 * x ** 2 + 88 * x - 85) * np.exp(-x),
        "x0": [0.5, 2],
        "opseg": (-0.5, 8),
        "ylim": (-8, 4),
        "fajl": "funkcija2.png",
    },
    {
        "naslov": r"$f(x)=\sin(x)+\sin\left(\frac{10}{3}x\right)$",
        "f": lambda x: np.sin(x) + np.sin(10 / 3 * x),
        "df": lambda x: np.cos(x) + 10 / 3 * np.cos(10 / 3 * x),
        "ddf": lambda x: -np.sin(x) - 100 / 9 * np.sin(10 / 3 * x),
        "x0": [3, 6, 7],
        "opseg": (2.7, 7.5),
        "ylim": (-2.2, 2.2),
        "fajl": "funkcija3.png",
    },
    {
        "naslov": r"$f(x)=e^{-x}$",
        "f": lambda x: np.exp(-x),
        "df": lambda x: -np.exp(-x),
        "ddf": lambda x: np.exp(-x),
        "x0": [1, 10],
        "opseg": (-1, 30),
        "ylim": (-0.1, 5),
        "fajl": "funkcija4.png",
    },
]

for fn in funkcije:
    f, df, ddf = fn["f"], fn["df"], fn["ddf"]
    a, b = fn["opseg"]
    print(f"\n{fn['naslov']}")

    ekstremi = lokalni_ekstremi(df, a, b)
    for e in ekstremi:
        print(f"  stvarni ekstrem: x = {e: .6f}, f(x) = {f(e): .6f} ({vrsta(ddf, e)})")
    if not ekstremi:
        print("  funkcija nema lokalnih ekstrema na posmatranom opsegu")

    rjesenja = []
    for x0 in fn["x0"]:
        x, k = NR(f, df, ddf, x0, N, EPS)
        rjesenja.append(x)
        print(f"  NR x0 = {x0:>4}: x = {x: .6f}, f(x) = {f(x): .6f}, "
              f"f'(x) = {df(x): .2e}, iteracija: {k}, {vrsta(ddf, x)}")

    x = np.arange(a, b, 0.01)
    plt.figure()
    plt.plot(x, f(x), color="black")
    plt.plot(ekstremi, [f(e) for e in ekstremi], color="red", marker="o",
             linestyle="none", markerfacecolor="none", markersize=10, label="lokalni ekstremi")
    plt.plot(rjesenja, [f(r) for r in rjesenja], color="green", marker="x",
             linestyle="none", markersize=10, markeredgewidth=2, label="Newton-Raphson")
    plt.xlim(a, b)
    if fn["ylim"]:
        plt.ylim(*fn["ylim"])
    plt.grid(True)
    plt.xlabel("$x$")
    plt.ylabel("$f(x)$")
    plt.title(fn["naslov"])
    plt.legend()
    plt.savefig(fn["fajl"], dpi=150)

plt.show()
