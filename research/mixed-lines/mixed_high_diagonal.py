"""Verify the mixed diagonal bound and handle exact pole cancellation."""

import json
from functools import cache
from math import comb
from pathlib import Path

from mixed_common import inverse, mul, reduce_positive, split, unit
from mixed_diagonal import left_order as diagonal_order
from mixed_double_change import cost, expanded, order, points, values
from mixed_extension import left_order as side_order
from mixed_side import root


def remove(row, over_q):
    poles = [term for term in expanded(row, over_q) if term[1] == 1]
    if not poles:
        return
    degree = max(h//2 for _, _, h, *_ in poles)
    total = {}
    for r, _, h, j, k, c, coeff in poles:
        power = degree - h//2
        for i in range(power+1):
            key = (2*i-r, h % 2, j, k, c)
            total[key] = total.get(key, 0) + coeff * (-1)**i * comb(power, i)
    assert not any(total.values())


def check(data):
    side, theta, lo, hi, d, z, prime, rows = data
    assert all(type(u) is int for u in data[:7]) and d > 0
    assert all(type(u) is int for row in rows for term in row for u in term)
    assert all(j in (0, 1) and k in (0, 1) and c in (0, 1)
               for row in rows for r, l, n, j, k, c, u in row)

    terms = [term for row in rows for term in expanded(row, side)]
    assert max(l for r, l, *_ in terms) <= 1
    if theta == 0:
        assert z == 0
        for row in rows:
            remove(row, side)
        order(rows, side, 39, d)
        for m in (lo, hi):
            order(rows, not side, m, d)
    else:
        delta = d - 2 * (hi+1)
        assert delta >= 3
        assert (side, z) in ((0, -4), (1, -3)) or (side == 0 and z > 0)
        if z > 0:
            order(rows, side, 39, z - 38)
        else:
            assert max(r for r, *_ in terms) <= -z - 1
        for m in (lo, hi):
            (side_order if side else diagonal_order)(rows, m, d + 2*(m-hi))

    assert points(prime)
    bad = set(range(4 * len(points(prime))))
    for row in rows:
        terms = [(values(tuple(col), prime), u) for *col, u in row]
        bad = {i for i in bad if not sum(v[i] * u for v, u in terms) % prime}
    assert not bad

    C = max(sum(cost(tuple(col)) * abs(u) for *col, u in row) for row in rows)
    product = None
    if theta == 0:
        product = root(C, d)
        a = product // 17
        b = product // 7
    elif side:
        a = root(27*(64*C)**2-1, 2*delta-3)
        b = root(3*a-1, 2)
    else:
        if z > 0:
            b = root((64*C-1)//7**z, delta)
        else:
            b = root(160*C-1, delta-1)
        a = root((5*b-1)//2, 4)
    print("bounds", side, theta, lo, hi, d, z, prime, len(rows), C.bit_length(), a, b, product)
    return side, theta, lo, hi, a, b, product


def finite(cells):
    gen = split(max(max(a, b) for *_, a, b, _ in cells))
    shifts = ((17, -12), inverse, (1, 0), unit)

    @cache
    def rep(p, k):
        if k == 1:
            return gen[p]
        return reduce_positive(mul(rep(p, k//2), rep(p, k-k//2)))

    def traces(p, k, side):
        z = rep(p, k)
        for s in shifts:
            u, v = mul(z, s)
            if u < (3 if side else 4) * p**k:
                yield u if side else v

    def powers(limit, side):
        for p in gen:
            if p > limit or (not side and p % 8 != 1):
                continue
            k = 1
            while p**k <= limit:
                yield p**k, p, k
                k += 1

    for side, theta, lo, hi, a, b, product in cells:
        pairs = active = both = 0
        fixed, other = (a, b) if side else (b, a)
        candidates = sorted(powers(other, not side))
        for W, p, g in powers(fixed, side):
            for k in range(((lo+1)*g+1)//2, ((hi+1)*g)//2+1):
                norm = 64 * p**(4*k)
                u = tuple(traces(p, g if theta else 2*k-g, side))
                for T, q, h in candidates:
                    if product and W*T > product:
                        break
                    if q == p or T**38 * q*q >= norm:
                        continue
                    if theta:
                        if side and T*T >= 3*W:
                            continue
                        if not side and 2*T**4 >= 5*W:
                            continue
                    pairs += 1
                    if all(v % (T*T) for v in u):
                        continue
                    active += 1
                    j = 20*h+1
                    while q**(2*j-2*h) < norm:
                        if any(v % (W*W) == 0 for v in traces(q, 2*j-h, not side)):
                            both += 1
                        j += 1
        print("finite", side, theta, lo, hi, pairs, active, both)
        assert not both


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    rows = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert [r[:4] for r in rows] == [
        [0, 0, 10, 23], [0, 1, 10, 12], [0, 1, 12, 15], [0, 1, 15, 23]]
    finite([check(row) for row in rows])


if __name__ == "__main__":
    main()
