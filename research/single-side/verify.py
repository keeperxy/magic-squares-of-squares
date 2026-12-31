"""Finite Padé identities and local norm obstructions. Python 3.9+."""

from fractions import Fraction
from functools import lru_cache
from math import comb, gcd, isqrt, lcm, prod


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def rising(t, n):
    return prod(t + j for j in range(n))


@lru_cache(None)
def polynomial(d, a):
    """Construct reciprocal P and truncate P sqrt(1+s) to obtain Q."""
    half = Fraction(1, 2)
    P = [Fraction(0)] * (2*d + 1)
    for i in range(d + 1):
        c = Fraction(comb(d, i) * rising(2*d+a+1, i) * rising(d+a-i+half, i),
                     rising(1+half, 2*i))
        for j in range(2*i + 1):
            P[d-i+j] += c * comb(2*i, j)
    L = 3*d + a + 1
    root = [Fraction(1)]
    for k in range(1, L + 1):
        root.append(root[-1] * (half-k+1) / k)
    V = [sum(P[j] * root[k-j] for j in range(min(k, 2*d) + 1)) for k in range(L + 1)]
    Q = V[:2*d+a+1]
    require(P == P[::-1] and P[0] and Q[-1], "degrees and reciprocity")
    require(not any(V[len(Q):L]) and V[L], "first missing block")
    D = lcm(*(v.denominator for v in P + Q))
    P, Q = [[int(D*x) for x in values] for values in (P, Q)]
    C = D * V[L]
    E = (Q[-1] if a else 0) - Fraction(P[0], 2)
    H = sum(scale * abs(v) * 64**abs(i-d) for scale, row in [(33, P), (16, Q)]
            for i, v in enumerate(row))
    return H, C, E


def bounds():
    for d, a, bound in [(1, 1, 1300), (2, 1, 18000), (2, 0, 11000),
                        (3, 1, 6000000), (3, 0, 1000000),
                        (4, 1, 10**9), (4, 0, 10**9), (5, 1, 10**12),
                        (5, 0, 10**12), (6, 1, 10**18)]:
        H, C, E = polynomial(d, a)
        require(H < bound**2, "real bound")
        for c in (C, E):
            require(c and c.denominator & (c.denominator-1) == 0, "dyadic coefficient")
            require(all(c.numerator % j**2 for j in range(7, isqrt(abs(c.numerator))+1, 2)
                        if gcd(j, 30) == 1), "square divisor")
        print(f"d={d}, a={a}, H={H}, C={C}, E={E}")
    for d in range(7, 15):
        H = max(polynomial(i, j)[0] for i, j in [(d, 0), (d, 1), (d-1, 1)])
        require(H**2 < 10**(6*(2*d-5)), "three-row bound")
    require((510000 * 16 * 10048**15)**2 < 10**(6*23), "uniform bound")


def generators(bound):
    """One oriented norm-one generator at each split prime below bound."""
    composite = bytearray(bound)
    for p in range(2, isqrt(bound)+1):
        if not composite[p]:
            for i in range(p*p, bound, p):
                composite[i] = 1
    keep = {}
    for r in range(1, isqrt(3*bound)+1, 2):
        for s in range(1, isqrt((3*bound-r*r)//2)+1):
            p, u, v = abs(r*r-2*s*s), r*r+2*s*s, 2*r*s
            if 1 < p < bound and u < 3*p and not composite[p]:
                require(gcd(u, v) == 1 and u*u-2*v*v == p*p, "generator")
                keep[p] = (u, v)
    require(set(keep) == {p for p in range(7, bound)
                          if p % 8 in (1, 7) and not composite[p]}, "prime coverage")
    return keep


def exponents(p, bound):
    g = 1
    while p**g < bound:
        yield g
        g += 1


def models(p):
    """Return g, k and the row of the table of residual cases."""
    for h in exponents(p, 1300):
        for g in range(h+1, 3*h+3):
            if p**g < 152*p**(3*h):
                yield g, 2*g+h, 0
        for j in exponents(p, 18000):
            yield h+j, 3*h+4*j, 2
    for g in exponents(p, 54000):
        yield g, 3*g, 1
    for g in exponents(p, 18000):
        for k in range(4*g, 5*g+1):
            if 2*k != 9*g:
                yield g, k, 3
    for h in exponents(p, 11000):
        yield 2*h, 9*h, 4
    for h in exponents(p, 6000000):
        for g in range(h//2+1, h):
            yield g, 4*g+h, 5
    for g in exponents(p, 1000000):
        yield g, 6*g, 6


def mul(a, b):
    return a[0]*b[0]+2*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def power(a, n):
    w = (1, 0)
    for _ in range(n):
        w = mul(w, a)
    return w


@lru_cache(None)
def unit(j):
    return power((3, 2 if j >= 0 else -2), abs(j))


def representatives(alpha, r, p):
    """Numerators of powers of alpha times even unit powers."""
    w, d = power(alpha, r), p**r
    for j in range(-r, r+2):
        z = mul(w, unit(j))
        if 2*z[0] < 9*d:
            yield z


def local():
    residues = [(l, {j*j % l for j in range(l)}) for l in range(3, 110)
                if all(l % i for i in range(2, isqrt(l)+1))]
    cases, norms = [0]*7, [0]*7
    for p, (a, b) in generators(10**6).items():
        for g, k, row in models(p):
            cases[row] += 1
            G, P = p**g, p**k
            for alpha in [(a, b), (a, -b)]:
                for u, v in representatives(alpha, g, p):
                    if v <= 0:
                        continue
                    for A, B in representatives(alpha, 2*k, p):
                        D, rem = divmod(B*(u*u+2*v*v)-2*A*u*v, G*G)
                        require(rem == 0, "integral coordinate")
                        for sign in [-1, 1]:
                            N = P**4+B*(B+sign*D)
                            norms[row] += 1
                            require(any(N % l not in sq for l, sq in residues),
                                    "missing local obstruction")
    require(cases == [248, 2767, 138, 2102, 667, 35, 39319], "model counts")
    require(norms == [2992, 33686, 1652, 25588, 8158, 402, 480522], "norm counts")
    print("Models by row", cases)
    print("Local obstructions by row", norms)


if __name__ == "__main__":
    bounds()
    local()
