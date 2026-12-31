"""Bound the individual diagonal fraction in the mixed case."""

import json
from functools import cache, lru_cache
from pathlib import Path

from mixed_common import branch, inverse, mul, reduce_positive, split, unit
from mixed_double_change import cost, expanded, order, points, values
from mixed_side import root


@cache
def side_units(m, v, L):
    x, z, piece, _ = branch(m, 1, v, L, True)
    U = piece(1, 0, 0)
    S = [1]
    for i in range(1, L):
        rem = U[i] - sum(S[j]*S[i-j] for j in range(1, i))
        assert not rem % 2
        S.append(rem//2)

    @cache
    def series(h, j, k):
        T = piece(h//2, j, k)
        if not h % 2:
            return T
        return [sum(S[t]*T[d-t] for t in range(d+1)) for d in range(L)]

    return x, z, series


def left_order(rows, m, d):
    terms = [list(expanded(row, True)) for row in rows]
    a = max(r for row in terms for r, *_ in row)
    b = max(l for row in terms for _, l, *_ in row)
    L = d + a*m + b
    for v in range(1, (L-1)//m + 2):
        x, z, series = side_units(m, v, L)
        for row in terms:
            total = [[0] * L for _ in range(4)]
            for r, l, h, j, k, c, coeff in row:
                off = (a-r)*m + b-l
                if off >= L:
                    continue
                coeff *= x**(a-r) * z**(b-l)
                for t, u in enumerate(series(h, j, k)[: L - off]):
                    total[c][off + t] += coeff * u
            assert not any(map(any, total)), (m, v)


def check(data):
    theta, lo, hi, d, z, prime, rows = data
    H = 2 * (hi + 1)
    assert all(type(u) is int for u in data[:6]) and d >= H and z > 0
    assert theta in (0, 1)
    assert all(type(u) is int for row in rows for term in row for u in term)
    assert all(j in (0, 1) and k in (0, 1) and c in (0, 1)
               for row in rows for r, l, n, j, k, c, u in row)

    for m in (lo, hi):
        target = d + 2 * (m - hi)
        if theta:
            left_order(rows, m, target)
        else:
            order(rows, True, m, target)
    assert max(l for row in rows for _, l, *_ in expanded(row, False)) <= 1
    order(rows, False, 39, z - 38)

    assert points(prime)
    bad = set(range(4 * len(points(prime))))
    for row in rows:
        terms = [(values(tuple(col), prime), u) for *col, u in row]
        bad = {i for i in bad if not sum(v[i] * u for v, u in terms) % prime}
    assert not bad

    C = max(sum(cost(tuple(col)) * abs(u) for *col, u in row) for row in rows)
    if 7**(40*(d-H) + H*z) >= 64**d * C**H:
        print("closed", theta, lo, hi, d, z, prime, len(rows), C.bit_length())
        return None
    assert d > H
    b = root((64*C-1) // 7**z, d-H)
    a = root(64**d*C**H-1, 38*(d-H) + H*z)
    print("bounds", theta, lo, hi, d, z, prime, len(rows), C.bit_length(), a, b)
    return theta, lo, hi, d, z, C, a, b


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

    for theta, lo, hi, d, z, C, a, b in cells:
        pairs = active = both = 0
        ps = sorted(powers(a, False))
        for B, q, h in powers(b, True):
            first = max(h if theta else h+1, ((lo+1)*h+1)//2)
            for j in range(first, ((hi+1)*h)//2+1):
                norm = 64 * q**(4*j)
                lhs = B**(d-2*(hi+1)) * q**(4*j)
                if 7**40 >= norm or lhs * 7**z >= C * norm:
                    continue
                v = tuple(traces(q, h if theta else 2*j-h, True))
                for A, p, g in ps:
                    if A**38 >= norm or lhs * A**z >= C * norm:
                        break
                    if q == p or A**38 * p**2 >= norm:
                        continue
                    pairs += 1
                    if not any(t % (A*A) == 0 for t in v):
                        continue
                    active += 1
                    k = 20*g+1
                    while p**(2*k-2*g) < norm:
                        if any(u % (B*B) == 0 for u in traces(p, 2*k-g, False)):
                            both += 1
                        k += 1
        print("finite", theta, lo, hi, pairs, active, both)
        assert both == 0


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    rows = json.loads(Path(__file__).with_suffix(".json").read_text())
    cuts = [1, 2, 4, 6, 8, 10]
    cases = [[theta, lo, hi] for theta in (0, 1) for lo, hi in zip(cuts, cuts[1:])]
    assert [row[:3] for row in rows] == cases
    cells = list(filter(None, (check(row) for row in rows)))
    if cells:
        finite(cells)


if __name__ == "__main__":
    main()
