def ProstiFaktori(n):
    if isinstance(n, bool) or not isinstance(n, int) or n <= 0:
        print("Došlo je do greške.")
        return None
    v = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            v.append(d)
            n //= d
        d += 1
    if n > 1:
        v.append(n)
    return v


print(ProstiFaktori(18))
print(ProstiFaktori(12))
print(ProstiFaktori(97))
print(ProstiFaktori(360))
print(ProstiFaktori(1))
ProstiFaktori(-5)
ProstiFaktori(0)
ProstiFaktori(4.5)
