"""Verify the q-place series when exactly one pair changes sign."""

import json
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path

from two_sides import bar, mod, mul, power


def terms(C):
    r, l, i, j, k, c = C
    h = j + k
    other = (h - r, -h - l, h - i, j, k, c)
    yield C, 1
    if tuple(C) != other:
        yield other, (-1) ** c
    else:
        assert c == 0


def branch(m, z, L):
    """Expand at X=4zT^m, Z=4T modulo T^L."""
    one = [1] + [0] * (L - 1)

    def shift(a, i, k):
        return [0] * min(i, L) + [v * k for v in a[: max(0, L - i)]]

    def add(*s):
        return list(map(sum, zip(*s)))

    def conv(u, v):
        return [sum(u[i] * v[d - i] for i in range(d + 1)) for d in range(L)]

    def divide(u, v):
        assert v[0] == 1
        out = []
        for i in range(L):
            out.append(u[i] - sum(v[j] * out[i - j] for j in range(1, i + 1)))
        return out

    def sqrt(u, scale):
        assert u[0] == scale
        t = [1]
        for i in range(1, L):
            a = u[i] - scale * sum(t[j] * t[i - j] for j in range(1, i))
            assert a % (2 * scale) == 0
            t.append(a // (2 * scale))
        return t

    H = divide(
        add(one, shift(one, 1 + m, 96 * z), shift(one, 2 + 2 * m, 256 * z * z)),
        add(one, shift(one, 2 * m, 16 * z * z)),
    )
    V = H
    for _ in range((L + 1) // 2):
        V = add(H, shift(divide(one, V), 2, -16))
    inv = divide(one, V)
    U = shift(inv, 2, 16)
    C = add(one, shift(one, m + 1, -64 * z), shift(one, 2 * m + 2, 256 * z * z))
    e = sqrt(add(C, shift(U, 2 * m, 16 * z * z), V), 2)
    f = sqrt(add(C, U, shift(V, 2 * m, 16 * z * z)), 1)

    @cache
    def calc(h, j, k):
        if j:
            return conv(e, calc(h, 0, k))
        if k:
            return conv(f, calc(h, 0, 0))
        if h > 0:
            return conv(V, calc(h - 1, 0, 0))
        if h < 0:
            return conv(inv, calc(h + 1, 0, 0))
        return one

    return calc


def bound(C):
    r, l, i, j, k, c = C
    R = Q(3147, 1000)
    S = Q(2415, 1000)
    w = R ** (abs(i - r) + abs(r + 2 * l + i)) * S ** abs(2 * l + j + k)
    if len(list(terms(C))) == 2:
        w += (-1) ** c / w
    return w * Q(3465, 1000) ** (j + k) * Q(1415, 1000) ** c


@cache
def points():
    pts = set()
    units = list(product([-1, 1], repeat=2))
    for u, v, w in product(units, repeat=3):
        t = mul(v, (-u[0], u[1]))
        W = mul(u, v)
        h = mul(v, (-w[0], w[1]))
        for a, b in product([-1, 1], repeat=2):
            E = mul((0, a), bar(w))
            F = mul((0, b), bar(w))
            pts.add(tuple(map(mod, [t, mul(h, h), W, E, F])))
    return sorted(pts)


def value(col, pt):
    val = (0, 0)
    for C, sg in terms(col):
        z = (sg, 0)
        for h, x in zip(C, pt + ((0, 1),)):
            z = mul(z, power(x, h))
        val = (val[0] + z[0], val[1] + z[1])
    assert val[1] % 3 == 0
    return val[0] % 3


def check(row):
    lo, hi, g, cols, vec = row
    assert 2 <= lo < hi and g > 0
    for C in cols:
        assert len(C) == 6 and all(type(v) is int for v in C)
        assert all(v in (0, 1) for v in C[3:])
    assert all(len(v) == len(cols) and all(type(z) is int for z in v) for v in vec)
    allterms = [C for m in cols for C, _ in terms(m)]
    d = max(abs(C[0]) for C in allterms)
    assert max(abs(C[2]) for C in allterms) <= 1
    b = max(-2 * C[1] - C[2] for C in allterms)
    for m in (lo, hi):
        L = d * m + b + g
        for z in range(1, (L - 1) // m + 2):
            calc = branch(m, z, L)
            for v in vec:
                summands = {}
                for coeff, col in zip(v, cols):
                    if not coeff:
                        continue
                    for (r, l, i, j, k, c), sg in terms(col):
                        a = d - r
                        t = b + 2 * l + i
                        assert min(a, t) >= 0
                        order = m * a + t
                        if order >= L:
                            continue
                        key = (-l - i, j, k, (c + j) % 2, order)
                        u = coeff * sg * (4 * z) ** a * 4**t * 2 ** ((c + j) // 2)
                        summands[key] = summands.get(key, 0) + u
                out = [[0] * L for _ in range(2)]
                for (h, j, k, c, off), u in summands.items():
                    if u:
                        for idx, t in enumerate(calc(h, j, k)[: L - off]):
                            out[c][off + idx] += t * u
                assert not any(out[0]) and not any(out[1]), (lo, hi, m, z)
            calc.cache_clear()
    for pt in points():
        vals = [value(c, pt) for c in cols]
        assert any(sum(x * y for x, y in zip(v, vals)) % 3 for v in vec)
    costs = list(map(bound, cols))
    size = max(sum(abs(x) * y for x, y in zip(v, costs)) for v in vec)
    gap = 4 * g - d - 39
    assert gap > 0 and size * Q(5, 2) ** g < 512**gap
    print(
        lo,
        hi,
        g,
        d,
        b,
        len(cols),
        len(vec),
        int(size).bit_length(),
        len(points()),
        flush=True,
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert [r[:2] for r in data] == [[2, 4], [4, 8], [8, 24]]
    for row in data:
        check(row)
