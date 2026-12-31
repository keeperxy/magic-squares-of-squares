"""Verify one_change_low.json using only integer and rational arithmetic."""

from fractions import Fraction as Q
from itertools import product
from json import loads
from pathlib import Path


def check(ok):
    if not ok:
        raise ValueError("invalid one-change certificate")


def expand(d, n, eps, vec):
    """Expand paired columns as coefficient times T^i R^j Z^b."""
    check(eps in (-1, 1) and all(type(c) is int for c in vec))
    cols = []
    for b in (0, 1):
        for j in range(n - b, -1, -2):
            for i in range(-d + b, d - b + 1, 2):
                if j == 0 and (i < 0 or (i == 0 and eps * (-1) ** b < 0)):
                    continue
                cols.append((i, j, b))
    check(len(cols) == len(vec))
    for (i, j, b), c in zip(cols, vec):
        if c:
            yield c, i, j, b
            if (i, j) != (0, 0):
                yield c * eps * (-1) ** b, -i, -j, b


def check_series(forms, d, n, e, m):
    """After multiplication by T^d R^n, truncate at weight d+mn+e."""
    limit = d + m * n + e
    poly = {(2, 0): -1, (0, 2): 1, (2, 2): 6, (4, 2): 1, (2, 4): -1, (4, 4): 1}
    term = {(0, 0): Q(1)}
    root = {}
    k = 0
    while term:
        for index, value in term.items():
            root[index] = root.get(index, 0) + value
        scale = Q(1 - 2 * k, 2 * k + 2)
        nxt = {}
        for (i, j), a in term.items():
            for (r, s), b in poly.items():
                if i + r + m * (j + s) < limit:
                    idx = (i + r, j + s)
                    nxt[idx] = nxt.get(idx, 0) + a * b * scale
        term = nxt
        k += 1
    for form in forms:
        sums = {}
        for c, i, j, b in form:
            r, s = i + d - b, j + n - b
            check(min(r, s) >= 0)
            for (u, v), t in (root if b else {(0, 0): 1}).items():
                if r + u + m * (s + v) < limit:
                    idx = (r + u, s + v)
                    sums[idx] = sums.get(idx, 0) + c * t
        check(not any(sums.values()))


def check_size(form, e, n):
    bound = sum(
        abs(c)
        * Q(3147, 1000) ** (abs(i - j) + abs(j))
        * Q(2415, 1000) ** abs(i)
        * 70**b
        for c, i, j, b in form
    )
    check(4 * e > n and bound**4 * Q(5, 2) ** n < 2 ** (23 * (4 * e - n)))


# Coordinates in F_3[s]/(s^2-2).
def mul(x, y):
    a, b = x
    c, d = y
    return ((a * c + 2 * b * d) % 3, (a * d + b * c) % 3)


def power(x, n):
    check(x != (0, 0))
    y = (1, 0)
    for _ in range(n % 8):
        y = mul(x, y)
    return y


def check_nonzero(forms):
    units = [
        w for w in product(range(3), repeat=2) if (w[0] ** 2 - 2 * w[1] ** 2) % 3 == 2
    ]
    check(len(units) == 4)
    for a, b, c in product(units, repeat=3):
        t = power(mul(a, c), -1)
        r = mul(a, power(b, -1))
        v = mul(b, power(c, -1))
        r2, rt2 = power(r, 2), power(mul(r, t), 2)
        numerator = ((1 + r2[0] - rt2[0]) % 3, (r2[1] - rt2[1]) % 3)
        w = mul(numerator, mul(v, power(mul(r, t), -1)))
        for delta in (1, -1):
            z = mul(w, (delta, 0))
            for form in forms:
                x, y = 0, 0
                for coeff, i, j, h in form:
                    m = mul(power(t, i), power(r, j))
                    u, v0 = mul(m, z) if h else m
                    x += coeff * u
                    y += coeff * v0
                if x % 3 or y % 3:
                    break
            else:
                raise ValueError("all forms vanish modulo three")


def main():
    data = loads(Path(__file__).with_suffix(".json").read_text())
    at = 2
    for lo, hi, d, n, e, vectors in data:
        check(at == lo < hi and min(d, n, e) >= 1)
        forms = [list(expand(d, n, eps, v)) for eps, v in vectors]
        check_series(forms, d, n, e, lo)
        check_series(forms, d, n, e, hi)
        for f in forms:
            check_size(f, e, n)
        check_nonzero(forms)
        print(lo, hi, d, n, e, len(forms))
        at = hi
    check(at == 39)
    print("All intervals passed")


if __name__ == "__main__":
    main()
