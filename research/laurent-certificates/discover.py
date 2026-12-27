#!/usr/bin/env python3
"""Find short integral expressions. Only verify.py is needed to check them."""

import argparse
from itertools import product
import json
from math import lcm

try:
    from gmpy2 import mpq as Rational
except ImportError:
    from fractions import Fraction as Rational

from dyadic import direct, height, obstruction
from integrality import integral, order, subtract, translates
from patterns import census, equations, scale, signed_columns, SIGNS


class Span:
    """Sparse rational elimination with optional input coordinates."""

    def __init__(self):
        self.rows = {}

    def add(self, row, coords=None):
        """Return True on dependence, leaving its coefficients in coords."""
        while row:
            pivot = min(row)
            value = row[pivot]
            if pivot not in self.rows:
                if value != 1:
                    for part in (row, coords):
                        if part:
                            for key in part:
                                part[key] /= value
                self.rows[pivot] = row, coords
                return False
            other, history = self.rows[pivot]
            subtract(row, value, other)
            if coords is not None:
                subtract(coords, value, history)
        return True

    def back_substitute(self):
        for pivot in sorted(self.rows, reverse=True):
            row, _ = self.rows[pivot]
            for key in list(row):
                if key != pivot and key in self.rows:
                    subtract(row, row[key], self.rows[key][0])

    def residual(self, key):
        if key not in self.rows:
            return {key: Rational(1)}
        return {k: -v for k, v in self.rows[key][0].items() if k != key}


def quotient(rows, radius, axis):
    """Residual coordinates modulo the projected translates on one side."""
    span = Span()
    for row in translates(rows, radius, axis):
        span.add({key: Rational(value) for key, value in row.items()})
    span.back_substitute()
    return span


def short_order(e):
    return sum(map(abs, e)), max(map(abs, e)), e


def candidates(widths, radius, projections, parity):
    """The dependencies of the combined residual map pass the rational test."""
    span = Span()
    box = product(*(range(-n-radius, n+radius+1) for n in widths))
    points = sorted((e for e in box if e > (0, 0, 0)), key=short_order)
    for e in points:
        row = {}
        for i, face in enumerate(projections):
            if not e[i]:
                continue
            key = order(e if e[i] > 0 else scale(-1, e), i)
            sign = 1 if e[i] > 0 else parity
            for k, c in face.residual(key).items():
                row[i, k] = sign*c
        coeff = {e: Rational(1)}
        if span.add(row, coeff):
            multiple = lcm(*(int(t.denominator) for t in coeff.values()))
            yield {t: int(c*multiple) for t, c in coeff.items()}


def discover(widths, matrix, signs, limit):
    columns = signed_columns(matrix, signs)
    rows = equations(columns)
    if direct(rows):
        return []
    for radius in range(1, limit + 1):
        faces = [quotient(rows, radius, i) for i in range(3)]
        for parity in (1, -1):
            shortlist = []
            for terms in candidates(widths, radius, faces, parity):
                reason = obstruction(columns, rows, parity, terms)
                if reason:
                    key = (reason != "equal", len(terms), height(parity, terms))
                    shortlist.append((key, terms))
            for _, terms in sorted(shortlist, key=lambda pair: pair[0]):
                if integral(rows, radius, parity, terms):
                    return [radius, parity, *[list(e) + [c] for e, c in sorted(terms.items())]]
    raise ValueError(f"No certificate found for {matrix}, signs {signs}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--widths", nargs=3, type=int, default=(2, 1, 1))
    parser.add_argument("--radius", type=int, default=3)
    args = parser.parse_args()
    widths = tuple(args.widths)
    for m in census(widths):
        proofs = [discover(widths, m, s, args.radius) for s in SIGNS]
        print(json.dumps([m, proofs], separators=(",", ":")), flush=True)


if __name__ == "__main__":
    main()
