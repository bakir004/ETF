import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d

import zadatak2
from zadatak1 import LS
from zadatak2 import ILS

zadatak2.rng = np.random.default_rng(2026)

DELTA_X = 0.01
N = 10000
EPS = 1e-10
M = 100


def paraboloid(x1, x2):
    return x1 ** 2 + x2 ** 2


def rastrigin(x1, x2):
    return 20 + (x1 ** 2 - 10 * np.cos(2 * np.pi * x1)) + (x2 ** 2 - 10 * np.cos(2 * np.pi * x2))


def drop_wave(x1, x2):
    r2 = x1 ** 2 + x2 ** 2
    return -(1 + np.cos(12 * np.sqrt(r2))) / (0.5 * r2 + 2)


def holder_table(x1, x2):
    return -np.abs(np.sin(x1) * np.cos(x2) * np.exp(np.abs(1 - np.sqrt(x1 ** 2 + x2 ** 2) / np.pi)))


funkcije = [
    {
        "naziv": "Paraboloid",
        "f": paraboloid,
        "opseg": [(-5, 5), (-5, 5)],
        "x0": (4, -3),
        "minimumi": [(0, 0)],
        "fajl": "paraboloid.png",
    },
    {
        "naziv": "Rastrigin",
        "f": rastrigin,
        "opseg": [(-5.12, 5.12), (-5.12, 5.12)],
        "x0": (3.7, -2.4),
        "minimumi": [(0, 0)],
        "fajl": "rastrigin.png",
    },
    {
        "naziv": "Drop-Wave",
        "f": drop_wave,
        "opseg": [(-5.12, 5.12), (-5.12, 5.12)],
        "x0": (2.5, 1.5),
        "minimumi": [(0, 0)],
        "fajl": "drop_wave.png",
    },
    {
        "naziv": "Holder Table",
        "f": holder_table,
        "opseg": [(-10, 10), (-10, 10)],
        "x0": (1, 1),
        "minimumi": [(8.05502, 9.66459), (-8.05502, 9.66459), (8.05502, -9.66459), (-8.05502, -9.66459)],
        "fajl": "holder_table.png",
    },
]


def nacrtaj(fn, x_ls, x_ils):
    f = fn["f"]
    (a1, b1), (a2, b2) = fn["opseg"]
    X1, X2 = np.meshgrid(np.linspace(a1, b1, 300), np.linspace(a2, b2, 300))
    Y = f(X1, X2)

    fig = plt.figure(figsize=(9, 7))
    ax = plt.axes(projection="3d")
    ax.computed_zorder = False  # tačke se crtaju iznad contour linija
    ax.contour(X1, X2, Y, 50, cmap="binary", zorder=1)
    for i, (m1, m2) in enumerate(fn["minimumi"]):
        ax.scatter(m1, m2, f(m1, m2), facecolors="none", edgecolors="red", marker="o",
                   s=250, linewidths=2.5, depthshade=False, zorder=3,
                   label="globalni minimum" if i == 0 else None)
    ax.scatter(*x_ls, f(*x_ls), color="blue", marker="x", s=200, linewidths=3,
               depthshade=False, zorder=4, label="LS")
    ax.scatter(*x_ils, f(*x_ils), color="green", marker="+", s=300, linewidths=3,
               depthshade=False, zorder=5, label="ILS")
    ax.set_xlim(a1, b1)
    ax.set_ylim(a2, b2)
    ax.set_zlim(Y.min(), Y.max())
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    ax.set_zlabel("$f(x_1,x_2)$")
    ax.set_title(fn["naziv"])
    ax.grid(True)
    ax.legend()
    fig.tight_layout()
    fig.savefig(fn["fajl"], dpi=150)


if __name__ == "__main__":
    for fn in funkcije:
        f = fn["f"]
        x_ls, v_ls, k = LS(f, fn["opseg"], fn["x0"], DELTA_X, N, EPS)
        x_ils, v_ils, mem = ILS(f, fn["opseg"], fn["x0"], DELTA_X, N, EPS, M)
        v_min = f(*fn["minimumi"][0])

        print(f"=== {fn['naziv']} (x0 = {fn['x0']}) ===")
        print(f"  globalni min: f = {v_min:.6f}")
        print(f"  LS : x = ({x_ls[0]:8.4f}, {x_ls[1]:8.4f}), f = {v_ls:.6f}, iteracija: {k}")
        print(f"  ILS: x = ({x_ils[0]:8.4f}, {x_ils[1]:8.4f}), f = {v_ils:.6f}, poziva LS: {len(mem)}")
        n_glob = sum(abs(f(*p) - v_min) < 1e-3 for p in mem)
        print(f"  ILS: {n_glob}/{len(mem)} lokalnih pretraga je završilo u globalnom minimumu")

        nacrtaj(fn, x_ls, x_ils)

    plt.show()
