"""Finite residue certificate for a singleton 1217 with two nonsquare axes."""

from itertools import product
from math import gcd, prod

from common_parts import ROWS, certify_prime, chi, power, require


ALPHA = (31, 16)
FACTORS = (257, 1151, 1206017, 3081673031039)
STAGES = (
    (13, (74, 148, 148, 74)),
    (17, (16, 32, 32, 16)),
    (37, (6, 12, 12, 6)),
    (149, (3, 9, 9, 3)),
    (181, (1, 3, 3, 1)),
    (5, (0, 0, 0, 0)),
)


def assignments(factors):
    """Four coprime gcds, allowing unused primes (label 4)."""
    for labels in product(range(5), repeat=len(factors)):
        if not {0, 1}.intersection(labels) or not {2, 3}.intersection(labels):
            continue
        yield tuple(prod(q for q, label in zip(factors, labels) if label == line)
                    for line in range(4))


def check_prime(p, k):
    certify_prime(p)
    require(p % 4 == 1 and k % p != 0)
    a, b = next((a, b) for a in range(p) for b in range(p) if a*a + b*b == p)
    require(gcd(k, power((a, b), 16)[0]) == 1)


def signatures(p):
    """Use one split component, parametrized by the nonzero field elements."""
    i = next(t for t in range(p) if (t*t + 1) % p == 0)
    x, y = ALPHA
    vertex = pow((x + i*y) * pow(x - i*y, -1, p), 4, p)
    half = pow(2, -1, p)
    roots = {}
    slots = {}
    for z in range(1, p):
        w = pow(z, -1, p)
        r, t = (z + w) * half % p, (w - z) * i * half % p
        roots[z] = ((r + t) % p, (r - t) % p)
        slots.setdefault((chi(z, p), 2*r*t % p), []).append(z)

    def line(v, u, w):
        return chi(2*v + u + w, p) or chi(2*v - u - w, p)

    allowed = [set() for _ in ROWS]
    for (h, a), za in slots.items():
        for (h2, b), zb in slots.items():
            if h != h2:
                continue
            zc = slots.get((h, (a + b) % p), ())
            zd = slots.get((h, (a - b) % p), ())
            for z in product(za, zb, zc, zd):
                (ap, am), (bp, bm), (cp, cm), (dp, dm) = map(roots.get, z)
                signs = (line(ap, cp, dp), line(am, cm, dm),
                         line(bp, cp, dm), line(bm, cm, dp))
                for row, found in zip(ROWS, allowed):
                    if prod(pow(t, s, p) for t, s in zip(z, row)) % p == vertex:
                        found.add(tuple(h * v for v in signs))
    return allowed


def verify():
    require(sum(t*t for t in ALPHA) == 1217)
    certify_prime(1217)
    k = power(ALPHA, 16)[0]
    require(prod(FACTORS) == k and len(set(FACTORS)) == len(FACTORS))
    for q in FACTORS:
        certify_prime(q)
    initial = set(assignments(FACTORS))
    require(len(initial) == 464)
    left = [initial.copy() for _ in ROWS]
    for p, expected in STAGES:
        check_prime(p, k)
        for group, allowed in zip(left, signatures(p)):
            group.difference_update({g for g in group
                                     if tuple(chi(t, p) for t in g) not in allowed})
        counts = tuple(map(len, left))
        print(f"p = {p:3}: {counts}")
        require(counts == expected)
    require(not any(left))


if __name__ == "__main__":
    verify()
