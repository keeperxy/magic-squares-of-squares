"""Small-gap part of the three-intermediate proof. AI-generated, unrefereed.

Use Gaussian integer pairs. The two remaining groups enter only through
the gap factors c and d. Either can be 1, but their norms have product
at least 5*13. See bands.md for the two divisibilities and square tests.
"""

from itertools import product
from math import gcd, isqrt

FLOOR = 1 << 23
TOP = 9


def multiply(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def power(z, n):
    t = 1, 0
    while n:
        if n & 1:
            t = multiply(t, z)
        z = multiply(z, z)
        n //= 2
    return t


def primitive(limit):
    for a in range(1, isqrt(limit)+1, 2):
        for b in range(2, isqrt(limit-a*a)+1, 2):
            if gcd(a, b) == 1:
                yield a*a+b*b, (a, b)


def screen(z, modulus):
    """Check modulus | xy(9x²+y²)(x²+9y²), with x+iy = z²."""
    a, b = z
    x = (a*a-b*b) % modulus
    y = (2*a*b) % modulus
    return x*y*(9*x*x+y*y)*(x*x+9*y*y) % modulus == 0


def cosine(z):
    """Numerator and denominator of Re((z/conjugate(z))²)."""
    a, b = z
    return (a*a-b*b)**2-4*a*a*b*b, (a*a+b*b)**2


def square(n):
    return n >= 0 and isqrt(n)**2 == n


def determinant(u, v):
    x, r = cosine(u)
    y, s = cosine(v)
    a, b, den = x*s, y*r, r*s
    if square(4*a*a+b*b-den*den) or square(a*a+4*b*b-den*den):
        return True
    # In the mixed determinant, exchange is equivalent to changing
    # both signs, so these four choices include both orders.
    return any(square((den+h-j)**2 + 4*(den+h)*(den-j))
               for h, j in product((a, -a), (b, -b)))


def choices(p, limit, factors):
    for c_norm, c in factors:
        if c_norm > limit:
            break
        if gcd(p, c_norm) != 1:
            continue
        for d_norm, d in factors:
            if c_norm*d_norm > limit:
                break
            if c_norm*d_norm >= 65 and gcd(d_norm, c_norm*p) == 1:
                yield c_norm**2, d_norm**2, c, d


def small_gaps():
    bases = sorted(primitive(FLOOR//5))
    factors = [(1, (1, 0))]
    for norm, (a, b) in bases:
        factors.extend(((norm, (a, b)), (norm, (a, -b))))

    count = 0
    for p, gamma in bases:
        if 65*p > FLOOR:
            break
        n = 1
        while 65*p**n <= FLOOR:
            pairs = list(choices(p, FLOOR//p**n, factors))
            for k in range(3*n+1, TOP*n+1):
                u = power(gamma, 2*k-n)
                v = power(gamma, 2*k)
                for c2, d2, c, d in pairs:
                    # At a prime of c it is the second pair that consists
                    # of two ordinary slots, and conversely.
                    if d2 != 1 and not screen(u if c2 == 1 else multiply(u, c), d2):
                        continue
                    if c2 != 1 and not screen(v if d2 == 1 else multiply(v, d), c2):
                        continue
                    count += 1
                    if determinant(multiply(u, c), multiply(v, d)):
                        raise ArithmeticError((p, gamma, n, k, c, d))
            n += 1
    print(f"Excluded gap products through {FLOOR} with {count} determinant checks.")


if __name__ == "__main__":
    small_gaps()
