"""Verify reciprocal forms with prescribed leading terms at p."""

from fractions import Fraction
from itertools import combinations, pairwise
from json import loads
from math import gcd
from pathlib import Path

from two_changes_strips import check, real_bound, unpack


def product(f, g, n):
    h = [0] * n
    for i, x in enumerate(f[:n]):
        if x:
            for j, y in enumerate(g[: n - i]):
                h[i + j] += x * y
    return h


def times(f, c):
    return [c * x for x in f]


def add(*fs):
    return [sum(r) for r in zip(*fs)]


def inverse(f):
    check(f[0] == 1)
    g = [1]
    for i in range(1, len(f)):
        g.append(-sum(f[j] * g[i - j] for j in range(1, i + 1)))
    return g


def discriminant(t, k, z, size):
    # X=2T^t and second variable=2z T^k.
    rhs = [0] * size
    for i, j, c in ((2, 0, 1), (0, 2, -1), (2, 2, 6), (4, 2, -1), (2, 4, 1), (4, 4, 1)):
        a = i * t + j * k
        if a < size:
            rhs[a] += c * (2**i) * (2 * z) ** j
    values = [1]
    for a in range(1, size):
        h = rhs[a] - sum(values[i] * values[a - i] for i in range(1, a))
        check(h % 2 == 0)
        values.append(h // 2)
    return values


def interpolate(values):
    # Lagrange interpolation at 0,1,...,len(values)-1.
    m = len(values)
    h = [0] * m
    for i, v in enumerate(values):
        f = [1]
        den = 1
        for j in range(m):
            if j != i:
                f = product(f, [-j, 1], len(f) + 1)
                den *= i - j
        h = add(h, times(f, Fraction(v, den)))
    check(all(x.denominator == 1 for x in h))
    return list(map(int, h))


def check_p(rows, k, d, n, e):
    # X=2T^2, u=2z T^k, including terms of weight exactly e.
    size = 2 * (d + e) + k * n
    values = [[] for _ in rows]
    for z in range(size // k + 1):
        root = discriminant(2, k, z, size + 1)
        for t, row in enumerate(rows):
            h = [0] * (size + 1)
            for i, j, b, x in row:
                s, r = i + d - b, j + n - b
                a = 2 * s + r * k
                if a > size:
                    continue
                scale = x * 2**s * (2 * z) ** r
                if b:
                    for m, y in enumerate(root[: size + 1 - a], a):
                        h[m] += scale * y
                else:
                    h[a] += scale
            check(not any(h[:-1]))
            values[t].append(h[-1])
    return [interpolate(v) for v in values]


def check_q(rows, d, n, e, r):
    # Substitute X=2T, v=2z T^r. Then u is a unit with constant term 1.
    size = d + e

    def mon(i, c):
        f = [0] * size
        if i < size:
            f[i] = c
        return f

    for z in range((size - 1) // r + 1):
        root = discriminant(1, r, z, size)
        c = add(mon(0, 1), mon(2, 4))
        den = add(c, mon(2 + 2 * r, -16 * z * z))
        u = product(add(root, mon(r + 1, 12 * z)), inverse(den), size)
        ui = inverse(u)
        w0 = add(product(c, ui, size), product(mon(2, -4), u, size))
        w = add(mon(0, -3), product(mon(r - 1, z), w0, size))
        powers = {0: mon(0, 1)}
        for j in range(1, n + 1):
            powers[j] = product(powers[j - 1], u, size)
            powers[-j] = product(powers[1 - j], ui, size)
        for row in rows:
            h = [0] * size
            for i, j, b, x in row:
                f = powers[j]
                if b:
                    f = product(f, w, size)
                h = add(h, product(mon(i + d, x * 2 ** (i + d)), f, size))
            check(not any(h))


def determinant(a):
    sign = den = 1
    for j in range(len(a) - 1):
        if not a[j][j]:
            k = next((k for k in range(j + 1, len(a)) if a[k][j]), None)
            if k is None:
                return 0
            a[j], a[k] = a[k], a[j]
            sign *= -1
        for i in range(j + 1, len(a)):
            for k in range(j + 1, len(a)):
                t = a[i][k] * a[j][j] - a[i][j] * a[j][k]
                check(t % den == 0)
                a[i][k] = t // den
        den = a[j][j]
    return a[-1][-1] * sign


def trims(f):
    f = f[:]
    while f and not f[-1]:
        f.pop()
    while f and not f[0]:
        f.pop(0)
    check(f)
    return f


def resultant(f, g):
    f, g = trims(f), trims(g)
    n, m = len(f) - 1, len(g) - 1
    check(n + m > 0)
    rows = [[0] * i + f + [0] * (m - 1 - i) for i in range(m)]
    rows += [[0] * i + g + [0] * (n - 1 - i) for i in range(n)]
    return determinant(rows)


def harmless(g):
    check(g > 0)
    for p in (2, 3, 5):
        while g % p == 0:
            g //= p
    check(g == 1)


def verify(record):
    a, b, d, n, e, s, vectors = record
    check(2 <= a < b and min(d, n, e) > 0 and s == 4)
    rows = [unpack(d, n, sign, vec) for sign, vec in vectors]
    u = check_p(rows, a, d, n, e)
    v = check_p(rows, b, d, n, e)
    check_q(rows, d, n, e, s)
    for h, k in zip(u, v):
        check(h[n] == k[n])
    harmless(gcd(*(h[n] for h in u)))
    bound = max(real_bound(row) for row in rows)
    bits = int(bound).bit_length()
    check(bound < 2**bits and bits <= 28 * e)
    print(a, b, d, n, e, s, bits, len(vectors))
    return a, b, u, v


def coverage(records):
    leaves = [verify(r) for r in records]
    check(leaves[0][0] == 2 and leaves[-1][1] > 10)
    for (a, b, u, v), (c, d, w, z) in pairwise(leaves):
        check(a < c <= b < d)
        if c == b:
            g = gcd(*(resultant(f, h) for f, h in combinations(v + w, 2)))
            print("endpoint", b, "resultant gcd", g)
            harmless(g)


if __name__ == "__main__":
    coverage(loads(Path(__file__).with_suffix(".json").read_text()))
