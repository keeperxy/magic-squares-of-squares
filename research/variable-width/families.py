"""Signed systems of three groups with one width left as an indeterminate."""

from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(1, str(HERE.parent / "rank-three"))

from models import edge_bounds, relation
from census import contradiction, local_data, local_filter, triple_bounds
from patterns import COLUMNS, SIGNS, coherent, orient, rows


def canonical(matrix):
    # The first row is positive. Only physical permutations and
    # orientations of the other generators remain to be chosen.
    return max(tuple(orient(tuple(row[j] for j in cols)) for row in matrix)
               for cols in COLUMNS)


def matrices(h, l):
    """The first row records the order of its entries, not their magnitudes."""
    patterns = set()
    for matrix in product(rows(2, True), rows(h), rows(l)):
        if len(set(zip(*matrix))) < 4 or coherent(matrix):
            continue
        if h == l:
            if matrix[1] == matrix[2]:
                continue  # Rank at most two.
            swapped = matrix[0], matrix[2], matrix[1]
            patterns.add(max(canonical(matrix), canonical(swapped)))
        else:
            patterns.add(canonical(matrix))
    return sorted(patterns)


def auxiliary(matrix):
    """Write k=m+n and relax P^m and P^n to two height variables."""
    first, f, b = matrix
    return ((1, 1, 1, 1), tuple(x - 1 for x in first), f, b)


def phases(matrix):
    """Monomials in T=X^k, B=X^n, Y and Z."""
    first, f, b = matrix
    return ((1, 1, 1, 1), tuple(x - 2 for x in first), f, b)


def full(matrix):
    return all(abs(t) == 1 for t in matrix[2])


def flat(matrix):
    """The three ordinary columns at P have dependent differences."""
    x, y, z = matrix
    i, j, k = (u for u in range(4) if x[u] == 2)
    return (y[j]-y[i])*(z[k]-z[i]) == (y[k]-y[i])*(z[j]-z[i])


def remaining(h, l, stats):
    for matrix in matrices(h, l):
        stats["patterns"] += 1
        a = auxiliary(matrix)
        extra = tuple(edge_bounds(a))
        if contradiction([*triple_bounds(a), *extra], limited=True):
            stats["unsigned"] += 8
            continue
        # The two powers of P have the same prime support. Skip any
        # nonzero formal difference that might specialize to zero.
        data = []
        for record in local_data(a):
            d = record[-1]
            if d[0] * d[1] < 0 and not any(d[2:]):
                continue
            data.append(record)
        for s in SIGNS:
            reason, local = local_filter(a, s, data)
            if reason:
                stats[reason] += 1
            elif contradiction([*triple_bounds(a, s), *local, *extra], limited=True):
                stats["signed"] += 1
            elif flat(matrix):
                # The relation is checked on all four formal rows.
                power = relation(phases(matrix))
                if not power or sorted(map(abs, power)) != [0, 1, 3, 4]:
                    raise ValueError("A new multiplicative relation needs a proof")
                stats["unequal"] += 1
            else:
                stats["wide" if l > 1 else "full" if full(matrix) else "zero"] += 1
                yield matrix, s
