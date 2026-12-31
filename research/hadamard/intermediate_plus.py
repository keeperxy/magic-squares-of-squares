"""Check the larger basis of signed roots at the second intermediate edge."""

import json
from fractions import Fraction
from itertools import product
from pathlib import Path

import intermediate_other as lower
from intermediate_other import ONE, ZERO, T, divide

CASES = {
    "P4": (15, [(3, 1, 0), (4, 1, 7), (5, 1, 0)], min(73**14, 108649**7)),
    "P5": (16, [(4, 1, 0), (5, 1, 7), (6, 1, 0)], min(73**14, 108649**7)),
    "P6": (17, [(5, 1, 0), (6, 1, 8), (7, 1, 0)], min(73**16, 108649**8)),
    "P8": (18, [(7, 1, 7), (8, 1, 6), (9, 1, 0)], min(73**12, 108649**7)),
}


def indices(n):
    for g, a, b, c, d in product(range(13), range(2), range(2), range(2), range(2)):
        if g in (1, 2, 4, 5) and (a or (c and d)):
            continue
        if g >= 9 and (a or c or d):
            continue
        if g in (3, 6, 7, 8) and (c or d):
            continue
        cost = a + b + c + d + (g != 0) + (g >= 9)
        for k in range(int(g in (4, 5, 6, 8, 9, 10)), n - cost + 1, 2):
            for j in range(k + 1):
                yield g, a, b, c, d, k - j, j, n - cost - k


def weight(col):
    g, _, _, _, _, i, j, _ = col
    return Fraction(
        i**i * j**j * (1, 3, 3, 1, 3, 3, 1, 1, 1, 3, 3, 3, 3)[g], (i + j) ** (i + j)
    )


def at_three(terms):
    out = [0, 0]
    for e, h, i, j in product((-1, 1), repeat=4):
        factors = (1, 2 * i, 2 * j, i * j, 0, 0, 0, i * j * h, 0, 0, 0, 0, 0)
        val = sum(
            k * e**b * h ** (c + d) * factors[g]
            for k, (g, a, b, c, d, u, v, _) in terms
            if not (u + v)
        )
        assert val % 9
        out[int(val % 3 == 0)] += 1
    return out


def add(x, y, a=1):
    return [u + a * v for u, v in zip(x, y)]


def truncated(limit):
    """Series in q*T^2 with coefficients modulo (1/T)^limit."""

    def multiply(x, y):
        return [
            sum((x[k] * y[j - k] for k in range(j + 1)), ZERO).truncate(limit)
            for j in range(len(x))
        ]

    def root(x, seed):
        y = [ONE * seed]
        for j in range(1, len(x)):
            v = x[j] - sum((y[k] * y[j - k] for k in range(1, j)), ZERO)
            y.append(divide(v.truncate(limit), 2 * seed))
        return y

    def quotient(x, y, seed):
        assert y[0] == ONE * seed
        a = []
        for j in range(len(x)):
            v = x[j] - sum((a[k] * y[j - k] for k in range(j)), ZERO)
            a.append(divide(v.truncate(limit), seed))
        return a

    return multiply, root, quotient


