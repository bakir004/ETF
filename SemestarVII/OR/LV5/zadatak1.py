import itertools
import math

import numpy as np

rng = np.random.default_rng()


def ogranici(x, opseg):
    return np.array([min(max(xi, a), b) for xi, (a, b) in zip(x, opseg)])


def slucajni_susjed(x, delta_x, opseg):
    """Slučajno izabrana tačka iz N(x, delta): jedan od susjeda na mreži koraka
    delta_x (u 2D jedan od 8), ograničen na problemski prostor."""
    pomaci = [p for p in itertools.product((-1, 0, 1), repeat=len(x)) if any(p)]
    while True:
        pomak = np.array(pomaci[rng.integers(len(pomaci))])
        x_n = ogranici(x + delta_x * pomak, opseg)
        if not np.allclose(x_n, x):  # na rubu opsega pomak može vratiti istu tačku
            return x_n


def IzborNovogRjesenja(f, x, x_opt):
    """Najbolje rješenje se mijenja samo ako je nova tačka bolja."""
    return x if f(*x) < f(*x_opt) else x_opt


def AzurirajTemperaturu(T, alfa):
    """Geometrijsko hlađenje: T_(k+1) = alfa * T_k."""
    return alfa * T


def SA(f, opseg, x0, delta_x, N, eps, T0, K=100, alfa=0.99):
    """Simulirano hlađenje (traženje minimuma).

    opseg   - lista parova [(a1, b1), (a2, b2), ...] za svaku dimenziju
    x0      - početna tačka
    delta_x - korak diskretizacije problemskog prostora
    N       - maksimalan broj iteracija (temperaturnih nivoa)
    eps     - minimalna promjena vrijednosti funkcije između dvije iteracije
    T0      - početna temperatura
    K       - broj koraka na jednoj temperaturi
    alfa    - faktor hlađenja (0 < alfa < 1)

    Zaustavlja se nakon N iteracija ili kad se tokom svih K koraka jedne
    temperature vrijednost f(x) nije promijenila za više od eps ("smrzavanje").

    Vraća (x*, f(x*), broj_iteracija).
    """
    x = ogranici(np.asarray(x0, dtype=float), opseg)
    x_opt = x
    T = T0

    for k in range(1, N + 1):
        najveca_promjena = 0
        for _ in range(K):
            v = f(*x)
            x_n = slucajni_susjed(x, delta_x, opseg)
            v_n = f(*x_n)
            if v_n < v:
                x, v_novo = x_n, v_n                      # bolja tačka - uvijek se prihvata
            elif rng.random() < math.exp(-abs(v - v_n) / T):
                x, v_novo = x_n, v_n                      # lošija - prihvata se s vjerovatnoćom p
            else:
                v_novo = v                                # odbijena
            najveca_promjena = max(najveca_promjena, abs(v_novo - v))
            x_opt = IzborNovogRjesenja(f, x, x_opt)

        T = AzurirajTemperaturu(T, alfa)

        if najveca_promjena < eps:
            return x_opt, f(*x_opt), k

    return x_opt, f(*x_opt), N


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    f = lambda x1, x2: (x1 - 1) ** 2 + (x2 + 2) ** 2
    x, v, k = SA(f, [(-5, 5), (-5, 5)], x0=(4, 4), delta_x=0.05, N=1000, eps=1e-10, T0=1)
    print("f(x1,x2) = (x1-1)^2 + (x2+2)^2, x0 = (4, 4)")
    print(f"x* = ({x[0]:.4f}, {x[1]:.4f}), f(x*) = {v:.6f}, iteracija: {k}")
