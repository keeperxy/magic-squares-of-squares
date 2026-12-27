"""Exact Frobenius calculation for the slope Néron–Severi ranks.

Python standard library only. Polynomial coefficient lists are in ascending
order unless a function explicitly takes the output of frobenius().
"""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import gcd, lcm

GRID = tuple(product((-1, 0, 1), repeat=2))
PRIMES = (19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73)
SAMPLES = tuple(zip(range(4, 18), PRIMES))


def normalize(cells, direction):
    points = [(direction*x, direction*y) for x, y in cells]
    a, b = min(x for x, y in points), min(y for x, y in points)
    d = gcd(*(z for x, y in points for z in (x - a, y - b)))
    return tuple(sorted(((x - a)//d, (y - b)//d) for x, y in points))


def representatives():
    for n in (4, 6, 8):
        shapes = Counter(min(normalize(I, 1), normalize(I, -1))
                         for I in combinations(GRID, n))
        for I, count in shapes.items():
            if n > 4 and normalize(I, -1) == I:
                yield I, count, 0
                yield I, count, 1
            else:
                yield I, count, None


def roots(factor, s, p):
    I, count, part = factor
    labels = [i*s + j for i, j in I]
    if part is not None:
        centers = labels[0] + labels[-1]
        labels = [(2*r - centers)**2 for r in labels[:len(I)//2]] + [0]*part
    return tuple(a % p for a in labels)


def character_rows(p, n):
    """For each choice of nonconstant field coordinates, vary the constant."""
    chi = [0 if not x else (1 if pow(x, (p-1)//2, p) == 1 else -1)
           for x in range(p)]
    if n == 1:
        yield chi
    if n == 2:
        d = chi.index(-1)
        for b in range(p):
            yield [chi[(a*a - d*b*b) % p] for a in range(p)]
    if n == 3:
        d = next(k for k in range(p) if all((a**3 + a + k) % p for a in range(p)))
        for b, c in product(range(p), repeat=2):
            h = b*b + 3*b*c*d + c*c
            k = -d*(b**3 + b*c*c - c**3*d)
            yield [chi[(((a - 2*c)*a + h)*a + k) % p] for a in range(p)]


def trace_power(p, n, labels):
    # The character of x - r is obtained by cyclically shifting a row.
    total = int(len(labels) % 2 == 0)
    for row in character_rows(p, n):
        for a in range(p):
            z = 1
            for r in labels:
                z *= row[a - r]
            total += z
    return -total


@cache
def frobenius(p, labels):
    """Coefficients of the monic characteristic polynomial, highest first."""
    if len(set(labels)) != len(labels):
        raise ValueError("Repeated label")
    g = (len(labels) - 1)//2
    tr = [0] + [trace_power(p, n, labels) for n in range(1, g+1)]
    coeff = [1]
    for j in range(1, g+1):
        a = -sum(coeff[k]*tr[j-k] for k in range(j))
        coeff.append(a//j)
    return tuple(coeff + [coeff[j]*p**(g-j) for j in reversed(range(g))])


def remainder(coeff, monic, p):
    d = len(monic) - 1
    v = list(coeff)
    for i in range(len(v) - 1, d - 1, -1):
        c = v[i] % p
        for j in range(d):
            v[i-d+j] -= c*monic[j]
    return [z % p for z in v[:d]]


@cache
def irreducible(F, ell):
    for j in range(1, len(F)//2 + 1):
        for low in product(range(ell), repeat=j):
            if not any(remainder(reversed(F), low + (1,), ell)):
                return False
    return True


def simple_root(F, ell):
    for x in range(ell):
        y = derivative = 0
        for a in F:
            derivative = (derivative*x + y) % ell
            y = (y*x + a) % ell
        if not y and derivative:
            return True
    return False


def phi(k):
    return sum(gcd(i, k) == 1 for i in range(1, k+1))


POWER = lcm(*(k for k in range(1, 1801) if phi(k) <= 30))


@cache
def distinct_powers(F):
    """Check that X^POWER generates the full separable algebra modulo p."""
    p = 1000000007
    f = tuple(reversed(F))
    n = len(f) - 1
    x = [0, 1] + [0]*(n-2)
    one = [1] + [0]*(n-1)

    def multiply(u, v):
        w = [0]*(2*n - 1)
        for i, a in enumerate(u):
            for j, b in enumerate(v):
                w[i+j] += a*b
        return remainder(w, f, p)

    # Confirm separability by the Euclidean algorithm.
    u, v = list(f), [(i*f[i]) % p for i in range(1, n+1)]
    while v:
        v = [(z*pow(v[-1], -1, p)) % p for z in v]
        u, v = v, remainder(u, v, p)
        while v and v[-1] == 0:
            v.pop()
    if len(u) != 1:
        return False

    e, z = POWER, one
    while e:
        if e & 1:
            z = multiply(z, x)
        x = multiply(x, x)
        e >>= 1
    basis = {}
    u = one
    for _ in range(n):
        v = list(u)
        for i, t in enumerate(v):
            if t:
                if i not in basis:
                    basis[i] = [(w*pow(t, -1, p)) % p for w in v]
                    break
                for j, w in enumerate(basis[i]):
                    v[j] = (v[j] - t*w) % p
        u = multiply(u, z)
    return len(basis) == n


def witness(polynomials):
    for ell in (3, 5):
        a = next((p for p, F in zip(PRIMES, polynomials)
                  if irreducible(F, ell) and distinct_powers(F)), None)
        b = next((p for p, F in zip(PRIMES, polynomials)
                  if simple_root(F, ell) and distinct_powers(F)), None)
        if a and b:
            return ell, a, b
    raise ValueError("No endomorphism certificate")


def main():
    factors = list(representatives())
    polynomials = [[frobenius(p, roots(f, s, p)) for s, p in SAMPLES] for f in factors]
    print("Representatives", len(factors), "exponent", POWER)
    print("First witness primes", dict(Counter(witness(F)[0] for F in polynomials)))
    trace_keys = [(len(F[0]), tuple(G[1] for G in F)) for F in polynomials]
    print("Distinct signed trace lists", len(set(trace_keys)))
    rational = sum(r*(r+1)//2 for I, r, part in factors)
    geometric = rational
    for i, j in combinations(range(len(factors)), 2):
        a, t = trace_keys[i]
        b, u = trace_keys[j]
        if a == b and tuple(map(abs, t)) == tuple(map(abs, u)):
            x, y = factors[i][1], factors[j][1]
            print("Absolute trace match", i, j, "multiplicities", x, y)
            geometric += x*y
    print("Class counts", rational, geometric)


if __name__ == "__main__":
    main()