def boundary(n, terms, checks, axis):
    if axis == "p":
        length = max(((n + 1) * (a + b) + g - 1) // (2 * b) + 1 for a, b, g in checks)
        limit = n + 1 + max((n * b + g + a - 1) // a for a, b, g in checks)
        multiply, root, quotient = truncated(limit)
        # Here T in the code denotes the reciprocal of the note's T.
        scale = 32 * T
        t = [ONE, 16 * (T**2 - 1)] + [ZERO] * (length - 2)
    else:
        multiply, root, quotient = lower.multiply, lower.root, lower.quotient
        length = n + 1
        scale = 32 * T * (1 - T**2)
        t = [T] + [ZERO] * (length - 1)
    one = [ONE] + [ZERO] * (length - 1)
    z = [ZERO, scale] + [ZERO] * (length - 2)

    def radical(u, seed):
        v = multiply(u, u)
        v[2] += scale**2
        return root(v, seed)

    A = radical(one, 1)
    B = radical(t, 1 if axis == "p" else (T if axis == "X" else -T))
    C = radical(add(one, t), 2 if axis == "p" else (1 + T if axis == "Y" else -1 - T))
    if axis == "p":
        D = [ZERO, 16 * (1 + T**2)] + [ZERO] * (length - 2)
    else:
        D = radical(add(one, t, -1), 1 - T if axis == "Z" else T - 1)

    powers = [[ONE]]
    for _ in range(n):
        old = powers[-1]
        new = [u * t[0] for u in old]
        if axis == "p":
            new.append(ZERO)
            for i, u in enumerate(old):
                new[i + 1] += u * t[1]
        powers.append(new)
    scales = [scale**r for r in range(n + 1)]
    groups = {}
    for coeff, (g, a, b, c, d, _, j, r) in terms:
        if not coeff or r >= length:
            continue
        row = groups.setdefault((g, a, b, c, d), [ZERO] * length)
        factor = coeff * scales[r]
        for k, entry in enumerate(powers[j][: length - r]):
            row[r + k] += factor * entry

    for factor in (D, C, B, A):
        merged = {}
        for key, row in groups.items():
            value = multiply(factor, row) if key[-1] else row
            if key[:-1] in merged:
                value = add(value, merged[key[:-1]])
            merged[key[:-1]] = value
        groups = merged
    sums = [groups.get((g,), [ZERO] * length) for g in range(13)]

    r = add(A, z, -1)
    delta = add(C, D, -1)
    t4 = [4 * v for v in t]
    d2 = [2 * v for v in delta]
    f0 = multiply(t4, sums[0])

    def side(g, sign):
        factor = multiply(delta, add(add(A, A), delta, sign))
        a = add(sums[g], multiply(r, sums[g + 3]))
        b = add(sums[g + 8], multiply(r, sums[g + 10]))
        return add(multiply(t4, a), multiply(factor, b))

    f1 = side(1, -1)
    f2 = side(2, 1)
    f3 = multiply(z, add(multiply(t4, sums[3]), multiply(d2, sums[6])))
    p = add(one, t)
    f3 = add(f3, multiply(sums[7], add(multiply(t4, C), multiply(p, d2), -1)))
    f3 = add(f3, multiply(sums[8], add(multiply(t4, p), multiply(C, d2), -1)))
    if axis == "X":
        assert not any(f3) and not any(any(f[:n]) for f in (f0, f1, f2))
        return
    if axis == "Z":
        C, D, f1, f2 = D, C, f2, f1
    E = add(A, z)
    sign = 2 if axis == "p" else -2
    K = root(multiply(E, add(add(A, A), add(C, D, -1))), sign)
    ratio = quotient(add(E, E), K, sign)
    rows = (add(f0, multiply(K, f1)), add(f3, multiply(z, multiply(ratio, f2))))
    for l, row in enumerate(rows):
        if axis == "p":
            for k, poly in enumerate(row):
                assert poly.degree() <= 2 * k
                for j, c in enumerate(poly.coeffs()):
                    if c:
                        assert all(
                            a * (j - n - l) + b * (2 * k - j - n) >= g
                            for a, b, g in checks
                        )
        else:
            assert not any(row[:n])


def verify(name, data, n, checks, lower):
    assert all(type(x) is int for x in data)
    terms = list(zip(data, indices(n), strict=True))
    for axis in "XYZp":
        boundary(n, terms, checks, axis)
    counts = at_three(terms)
    w = sum(abs(c) * weight(col) for c, col in terms)
    assert w < lower
    print(name, n, len(terms), counts, int(w) + 1)


def main():
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert data.keys() == CASES.keys()
    for name, spec in CASES.items():
        verify(name, data[name], *spec)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
