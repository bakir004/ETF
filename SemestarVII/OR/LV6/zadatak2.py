import random as r

from zadatak1 import Populacija

# Vjerovatnoca mutiranja je inace PUNO manja, ali ovdje cisto
# da vidimo da li "mutira" kako treba
p = Populacija(10, 0.99, 0.99, 10, 1, 10)  # DuzinaHromozoma = 10
# Posljednji parametar mozemo izostaviti jer ima
# podrazumijevanu vrijednost 16
r1 = r.randint(1, p.GetVelicinaPopulacije() - 1)
r2 = r.randint(1, p.GetVelicinaPopulacije() - 1)
p1 = p.GetPopulacija()[r1]  # dva random roditelja...
p2 = p.GetPopulacija()[r2]
print("P1", p1.GetHromozom())
print("P2", p2.GetHromozom())

print("\n--- Ukrstanje u jednoj tacki ---")
(c1, c2) = p.OpUkrstanjeTacka(p1, p2)
print("C1", c1.GetHromozom())
print("C2", c2.GetHromozom())

print("\n--- Ukrstanje u dvije tacke ---")
(d1, d2) = p.OpUkrstanjaDvijeTacke(p1, p2)
print("D1", d1.GetHromozom())
print("D2", d2.GetHromozom())

print("\n--- Binarna mutacija ---")
print("C1", c1.GetHromozom(), "C1 prije mutiranja")
c3 = p.OpBinMutacije(c1)
print("C3", c3.GetHromozom(), "C1 nakon mutiranja")

print("\n--- Podrazumijevana duzina hromozoma ---")
q = Populacija(6, 0.8, 0.01, 50, 2)
print("Duzina:", q.GetDuzinaHromozoma(), "->", q.GetPopulacija()[0].GetHromozom())

print("\n--- Provjera neispravnih parametara ---")
neispravni = [
    ("VjerovatnocaMutacije = 1.5", lambda: Populacija(10, 0.9, 1.5, 10, 1)),
    ("VjerovatnocaUkrstanja = -0.1", lambda: Populacija(10, -0.1, 0.1, 10, 1)),
    ("VelicinaElite = 3", lambda: Populacija(10, 0.9, 0.1, 10, 3)),
    ("VelicinaPopulacije = 0", lambda: Populacija(0, 0.9, 0.1, 10, 1)),
    ("MaxGeneracija = 2.5", lambda: Populacija(10, 0.9, 0.1, 2.5, 1)),
    ("SetVjerovatnocaMutacije(2)", lambda: p.SetVjerovatnocaMutacije(2)),
    ("SetHromozom([0, 2, 1])", lambda: p1.SetHromozom([0, 2, 1])),
]
for opis, poziv in neispravni:
    try:
        poziv()
        print(f"{opis}: NIJE bacen izuzetak!")
    except Exception as e:
        print(f"{opis}: {type(e).__name__}: {e}")
