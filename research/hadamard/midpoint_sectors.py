"""Verify the additional opposite-sign midpoint intervals."""

import json
from itertools import combinations, product
from math import gcd, isqrt
from pathlib import Path

from edge_intermediate import check_pole, possible, tables
from midpoint_opposite import check_local, resultant

# For each sign pair the first row covers A>B, the second A<B.
LEADS = (
    ((2, 2), (0, 2), (4, -4), (-10, 8), (4, -4), (1, 3), (6, -8), (-4, 4)),
    ((2, 4), (-8, 4), (6, -12), (-18, 8), (6, -12), (4, 2), (8, -20), (-14, 6)),
    ((2, 2), (-20, 6), (5, -13), (-20, 6), (4, -8), (-3, 3), (6, -18), (-18, 6)),
    ((0, 12), (-24, 6), (4, -12), (-26, 6), (2, -2), (-2, 2), (4, -12), (-12, 4)),
)


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def parameter(p):
    for x in range(1, isqrt(p) + 1, 2):
        y = isqrt(p - x * x)
        if x * x + y * y == p:
            return x, y
    raise AssertionError(p)


def screen(rows, delta, A, B, p, order, W):
    x, y = parameter(p)
    divisor = p**order
    bound = W // divisor
    alive = bytearray([1]) * (2 * bound + 1)
    alive[bound] = 0
    for q in range(3, 252, 4):
        if not prime(q):
            continue
        G, _, _ = tables(q)
        lam = G(x * x - y * y, 2 * x * y) * pow(p, -1, q)
        U = lam ** (A if delta == 1 else A + 2 * B)
        residues = possible(q, U, G(1), rows)
        for i in range(q):
            if (i - bound) * divisor % q not in residues:
                alive[i::q] = bytes(len(range(i, len(alive), q)))
        if 1 not in alive:
            return bound, q
    raise AssertionError((A, B, p, alive.index(1) - bound))


def residual(rows, delta, W, rays):
    (u, v, g), (a, b, h) = rays
    p = 5
    min_s = 1 if (a - b) % 2 == 0 else 2
    while p ** (h * min_s) <= W:
        if prime(p):
            r = 0
            while p ** (r * g + h * min_s) <= W:
                s = min_s
                while p ** (r * g + s * h) <= W:
                    A, B = r * u + s * a, r * v + s * b
                    if (A - B) % 2 == 0:
                        yield screen(rows, delta, A, B, p, r * g + s * h, W)
                    s += 1
                r += 1
        p += 4


def verify(index, polys, lead, outer):
    delta, sign, swap = list(product((1, -1), (1, -1), (False, True)))[index]
    x, y = lead
    rays = []
    for k in (outer - 1, outer):
        u, v = (1, k) if swap else (k, 1)
        rays.append((u, v, x * u + y * v))
    assert min(g for _, _, g in rays) > 0
    costs, tops, edges, checks = [], [], [], []
    for rows in polys:
        coeff = {}
        for i, j, m, seq in rows:
            assert all(type(z) is int for z in (i, j, m, *seq)) and 0 <= m <= 6
            for offset, c in enumerate(seq):
                if c:
                    key = i, j + offset, m
                    assert key not in coeff
                    coeff[key] = c
        check_pole(coeff, depth=40)
        top, poly = check_local(coeff, delta, sign, rays, lead, step=1)
        assert top.denominator.bit_count() == 1
        tops.append(top.numerator)
        if poly:
            edges.append(poly)
        W = sum(abs(c) * (1, 4, 4, 7, 16, 28, 49)[m] for (_, _, m), c in coeff.items())
        costs.append(W)
        checks.extend(residual(rows, delta, W, rays))
    assert gcd(*tops).bit_count() == 1
    common = gcd(*(resultant(f, g) for f, g in combinations(edges, 2)))
    assert common > 0
    while common % 3 == 0:
        common //= 3
    assert common.bit_count() == 1
    print(
        outer,
        index + 1,
        len(costs),
        max(costs),
        len(checks),
        max((n for n, _ in checks), default=0),
        max((q for _, q in checks), default=0),
        flush=True,
    )


def main():
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert len(data) == len(LEADS) == 4
    for n, groups in enumerate(data):
        assert len(groups) == len(LEADS[n]) == 8
        for i, polys in enumerate(groups):
            verify(i, polys, LEADS[n][i], n + 3)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
