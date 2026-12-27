"""Bounds and possible integer values of the Laurent witnesses."""

from functools import lru_cache
from itertools import product
from math import lcm

from families import phases
from census import RELATIONS, TRIPLES
from dyadic import dot, height
from faces import require
from sieve import circle


def edge(row):
    return min(map(abs, row[2:])) < max(map(abs, row))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


@lru_cache(maxsize=1)
def at_two(matrix, signs):
    basis = phases(matrix)
    linear = [tuple(sum(x*y*z for x, y, z in zip(row, signs, coeffs, strict=True))
                    for row in basis) for coeffs in ((1, 1, -1, 0), (1, -1, 0, -1))]
    even = tuple(map(edge, matrix))
    steps = (even[0], *even)
    points = [(0, 0, 0, 0)]
    for bit in (1, 2, 4, 8, 16):
        moves = tuple(product(*((0,) if bit == 1 and flag else (0, bit) for flag in steps)))
        candidates = (add(v, move) for v in points for move in moves)
        points = [w for w in candidates if all(dot(row, w) % (2*bit) == 0 for row in linear)]
    return points


def dyadic_classes(matrix, signs, terms, parity):
    """Sine divided by 8 or centered cosine divided by 32, modulo 32."""
    points = at_two(matrix, signs)
    if parity == -1:
        linear = tuple(sum(c*t[i] for t, c in terms.items()) for i in range(4))
        return {dot(linear, w) % 32 for w in points}
    # For q = dot(term, w), (cos - 1)/32 = -q^2 - 16*q^4 mod 32.
    # Since 16*q^4 = 16*q^2 mod 32, the visible part is quadratic.
    pairs = [(i, j) for i in range(4) for j in range(i, 4)]
    coeffs = [(-17 if i == j else -34) * sum(c*t[i]*t[j] for t, c in terms.items())
              for i, j in pairs]
    return {sum(c*w[i]*w[j] for (i, j), c in zip(pairs, coeffs)) % 32 for w in points}


@lru_cache(maxsize=16)
def inert_points(matrix, signs, p):
    """Enumerate square phases T,B,Y,Z satisfying the two offset equations."""
    squares = circle(p)[::2]
    n = len(squares)
    sine = [y for _, y in squares]
    angles = [[] for _ in range(p)]
    for k, v in enumerate(sine):
        angles[v].append(k)
    first, f, b = matrix
    o = first.index(1)
    i, j, l = TRIPLES[o]
    # One relation uses only the three ordinary offsets. The other
    # determines the exceptional offset with coefficient plus or minus one.
    a = RELATIONS[o]
    r = (1, -1, 0, -1) if o == 3 else (1, 1, -1, 0)
    result = []
    for y, z in product(range(n), repeat=2):
        u = [(y*v+z*w) % n for v, w in zip(f, b)]
        for t in range(n):
            x1 = signs[i]*sine[(t+u[i]) % n]
            x2 = signs[j]*sine[(t+u[j]) % n]
            x3 = signs[l]*sine[(t+u[l]) % n]
            if (a[i]*x1+a[j]*x2+a[l]*x3) % p:
                continue
            value = -signs[o]*r[o]*(r[i]*x1+r[j]*x2+r[l]*x3)
            for k in angles[value % p]:
                result.append((t, (t+u[o]-k) % n, y, z))
    return result


def possible(matrix, signs, parity, terms, primes):
    radius = height(parity, terms)
    unit = 24 if parity == -1 else 32
    if radius <= unit:
        require(not primes, "Sieve primes supplied despite a decisive height bound")
        return [0]
    classes = dyadic_classes(matrix, signs, terms, parity)
    scale = 8 if parity == -1 else 32
    values = [j for j in range(-((radius-1)//unit)*unit, radius, unit)
              if (j//scale) % 32 in classes]
    for p in primes:
        points = inert_points(matrix, signs, p)
        table = [(y if parity == -1 else x-1) for x, y in circle(p)[::2]]
        residues = {sum(c*table[dot(t, v) % len(table)] for t, c in terms.items()) % p
                    for v in points}
        values = [j for j in values if j % p in residues]
    require(0 in values, "Lost the identity phases")
    return values


def determinant(matrix):
    """Exact elimination, including the sign of each row exchange."""
    from fractions import Fraction

    rows = [list(map(Fraction, row)) for row in matrix]
    result = Fraction(1)
    for i, row in enumerate(rows):
        if not row[i]:
            pivot = next((j for j in range(i+1, len(rows)) if rows[j][i]), None)
            if pivot is None:
                return Fraction(0)
            rows[i], rows[pivot] = rows[pivot], row
            row = rows[i]
            result = -result
        result *= row[i]
        for other in rows[i+1:]:
            if other[i]:
                ratio = other[i] / row[i]
                for k in range(i, len(row)):
                    other[k] -= ratio * row[k]
    return result


def necessary_multiple(face, residue, values, parity, index):
    """An integer divisible by the square of every prime in this group."""
    require(residue, "Missing local obstruction")
    if len(residue) == 1 and values == [0]:
        coefficient, = residue.values()
        return abs(coefficient.numerator)
    require(index == 0, "A quotient determinant needs the first pole")
    a = face.multiplication(residue)
    if parity == -1:
        a = [[dot(row, col) for col in zip(*a)] for row in a]
        shifts = {4*j*j for j in values}
    else:
        shifts = {-2*j for j in values}
    bound = 1
    for shift in shifts:
        matrix = [[v + (shift if i == j else 0) for j, v in enumerate(row)]
                  for i, row in enumerate(a)]
        bound = lcm(bound, determinant(matrix).numerator)
    return bound
