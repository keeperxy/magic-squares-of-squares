"""Finite arithmetic for the 1217 block exclusion. Python 3, no dependencies."""

from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod

P = 1217
N = P**4
B, A = -1719210650879, -1362462380160  # real, imaginary parts of (31+16i)^8
K = B*B - A*A
D = N*N + A*A
H = 2*(2*D - 3*A*N)
C = 2*K
M = H*H + C*C
FACTORS = (257, 1151, 1206017, 3081673031039)
SPLIT = ((5, 2), (7, 2), (2, 3), (11, 6), (25, 24), (70, 37),
         (37, 132), (1528, 727), (80391, 40376), (8492656, 43208639))


def check(ok):
    if not ok:
        raise ArithmeticError("1217 certificate failed")


def mul(z, w):
    x, y = z
    a, b = w
    return x*a - y*b, x*b + y*a


def norm(z):
    x, y = z
    return x*x + y*y


def prime(q):
    """Certify q by a witness of order q-1, factoring q-1 by trial division."""
    n = q-1
    d = 2
    factors = []
    while d*d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    check(q > 2 and any(pow(a, q-1, q) == 1 and
                        all(pow(a, (q-1)//l, q) != 1 for l in factors)
                        for a in range(2, 200)))


def chi(a, q=P):
    return (pow(a, (q-1)//2, q) + 1) % q - 1


def setup():
    prime(P)
    z = (31, 16)
    check(norm(z) == P)
    for _ in range(3):
        z = mul(z, z)
    check(z == (B, A))
    check(prod(FACTORS) == K and all(chi(q) == 1 for q in FACTORS))
    qs = tuple(map(norm, SPLIT))
    check(M == 4*25*prod(qs) == 4*D*(5*N*N + 8*A*A - 12*A*N))
    check(gcd(H, C) == 2 and chi(-2*H, 5) == -1)
    check(len(set(FACTORS + qs + (5, P))) == len(FACTORS + qs) + 2)
    for q in FACTORS + qs + (5,):
        prime(q)
    for x, y in SPLIT:
        check((H*y-C*x) % norm((x, y)) == 0)


def slopes():
    roots = {}
    for u in range(1, P):
        roots.setdefault(u*u % P, []).append(u)
    fourth = {u*u % P for u in roots}
    eighth = {u*u % P for u in fourth}
    check({2, P-1, 78} <= fourth and 78**2 % P == P-1)
    check(pow(2, 4, P) in eighth)

    def test(t):
        return any(chi(2+u+w) == 1 for u in roots[(1+t) % P]
                   for w in roots[(1-t) % P])

    ts = {t for t in fourth if (1+t) % P in fourth and (1-t) % P in fourth
          and t*(1-t*t) % P in eighth}
    final = {t for t in ts if test(t) and test(pow(t, -1, P))}
    check(len(ts) == 6 and final == {78, P-78})
    print("Slopes:", len(ts), "before progression tests,", sorted(final), "after")


def descent():
    # The mask records the square class of the norm in the basis 2, N(z) for z in SPLIT.
    generators = [(0, 1), (1, 1), *SPLIT] + [(q, 0) for q in FACTORS]
    candidates = [((1, 0), 0)]
    for j, g in enumerate(generators):
        bit = 1 << (j-1) if 1 <= j <= len(SPLIT)+1 else 0
        candidates += [(mul(z, g), mask | bit) for z, mask in candidates]
    for g in SPLIT:
        q = norm(g)
        i = H*pow(C, -1, q) % q
        check(i*i % q == q-1)
        candidates = [(z, mask) for z, mask in candidates
                      if chi(z[0]+i*z[1], q) == (chi(-2*H, q) if norm(z) % q == 0 else 1)]
    for q in FACTORS:
        if q % 4 == 1:
            continue
        def allowed(z):
            m = norm(z)
            if m % q:
                return chi(m, q) == 1
            check(m % (q*q) == 0)
            return chi(m//(q*q), q) == chi(H, q)
        candidates = [(z, mask) for z, mask in candidates if allowed(z)]
    check(len(candidates) == len({mask for z, mask in candidates}) == 32)
    check(all(chi(x-78*y) == 1 for (x, y), mask in candidates))
    check(sum(chi(norm(z)) == 1 for z, mask in candidates) == 16)
    print("Gaussian classes:", len(candidates), "with distinct norms, 16 square at 1217")


def add(U, V, p=P, h=H, m0=M):
    if U is None:
        return V
    if V is None:
        return U
    x, y = U
    u, v = V
    if x == u:
        if (y+v) % p == 0:
            return None
        m = (3*x*x-4*h*x+m0)*pow(2*y, -1, p)
    else:
        m = (v-y)*pow(u-x, -1, p)
    w = (m*m+2*h-x-u) % p
    return w, (m*(x-w)-y) % p


def times(t, U, p=P, h=H, m0=M):
    V = None
    while t:
        if t % 2:
            V = add(V, U, p, h, m0)
        U = add(U, U, p, h, m0)
        t //= 2
    return V


def marks():
    xs = [Fraction(4*D*(N-A), N), Fraction(2*D*N, N+A), Fraction(2*(N-A)*(3*N-2*A+2*B))]
    for j, x in enumerate(xs):
        f = x*((x-H)**2+C*C)
        y = Fraction(isqrt(f.numerator), isqrt(f.denominator))
        check(y*y == f)
        if j == 0:
            check(x.denominator % P == 0)
        else:
            check(y.denominator % P and y.numerator % P == 0)
    classes = [D, 2*D, 2*(3*N-2*A+2*B), M]
    for x, d in zip(xs, classes):
        t = x.numerator*x.denominator*d
        check(isqrt(t)**2 == t)
    for bits in product(range(2), repeat=4):
        t = prod(d for d, e in zip(classes, bits) if e)
        check(chi(t) == 1 and (not any(bits) or isqrt(t)**2 != t))


def reduction():
    check((H-78*C) % P == 47 and (H+78*C) % P == 1202 and 4*D % P == 16)
    squares = {y*y % P: y for y in range(P)}
    images, targets = {None}, set()
    for x in range(P):
        f = x*((x-H)**2+C*C) % P
        if f not in squares:
            continue
        for y in {squares[f], -squares[f] % P}:
            U = x, y
            at_zero = chi(x or M)
            at_47 = chi(x-47 if x != 47 else 47*(47-1202))
            if at_47 == 1:
                images.add(times(76, U))
            if times(76, U) is None:
                check(at_zero == 1)
            if x == 16:
                targets.add(times(19, U))
    check(images == {None, (1202, 0)} and targets == {(47, 0)})
    print("Allowed 76-multiples: O, (1202, 0). Required 19R: (47, 0).")


if __name__ == "__main__":
    setup()
    slopes()
    descent()
    marks()
    reduction()
