import itertools
from collections import deque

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


def kljuc(x):
    """Tačka kao tuple (zaokružen), da bi se mogla porediti s tačkama u tabu listi."""
    return tuple(np.round(x, 9))


def IzborNovogRjesenja(f, x, x_opt):
    """Najbolje rješenje se mijenja samo ako je nova tačka bolja."""
    return x if f(*x) < f(*x_opt) else x_opt


def AzuriranjeTabuListe(T, T_skup, x, L):
    """Dodaje x na kraj tabu liste; ako je lista duža od L, izbacuje najstariju tačku."""
    T.append(kljuc(x))
    T_skup.add(kljuc(x))
    if len(T) > L:
        T_skup.discard(T.popleft())


def TS(f, opseg, x0, delta_x, N, eps, L):
    """Tabu pretraživanje (traženje minimuma).

    opseg   - lista parova [(a1, b1), (a2, b2), ...] za svaku dimenziju
    x0      - početna tačka
    delta_x - korak diskretizacije problemskog prostora
    N       - maksimalan broj iteracija
    eps     - minimalna promjena vrijednosti funkcije između dvije iteracije
    L       - dužina tabu liste

    Zaustavlja se nakon N iteracija, kad nema dozvoljenih susjeda, ili kad se
    najbolje rješenje ne poboljša za više od eps tokom L uzastopnih iteracija.

    Vraća (x*, f(x*), broj_iteracija).
    """
    x = ogranici(np.asarray(x0, dtype=float), opseg)
    x_opt = x
    T = deque()       # tabu lista (redoslijed - za izbacivanje najstarije tačke)
    T_skup = set()    # iste tačke u skupu - za brzu provjeru "da li je tačka tabu"
    AzuriranjeTabuListe(T, T_skup, x, L)
    v = f(*x)
    v_opt = v
    bez_poboljsanja = 0

    for k in range(1, N + 1):
        # Ñ(x, δ) = N(x, δ) \ T
        dozvoljeni = [x_n for x_n in okolina(x, delta_x, opseg) if kljuc(x_n) not in T_skup]
        if not dozvoljeni:
            return x_opt, f(*x_opt), k

        # najbolji dozvoljeni susjed - prelazi se u njega čak i ako je lošiji od x
        x_novo, v_novo = dozvoljeni[0], f(*dozvoljeni[0])
        for x_n in dozvoljeni[1:]:
            v_n = f(*x_n)
            if v_n < v_novo:
                x_novo, v_novo = x_n, v_n

        x, v = x_novo, v_novo
        x_opt = IzborNovogRjesenja(f, x, x_opt)
        AzuriranjeTabuListe(T, T_skup, x, L)

        # uslov zaustavljanja po eps
        if v_opt - f(*x_opt) > eps:
            v_opt = f(*x_opt)
            bez_poboljsanja = 0
        else:
            bez_poboljsanja += 1
            if bez_poboljsanja >= L:
                return x_opt, f(*x_opt), k

    return x_opt, f(*x_opt), N


if __name__ == "__main__":
    f = lambda x1, x2: (x1 - 1) ** 2 + (x2 + 2) ** 2
    x, v, k = TS(f, [(-5, 5), (-5, 5)], x0=(4, 4), delta_x=0.01, N=1000, eps=1e-10, L=50)
    print("f(x1,x2) = (x1-1)^2 + (x2+2)^2, x0 = (4, 4)")
    print(f"x* = ({x[0]:.4f}, {x[1]:.4f}), f(x*) = {v:.6f}, iteracija: {k}")
