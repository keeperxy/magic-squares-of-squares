"""Finite two-adic calculations for the signed sine equations."""

from collections import Counter
from fractions import Fraction
from math import gcd

from patterns import orient, scale


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return tuple(a[i]*b[j] - a[j]*b[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def primitive(v):
    divisor = gcd(*v)
    return tuple(t // divisor for t in v)


def valuation(t):
    if not t:
        return float("inf")
    a, b = t.numerator, t.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def linear(f):
    return tuple(sum(c * e[i] for e, c in f.items()) for i in range(3))


def combine(first, second, factor):
    return {e: first.get(e, 0) + factor * second.get(e, 0)
            for e in first.keys() | second.keys()}


def vanishes(f, project):
    """Cancel sines after projecting exponents to a torsion-free quotient."""
    totals = Counter()
    for e, c in f.items():
        v = project(e)
        if any(v):
            totals[orient(v)] += c if v == orient(v) else -c
    return not any(totals.values())


def direct(equations):
    f, g = equations
    a, b = linear(f), linear(g)
    if not any(a) or not any(b):
        return "addition"
    for row in (f, g, combine(f, g, 1), combine(f, g, -1)):
        direction = linear(row)
        if (valuation(gcd(*direction)) < 5
                and vanishes(row, lambda e: cross(e, direction))):
            return "plane"
    normal = cross(a, b)
    if (valuation(gcd(*normal)) < 5
            and all(vanishes(row, lambda e: (dot(e, normal),)) for row in (f, g))):
        return "line"
    return None


def cubic_correction(equations, d):
    """Solve A h = C(d)/6 with h[j] = 0 for an odd entry d[j]."""
    x, y = map(linear, equations)
    j = next(i for i, t in enumerate(d) if t % 2)
    a, b = (i for i in range(3) if i != j)
    det = x[a]*y[b] - x[b]*y[a]
    cx, cy = (sum(c * dot(e, d)**3 for e, c in row.items()) for row in equations)
    h = [0, 0, 0]
    h[a] = Fraction(y[b]*cx - x[b]*cy, 6*det)
    h[b] = Fraction(x[a]*cy - y[a]*cx, 6*det)
    return tuple(h)


def singular_normal(x, y, columns):
    """Replace a dependent linear equation by the divided arcsine relation."""
    a, b = columns[:2]
    i = next(i for i in range(3) if x[i] or y[i])
    u, v = primitive((y[i], -x[i]))
    row = tuple((v-u)*t - (u+v)*s for t, s in zip(a, b))
    return min((cross(x, row), cross(y, row)), key=lambda t: valuation(gcd(*t)))


def height(parity, terms):
    return sum(map(abs, terms.values())) + (abs(sum(terms.values())) if parity == 1 else 0)


def obstruction(columns, equations, parity, terms):
    """Classify a proposed integral witness, or return None on insufficient data."""
    size = height(parity, terms)
    if parity == 1 and size <= 32 and (len(terms) == 1 or
                                      (len(terms) == 2 and sum(terms.values()) == 0)):
        return "equal"
    result = nonzero_multiple(columns, equations, parity, terms)
    if result and size <= result[1]:
        return result[0]
    return None


def nonzero_multiple(columns, equations, parity, terms):
    """Prove nonvanishing and a divisor, before imposing a real height bound."""
    x, y = map(linear, equations)
    normal = cross(x, y)
    singular = not any(normal)
    if singular:
        normal = singular_normal(x, y, columns)
    k = valuation(gcd(*normal))
    if k >= (4 if singular else 5):
        return None
    d = primitive(normal)
    if parity == -1:
        w = valuation(dot(linear(terms), d))
        if w < (4 if singular else 5) - k:
            return ("singular sine" if singular else "sine"), 24 << w
        return None

    w = valuation(sum(c * dot(e, d)**2 for e, c in terms.items()))
    if singular:
        if w < min(4, 5-k, 8-2*k):
            return "singular cosine", 32 << w
        return None
    if w >= min(9, 10-2*k):
        return None
    h = cubic_correction(equations, d)
    correction = sum(c * (2 * dot(e, d) * dot(e, h) - Fraction(dot(e, d)**4, 12))
                     for e, c in terms.items())
    if w < 6 + valuation(correction):
        return "cosine", 32 << w
    return None
