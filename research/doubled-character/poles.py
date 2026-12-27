"""Exact principal parts over Q[z]/(z^d - c) at the three possible poles."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import gcd


# Index the determinant rows in reading order, starting at zero.
OFFSETS = {
    1: (0, 1, 1, 0),
    4: (3, 2, -1, 0),
    5: (-1, 0, 3, 2),
    6: (2, 3, 0, -1),
    7: (0, -1, 2, 3),
}
RAYS = (-1, 0, 1)


@cache
def determinant(index, sigma, tau):
    """Expand (3) after U = sigma X^2, V = tau Y, up to a scalar."""
    ell, m, n, k = OFFSETS[index]
    terms = [
        (4, 0, 2),
        (2, 2, n - ell),
        (2, 1, k - m),
        (2, -1, -k - m),
        (2, -2, -n - ell),
        (0, 1, ell * k - m * n),
    ]
    content = gcd(*(v for a, b, v in terms))
    poly = {}
    for a, b, v in terms:
        coeff = (v // content) * sigma ** ((a // 2) % 2) * tau ** (b % 2)
        poly[a, b] = coeff
        poly[-a, -b] = -coeff
    if index == 6:
        assert sigma == 1
        # Remove X + 1/X. Check the remainder including negative powers.
        quotient = {}
        for a in range(4, -4, -1):
            for b in range(-2, 3):
                if v := poly.get((a, b), 0):
                    quotient[a - 1, b] = v
                    poly[a, b] -= v
                    poly[a - 2, b] = poly.get((a - 2, b), 0) - v
        assert not any(poly.values())
        poly = quotient
    assert all(v == -poly[-a, -b] for (a, b), v in poly.items())
    return poly


def edge(poly, w):
    top = max(w * a + b for a, b in poly)
    (lo, u), (hi, v) = sorted(
        (a, c) for (a, b), c in poly.items() if w * a + b == top
    )
    d = 2 * (hi - lo)
    assert d in (4, 8) and {abs(u), abs(v)} <= {1, 2}
    return top, lo, d, Fraction(-u, v)


@cache
def lift(case, w):
    """Return [t^m] delta^a, where t = 1/Y, delta = L/M^w and delta(0) = z."""
    poly = determinant(*case)
    top, lo, d, c = edge(poly, w)
    lead = poly[lo, top - w * lo]
    # Divide the edge equation by the low monomial.
    # delta^d = c - sum(coeff / high) delta^a t^j over lower terms.
    rhs = [
        (top - w * a - b, 2 * (a - lo), c * v / lead)
        for (a, b), v in poly.items()
        if w * a + b < top
    ]

    def shift(out, source, exponent, factor):
        for i, v in source.items():
            q, r = divmod(i + exponent, d)
            out[r] += factor * v * c**q

    def cross(a, m):
        # Logarithmic differentiation of delta^a. Leave out delta_m for now.
        out = defaultdict(Fraction)
        for j in range(1, m):
            factor = Fraction((a + 1) * j - m, m)
            for i, v in root(j).items():
                shift(out, power(a, m - j), i - 1, v * factor)
        return out

    @cache
    def root(m):
        out = defaultdict(Fraction)
        for j, a, v in rhs:
            if j <= m:
                shift(out, power(a, m - j), 0, v)
        shift(out, cross(d, m), 0, -1)
        # Divide by d z^(d-1).
        result = defaultdict(Fraction)
        shift(result, out, 1 - d, Fraction(1, d))
        return {k: v for k, v in result.items() if v}

    @cache
    def power(a, m):
        if m == 0:
            q, r = divmod(a, d)
            return {r: c**q}
        if a == 0:
            return {}
        out = cross(a, m)
        shift(out, root(m), a - 1, a)
        return {k: v for k, v in out.items() if v}

    return power


def principal_parts(case, w, missing, term):
    """A column of the linear system for pole cancellation in 2P."""
    a, b, kind = term
    degree = w * a + b
    if degree == 0:
        return
    sign = 1 if degree > 0 else -1
    degree *= sign
    power = lift(case, w)
    d, c = edge(determinant(*case), w)[2:]
    # At the selected ray multiply by z^j - i^e.
    factors = [(0, 0)]
    if missing is not None:
        j, e = missing
        factors = [(j, 0), (0, e + 2)]
    for m in range((degree + 1) // 2):
        for i, v in power(sign * a, m).items():
            for j, phase in factors:
                shift, k = divmod(i + j, d)
                unit = (phase - kind * sign) % 4
                value = v * c**shift * (-1 if unit >= 2 else 1)
                yield (degree - 2 * m, k, unit % 2), value


def check_poles(case, target, missing, terms):
    for w in RAYS:
        totals = defaultdict(Fraction)
        factor = missing if w == target else None
        for a, b, kind, v in terms:
            for index, value in principal_parts(case, w, factor, (a, b, kind)):
                totals[index] += v * value
        assert not any(totals.values()), (case, w, target, missing)
