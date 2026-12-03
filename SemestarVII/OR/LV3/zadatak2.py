import numpy as np

from zadatak1 import LS

rng = np.random.default_rng()


def Perturbacija(x, opseg, memorija):
    return np.array([rng.uniform(a, b) for a, b in opseg])


def UslovPrihvatanja(f, x_opt, x_novo, memorija):
    return x_novo if f(*x_novo) < f(*x_opt) else x_opt


def AzuriranjeMemorije(x_opt, x_novo, memorija):
    return memorija + [x_novo]


def ILS(f, opseg, x0, delta_x, N, eps, M):
    """Ponavljano lokalno pretraživanje - M poziva funkcije LS.

    Vraća (x*, f(x*), memorija), gdje je memorija lista svih tačaka
    pronađenih lokalnim pretraživanjem.
    """
    x_opt, _, _ = LS(f, opseg, x0, delta_x, N, eps)
    memorija = AzuriranjeMemorije(None, x_opt, [])

    for _ in range(M - 1):
        x_p = Perturbacija(x_opt, opseg, memorija)
        x_novo, _, _ = LS(f, opseg, x_p, delta_x, N, eps)
        x_opt = UslovPrihvatanja(f, x_opt, x_novo, memorija)
        memorija = AzuriranjeMemorije(x_opt, x_novo, memorija)

    return x_opt, f(*x_opt), memorija


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    f = lambda x1, x2: x1 ** 2 + x2 ** 2 + 10 * np.sin(x1) ** 2
    x, v, mem = ILS(f, [(-5, 5), (-5, 5)], x0=(4, 4), delta_x=0.01, N=10000, eps=1e-10, M=10)
    print(f"x* = ({x[0]:.4f}, {x[1]:.4f}), f(x*) = {v:.6f}, broj tačaka u memoriji: {len(mem)}")
