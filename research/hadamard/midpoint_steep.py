"""Verify the steep opposite-sign midpoint certificates."""

import json
from collections import defaultdict
from functools import lru_cache
from math import gcd
from pathlib import Path

from edge_intermediate import check_pole, terms
from midpoint_opposite import check_local
from split_y_13 import HALF, ring


@lru_cache(None)
def vertical(delta, sign, cap):
    # z = alpha^2/E, b = beta^2. Remove the factor sqrt(E)
    # from one of I and J before expanding in z.
    mon, _ = ring(cap)
    z, b = mon(1), mon(0, 1)
    E = 1 - b**2
    a = z * E
    h = a * b
    K = 1 + 6 * h**2 + h**4
    Y = delta * (K + 4 * a**2 * (1 + b**4)) ** HALF
    L = -1 + 5 * h - h**2 + h**3 + (1 - h) * Y
    C = Y - (1 - h) ** 2
    plus = 1 + h**2 + 2 * z * b * (1 + b**2)
    if delta == 1:
        P = 1 + h + HALF * b**2 * L
        D = plus
        Q = HALF * (K + (1 - h**2) * Y) * P ** (-1)
        R = 1 + a * b**3
    else:
        numerator = -(b**2) * (1 + h) - HALF * L
        P = mon(c=0)
        # Exact polynomial division by 1 - b^2 at every order of z.
        for i in range(cap + 1):
            carry = [0, 0]
            m = max((j for r, j, _ in numerator if r == i), default=0)
            for j in range(m + 1):
                carry[j % 2] += numerator.get((i, j, 0), 0)
                P += mon(i, j, c=carry[j % 2])
        assert P * E == numerator
        D = 1 + h**2 - 2 * z * b * (1 + b**2)
        Q = plus * (
            a**2 * (1 + h) + HALF * (1 - h + 5 * h**2 - h**3 + (h - 1) * Y)
        ) ** (-1)
        R = a + b
    I = sign * (D * P ** (-1)) ** HALF
    J = Q**HALF
    S, Sc, V, Vc = R * I, R * J, C * I, C * J
    real = [S * Sc, V * Sc, V * Vc]
    return [[mon(), Y, S, V, *real], [mon(), Y, Sc, Vc, *real]], E


def check_vertical(coeff, delta, sign, x):
    if delta == 1:
        shifts = ((0, 0, 0, 0, 3, 4, 5), (0, 4, 3, 5, 3, 4, 5))
        second = ((0, 0, 0, 0, 5, 4, 3), (0, 4, 5, 3, 5, 4, 3))
    else:
        shifts = ((0, 0, 0, 0, 1, 2, 3), (0, 4, 1, 3, 1, 2, 3))
        second = ((0, 0, 2, 0, 3, 4, 5), (0, 4, 1, 5, 3, 4, 5))
    data = [
        (j - i - shifts[k][m], j - (delta + 1) * i - second[k][m], m, k, c)
        for i, j, m, c, k in terms(coeff)
    ]
    lo = min(i for i, *_ in data)
    if lo >= x:
        return
    basis, E = vertical(delta, sign, (x - 1 - lo) // 2)
    factor = -lo
    value = defaultdict(int)
    cache = {}
    for i, j, m, k, c in data:
        if i >= x:
            continue
        radical = int(m >= 4 or (m in (2, 3) and k == (delta == -1)))
        d = factor + i + radical
        key = (m, k, d // 2)
        if key not in cache:
            cache[key] = basis[k][m] * E ** (d // 2)
        for (u, v, _), a in cache[key].items():
            if i + 2 * u < x:
                value[i + 2 * u, j + 2 * v, d % 2] += a * c
    assert not any(value.values())


def verify(delta, sign, x, y, polys):
    tops = []
    g = 6 * x + y
    assert min(g, x) > 0
    bounds = []
    for rows in polys:
        coeff = {}
        for i, j, m, seq in rows:
            assert all(type(z) is int for z in (i, j, m, *seq)) and 0 <= m <= 6
            for offset, c in enumerate(seq):
                if c:
                    key = i, j + offset, m
                    assert key not in coeff
                    coeff[key] = c
        check_pole(coeff, depth=32)
        check_vertical(coeff, delta, sign, x)
        top, _ = check_local(coeff, delta, sign, [(6, 1, g)], (x, y), step=1)
        assert top.denominator.bit_count() == 1
        tops.append(top.numerator)
        W = sum(abs(c) * (1, 4, 4, 7, 16, 28, 49)[m] for (_, _, m), c in coeff.items())
        bounds.append(W)
    assert gcd(*tops) == 1
    assert max(bounds) < 5 ** (g + x)
    print(delta, sign, x, y, g, len(polys), max(bounds), tops)


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    groups = json.loads(Path(__file__).with_suffix(".json").read_text())
    coherent = groups.pop()
    assert coherent[:4] == [1, 1, 0, 8]
    assert [row[:4] for row in groups] == [
        [1, 1, 1, 7],
        [1, -1, 1, 7],
        [-1, 1, 1, 3],
        [-1, -1, 1, 9],
    ]
    for group in groups:
        assert len(group[4]) == 2
        verify(*group)

    coeff = {}
    for i, j, m, seq in coherent[4]:
        assert len(seq) == 1 and all(type(z) is int for z in (i, j, m, *seq))
        assert 0 <= m <= 6 and (i, j, m) not in coeff
        coeff[i, j, m] = seq[0]
    assert sum(c for (_, _, m), c in coeff.items() if not m) % 2 == 1
    check_pole(coeff, depth=20)
    check_local(coeff, 1, 1, [(1, 6, 8)], (8, 0), step=1)
    W = sum(abs(c) * (1, 4, 4, 7, 16, 28, 49)[m] for (_, _, m), c in coeff.items())
    assert W < 5**8
    print("coherent", len(coeff), W)


if __name__ == "__main__":
    main()
