"""Verify reciprocal auxiliary forms for two partial sides."""

from fractions import Fraction
from itertools import product
from json import loads
from math import comb
from pathlib import Path


def check(ok):
    if not ok:
        raise ValueError("invalid reciprocal certificate")


def unpack(d, sign, vec):
    n = 2 * d + 1
    check(sign in (-1, 1))
    check(len(vec) == 2 * n + d + (sign == 1))
    check(all(type(x) is int for x in vec))
    p = vec[:n]
    q = vec[n : 2 * n]
    s = vec[2 * n :]
    s = s + [0] * (sign == -1) + [sign * x for x in reversed(s[:d])]
    check(len(s) == n)
    return (p, [sign * x for x in reversed(p)]), (q, s, [sign * x for x in reversed(q)])


def check_jets(rows, lo, hi, d, g):
    # Work in the two-variable series ring. The j-th coefficient of
    # sqrt(1+2CZ+X^2 Z^2) is a polynomial in X of degree at most 2j.
    def product_of(a, b, size):
        c = [0] * size
        for i, x in enumerate(a[:size]):
            if x:
                for j, y in enumerate(b[: size - i]):
                    c[i + j] += x * y
        return c

    base = [
        Fraction((-1) ** (i // 2) * comb(i, i // 2), 2**i) if i % 2 == 0 else 0
        for i in range(d + g + hi)
    ]
    poly = []
    series = []
    j = 0
    while True:
        size = d + g + (1 - j) * (hi if j < 1 else lo)
        if size <= 0:
            break
        if not j:
            r = [1]
        else:
            r = [0] * (2 * j + 1)
            if j == 1:
                r = [2, 6, 2]
            if j == 2:
                r[2] = 1
            for i in range(1, j):
                prod = product_of(poly[i], poly[j - i], len(r))
                r = [x - y for x, y in zip(r, prod)]
            r = [Fraction(x, 2) for x in r]
        poly.append(r)
        series.append(product_of(base, r, size))
        for p, q in rows:
            values = product_of(p[0], series[j], size)
            if j:
                second = product_of(p[1], series[j - 1], size)
                values = [x + y for x, y in zip(values, second)]
            if j < len(q):
                for i, x in enumerate(q[j][:size]):
                    values[i] -= x
            check(not any(values))
        j += 1


def real_bound(row, d):
    t = Fraction(583, 100)
    (p, _), (q, s, _) = row
    return (
        sum(32 * abs(x) * t ** abs(i - d) for i, x in enumerate(p))
        + sum(12 * abs(x) * t ** abs(i + 1 - d) for i, x in enumerate(q))
        + sum(abs(x) * t ** abs(i - d) for i, x in enumerate(s))
    )


def mod3(rows):
    # Arithmetic in F_3[r] with r^2 = 2.
    def mul(a, b):
        x, y = a
        u, v = b
        return (x * u + 2 * y * v) % 3, (x * v + y * u) % 3

    def add(a, b):
        return (a[0] + b[0]) % 3, (a[1] + b[1]) % 3

    def inv(a):
        s = mul(a, a)
        return mul(mul(a, s), mul(s, s))

    def evalpoly(f, x):
        a = (0, 0)
        for coeff in reversed(f):
            a = add(mul(a, x), (coeff, 0))
        return a

    ws = [
        w for w in product(range(3), repeat=2) if (w[0] ** 2 - 2 * w[1] ** 2) % 3 == 2
    ]
    check(len(ws) == 4)
    triples = set()
    for w1, w2, w3 in product(ws, repeat=3):
        for delta, eps in product(((1, 0), (2, 0)), repeat=2):
            x = mul(delta, mul(w1, inv(w2)))
            z = inv(mul(x, mul(w3, w3)))
            v = mul(w2, inv(w3))
            u = inv(mul(w1, w3))
            y = mul(eps, add(v, mul(delta, u)))
            triples.add((x, z, y))
    for x, z, y in triples:
        for p, q in rows:
            left = mul(y, add(evalpoly(p[0], x), mul(z, evalpoly(p[1], x))))
            right = add(
                evalpoly(q[0], x),
                mul(z, add(evalpoly(q[1], x), mul(z, evalpoly(q[2], x)))),
            )
            if left != right:
                break
        else:
            raise ValueError("vanishing on a residue triple")
    return len(triples)


def verify(record):
    lo, hi, d, g, vectors = record
    check(2 <= lo < hi and min(d, g) > 0)
    rows = [unpack(d, sign, vec) for sign, vec in vectors]
    check_jets(rows, lo, hi, d, g)
    bound = max(real_bound(row, d) for row in rows)
    tuples = mod3(rows)
    bits = int(bound).bit_length()
    check(bound < 2**bits)
    return lo, hi, d, g, bits, tuples, len(vectors)


if __name__ == "__main__":
    for record in loads(Path(__file__).with_suffix(".json").read_text()):
        print(*verify(record))
