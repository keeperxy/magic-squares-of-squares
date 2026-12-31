"""Compare the central gcd characters over p and a split auxiliary prime."""

from fractions import Fraction
from math import gcd, isqrt, prod

from classes import N, exponent_classes, pair, period
from diagonal import Field
from rotations import mul, power, prime, require


def midpoint_sign(r, t, W):
    """Return all possible signs of X/G and the count of local lifts."""
    F = Field(r)
    s = F.s
    for a in (s, -s):
        require(((t[0]+a*t[1])**2+(W[0]+a*W[1])**2-1) % r)
    signs = []
    for z in range(1, r):
        inverse = pow(z, -1, r)
        w = ((z-inverse)*pow(2, -1, r) % r, (z+inverse)*pow(2*s, -1, r) % r)
        i, j = mul(t, w, r), mul(W, w, r)
        B, I, J = (a[0]**2 % r for a in (w, i, j))
        if (I+J-1-B) % r or (I+B) % r not in F.roots or (J+B) % r not in F.roots:
            continue
        require(w[1] != 0)
        h = pow(w[1], -2, r)
        signs.append(F.midpoint(h)*F.midpoint(j[1]**2*h))
    return set(signs), len(signs)


def check(u, v, b, j, r, factors):
    p, G = 73, 73**2
    alpha = Fraction(89, p), Fraction(b, p)
    t = Fraction(u, G), Fraction(v, G)
    require(89**2-2*b*b == G and gcd(89, b) == 1)
    require(mul(mul(alpha, alpha), (3, 2) if j else (1, 0)) == t)
    require(prod(factors) == u*u-v*v and all(prime(f) for f in factors))
    require(all(Field(p).chi(f) == Field(r).chi(f) for f in factors))
    require(pow(2, (p-1)//4, p) == 1 and N % period(r) == 0)
    classes = exponent_classes(p, alpha, t, -1)
    W = {mul(power(pair(alpha, r), 2*m, r), power((3, 2), n, r), r)
         for m, n in classes}
    t0 = pair(t, r)
    targets = {(1, 0)} | {mul(mul(t0, t0, r), (3, h), r) for h in (2, -2)}
    require(len(classes) == 3 and W == targets)
    for w in sorted(W):
        signs, count = midpoint_sign(r, t0, w)
        require(count == (4 if w == (1, 0) else 2))
        require(signs == {-1})
        print("u, r, classes, W, lifts, signs", u, r, len(classes), w, count, signs)


if __name__ == "__main__":
    rows = {5907: (-36, 1, 463, [5, 13, 593, 821]),
            10513: (36, 0, 113, [5, 821, 16921])}
    G = 73**2
    seen = set()
    for v in range(1, 3*G):
        u = isqrt(G*G+2*v*v)
        if u < 4*G and u*u-2*v*v == G*G and gcd(u, v) == 1:
            check(u, v, *rows[u])
            seen.add(u)
    require(seen == set(rows))
