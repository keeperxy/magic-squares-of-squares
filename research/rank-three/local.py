"""Additional local obstructions in a three-generator basis."""

from itertools import combinations, product
from math import gcd

from dyadic import (cross, dot, height, linear, nonzero_multiple, obstruction,
                    primitive, singular_normal, valuation, vanishes)
from faces import require
from patterns import equations, signed_columns
from sieve import exclude


def divided_line(rows):
    """Can one linear row be divided by two in the lattice argument?"""
    normal = cross(*map(linear, rows))
    if valuation(gcd(*normal)) != 5:
        return False

    def quotient(e):
        return (dot(e, normal),)

    if not all(vanishes(row, quotient) for row in rows):
        return False
    for row, other in (rows, rows[::-1]):
        # A matched difference is allowed to be even or congruent to
        # the other linear row. Both have sine divisible by 2**(s+1).
        h = linear(other)
        classes = {0: (0, 0, 0)}
        for e in row:
            key = abs(dot(e, normal))
            parity = min(tuple(t % 2 for t in e), tuple((t+u) % 2 for t, u in zip(e, h)))
            if classes.setdefault(key, parity) != parity:
                break
        else:
            if all(t % 2 == 0 for t in linear(row)):
                return True
    return False


def at_three(basis, signs):
    """The line argument at 3 after all possible twists to the identity."""
    for mask in product((0, 1), repeat=3):
        twisted = tuple(s * (-1)**(dot(mask, col) % 2)
                        for s, col in zip(signs, zip(*basis)))
        rows = equations(signed_columns(basis, twisted))
        normal = cross(*map(linear, rows))
        if gcd(*normal) % 9 == 0:
            return False
        if not all(vanishes(row, lambda e: (dot(e, normal),)) for row in rows):
            return False
    return True


def determinant(rows, terms):
    """Exclude a zero sine witness by the largest Smith invariant."""
    a, b = map(linear, rows)
    c = linear(terms)
    normal = cross(a, b)
    minors = (*normal, *cross(b, c), *cross(c, a))
    return valuation(dot(normal, c)) < 5 + valuation(gcd(*minors))


def whole(basis, signs, columns, rows, parity, terms, primes):
    if not primes:
        reason = obstruction(columns, rows, parity, terms)
        if reason:
            return reason
    multiple = nonzero_multiple(columns, rows, parity, terms)
    if multiple:
        label, divisor = multiple
    elif parity == -1 and determinant(rows, terms):
        label, divisor = "determinant", 24
    else:
        raise ValueError("No proof of nonvanishing")
    values = [(t, int(parity == -1), c) for t, c in terms.items()]
    exclude(basis, signs, values, False, primes, divisor, height(parity, terms))
    return label + (" with sieve" if primes else "")


def inconsistent(rows):
    """A nonsingular triple or a pair giving an exact line obstruction."""
    for a, b, c in combinations(rows, 3):
        if determinant((a, b), c):
            return True
    for a, b in combinations(rows, 2):
        normal = cross(linear(a), linear(b))
        if (valuation(gcd(*normal)) < 5
                and all(vanishes(row, lambda e: (dot(e, normal),)) for row in (a, b))):
            return True
    return False


def mixed(basis, signs, rows, values, primes, half, reduced=None):
    x, y = map(linear, rows)
    normal = cross(x, y)
    singular = not any(normal)
    if singular:
        normal = singular_normal(x, y, signed_columns(basis, signs))
    # The divided relation loses one more bit than a linear row.
    k = valuation(gcd(*normal)) + int(singular)
    require(k < 5, "Insufficient precision on the tangent")
    d = primitive(normal)
    # A polynomial supported on even exponents uses whole phases.
    even = half and all(all(x % 2 == 0 for x in e) for e, kind, c in values)
    a = 2 if half and not even else 3
    l = q = total = size = 0
    for e, kind, c in values:
        r = dot(e, d[:len(e)]) // (2 if even else 1)
        if kind == 1:
            l += c*r
        else:
            q += c*r*r
            total += c
        size += abs(c)
    if valuation(l) < min(5-k, 2*a-1, a-1+valuation(q)):
        exponent = a + valuation(l)
    else:
        require(all(kind == 0 for e, kind, c in values) and
                valuation(q) < min(2*a-2, 6-k), "No nonzero leading term")
        exponent = 2*a - 1 + valuation(q)
    exclude(basis, signs, values, half, primes, 1 << exponent, size + abs(total), reduced)
