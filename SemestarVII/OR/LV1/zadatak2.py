import random
import timeit


def BinarnaPretraga(lista, element):
    lijevo, desno = 0, len(lista) - 1
    while lijevo <= desno:
        sredina = (lijevo + desno) // 2
        if lista[sredina] == element:
            return sredina
        elif lista[sredina] < element:
            lijevo = sredina + 1
        else:
            desno = sredina - 1
    return -1


lista = [1, 3, 5, 7, 9, 11, 13, 15]
for x in [1, 7, 15, 4]:
    print(f"BinarnaPretraga({x}) = {BinarnaPretraga(lista, x)}", end="  |  ")
    try:
        print(f"lista.index({x}) = {lista.index(x)}")
    except ValueError:
        print(f"lista.index({x}) -> ValueError (element nije u listi)")

n = 1_000_000
velika = sorted(random.sample(range(10 * n), n))
trazeni = velika[-1]
assert BinarnaPretraga(velika, trazeni) == velika.index(trazeni)

t_bin = timeit.timeit(lambda: BinarnaPretraga(velika, trazeni), number=100)
t_idx = timeit.timeit(lambda: velika.index(trazeni), number=100)
print(f"\nn = {n}, 100 poziva:")
print(f"  BinarnaPretraga: {t_bin:.5f} s")
print(f"  list.index():    {t_idx:.5f} s")
