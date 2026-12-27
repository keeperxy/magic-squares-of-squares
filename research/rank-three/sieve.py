"""Exact possible values of an integer witness at inert primes."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import isqrt

from dyadic import dot
from faces import require


@cache
def circle(p):
    require(type(p) is int and p >= 3 and p % 4 == 3 and
            all(p % q for q in range(2, isqrt(p) + 1)), "Expected an inert prime")
    group = {(x, y) for x, y in product(range(p), repeat=2) if (x*x+y*y) % p == 1}
    for a, b in sorted(group):
        x, y = 1, 0
        points = []
        for _ in range(len(group)):
            points.append((x, y))
            x, y = (a*x-b*y) % p, (a*y+b*x) % p
        if set(points) == group and (x, y) == (1, 0):
            return tuple(points)
    raise ValueError("No generator for the finite norm-one group")


def whole_points(basis, signs, p):
    squares = circle(p)[::2]
    n = len(squares)
    # Precompute the last-coordinate shifts. The inner loop enumerates
    # every square of the norm-one group, including the identity.
    last = [tuple(z*r for r in basis[2]) for z in range(n)]
    s, t, u, v = signs
    sine = [y for _, y in squares]
    for i, j in product(range(n), repeat=2):
        a, b, c, d = (i*x + j*y for x, y in zip(*basis[:2]))
        for z, (e, f, g, h) in enumerate(last):
            left = s*sine[(a+e) % n]
            right = t*sine[(b+f) % n]
            if ((left+right-u*sine[(c+g) % n]) % p == 0 and
                    (left-right-v*sine[(d+h) % n]) % p == 0):
                yield (i, j, z)


@cache
def projected_points(basis, signs, p):
    """Admissible pairs of half-phases after eliminating a full third row."""
    squares = circle(p)[::2]
    n = len(squares)
    # A and B have to lie on the same line spanned by a square unit.
    lines = {(x*t % p, y*t % p) for x, y in squares for t in range(p)}
    columns = tuple((x*z, y*z, s*z) for (x, y, z), s in zip(zip(*basis), signs))
    result = []
    for u, v in product(range(n), repeat=2):
        terms = [(s*x, s*y) for a, b, s in columns for x, y in (squares[(a*u+b*v) % n],)]
        (x, y), (t, w), (r, h), (f, g) = terms
        a, b = (x+t-r) % p, (y+w-h) % p
        c, d = (x-t-f) % p, (y-w-g) % p
        if (a, b) in lines and (c, d) in lines and (a*d-b*c) % p == 0:
            result.extend(product((u, u+n), (v, v+n)))
    return result


@cache
def triples(basis, signs, p):
    return tuple(whole_points(basis, signs, p))


def lifted_points(basis, signs, p):
    """Both square roots of each coordinate of every admissible triple."""
    n = len(circle(p)) // 2
    for i, j, k in triples(basis, signs, p):
        yield from product((i, i+n), (j, j+n), (k, k+n))


def vanishes(h, point, table, p):
    """Evaluate the reduced equation in the squares of the two half-phases."""
    parts = [(table[2*dot(e, point) % len(table)], c) for e, c in h.items()]
    return all(sum(pair[j]*c for pair, c in parts) % p == 0 for j in (0, 1))


def allowed(basis, signs, terms, p, half, reduced=None):
    table = circle(p)
    if half and len(terms[0][0]) == 2:
        points = projected_points(basis, signs, p)
        if reduced:
            points = (t for t in points if vanishes(reduced, t, table, p))
    elif half:
        points = lifted_points(basis, signs, p)
    else:
        points = triples(basis, signs, p)
        table = table[::2]
    n = len(table)
    return {sum(c * (table[dot(e, t) % n][kind] - (1-kind)) for e, kind, c in terms) % p
            for t in points}


def exclude(basis, signs, terms, half, primes, divisor, height, reduced=None):
    """Sieve every nonzero multiple of divisor strictly between -height and height."""
    limit = (height-1) // divisor
    if not limit:
        require(not primes, "Sieve primes supplied despite the height bound")
        return
    filters = []
    for p in primes:
        residues = allowed(basis, signs, terms, p, half, reduced)
        possible = {k for k in range(p) if k*divisor % p in residues}
        if len(possible) < p:
            filters.append((p, possible))
    require(filters, "No effective sieve prime")
    filters.sort(key=lambda pair: Fraction(len(pair[1]), pair[0]))
    prime, first = filters[0]
    rest = filters[1:]
    for residue in first:
        start = -limit + (residue+limit) % prime
        for k in range(start, limit+1, prime):
            if k and all(k % p in values for p, values in rest):
                raise ValueError(f"Possible nonzero integer value {divisor*k}")
