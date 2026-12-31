"""Verify the q-place series for a bounded slope and two changes."""

import json
from functools import cache
from pathlib import Path

from single_change import bound, points, terms, value


def branch(m, z, L):
    """Expand at X=4T^2, Z=4zT^m modulo T^L."""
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
        add(one, shift(one, 2 + m, 96 * z), shift(one, 4 + 2 * m, 256 * z * z)),
        add(one, shift(one, 4, 16)),
    )
    V = H
    for _ in range((L + 1) // 2):
        V = add(H, shift(divide(one, V), 2 * m, -16 * z * z))
    inv = divide(one, V)
    U = shift(inv, 2 * m, 16 * z * z)
    C = add(one, shift(one, m + 2, -64 * z), shift(one, 2 * m + 4, 256 * z * z))
    e = sqrt(add(C, shift(U, 4, 16), V), 2)
    f = sqrt(add(C, U, shift(V, 4, 16)), 1)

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


def check(row, bits):
    lo, hi, g, cost, sign, cols, vec = row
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
        L = 2 * d + m * b + 2 * g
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
                        order = 2 * a + m * t
                        if order >= L:
                            continue
                        key = (-l - i, j, k, (c + j) % 2, order)
                        u = coeff * sg * 4**a * (4 * z) ** t * 2 ** ((c + j) // 2)
                        summands[key] = summands.get(key, 0) + u
                out = [[0] * L for _ in range(2)]
                for (h, j, k, c, off), u in summands.items():
                    if u:
                        for idx, t in enumerate(calc(h, j, k)[: L - off]):
                            out[c][off + idx] += t * u
                assert not any(out[0]) and not any(out[1]), (lo, hi, m, z)
            calc.cache_clear()
    # At p only the coefficient of Z^-1 may need cancellation.
    assert d <= 39 + cost
    if sign:
        L = 2 * (d - cost)
        assert L > 0
        calc = branch(5, 0, L)
        for eta in (1, -1):
            for v in vec:
                out = [[0] * L for _ in range(2)]
                for coeff, col in zip(v, cols):
                    if not coeff:
                        continue
                    for (r, l, i, j, k, c), sg in terms(col):
                        if i != 1 or r <= cost:
                            continue
                        off = 2 * (d - r)
                        u = coeff * sg * 4 ** (d - r) * 2 ** ((c + k) // 2)
                        u *= eta**j * (eta * sign) ** k
                        for idx, t in enumerate(calc(l + 1, k, j)[: L - off]):
                            out[(c + k) % 2][off + idx] += t * u
                assert not any(out[0]) and not any(out[1]), (lo, hi, cost, sign, eta)
        calc.cache_clear()
    else:
        assert d <= cost

    for pt in points():
        vals = [value(c, pt) for c in cols]
        assert any(sum(x * y for x, y in zip(v, vals)) % 3 for v in vec)
    costs = list(map(bound, cols))
    size = max(sum(abs(x) * y for x, y in zip(v, costs)) for v in vec)
    assert size < 2**bits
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
    expected = [
        (5, 6, 14, 12, 0, 85),
        (6, 8, 20, 18, 0, 131),
        (8, 12, 19, -18, 1, 212),
        (8, 12, 19, -18, -1, 212),
        (8, 12, 25, 20, 0, 203),
        (12, 16, 25, -18, 1, 247),
        (12, 16, 25, -18, -1, 247),
        (12, 16, 30, 22, 0, 222),
    ]
    for row, (*params, bits) in zip(data, expected, strict=True):
        assert row[:5] == params
        check(row, bits)
