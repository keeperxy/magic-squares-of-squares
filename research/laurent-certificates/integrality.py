"""Exact membership in three projected Laurent row spans over Z[1/2]."""

from itertools import product

from patterns import scale


def subtract(row, amount, other):
    for e, value in other.items():
        new = row.get(e, 0) - amount * value
        if new:
            row[e] = new
        else:
            row.pop(e, None)


def insert(basis, row):
    """Euclidean elimination. Each stored row is an integer combination."""
    while row:
        pivot = min(row)
        if pivot not in basis:
            if row[pivot] < 0:
                row = {e: -v for e, v in row.items()}
            basis[pivot] = row
            return
        old = basis[pivot]
        subtract(row, row[pivot] // old[pivot], old)
        if pivot in row:
            # The positive remainder is smaller than the old pivot.
            basis[pivot], row = row, old


def reduces(basis, target):
    """True proves that a power of two times target lies in the span."""
    while target:
        pivot = min(target)
        if pivot not in basis:
            return False
        row = basis[pivot]
        value = row[pivot]
        odd = value // (value & -value)
        if target[pivot] % odd:
            return False
        factor = value // odd
        if factor != 1:
            target = {e: factor * v for e, v in target.items()}
        subtract(target, target[pivot] // value, row)
    return True


def order(e, axis):
    # Larger pole first, then reverse lexicographic order.
    return (-e[axis],) + scale(-1, e)


def translates(equations, radius, axis):
    shifts = product(range(-radius, radius + 1), repeat=3)
    for shift in sorted(shifts, key=lambda e: order(e, axis)):
        for f in equations:
            row = {}
            for e, c in f.items():
                for sign in (1, -1):
                    t = tuple(a + sign * b for a, b in zip(shift, e))
                    if t[axis] > 0:
                        row[order(t, axis)] = sign * c
            yield row


def integral(equations, radius, parity, terms):
    for axis in range(3):
        basis = {}
        for row in translates(equations, radius, axis):
            insert(basis, row)
        target = {}
        for e, c in terms.items():
            if e[axis] > 0:
                target[order(e, axis)] = c
            elif e[axis] < 0:
                target[order(scale(-1, e), axis)] = parity * c
        if not reduces(basis, target):
            return False
    return True
