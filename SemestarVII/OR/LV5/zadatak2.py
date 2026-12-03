import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits import mplot3d  # noqa: F401

import zadatak1
from zadatak1 import SA

zadatak1.rng = np.random.default_rng(2026)

N = 2000
EPS = 1e-10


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
        "delta_x": 0.05,
        "T0": 1,
        "fajl": "paraboloid.png",
    },
    {
        "naziv": "Rastrigin",
        "f": rastrigin,
        "opseg": [(-5.12, 5.12), (-5.12, 5.12)],
        "x0": (3.7, -2.4),
        "minimumi": [(0, 0)],
        "delta_x": 0.1,
        "T0": 30,
        "fajl": "rastrigin.png",
    },
    {
        "naziv": "Drop-Wave",
        "f": drop_wave,
        "opseg": [(-5.12, 5.12), (-5.12, 5.12)],
        "x0": (2.5, 1.5),
        "minimumi": [(0, 0)],
        "delta_x": 0.1,
        "T0": 1,
        "fajl": "drop_wave.png",
    },
    {
        "naziv": "Holder Table",
        "f": holder_table,
        "opseg": [(-10, 10), (-10, 10)],
        "x0": (1, 1),
        "minimumi": [(8.05502, 9.66459), (-8.05502, 9.66459), (8.05502, -9.66459), (-8.05502, -9.66459)],
        "delta_x": 0.2,
        "T0": 10,
        "fajl": "holder_table.png",
    },
]


def nacrtaj(fn, x_sa):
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
    ax.scatter(*x_sa, f(*x_sa), color="blue", marker="x", s=200, linewidths=3,
               depthshade=False, zorder=4, label="SA")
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
        x_sa, v_sa, k = SA(f, fn["opseg"], fn["x0"], fn["delta_x"], N, EPS, fn["T0"])
        v_min = f(*fn["minimumi"][0])

        print(f"=== {fn['naziv']} (x0 = {fn['x0']}, delta_x = {fn['delta_x']}, T0 = {fn['T0']}) ===")
        print(f"  globalni min: f = {v_min:.6f}")
        print(f"  SA: x = ({x_sa[0]:8.4f}, {x_sa[1]:8.4f}), f = {v_sa:.6f}, iteracija: {k}")

        nacrtaj(fn, x_sa)

    plt.show()
