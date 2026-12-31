"""Traces with the two primitive ratios and an odd power at either prime."""

import json
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path

from mixed_common import (
    bar,
    branch,
    mul,
    power,
    root,
)
from mixed_common import finite_changes as finite


def twin(r, l, n, j, k, c):
    s = j + k
    return s - r, s - l, s - n, j, k, c


def pair(col):
    yield col, 1
    other = twin(*col)
    if other != col:
        yield other, (-1) ** col[-1]
    else:
        assert col[-1] == 0


@cache
def cost(col):
    r, l, n, j, k, c = col
    R, S = Fraction(3147, 1000), Fraction(2415, 1000)
    z = Fraction(3465, 1000) ** (j + k) * Fraction(1415, 1000) ** c
    q = R ** (abs(l - r) + abs(l + n - j - k)) * S ** abs(r - n)
    if col != twin(*col):
        q += (-1) ** c / q
    v = q * z
    return (v.numerator + v.denominator - 1) // v.denominator


@cache
def points(p):
    assert p in (3, 5)
    el = range(p)
    units = [
        (a, b) for a, b in product(el, repeat=2) if (a * a - 2 * b * b + 1) % p == 0
    ]
    out = set()
    for u, v, w in product(units, repeat=3):
        a, b, c = u[0] ** 2, v[0] ** 2, w[0] ** 2
        if (a + c - 1 - b) % p:
            continue
        t = mul(v, (-u[0], u[1]))
        U = mul(v, (-w[0], w[1]))
        V = mul(u, w)
        for x, y in product(el, repeat=2):
            if (x * x - 2 * (a + b)) % p or (y * y - 2 * (b + c)) % p:
                continue
            e = mul((0, x), bar(v))
            f = mul((0, y), bar(w))
            out.add(tuple((r % p, l % p) for r, l in (t, V, U, e, f)))
    return sorted(out)


@cache
def values(col, p):
    r, l, n, j, k, c = col
    out = []
    for t, V, U, E, F in points(p):
        u = mul(mul(power(t, r, p), power(V, l, p)), power(U, j - n, p))
        for bit, s in [(j, E), (k, F), (c, (0, 1))]:
            if bit:
                u = mul(u, s)
        if col == twin(*col):
            assert u[1] % p == 0
            z = u[0]
        else:
            z = 2 * u[0]
        for x, y in product([-1, 1], repeat=2):
            out.append(z * x ** ((r + l) % 2) * y ** (c + k) % p)
    return tuple(out)


@cache
def units(m, v, L, rev):
    x, z, piece, _ = branch(1, m, v, L, rev)
    U = piece(1, 0, 0)
    S = [1]
    for i in range(1, L):
        rem = U[i] - sum(S[j] * S[i - j] for j in range(1, i))
        assert not rem % 2
        S.append(rem // 2)

    @cache
    def series(h, j, k):
        T = piece(h // 2, j, k)
        if not h % 2:
            return T
        return [sum(S[t] * T[d - t] for t in range(d + 1)) for d in range(L)]

    return x, z, series


def expanded(row, rev):
    for *col, coeff in row:
        for (r, l, n, j, k, c), sign in pair(tuple(col)):
            h = l + j - n
            t = c + (0 if rev else k)
            a = coeff * sign * (1 << (t // 2))
            if rev and (h // 2) % 2:
                a = -a
            coord = t % 2 + (2 * (h % 2) if rev else 0)
            yield r, n if rev else l, -h if rev else h, j, k, coord, a


def order(rows, rev, m, g):
    terms = [list(expanded(row, rev)) for row in rows]
    a = max(r for row in terms for r, *_ in row)
    b = max(l for row in terms for _, l, *_ in row)
    L = g + a + b * m
    for v in range(1, (L - 1) // m + 2):
        x, z, series = units(m, v, L, rev)
        for row in terms:
            total = [[0] * L for _ in range(4)]
            for r, l, h, j, k, c, coeff in row:
                off = a - r + (b - l) * m
                if off >= L:
                    continue
                coeff *= x ** (a - r) * z ** (b - l)
                for t, u in enumerate(series(h, j, k)[: L - off]):
                    total[c][off + t] += coeff * u
            assert not any(map(any, total)), (rev, m, v)


def check(data):
    lp, hp, lq, hq, g, prime, rows = data
    assert all(type(u) is int for u in data[:6]) and g > 0
    assert all(type(u) is int for row in rows for term in row for u in term)
    assert all(
        j in (0, 1) and k in (0, 1) and c in (0, 1)
        for row in rows
        for r, l, n, j, k, c, z in row
    )
    for m in (lp, hp):
        order(rows, False, m, g)
    for m in (lq, hq):
        order(rows, True, m, g)
    size = max(sum(cost(tuple(col)) * abs(z) for *col, z in row) for row in rows)
    assert points(prime)
    bad = set(range(4 * len(points(prime))))
    for row in rows:
        terms = [(values(tuple(col), prime), z) for *col, z in row]
        bad = {i for i in bad if not sum(v[i] * z for v, z in terms) % prime}
    assert not bad
    N = root(size, g)
    print("order", lp, hp, lq, hq, g, prime, len(rows), N)
    return lp, hp, lq, hq, N


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    cuts = [1, 2, 4, 8, 15, 23, 39]
    intervals = list(zip(cuts, cuts[1:]))
    cases = [
        [*p, *q]
        for p, q in product(intervals[1:], intervals)
        if p[1] == 39 or q[1] == 39
    ]
    rows = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert [r[:4] for r in rows] == cases
    finite([check(row) for row in rows])


if __name__ == "__main__":
    main()
