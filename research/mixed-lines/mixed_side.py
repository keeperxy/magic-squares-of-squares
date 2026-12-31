"""Verify the larger side bound when both relative signs change."""

import json
from functools import lru_cache
from pathlib import Path

from mixed_common import inverse, mul, reduce_positive, split, unit
from mixed_double_change import cost, expanded, order, points, values


def root(n, k):
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    return lo


def check(data):
    lo, hi, d, z, prime, rows = data
    H = 2 * (hi + 1)
    assert all(type(u) is int for u in data[:5]) and d >= H and z > 0
    assert all(type(u) is int for row in rows for term in row for u in term)
    assert all(
        j in (0, 1) and k in (0, 1) and c in (0, 1)
        for row in rows
        for r, l, n, j, k, c, u in row
    )

    for m in (lo, hi):
        order(rows, False, m, d)
    assert max(n for row in rows for _, n, *_ in expanded(row, True)) <= 1
    order(rows, True, 39, z - 38)

    assert points(prime)
    bad = set(range(4 * len(points(prime))))
    for row in rows:
        terms = [(values(tuple(col), prime), u) for *col, u in row]
        bad = {i for i in bad if not sum(v[i] * u for v, u in terms) % prime}
    assert not bad

    C = max(sum(cost(tuple(col)) * abs(u) for *col, u in row) for row in rows)
    if 17 ** (40 * (d - H) + H * z) >= 64**d * C**H:
        print("closed", lo, hi, d, z, prime, len(rows), C.bit_length())
        return None
    assert d > H
    a = root((64 * C - 1) // 17**z, d - H)
    b = root(64**d * C**H - 1, 38 * (d - H) + H * z)
    print("bounds", lo, hi, d, z, prime, len(rows), C.bit_length(), a, b)
    return lo, hi, d, z, C, a, b


def finite(cells):
    gen = split(max(max(a, b) for *_, a, b in cells))
    shifts = ((17, -12), inverse, (1, 0), unit)

    @lru_cache(maxsize=32768)
    def rep(p, k):
        if k == 1:
            return gen[p]
        return reduce_positive(mul(gen[p], rep(p, k - 1)))

    def powers(limit, diagonal):
        for p in gen:
            if p > limit or (diagonal and p % 8 != 1):
                continue
            e = 1
            while p**e <= limit:
                yield p**e, p, e
                e += 1

    def traces(p, k, diagonal):
        c = p**k
        for shift in shifts:
            u, v = mul(rep(p, k), shift)
            if u < (4 if diagonal else 3) * c:
                yield v if diagonal else u

    for lo, hi, d, z, C, a, b in cells:
        pairs = active = both = 0
        qs = sorted(powers(b, True))
        for A, p, g in powers(a, False):
            lhs = A**d
            for k in range(((lo + 1) * g + 1) // 2, ((hi + 1) * g) // 2 + 1):
                norm = 64 * p ** (4 * k)
                if 17**40 >= norm or lhs * 17**z >= C * norm:
                    continue
                u = tuple(traces(p, 2 * k - g, False))
                for B, q, h in qs:
                    if B**38 >= norm or lhs * B**z >= C * norm:
                        break
                    if q == p or B**38 * q**2 >= norm:
                        continue
                    pairs += 1
                    if not any(t % (B * B) == 0 for t in u):
                        continue
                    active += 1
                    j = 20 * h + 1
                    while q ** (2 * j - 2 * h) < norm:
                        if any(v % (A * A) == 0 for v in traces(q, 2 * j - h, True)):
                            both += 1
                        j += 1
        print("finite", lo, hi, pairs, active, both)
        assert both == 0


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    rows = json.loads(Path(__file__).with_suffix(".json").read_text())
    cuts = [2, 3, 4, 6, 8, 10, 12, 15]
    assert [row[:2] for row in rows] == [list(t) for t in zip(cuts, cuts[1:])]
    cells = list(filter(None, (check(row) for row in rows)))
    if cells:
        finite(cells)


if __name__ == "__main__":
    main()
