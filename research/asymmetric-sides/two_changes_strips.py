"""Verify reciprocal Laurent forms on a strip for two partial sides."""

from fractions import Fraction
from itertools import product
from json import loads
from math import ceil
from pathlib import Path


def check(ok):
    if not ok:
        raise ValueError("invalid strip certificate")


def unpack(d, n, sign, vec):
    check(sign in (-1, 1))
    row = []
    for i, j, b, x in vec:
        check(all(type(z) is int for z in [i, j, b, x]))
        check(b in (0, 1) and abs(i) + b <= d and abs(j) + b <= n)
        row.append((i, j, b, x))
        if i or j:
            row.append((-i, -j, b, x * sign * (-1) ** b))
        else:
            check(sign == (-1) ** b)
    return row


def real_bound(row):
    t = Fraction(3147, 1000)
    s = Fraction(2415, 1000)
    return sum(
        abs(x) * 9**b * t ** (abs(i - j) + abs(i)) * s ** abs(j) for i, j, b, x in row
    )


def root(r, z, size):
    # Square root of D^2 after X=2t and u=2z t^r.
    rhs = [0] * size
    for i, j, c in ((2, 0, 1), (0, 2, -1), (2, 2, 6), (4, 2, -1), (2, 4, 1), (4, 4, 1)):
        k = i + r * j
        if k < size:
            rhs[k] += c * (2**i) * (2 * z) ** j
    values = [1]
    for k in range(1, size):
        t = rhs[k] - sum(values[i] * values[k - i] for i in range(1, k))
        check(t % 2 == 0)
        values.append(t // 2)
    return values


def check_p(rows, r, d, n, e):
    size = d + r * n + e
    for z in range(1, ceil(Fraction(size, r)) + 1):
        values = root(r, z, size)
        for row in rows:
            h = [0] * size
            for i, j, b, x in row:
                s, t = i + d - b, j + n - b
                a = s + t * r
                if a >= size:
                    continue
                scale = x * 2**s * (2 * z) ** t
                if b:
                    for k, y in enumerate(values[: size - a], a):
                        h[k] += scale * y
                else:
                    h[a] += scale
            check(not any(h))


def check_q(rows, d, e):
    # Coefficients of t^(i+d) (1+t^2)^(-j/2) (-3)^b through degree d+e-1.
    for row in rows:
        h = [0] * (d + e)
        for i, j, b, x in row:
            t = x * (-3) ** b
            for k, a in enumerate(range(i + d, len(h), 2)):
                h[a] += t
                t = Fraction(t * (-j - 2 * k), 2 * k + 2)
        check(not any(h))


def mod3(rows):
    # Enumerate w_i of norm -1 as odd powers of 1+sqrt(2) in F_9.
    powers = [(1, 0)]
    for _ in range(8):
        x, y = powers[-1]
        powers.append(((x + 2 * y) % 3, (x + y) % 3))
    check(len(set(powers)) == 8 and powers[-1] == (1, 0))
    check(all((x * x - 2 * y * y) % 3 == 2 for x, y in powers[1::2]))
    triples = set()
    for r, s, t in product(range(1, 8, 2), repeat=3):
        h, k, l = powers[2 * r % 8], powers[2 * s % 8], powers[-2 * t % 8]
        w = ((h[0] + k[0] - l[0]) % 3, (h[1] + k[1] - l[1]) % 3)
        triples.add(((r - s) % 8, (-r - t) % 8, w))
    for x, u, (c, e) in triples:
        for row in rows:
            a = h = 0
            for i, j, b, y in row:
                r, s = powers[(i * x + j * u) % 8]
                if b:
                    r, s = c * r + 2 * e * s, c * s + e * r
                a += y * r
                h += y * s
            if a % 3 or h % 3:
                break
        else:
            raise ValueError("vanishing on a residue triple")
    return len(triples)


def verify(record):
    a, b, d, n, e, f, vectors = record
    check(2 <= a < b and min(d, n, e) > 0 and f == e)
    rows = [unpack(d, n, sign, vec) for sign, vec in vectors]
    check_p(rows, a, d, n, e)
    check_p(rows, b, d, n, e)
    check_q(rows, d, e)
    bound = max(real_bound(row) for row in rows)
    tuples = mod3(rows)
    bits = int(bound).bit_length()
    check(bound < 2**bits and bits <= 28 * e)
    return a, b, d, n, e, d + e, bits, tuples, len(vectors)


if __name__ == "__main__":
    for record in loads(Path(__file__).with_suffix(".json").read_text()):
        print(*verify(record))
