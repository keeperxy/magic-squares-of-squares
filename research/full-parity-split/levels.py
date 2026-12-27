"""Finite local certificate for the three quotient levels. Python 3, no dependencies."""

from collections import defaultdict
from itertools import permutations, product
from math import gcd, isqrt

ROWS = ((0, -2, 1, -1), (-2, 0, 1, 1), (1, -1, 0, -1), (1, 1, -1, 0))
SLOTS = range(4)
PRIMES = tuple(
    p for p in range(7, 270, 2)
    if (p % 4 == 1 or p <= 59 or p == 191)
    and all(p % d for d in range(2, isqrt(p) + 1))
)


def character(x, p):
    return pow(x, (p - 1) // gcd(p - 1, 8), p)


def outside_center(p):
    """Two cosets of fourth powers in the squares of the norm-one group."""
    def square(z):
        x, y = z
        return (x * x - y * y) % p, (2 * x * y) % p

    elements = {(x, y) for x in range(p) for y in range(p)
                if (x * x + y * y) % p == 1}
    squares = {square(z) for z in elements}
    fourths = {square(z) for z in squares}
    for eps, coset in [(1, fourths), (-1, squares - fourths)]:
        choices = defaultdict(list)
        for real, imag in coset:
            choices[imag].append(real)
        for a, b in product(list(choices), repeat=2):
            steps = (a, b, (a + b) % p, (a - b) % p)
            for real in product(*(choices[d] for d in steps)):
                yield eps, real, steps


def at_center(p, anchor, signs):
    """Return the block and the four nonzero 2R values up to a common fourth power."""
    fourths = {pow(x, 4, p) for x in range(1, p)}
    for block in SLOTS:
        row = tuple(-s if j == block != anchor else s for j, s in enumerate(signs))
        for b in range(p):
            steps = (1, b, 1 + b, 1 - b)
            h = tuple(row[0] * row[j] * steps[j] % p for j in SLOTS)
            if all(x in fourths for x in h):
                yield block, h


def local(p, data, anchor, signs, others, forms):
    degree = gcd(p - 1, 8)
    allowed = set()
    if degree == 8:
        unit = next(i for i in range(p) if (i * i + 1) % p == 0)
    for eps, real, steps in data:
        values = [character(sum(x * y for x, y in zip(f, real)), p) for f in forms]
        if degree == 2:
            allowed.add(tuple(values))
        elif degree == 4:
            allowed.add(tuple(eps * x % p for x in values))
        else:
            phases = [(real[j] + unit * signs[j] * steps[j]) % p for j in SLOTS]
            chi = [character(phases[anchor] * pow(phases[j], -1, p), p) for j in others]
            for eta in ((1, -1) if eps == 1 else (unit, -unit)):
                allowed.add(tuple(eta * x * y % p for x, y in zip(values, chi)))

    if degree == 2:
        return allowed
    for block, h in at_center(p, anchor, signs):
        inv = [pow(x, -1, p) for x in h]
        if degree == 8:
            chi = [character(x * inv[anchor], p) for x in h]
            if block != anchor:
                chi[anchor] = (chi[0] * chi[1] * chi[2] * chi[3]) % p
        values = []
        for j, form in zip(others, forms):
            if block in (anchor, j):
                x = sum(c * u for c, u in zip(form, inv))
                if degree == 8:
                    k, l = (i for i in others if i != j)
                    multiplier = chi[k] * chi[l]
            else:
                x = form[block] * h[block]
                if degree == 8:
                    multiplier = chi[anchor] * chi[j]
            values.append(character(x, p) * (multiplier if degree == 8 else 1) % p)
        allowed.add(tuple(values))
        if degree == 8:
            allowed.add(tuple(-x % p for x in values))
    return allowed


def levels(constant, bound):
    """All nonzero values in the required congruence class, of either sign."""
    step = 240 * abs(constant) if constant else 28800
    for n in range((-bound - constant) // step, (bound - constant) // step + 1):
        m = constant + n * step
        if 0 < abs(m) <= bound:
            yield m


def candidates(constants, bound):
    for i, j, k in permutations(range(3)):
        for x in levels(constants[i], isqrt(bound)):
            if abs(x) ** 3 > bound:
                continue
            for y in levels(constants[j], isqrt(bound // abs(x))):
                if (abs(x), i) > (abs(y), j):
                    continue
                for z in levels(constants[k], bound // abs(x * y)):
                    if (abs(y), j) <= (abs(z), k):
                        m = [0, 0, 0]
                        m[i], m[j], m[k] = x, y, z
                        yield tuple(m)


def certify():
    data = {p: list(outside_center(p)) for p in PRIMES}
    counts = defaultdict(int)
    for anchor, bound in [(0, 16_000_000), (2, 27_000_000)]:
        others = [j for j in SLOTS if j != anchor]
        weights = (1, 1, 1) if anchor == 0 else (1, 1, 2)
        for tail in product((1, -1), repeat=3):
            signs = (1,) + tail
            forms = [tuple(x * y for x, y in zip(ROWS[j], signs)) for j in others]
            constants = tuple(map(sum, forms))
            tables = [(p, local(p, data[p], anchor, signs, others, forms)) for p in PRIMES]
            survivors = []
            tested = 0
            for m in candidates(constants, bound):
                tested += 1
                if all(tuple(character(x, p) for x in m) in table for p, table in tables):
                    survivors.append(m)
            expected = [] if 0 in constants else [constants]
            if survivors != expected:
                raise ArithmeticError((anchor, signs, survivors))
            print("ac"[anchor // 2], signs, tested, survivors)
            for m in survivors:
                coeffs = tuple(sorted(abs(x * y) for x, y in zip(weights, m)))
                divisor = gcd(*coeffs)
                if sum(x * y for x, y in zip(weights, m)):
                    raise ArithmeticError("The coefficients do not sum to zero.")
                counts[tuple(z // divisor for z in coeffs)] += 1
    print("Primitive absolute coefficient triples", dict(sorted(counts.items())))


if __name__ == "__main__":
    certify()
