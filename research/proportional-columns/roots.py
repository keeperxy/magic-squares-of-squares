"""Reconstruct the auxiliary functions for the square-root sign argument."""

from fractions import Fraction
from functools import lru_cache
import json
from math import gcd
from pathlib import Path


def require(condition):
    if not condition:
        raise ArithmeticError("invalid square-root sign certificate")


def add(*polys):
    out = {}
    for p in polys:
        for key, c in p.items():
            out[key] = out.get(key, 0) + c
    return {key: c for key, c in out.items() if c}


def scale(p, a):
    return {key: c * a for key, c in p.items()}


def multiply(p, q, keep=None):
    out = {}
    for (i, j), c in p.items():
        for (k, l), d in q.items():
            key = i + k, j + l
            if keep is not None and not keep(*key):
                continue
            out[key] = out.get(key, 0) + c * d
    return {key: c for key, c in out.items() if c}


def reflect(poly, sign):
    return {(-i, -j): sign * v for (i, j), v in poly.items()}


@lru_cache(maxsize=None)
def series(mode, degree):
    # Polynomials in Z = X^2 and T = Y^2, allowing negative powers of T.
    one = {(0, 0): 1}
    base = {(0, 0): 1, (2, 0): 1}
    cross = {(1, 1): 1, (1, -1): 1}

    def root(numerator, denominator, initial, shift):
        # Solve denominator * E^2 = numerator coefficient by coefficient.
        # Substitute 16Z for Z to keep the arithmetic integral.
        # The new term in Z^j occurs linearly with coefficient 2 * initial.
        require(numerator[0, 0] == initial**2 and denominator[0, 0] == 1)
        coeffs = {(0, 0): initial}
        square = {(0, 0): initial**2}
        for j in range(1, degree + 1):
            row = {}
            for k in range(-j, j + 1):
                old = sum(d * 16**a * square.get((j - a, k - b), 0)
                          for (a, b), d in denominator.items())
                c, remainder = divmod(16**j * numerator.get((j, k), 0) - old, 2 * initial)
                require(remainder == 0)
                if c:
                    row[j, k] = c
            for (a, b), c in row.items():
                for (u, v), d in coeffs.items():
                    if a + u <= degree:
                        key = a + u, b + v
                        square[key] = square.get(key, 0) + 2 * c * d
                for (u, v), d in row.items():
                    if a + u <= degree:
                        key = a + u, b + v
                        square[key] = square.get(key, 0) + c * d
            coeffs.update(row)
        return {(2 * j - shift, 2 * k): Fraction(c, 16**j)
                for (j, k), c in coeffs.items()}

    if mode < 3:
        c, f = [(1, -1), (1, 2), (2, 1)][mode]
        p = add(base, cross, {(1, 0): 2})
        w = add(scale(base, c), scale(cross, f))
        s = add(multiply(w, w), {(2, 0): -4})
        return (root(multiply(p, s), one, c, 3), root(s, one, c, 2), root(p, one, 1, 1))

    p = add(base, cross, {(1, 0): 4})
    q = add(base, scale(cross, -1), {(1, 0): 4})
    r = add(base, scale(cross, -1), {(1, 0): -4})
    return (root(multiply(q, r), one, 1, 2), root(r, p, 1, 0), root(q, p, 1, 0))


def verify(mode, lo, hi, accuracy, certificates):
    a, b = lo.numerator, lo.denominator
    c, d = hi.numerator, hi.denominator
    require(b * c - a * d == 1 and b + d <= 10)
    require(accuracy > 0)
    with_corner = mode < 3
    minimum = 5 * 17 * 41 * 73 if mode < 2 else 73**4
    orders = (0, 1, 2) if with_corner else (0, 2, 2)
    bounds = (1, 2, 2, 4) if with_corner else (1, 8, 8, 8)
    factor = 2 if mode == 2 else 1
    common = [0, 0]
    max_size = 0

    def needed(i, j, k):
        left, right = b * (i - k) + a * j, d * (i - k) + c * j
        return min(left, right) < 0 or left == right == 0

    for sign, terms in certificates:
        require(sign in (-1, 1))
        seed = {(i, j): v for i, j, v in terms}
        main = {**seed, **reflect(seed, sign)}
        require(main == reflect(main, sign))
        require(all(i % 2 == int(with_corner) and j % 2 == 0 for i, j in main))
        width = max(abs(i + j * z) for i, j in main for z in (lo, hi))
        degree = 24
        while 2 * (degree + 1) * (1 - hi) <= width + 3 + 2 * accuracy:
            degree += 8
        pieces = []
        errors = []
        for f, k, symmetry in zip(series(mode, degree), orders, (-sign, -sign, sign)):
            def keep(i, j):
                return min(b * (i - k) + a * j, d * (i - k) + c * j) <= 2 * accuracy

            product = multiply(main, f, keep)
            forced = {(i, j): v for (i, j), v in product.items() if needed(i, j, k)}
            poly = {**forced, **reflect(forced, symmetry)}
            require(poly == reflect(poly, symmetry))
            require(all(v.denominator == 1 for v in poly.values()))
            error = add(poly, scale(product, -1))
            for i, j in error:
                left = b * (i - k) + a * j
                right = d * (i - k) + c * j
                require(min(left, right) >= 0 and left % 2 == right % 2 == 0)
                require(left + right >= 2 * accuracy)
            pieces.append(poly)
            errors.append(error)

        total = sum(weight * sum(map(abs, p.values()))
                    for weight, p in zip(bounds, pieces + [main]))
        require(total < minimum ** (2 * accuracy))
        max_size = max(max_size, total)
        for side, (i, j) in enumerate([(2 * c, -2 * d), (-2 * a, 2 * b)]):
            v0, v1, v2 = [e.get((accuracy * i + k, accuracy * j), 0)
                          for e, k in zip(errors, orders)]
            coefficient = v0 - v1 + (factor if with_corner else -1) * v2
            common[side] = gcd(common[side], coefficient.numerator)

    for g in common:
        require(g > 0)
        for p in (2, 3, 7, 11, 19, 23, 31, 43, 47, 59, 67, 71, 79, 83):
            while g % p == 0:
                g //= p
        require(g == 1)
    print(mode, lo, hi, accuracy, max_size, common)


intervals = [Fraction(x) for x in ("0", "1/4", "1/3", "1/2", "3/5", "2/3", "3/4", "4/5")]
cases = {(mode, a, b) for mode in range(4) for a, b in zip(intervals, intervals[1:])}
with Path(__file__).with_name("roots.jsonl").open(encoding="utf-8") as source:
    for line in source:
        mode, lo, hi, accuracy, certificates = json.loads(line)
        key = mode, Fraction(lo), Fraction(hi)
        cases.remove(key)
        verify(*key, accuracy, certificates)
require(not cases)
