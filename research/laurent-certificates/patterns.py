"""Generate normalized three-row patterns without the historical filter tables."""

from functools import cache
from itertools import combinations, product
from math import gcd


COLUMNS = tuple(a + b for a in ((0, 1), (1, 0)) for b in ((2, 3), (3, 2)))
SIGNS = tuple((1,) + s for s in product((1, -1), repeat=3))


def scale(a, v):
    return tuple(a * x for x in v)


def orient(v):
    return max(v, scale(-1, v))


@cache
def rows(width, anchor=False):
    """The first row can be made nonnegative by column conjugations."""
    result = set()
    for col in range(4):
        for j in range(width):
            if gcd(j, width) != 1:
                continue
            row = tuple(j if i == col else width for i in range(4))
            if anchor:
                result.add(row)
            else:
                for s in SIGNS:
                    result.add(orient(tuple(t * b for t, b in zip(row, s))))
    if width == 1:
        result.update(((1,) * 4,) if anchor else SIGNS)
    return sorted(result)


def coherent(matrix):
    """Use only triples having a row with no zero among the three entries."""
    for cols in combinations(range(4), 3):
        triple = [tuple(row[c] for c in cols) for row in matrix]
        if not any(all(row) for row in triple):
            continue
        for p, q in product((1, -1), repeat=2):
            if all(a*b*p >= 0 and b*c*p*q >= 0 and a*c*q >= 0
                   for a, b, c in triple):
                return True
    return False


def canonical(matrix):
    """Apply column switches and physical swaps, then orient and sort rows."""
    def variants():
        for perm in COLUMNS:
            for signs in SIGNS:
                switched = (orient(tuple(row[j] * b for j, b in zip(perm, signs)))
                            for row in matrix)
                yield tuple(sorted(switched, reverse=True,
                                   key=lambda row: (max(map(abs, row)), row)))
    return max(variants())


def census(widths):
    a, b, c = widths
    if not a >= b >= c >= 1:
        raise ValueError("Widths must be positive and nonincreasing")
    result = set()
    for m in product(rows(a, True), rows(b), rows(c)):
        if b == c and m[1] < m[2]:
            continue
        cols = {orient(v) for v in zip(*m)}
        if (0, 0, 0) in cols or len(cols) != 4 or coherent(m):
            continue
        result.add(canonical(m))
    return sorted(result)


def signed_columns(matrix, signs):
    return tuple(scale(s, col) for s, col in zip(signs, zip(*matrix), strict=True))


def equations(columns):
    a, b, c, d = columns
    return ({a: 1, b: 1, c: -1}, {a: 1, b: -1, d: -1})
