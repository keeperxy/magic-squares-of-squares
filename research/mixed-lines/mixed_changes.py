"""Checks for mixed lines when both relative signs change."""

import json
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path

from mixed_common import (
    branch,
    nonzero,
    root,
)
from mixed_common import finite_changes as finite


def twin(r, l, i, j, k):
    return j + k - r, k - l, 1 - i if j else i


def basis(a, b):
    out = []
    for i, j, k in product([0, 1], repeat=3):
        for r in range(j + k - a, a + 1):
            for l in range(k - b, b + 1):
                u, v, h = twin(r, l, i, j, k)
                if (j and i) or (not j and (r, l) < (u, v)):
                    continue
                for c in range(2):
                    if (r, l, i) != (u, v, h) or c == 0:
                        out.append((r, l, i, j, k, c))
    return out


@cache
def cost(column):
    r, l, i, j, k, c = column
    # Rational upper bounds on sqrt(2)+sqrt(3), 1+sqrt(2), 2 sqrt(3),
    # sqrt(2), and 2 (sqrt(6)+sqrt(2)), respectively.
    R = Fraction(3147, 1000)
    S = Fraction(2415, 1000)
    base = Fraction(3465, 1000) ** (j + k) * Fraction(1415, 1000) ** c
    base *= Fraction(7728, 1000) ** i
    u = R ** (abs(r - l) + abs(2 * l - k)) * S ** abs(r - l - j)
    if (r, l, i) != twin(r, l, i, j, k):
        u += (-1) ** c / u
    value = base * u
    return (value.numerator + value.denominator - 1) // value.denominator


def check(data):
    p1, p2, q1, q2, a, b, g, prime, vec = data
    assert all(type(u) is int for u in data[:8])
    cols = basis(a, b)
    assert all(len(v) == len(cols) for v in vec)
    for rev, weight in [(False, p1), (False, p2), (True, q1), (True, q2)]:
        L = g + a + (b + 1) * weight
        for q in range(1, (L - 1) // weight + 2):
            x, z, piece, dpart = branch(1, weight, q, L, rev)
            for v in vec:
                terms = {}
                for col, coeff in zip(cols, v):
                    if not coeff:
                        continue
                    r, l, i, j, k, c = col
                    e = c + (0 if rev else k)
                    if e == 2:
                        coeff *= 2
                    for sign in [1, -1]:
                        if sign == 1:
                            u, t, h, sg = r, l, i, 1
                        else:
                            u, t, h = twin(r, l, i, j, k)
                            if (u, t, h) == (r, l, i):
                                continue
                            sg = (-1) ** c
                        A = a - u
                        B = b + 1 - t - (1 - h if j and rev else h)
                        assert min(A, B) >= 0
                        order = A + B * weight
                        if order >= L:
                            continue
                        key = (h, j, k, e % 2, order)
                        terms[key] = terms.get(key, 0) + sg * coeff * x**A * z**B
                T = [[0] * L for _ in range(2)]
                for (i, j, k, c, off), coeff in terms.items():
                    if not coeff:
                        continue
                    if i and not j:
                        series = dpart(k)
                    elif i and rev:
                        series = piece(-1, j, k)
                        coeff = -coeff
                    else:
                        series = piece(i, j, k)
                    for idx, t in enumerate(series[: L - off]):
                        T[c][off + idx] += coeff * t
                assert not any(T[0]) and not any(T[1]), (data[:7], weight, q)
    costs = []
    for row in vec:
        assert all(type(z) is int for z in row)
        bound = sum(abs(z) * cost(col) for z, col in zip(row, cols))
        assert 0 < bound
        costs.append(bound)
    rows = [[[*col, z] for col, z in zip(cols, row) if z] for row in vec]
    nonzero(0, rows, prime)
    N = root(max(costs), g)
    print("order", p1, p2, q1, q2, g, prime, len(rows), N)
    return p1, p2, q1, q2, N


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    cuts = [1, 2, 4, 8, 15, 23]
    intervals = list(zip(cuts, cuts[1:]))
    cases = [[*p, *q] for p, q in product(intervals[1:], intervals)]
    rows = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert [r[:4] for r in rows] == cases
    assert all(r[4] >= 1 and r[5] >= 1 and r[6] >= 1 for r in rows)
    finite([check(row) for row in rows])


if __name__ == "__main__":
    main()
