"""Check twelve Laurent polynomials at two incident nonprimitive sides.

All coefficient arithmetic is in Q(sqrt(2)), represented by pairs.
The matrices are constructed from scratch. No lattice reduction is needed.
"""

import json
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, lcm
from pathlib import Path

ZERO = (0, 0)
ONE = (1, 0)
SQRT2 = (0, 1)
LAMBDA = (1, 1)
D_UNIT = (3, 2)
D_INV = (3, -2)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def mul(a, b):
    return (a[0] * b[0] + 2 * a[1] * b[1], a[1] * b[0] + a[0] * b[1])


def scale(a, t):
    return (a[0] * t, a[1] * t)


def conv(a, b, m):
    r = ZERO
    for i in range(m + 1):
        r = add(r, mul(a[i], b[m - i]))
    return r


def series_product(a, b):
    return [conv(a, b, i) for i in range(len(a))]


def series_sqrt(a, c):
    assert mul(c, c) == a[0]
    inv = scale((c[0], -c[1]), F(1, 2 * (c[0] ** 2 - 2 * c[1] ** 2)))
    R = [c]
    for i in range(1, len(a)):
        R.append(ZERO)
        R[i] = mul(inv, add(a[i], scale(conv(R, R, i), -1)))
    assert series_product(R, R) == a
    return R


@cache
def expansions(n, depth):
    # Normalized series in t^(-2) on the branch where W has a pole.
    m = 2 * n - 1
    T = [ONE] + [ZERO] * depth
    A = [
        scale(D_UNIT, (-1) ** i)
        if i < n
        else scale(D_INV, (-1) ** (i - n))
        if i <= m
        else ZERO
        for i in range(depth + 1)
    ]
    H = series_product(A, A)
    if m <= depth:
        H[m] = add(H[m], (-4, 0))
    B = series_sqrt(H, D_UNIT)
    C = [D_UNIT] + [ZERO] * depth
    if n <= depth:
        C[n] = (-4, 0)
    if 2 * n <= depth:
        C[2 * n] = D_INV
    U = [scale(add(a, b), F(1, 2)) for a, b in zip(A, B)]
    V = [scale(add(a, scale(b, -1)), F(1, 2)) for a, b in zip(A, B)]
    E = series_sqrt([add(c, add(u, v)) for c, u, v in zip(C, [ZERO] + U, V)], LAMBDA)
    J = series_sqrt(
        [add(c, add(u, v)) for c, u, v in zip(C, U, [ZERO] + V)], mul(LAMBDA, SQRT2)
    )
    return {
        (i, j, k): series_product(
            series_product(B if i else T, E if j else T), J if k else T
        )
        for i, j, k in product(range(2), repeat=3)
    }


def columns(n, h):
    # Index the rational basis in the same order as the coefficient file.
    m = 2 * n - 1
    for i, j, k in product(range(2), repeat=3):
        q = m * i + n * (j + k)
        for r in range((h - q) % 2, h - q + 1, 2):
            for b in range(2):
                if r or (b + i + j + k) % 2 == 0:
                    yield (r, i, j, k, b)


def matrix(n, h, g, x, y):
    # powers -h, -h+2, ..., <g
    length = (g + h + 1) // 2
    table = expansions(n, length)
    cols = list(columns(n, h))
    rows = [[0 for c in cols] for _ in range(4 * length)]
    for l, (r, i, j, k, b) in enumerate(cols):
        for rev in range(2):
            jet = table[i, k, j] if rev else table[i, j, k]
            sg = (-1) ** i * x**j * y**k if rev else 1
            q = (2 * n - 1) * i + n * (j + k)
            for shift, sign in [(r, 1)] + (
                [(-r, (-1) ** (i + j + k + b))] if r else []
            ):
                off = (h - q - shift) // 2
                for a in range(length - off):
                    z = mul(jet[a], SQRT2) if b else jet[a]
                    for v in range(2):
                        rows[4 * (a + off) + 2 * rev + v][l] += z[v] * sg * sign
    # Clear denominators independently in each coefficient equation.
    for i, u in enumerate(rows):
        f = lcm(*(x.denominator for x in u))
        z = [int(x * f) for x in u]
        v = gcd(*z) or 1
        rows[i] = [x // v for x in z]
    return cols, rows


def mod(x, p):
    return x[0] % p, x[1] % p


def conjugate(t):
    return (t[0], -t[1])


def power(t, k, p):
    a = ONE
    if k < 0:
        t = conjugate(t)
    for i in range(abs(k)):
        a = mod(mul(a, t), p)
    return a


def residues(n, p):
    # Include every norm-one pair satisfying the trace and the eight square tests.
    assert pow(2, (p - 1) // 2, p) == p - 1
    half = pow(2, -1, p)
    sq = {x * x % p for x in range(p)}
    norm1 = [
        (u, v) for u, v in product(range(p), repeat=2) if (u * u - 2 * v * v) % p == 1
    ]
    for t in norm1:
        z3 = mul(D_UNIT, power(t, 2 * n, p))[0] % p
        for W in norm1:
            if (2 * W[0] * t[0] - 3 - z3) % p:
                continue
            i, j = mul(W, conjugate(t))[0], mul(W, t)[0]
            a, b, c = [(x - 1) * half % p for x in (i, j, z3)]
            if (
                not {
                    a,
                    b,
                    c,
                    *(half * (1 + x) % p for x in (a, b, c)),
                    half * (a + c) % p,
                    half * (b + c) % p,
                }
                <= sq
            ):
                continue
            for y in range(p):
                if (y * y - 2 * (a + c)) % p:
                    continue
                for z in range(p):
                    if (z * z - 2 * (b + c)) % p:
                        continue
                    yield (t, (0, 2 * W[1]), (0, y), (0, z))


def values(cols, point, p):
    t, D, E, J = point
    r = []
    for a, i, j, k, b in cols:
        v = power(t, a, p)
        if a:
            v = add(v, scale(conjugate(v), (-1) ** (i + j + k + b)))
        for flag, Z in [(i, D), (j, E), (k, J), (b, SQRT2)]:
            if flag:
                v = mul(v, Z)
        assert v[1] % p == 0
        r.append(v[0] % p)
    return r


def bound(c, r):
    return sum(
        abs(int(v)) * 6**i * 4 ** (j + k) * 2 ** (b + a) * (1 + (a > 0))
        for (a, i, j, k, b), v in zip(c, r)
    )


def verify():
    data = iter(json.loads(Path(__file__).with_suffix(".json").read_text()))
    for n, h, g in [(3, 15, 7), (5, 21, 11), (7, 29, 13)]:
        pts = list(residues(n, 19))
        assert len(pts) == 48
        bounds = []
        for x, y in product((1, -1), repeat=2):
            cols, rows = matrix(n, h, g, x, y)
            vec = next(data)
            assert len(vec) == len(cols) and all(type(z) is int for z in vec)
            assert all(sum(a * b for a, b in zip(vec, row)) == 0 for row in rows)
            assert all(
                sum(a * b for a, b in zip(vec, values(cols, pt, 19))) % 19 for pt in pts
            )
            bounds.append(bound(cols, vec))
        assert max(bounds) < 119**g
        print(n, len(cols), len(rows), len(pts), max(bounds).bit_length(), g)
    assert next(data, None) is None


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -ZERO.")
    verify()
