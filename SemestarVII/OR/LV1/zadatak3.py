def GetParniNeparni(v):
    if not isinstance(v, (list, tuple)) and not hasattr(v, "tolist"):
        raise TypeError("Argument v mora biti vektor (lista, tuple ili numpy niz).")
    if hasattr(v, "tolist"):
        if getattr(v, "ndim", 1) != 1:
            raise ValueError("Argument v mora biti jednodimenzionalan vektor.")
        v = v.tolist()
    if len(v) == 0:
        raise ValueError("Vektor v ne smije biti prazan.")
    for x in v:
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError(f"Element {x!r} nije broj.")
        if x != int(x):
            raise ValueError(f"Element {x} nije cijeli broj, pa nije ni paran ni neparan.")

    parni = sum(1 for x in v if int(x) % 2 == 0)
    return parni, len(v) - parni


print(GetParniNeparni([1, 2, 3, 4, 5, 6, 7]))
print(GetParniNeparni([0, -2, -3, 8.0]))

for los_argument in [5, "1234", [], [1, 2.5], [1, "a"], [[1, 2], [3]]]:
    try:
        GetParniNeparni(los_argument)
    except (TypeError, ValueError) as e:
        print(f"GetParniNeparni({los_argument!r}) -> {type(e).__name__}: {e}")
