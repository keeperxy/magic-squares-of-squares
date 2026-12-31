"""Check the Laurent forms and the finite part of the separation proof."""

import json
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path


def coefficients(rows):
    """Expand the orbits of (i,j,k) -> (-i,-j-k,k)."""
    terms = {}
    for j, k, start, row in rows:
        assert k in (0, 1) and type(j) is int and type(start) is int
        for i, c in enumerate(row, start):
            assert (2*j+k, i) >= (0, 0) and type(c) is int
            for index in {(i, j, k), (-i, -j-k, k)}:
                assert index not in terms
                if c:
                    terms[index] = c
    return terms


def real_bound(terms):
    """Use lambda^(2m) < lambda^(2m) + lambda^(-2m)."""
    traces = [2, 6]
    upper = 0
    for (i, j, k), c in terms.items():
        m = (abs(2*i-2*j-k) + abs(2*j+k)) // 2
        while len(traces) <= m:
            traces.append(6*traces[-1] - traces[-2])
        upper += abs(c) * (3**k) * traces[m]
    return upper


@lru_cache(None)
def numerator(j):
    """X coefficients in [Z^j] sqrt(1+(2+6X+2X^2)Z+X^2 Z^2)."""
    result = [Fraction(0)] * (2*j+1)
    half_binomial = Fraction(1)
    for n in range(j+1):
        if 2*n >= j:
            row = [half_binomial * comb(n, j-n)]
            for _ in range(2*n-j):
                expanded = [Fraction(0)] * (len(row)+2)
                for i, c in enumerate(row):
                    for t, multiplier in enumerate((2, 6, 2)):
                        expanded[i+t] += c * multiplier
                row = expanded
            for i, c in enumerate(row, 2*(j-n)):
                result[i] += c
        half_binomial *= Fraction(1-2*n, 2*n+2)
    return result


@lru_cache(None)
def series(i, j):
    """The coefficient of X^i Z^j after division by sqrt(1+X^2)."""
    value = Fraction(0)
    for n, c in enumerate(numerator(j)):
        if i >= n and (i-n) % 2 == 0:
            m = (i-n) // 2
            value += c * Fraction((-1)**m * comb(2*m, m), 4**m)
    return value


def vanishing(terms, lo, hi, order):
    """Test every potentially offending term at either endpoint."""
    i0 = min(i for i, j, k in terms)
    j0 = min(j for i, j, k in terms)
    linear = [(i, j, c) for (i, j, k), c in terms.items() if k]
    count = 0
    for j in range(j0, max(0, (order-1-i0)//lo) + 1):
        for i in range(i0, order-min(j*lo, j*hi)):
            value = terms.get((i, j, 0), 0)
            for h, l, c in linear:
                if i >= h and j >= l:
                    value += c * series(i-h, j-l)
            assert value == 0, (lo, hi, i, j, value)
            count += 1
    return count


def multiply(u, v):
    a, b = u
    c, d = v
    return (a*c+2*b*d) % 5, (a*d+b*c) % 5


@lru_cache(None)
def power(u, n):
    # Every nonzero element of F_25 has order dividing 24.
    if n < 0:
        assert u != (0, 0)
        n %= 24
    value = (1, 0)
    for _ in range(n):
        value = multiply(value, u)
    return value


def reductions():
    units = [(a, b) for a, b in product(range(5), repeat=2) if (a*a-2*b*b) % 5 == 4]
    points = set()
    for u, v, w in product(units, repeat=3):
        if (u[0]**2+v[0]**2-w[0]**2-1) % 5:
            continue
        x = multiply(u, power(v, -1))
        z = power(multiply(x, power(w, 2)), -1)
        h = tuple((a+b) % 5 for a, b in zip(u, power(v, -1)))
        y = multiply(h, power(multiply(x, w), -1))
        points.add((x, z, y))
    return points


def nonzero(terms, point):
    x, z, y = point
    a = b = 0
    for (i, j, k), c in terms.items():
        u, v = multiply(multiply(power(x, i), power(z, j)), power(y, k))
        a += c*u
        b += c*v
    return a % 5 != 0 or b % 5 != 0


def verify():
    bands = json.loads(Path(__file__).with_name("forms.json").read_text())
    points = reductions()
    assert len(points) == 28
    # In the coordinates rho=2r-1, sigma=2s-1, 5s<=6r
    # is equivalent to 5 sigma <= 6 rho + 1.
    reach = Fraction(3)
    for lo, hi, order, forms in bands:
        assert 0 < lo <= reach and lo < hi and order > 0
        terms = [coefficients(rows) for rows in forms]
        assert max(map(real_bound, terms)) < 200_000**order
        counts = [vanishing(f, lo, hi, order) for f in terms]
        assert all(any(nonzero(f, pt) for f in terms) for pt in points)
        reach = max(reach, Fraction(5*hi-1, 6))
        print(f"[{lo},{hi}] L={order}, coefficients checked {counts}, covers rho through {reach}")
    assert reach >= 27


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    verify()
