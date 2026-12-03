import random

SLOVA = ['A', 'B', 'C', 'D', 'E']


def GenerisiListu(M):
    return [random.choice(SLOVA) for _ in range(M)]


def BrojPoklapanja(a, b):
    return sum(1 for x, y in zip(a, b) if x == y)


def NajslicnijeListe(liste):
    if len(liste) < 2:
        raise ValueError("Potrebne su bar dvije liste.")
    najbolji = (-1, None, None)
    for i in range(len(liste)):
        for j in range(i + 1, len(liste)):
            p = BrojPoklapanja(liste[i], liste[j])
            if p > najbolji[0]:
                najbolji = (p, i, j)
    p, i, j = najbolji
    return liste[i], liste[j], i, j, p


N, M = 6, 10
liste = [GenerisiListu(M) for _ in range(N)]
for k, l in enumerate(liste):
    print(k, ''.join(l))

a, b, i, j, p = NajslicnijeListe(liste)
print(f"\nNajsličnije su liste {i} i {j} sa {p}/{M} poklapanja:")
print(''.join(a))
print(''.join(b))
print(''.join('|' if x == y else ' ' for x, y in zip(a, b)))
