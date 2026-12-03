def NR(f, df, ddf, x0, N, eps):
    x = x0
    for k in range(1, N + 1):
        d2 = ddf(x)
        if d2 == 0:
            raise ZeroDivisionError(f"f''(x) = 0 u x = {x}, algoritam se ne može nastaviti.")
        x_novo = x - df(x) / d2
        if abs(f(x_novo) - f(x)) < eps:
            return x_novo, k
        x = x_novo
    return x, N


if __name__ == "__main__":
    f = lambda x: (x - 2) ** 2 + 1
    df = lambda x: 2 * (x - 2)
    ddf = lambda x: 2
    x, k = NR(f, df, ddf, x0=10, N=100, eps=1e-8)
    print(f"f(x) = (x-2)^2 + 1, x0 = 10 -> x* = {x:.6f}, f(x*) = {f(x):.6f}, iteracija: {k}")
