"""Require a nonempty full row, without a separate three-group result."""

from collections import defaultdict
from fractions import Fraction
from itertools import product

from checks import v2
from cover import beta, tangent
from poles import OFFSETS, RAYS, lift


def multiply(left, right):
    result = defaultdict(int)
    for (a, b), c in left.items():
        for (x, y), z in right.items():
            result[a + x, b + y] += c * z
    return {k: v for k, v in result.items() if v}


def weighted(case, n, kind, terms):
    """Expand Z^n times 2P (real) or 2iP (imaginary), dropping constants."""
    b = beta(case)
    dual = {(-u, -v): c for (u, v), c in b.items()}
    out = defaultdict(int)
    for a, y, d, coeff in terms:
        for sign in (-1, 1):
            poly = {(sign * a, sign * y): coeff * sign**kind}
            for _ in range((n - sign * d) // 2):
                poly = multiply(poly, b)
            for _ in range((n + sign * d) // 2):
                poly = multiply(poly, dual)
            for k, v in poly.items():
                out[k] += v
    return {k: v for k, v in out.items() if v}


def check_poles(case, n, kind, terms):
    poly = weighted(case, n, kind, terms)
    for w in RAYS:
        order = 2 if w else int(case[0] not in (1, 7))
        power = lift(case, w)
        totals = defaultdict(Fraction)
        for (a, b), coeff in poly.items():
            top = w * a + b - n * order
            for j in range(top):
                for k, v in power(2 * a, j).items():
                    totals[top - j, k] += coeff * v
        assert not any(totals.values()), (case, w)


def verify_full(records):
    expected = [
        (i, s, t)
        for i, s, t in product(OFFSETS, (1, -1), (1, -1))
        if i != 6 or s == 1
    ]
    assert [tuple(r[0]) for r in records] == expected
    for case, n, kind, terms in records:
        case = tuple(case)
        assert all(type(v) is int for v in [*case, n, kind])
        assert kind in (0, 1) and n in (1, 3)
        for a, b, d, coeff in terms:
            assert all(type(v) is int for v in (a, b, d, coeff))
            assert 0 < d <= n and (n - d) % 2 == 0 and coeff
        check_poles(case, n, kind, terms)
        x, y, z, k = tangent(case)
        leading = sum(v * (a * x + b * y + d * z) ** (2 - kind) for a, b, d, v in terms)
        order = v2(leading)
        if kind == 1:
            assert order < min(5, 5 - k)
            divisor = 2 ** (3 + order)
        else:
            assert order < min(4, 6 - k)
            divisor = 2 ** (5 + order)
        height = sum(abs(v) for a, b, d, v in terms)
        if kind == 0:
            height += abs(sum(v for a, b, d, v in terms))
        assert height < divisor
