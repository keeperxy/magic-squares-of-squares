"""The disk tests and local enumeration in mixed-five.md. Standard library only."""
from math import isqrt

from common_parts import require


def mul(z, w):
    a, b = z
    c, d = w
    return a*c - b*d, a*d + b*c


def bar(z):
    return z[0], -z[1]


def roots(M, i, second, negative):
    """Roots for t = 5^e w, e = -1 or +1, with w a unit modulo 5."""
    if second:
        a, b, c = -288+384*i, 312+384*i, -72+96*i
    else:
        a, b, c = -512-384*i, 88-384*i, -128-96*i
    if negative:
        coeff = [16, a, 25*b, 625*c, 5**8]       # 5^6 f(w/5)
    else:
        coeff = [400*5**6, a*5**4, b*25, c, 1]   # f(5w)/25

    def evaluate(w, m):
        u = w*w % m
        h = d = 0
        for z in coeff:
            d = (d*u + h) % m
            h = (h*u + z) % m
        return h, 2*w*d % m

    for w in range(1, 5):
        h, d = evaluate(w, 5)
        if h:
            continue
        require(d)
        n = 5
        while n < M:
            n = min(M, n*n)
            h, d = evaluate(w, n)
            w = (w-h*pow(d, -1, n)) % n
        require(evaluate(w, M)[0] == 0)
        yield w


SQUARES = {q: {i*i % q for i in range(q)}
           for q in (64, 63, 11, 13, 17, 19, 23, 29, 31, 37)}


def passes(r, s, M):
    """Necessary square tests at t = (r+i s)/M."""
    U = r*r + s*s
    D = M*M
    if U >= 4*D:
        return False
    V = U*U - 2*D*r*r
    if U*D + V == 0:
        return False
    H2 = 4*D**3*r*r - (U*D - V)**2
    L2 = D*D*r*r + U*V
    if H2 <= 0 or L2 <= 0:
        return False
    for q, sq in SQUARES.items():
        if L2 % q not in sq or H2 % q not in sq:
            return False
    return isqrt(H2)**2 == H2 and isqrt(L2)**2 == L2


def search():
    pi = 1, -2
    D = 1, 0
    M = 1
    counts = [0, 0]
    for k in range(1, 251):
        H = mul(D, pi)       # pi^h
        D = mul(H, pi)       # pi^(h+1)
        M *= 25              # norm of D
        if k == 1:
            continue
        i = -D[0]*pow(D[1], -1, M) % M
        require((i*i+1) % M == 0 and i % 5 == 3)
        den = mul(bar(H), pi)
        for second in (False, True):
            for negative in (False, True):
                lifts = list(roots(M, i, second, negative))
                require(len(lifts) == 2)
                for w in lifts:
                    if negative:
                        # bar(pi)^h pi / 5 = bar(pi)^(h-1)
                        require(den[0] % 5 == den[1] % 5 == 0)
                        a, b = den[0]//5, den[1]//5
                    else:
                        a, b = den[0]*5, den[1]*5
                    W = w*(a+i*b) % M
                    x, y = W*D[0] % M, -W*D[1] % M
                    for j in (-2, -1, 0, 1):
                        for l in (-2, -1, 0, 1):
                            X, Y = x+j*M, y+l*M
                            if X*X+Y*Y >= 4*M*M:
                                continue
                            a, b = mul((X, Y), D)
                            require(a % M == b % M == 0)
                            a, b = a//M, b//M
                            if (a+2*b) % 5 == 0:
                                continue  # t lacks the required pole at bar(pi)
                            counts[second] += 1
                            r, s = mul((a, b), bar(den))
                            require(not passes(r, s, M))
    return counts


if __name__ == "__main__":
    small = [(r, s) for r in range(10) for s in range(10)
             if passes(r, s, 5)]
    require(small == [(3, 4), (4, 3), (6, 0), (8, 0)])
    # G/H is 1 or -1. Check G^2=H^2 and G nonzero for both
    # signs of each coordinate by clearing the denominator 5^3.
    for r, s in small:
        for x in (-r, r):
            for y in (-s, s):
                g = 2*x*(25-x*x-y*y), 2*y*(x*x+y*y)
                h = bar(g)
                require(g != (0, 0) and mul(g, g) == mul(h, h))
    print("Small disk", small)
    print("High pole counts by factor", search())
