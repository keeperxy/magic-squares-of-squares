"""Exact finite part of the proposed two-wide-row reduction (AI-generated, unrefereed)."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
import json
from math import isqrt
from pathlib import Path


INDICES = range(4)
PAIRS = tuple(combinations(INDICES, 2))
SIGNS = tuple((1,) + t for t in product((1, -1), repeat=3))
RELATIONS = ((1, 1), (1, -1), (-1, 0), (0, -1))
BASIS = ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def markers():
    for o, s in product(INDICES, SIGNS):
        yield tuple(s[j] * (1 if j == o else 2) for j in INDICES)


def transforms(pattern):
    for a, b in product((1, -1), repeat=2):
        pts = [(a*x, b*y) for x, y in pattern]
        yield tuple(sorted(pts))
        yield tuple(sorted((y, x) for x, y in pts))


def quadrant(point):
    return tuple(t > 0 for t in point)


def census():
    cases = set()
    for x, y in product(markers(), repeat=2):
        pts = tuple(zip(x, y))
        if len(set(pts)) == 4 and max(Counter(map(quadrant, pts)).values()) <= 2:
            cases.add(min(transforms(pts)))
    return sorted(cases)


def ordered(pattern):
    for pts in transforms(pattern):
        x, y = zip(*pts)
        if tuple(sorted(y)) == y and x[0] < x[1] < x[2] == x[3]:
            return True
    return False


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b, strict=True))


def det(a, b):
    return a[0]*b[1] - a[1]*b[0]


def coefficients(order):
    v = [RELATIONS[j] for j in order]
    return tuple(det(v[i], v[j]) for i, j in PAIRS)


def prototype(corners):
    order = corners + tuple(j for j in INDICES if j not in corners)
    return coefficients(tuple(order.index(j) for j in INDICES))


def check_placements():
    for corners in PAIRS:
        c = prototype(corners)
        orbit = {tuple(sign*s[i]*s[j]*d for (i, j), d in zip(PAIRS, c))
                 for sign in (-1, 1) for s in SIGNS}
        for order in permutations(INDICES):
            if tuple(i for i in INDICES if order[i] < 2) == corners:
                require(coefficients(order) in orbit, "Uncovered placement")


def determinant(corners):
    h = {}
    for (i, j), c in zip(PAIRS, prototype(corners)):
        h[sub(BASIS[i], BASIS[j])] = c
        h[sub(BASIS[j], BASIS[i])] = -c
    return h


def parse(terms):
    out = {}
    for x, y, z, c in terms:
        require(all(type(n) is int for n in (x, y, z, c)), "Expected integers")
        require(c and (x, y, z) not in out, "Empty or repeated term")
        out[x, y, z] = c
    require(out, "Empty polynomial")
    return out


def bounds(poly):
    return [(min(axis), max(axis)) for axis in zip(*poly)]


def congruent(a, b, h):
    """Check that the difference is a Laurent multiple of h over the rationals."""
    r = {t: a.get(t, 0) - b.get(t, 0) for t in a.keys() | b.keys()
         if a.get(t, 0) != b.get(t, 0)}
    if not r:
        return
    box = [(u-x, v-y) for (u, v), (x, y) in zip(bounds(r), bounds(h))]
    head = max(h)
    while r:
        t = max(r)
        shift = sub(t, head)
        require(all(lo <= d <= hi for (lo, hi), d in zip(box, shift)),
                "Difference is not a multiple of the projection")
        c = Fraction(r[t], h[head])
        for u, m in h.items():
            w = tuple(x+y for x, y in zip(shift, u))
            r[w] = r.get(w, 0) - c*m
            if not r[w]:
                del r[w]


def degrees(row, t):
    # Coefficients of the intermediate magnitude and the positive gap.
    def pair(j):
        a = row[j]
        s = 1 if a > 0 else -1
        return s, s * int(abs(a) == 2)

    powers = (-sum(t), *t)
    return tuple(sum(u*v for u, v in zip(axis, powers))
                 for axis in zip(*(pair(j) for j in INDICES)))


def residue(row, poly, h, interval=((0, 1), (1, 2))):
    orders = {t: degrees(row, t) for t in h}
    top = tuple(map(max, zip(*orders.values())))
    head = [t for t, e in orders.items() if e == top]
    require(len(head) == 2, "Expected a binomial face")
    a, b = head
    delta = sub(a, b)
    value = Fraction(-h[b], h[a])
    k = next(i for i, v in enumerate(delta) if v)
    total = Fraction()
    for t, c in poly.items():
        d = degrees(row, t)
        # If the gap divided by twice the width is a/b, take the
        # intermediate magnitude and the gap in the ratio (b-2a):2a.
        require(all((b-2*a)*d[0] + 2*a*d[1] <= 0 for a, b in interval),
                "Positive degree in a pole representative")
        if d == (0, 0):
            n = t[k] // delta[k]
            require(t == tuple(n*u for u in delta), "Unresolved unit")
            total += c * value**n
    return total


def prime_choices(q, edge):
    # None allows every prime. An empty set allows none.
    n = abs(q.numerator)
    if n == 0:
        return None
    step = 8 if edge else 4
    return {p for p in range(1+step, isqrt(n)+1, step)
            if n % (p*p) == 0 and all(p % k for k in range(2, isqrt(p)+1))}


def evaluations(poly):
    return {sum(c * (-1)**(sum(u*v for u, v in zip(t, bits)) % 2)
                for t, c in poly.items()) for bits in product((0, 1), repeat=3)}


def verify_values(rows, corners, parity, poly, residues):
    bound = sum(map(abs, poly.values()))
    edge = [next(j for j, a in enumerate(row) if abs(a) == 1) not in corners
            for row in rows]
    if parity == 1:
        ev = evaluations(poly)
        mod32, mod3 = {a % 32 for a in ev}, {a % 3 for a in ev}
    for j in range(-bound, bound+1):
        if parity == 1:
            if j % 32 not in mod32 or j % 3 not in mod3:
                continue
            q = [r-j for r in residues]
        else:
            if j % 24:
                continue
            q = [r*r+j*j for r in residues]
        x, y = (prime_choices(v, e) for v, e in zip(q, edge))
        if x == set() or y == set():
            continue
        require(x is not None and y is not None and len(x | y) == 1,
                f"Possible integer {j} at primes {x}, {y}")


def verify(pattern, corners, record):
    points, indices, parity, first, second = record
    require(tuple(map(tuple, points)) == pattern and tuple(indices) == corners,
            "Unexpected pattern or corner placement")
    require(type(parity) is int and parity in (1, -1), "Invalid parity")
    h = determinant(corners)
    x, y = parse(first), parse(second)
    congruent(x, y, h)
    congruent(x, {tuple(-u for u in t): parity*c for t, c in x.items()}, h)
    rows = tuple(zip(*pattern))
    residues = [residue(row, poly, h) for row, poly in zip(rows, (x, y))]
    poly = min((x, y), key=lambda p: sum(map(abs, p.values())))
    verify_values(rows, corners, parity, poly, residues)


def main():
    check_placements()
    cases = census()
    remaining = [p for p in cases if not ordered(p)]
    repeated = [p for p in remaining if len(set(map(quadrant, p))) < 4]
    distinct = [p for p in remaining if p not in repeated]
    count = 0
    with Path(__file__).with_name("repeated.jsonl").open(encoding="ascii") as data:
        for p, corners in product(repeated, PAIRS):
            verify(p, corners, json.loads(next(data)))
            count += 1
        require(not data.read(), "Unexpected additional records")
    print(f"{len(cases)} patterns, {len(cases)-len(remaining)} ordered,"
          f" {len(repeated)} more with a repeated sign pair, {count} certificates")
    print("Remaining patterns with four different sign pairs")
    for p in distinct:
        print(p)


if __name__ == "__main__":
    main()
