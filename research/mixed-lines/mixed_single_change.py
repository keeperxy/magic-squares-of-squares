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

BOUND = {1: 1 << 18, -1: 1 << 20}
CUTS = {1: [1, 2, 4, 8, 15, 24], -1: [2, 4, 8, 15, 23, 39, 50]}


def check(data):
    theta, lo, hi, l, h, n, d, prime, rows = data
    assert all(type(u) is int for u in data[:8])
    assert n > 0 and d >= 0
    assert l <= (7 if theta == 1 else 6) and h >= 39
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
        assert 4 * n > d and size**4 * 5**d < BOUND[theta] ** (4 * n - d) * 2**d
    else:
        assert 2 * n > d and size**2 * 3**d < BOUND[theta] ** (2 * n - d)
    nonzero(theta, rows, prime)
    print(theta, lo, hi, n, d, prime, len(rows), size.bit_length())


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
    def trace(p, k, diagonal):
        c = p**k
        out = []
        for d in shifts:
            u, v = mul(rep(p, k), d)
            if u < (4 if diagonal else 3) * c:
                out.append(v if diagonal else u)
        return out

    pairs = active = both = 0
    ps = sorted(powers(isqrt(isqrt(5 * bound // 2)) if theta == 1 else bound, False))
    qs = sorted(powers(bound if theta == 1 else isqrt(3 * bound), True))
    for A, p, a in ps:
        for B, q, b in qs:
            if p == q:
                continue
            if theta == 1:
                if 2 * A**4 >= 5 * B:
                    continue
                first, div = trace(q, b, True), A**2
            else:
                if B**2 >= 3 * A:
                    break
                first, div = trace(p, a, False), B**2
            pairs += 1
            if not any(z % div == 0 for z in first):
                continue
            active += 1
            if theta == 1:
                second = (
                    z
                    for k in range(4 * a, ((H + 1) * a) // 2 + 1)
                    for z in trace(p, 2 * k - a, False)
                )
                div = B**2
            else:
                second = (
                    z
                    for j in range(b + 1, ((K + 1) * b) // 2 + 1)
                    for z in trace(q, 2 * j - b, True)
                )
                div = A**2
            if any(z % div == 0 for z in second):
                both += 1
                print("candidate", theta, A, B)
    print("finite", theta, bound, H, K, pairs, active, both)
    assert not both


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert [r[:3] for r in data] == [
        [t, l, h] for t in (1, -1) for l, h in zip(CUTS[t], CUTS[t][1:])
    ]
    for row in data:
        check(row)
    for theta in (1, -1):
        finite(theta, BOUND[theta], 39 if theta == 1 else 50, 24 if theta == 1 else 39)


if __name__ == "__main__":
    main()
