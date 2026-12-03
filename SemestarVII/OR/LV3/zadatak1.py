import itertools

import numpy as np


def ogranici(x, opseg):
    return np.array([min(max(xi, a), b) for xi, (a, b) in zip(x, opseg)])


def okolina(x, delta_x, opseg):
    """N(x, delta): sve tačke mreže koraka delta_x oko x (bez same tačke x),
    ograničene na problemski prostor."""
    susjedi = []
    for pomak in itertools.product((-1, 0, 1), repeat=len(x)):
        if any(pomak):
            x_n = ogranici(x + delta_x * np.array(pomak), opseg)
            if not np.allclose(x_n, x):
                susjedi.append(x_n)
    return susjedi


def LS(f, opseg, x0, delta_x, N, eps):
    """Lokalno pretraživanje (traženje minimuma).

    opseg   - lista parova [(a1, b1), (a2, b2), ...] za svaku dimenziju
    x0      - početna tačka
    delta_x - korak diskretizacije problemskog prostora
    N       - maksimalan broj iteracija
    eps     - minimalna promjena vrijednosti funkcije između dvije iteracije

    Vraća (x*, f(x*), broj_iteracija).
    """
    x_opt = ogranici(np.asarray(x0, dtype=float), opseg)
    v_opt = f(*x_opt)

    for k in range(1, N + 1):
        x_novo, v_novo = x_opt, v_opt
        for x_n in okolina(x_opt, delta_x, opseg):
            v_n = f(*x_n)
            if v_n < v_novo:
                x_novo, v_novo = x_n, v_n

        if v_opt - v_novo < eps:
            return x_opt, v_opt, k
        x_opt, v_opt = x_novo, v_novo

    return x_opt, v_opt, N


if __name__ == "__main__":
    f = lambda x1, x2: (x1 - 1) ** 2 + (x2 + 2) ** 2
    x, v, k = LS(f, [(-5, 5), (-5, 5)], x0=(4, 4), delta_x=0.01, N=10000, eps=1e-10)
    print(f"f(x1,x2) = (x1-1)^2 + (x2+2)^2, x0 = (4, 4)")
    print(f"x* = ({x[0]:.4f}, {x[1]:.4f}), f(x*) = {v:.6f}, iteracija: {k}")
