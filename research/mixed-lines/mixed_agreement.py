"""Interpolation and integer checks for one agreement on mixed lines."""

import json
from functools import cache
from math import isqrt
from pathlib import Path

from mixed_common import (
    bar,
    inverse,
    mul,
    nonzero,
    order_check,
    reduce_positive,
    split,
    unit,
)
from mixed_common import cost_agreement as cost

BOUND = 1 << 16
CUTS = [2, 4, 8, 15, 23]


def check(data):
    theta, lo, hi, l, h, n, d, rows = data
    assert all(type(u) is int for u in data[:7])
    assert n > 0 and d >= 0
    assert l <= (7 if theta == 1 else 6) and h >= CUTS[-1]
    assert all(type(u) is int for row in rows for term in row for u in term)
    assert all(
        j in (0, 1) and k in (0, 1) and c in (0, 1)
        for row in rows
        for r, t, i, j, k, c, z in row
    )
    for m in (lo, hi):
        order_check(theta, rows, theta == 1, m, 1, n)
    for m in (l, h):
        order_check(theta, rows, theta == -1, 1, m, -d)
    size = max(sum(cost(theta, tuple(col)) * abs(z) for *col, z in row) for row in rows)
    if theta == 1:
        assert 4 * n > d and size**4 * 5**d < BOUND ** (4 * n - d) * 2**d
    else:
        assert 2 * n > d and size**2 * 3**d < BOUND ** (2 * n - d)
    nonzero(theta, rows, 5 if lo == 1 else 3)
    print(theta, lo, hi, n, d, len(rows), size.bit_length())


def finite(theta, bound, H, K):
    gen = split(bound)

    @cache
    def rep(p, k):
        if k < 0:
            return reduce_positive(bar(rep(p, -k)))
        if k == 1:
            return gen[p]
        return reduce_positive(mul(gen[p], rep(p, k - 1)))

    shifts = ((17, -12), inverse, (1, 0), unit)

    def powers(limit, diagonal):
        for p in gen:
            if diagonal and p % 8 != 1:
                continue
            k = 1
            while p**k <= limit:
                yield p**k, p, k
                k += 1

    @cache
    def small_trace(p, k):
        c = p**k
        out = []
        for d in shifts:
            u, v = mul(rep(p, k), d)
            if u < (4 if theta == 1 else 3) * c:
                out.append(v if theta == 1 else u)
        return out

    pairs = active = choices = divides = squares = 0
    ps = sorted(powers(isqrt(isqrt(5 * bound // 2)) if theta == 1 else bound, False))
    qs = sorted(powers(bound if theta == 1 else isqrt(3 * bound), True))
    for A, p, a in ps:
        for B, q, b in qs:
            if p == q:
                continue
            if theta == 1:
                if 2 * A**4 >= 5 * B:
                    continue
                trace, div = small_trace(q, b), A**2
            else:
                if B**2 >= 3 * A:
                    break
                trace, div = small_trace(p, a), B**2
            pairs += 1
            if not any(z % div == 0 for z in trace):
                continue
            active += 1
            for k in range((3 * a + 1) // 2, ((H + 1) * a) // 2 + 1):
                if B**2 >= 3 * p ** (2 * k - a):
                    continue
                for j in range(b, ((K + 1) * b) // 2 + 1):
                    if 2 * A**4 >= 5 * q ** (2 * j - b):
                        continue
                    x = p**k * q**j
                    i, l = (a, 2 * j - b) if theta == 1 else (2 * k - a, b)
                    T = p**i * q**l
                    for sign in (-1, 1):
                        t = reduce_positive(mul(rep(p, i), rep(q, sign * l)))
                        vs = [v for u, v in (mul(t, d) for d in shifts) if u < 4 * T]
                        w = reduce_positive(mul(rep(p, k), rep(q, sign * j)))
                        for d in ((-7, 5), (-1, 1), (1, 1)):
                            z, y = mul(w, d)
                            if z * z >= 2 * x * x:
                                continue
                            assert z * z - 2 * y * y == -x * x
                            for v in vs:
                                choices += 1
                                V, rem = divmod(z * z - x * x, 2 * v)
                                if rem:
                                    continue
                                divides += 1
                                u2 = (x * x // T) ** 2 + 2 * V * V
                                if isqrt(u2) ** 2 == u2:
                                    squares += 1
                                    print("candidate", p, a, k, q, b, j, sign, v, V)
    print("finite", theta, bound, H, K, pairs, active, choices, divides, squares)
    assert not squares


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert [r[:3] for r in data] == [[1, 1, 2]] + [
        [t, l, h] for t in (1, -1) for l, h in zip(CUTS, CUTS[1:])
    ] + [[-1, 23, 30]]
    for row in data:
        check(row)
    for theta in (1, -1):
        finite(theta, BOUND, 23 if theta == 1 else 30, 23)


if __name__ == "__main__":
    main()
