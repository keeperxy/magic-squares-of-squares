"""Census of rank-three systems with at least one intermediate row."""

from itertools import combinations, groupby, product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[1:1] = [str(HERE.parent / folder) for folder in ("laurent-certificates", "width-six")]

from census import contradiction, local_data, local_filter, triple_bounds
from dyadic import cross, dot, primitive
from patterns import SIGNS, canonical, coherent, orient, rows


SHAPES = ((3, 1, 1), (2, 2, 1), (4, 1, 1),
          (2, 1, 1, 1), (3, 1, 1, 1), (2, 2, 1, 1), (2, 1, 1, 1, 1))
SEVEN = ((5, 1, 1), (4, 2, 1), (3, 3, 1), (3, 2, 2),
         (4, 1, 1, 1), (3, 2, 1, 1), (2, 2, 2, 1),
         (3, 1, 1, 1, 1), (2, 2, 1, 1, 1), (2, 1, 1, 1, 1, 1))
EIGHT = ((6, 1, 1), (5, 2, 1), (4, 3, 1), (4, 2, 2), (3, 3, 2),
         (5, 1, 1, 1), (4, 2, 1, 1), (3, 3, 1, 1), (3, 2, 2, 1), (2, 2, 2, 2),
         (4, 1, 1, 1, 1), (3, 2, 1, 1, 1), (2, 2, 2, 1, 1),
         (3, 1, 1, 1, 1, 1), (2, 2, 1, 1, 1, 1), (2, 1, 1, 1, 1, 1, 1))
SHAPES += SEVEN + EIGHT
MAX_TOTAL = 8
IDENTITY = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def path(shape):
    return HERE / "data" / ("-".join(map(str, shape)) + ".jsonl")


def drop(row, j):
    return row[:j] + row[j+1:]


def det(a, b, c):
    return dot(a, cross(b, c))


def relation(matrix):
    """Primitive kernel generator in rank three, None for all other ranks."""
    for basis in combinations(matrix, 3):
        v = tuple((-1)**j * det(*(drop(row, j) for row in basis)) for j in range(4))
        if any(v):
            if all(dot(row, v) == 0 for row in matrix):
                return orient(primitive(v))
            return None
    return None


def coordinates(matrix, basis):
    """Solve matrix = C basis in integers, checking all four columns."""
    if len(basis) != 3 or any(len(row) != 4 or any(type(x) is not int for x in row)
                              for row in basis):
        raise ValueError("Expected three integer rows of length four")
    normal = relation(basis)
    if not normal:
        raise ValueError("Dependent rows")
    j = next(i for i, t in enumerate(normal) if t)
    a, b, c = (drop(row, j) for row in basis)
    divisor = det(a, b, c)
    result = []
    for row in matrix:
        t = drop(row, j)
        numerators = (det(t, b, c), det(a, t, c), det(a, b, t))
        v = tuple(x // divisor for x in numerators)
        if tuple(dot(v, col) for col in zip(*basis)) != row:
            raise ValueError("Nonintegral or incorrect change of variables")
        result.append(v)
    return tuple(result)


def matrices(shape):
    """Use one nonnegative wide row and unordered sets of other equal widths."""
    if shape not in SHAPES:
        raise ValueError("Unexpected width list")
    groups = [combinations(rows(w), len(list(group))) for w, group in groupby(shape[1:])]
    result = set()
    for first, *blocks in product(rows(shape[0], True), *groups):
        other = sum(blocks, ())
        if first in other:
            continue
        matrix = (first,) + other
        # The anchor has no zero, so distinct columns cannot be opposites.
        if len(set(zip(*matrix))) != 4:
            continue
        if not relation(matrix):
            if len(shape) == 3 and not coherent(matrix):
                raise ValueError("An unaccounted lower-rank triple survived")
            continue
        if not coherent(matrix):
            result.add(canonical(matrix))
    return sorted(result)


def edge_bounds(matrix):
    """Use 97 A^2 < 9 B^2 for either corner and each exceptional edge."""
    for i, row in enumerate(matrix):
        width = max(map(abs, row))
        for o in (2, 3):
            gap = width - abs(row[o])
            if not gap:
                continue
            edge = 5-o
            for u in (0, 1):
                sign = 1 if row[u]*row[edge] > 0 else -1
                powers = tuple(2*gap if j == i else -2*abs(t[edge]-sign*t[u])
                               for j, t in enumerate(matrix))
                yield powers, 9, 97


def remaining(shape, counts):
    # The dense lists beginning at (3,2,2,1) are expensive to eliminate.
    limited = shape in EIGHT and (len(shape) > 4 or
                                  (len(shape) == 4 and shape[1] == 2 and shape[2] == 2))
    for matrix in matrices(shape):
        counts["matrices"] += 1
        extra = tuple(edge_bounds(matrix)) if sum(shape) >= 7 else ()
        if contradiction([*triple_bounds(matrix), *extra], limited=limited):
            counts["unsigned"] += 8
            continue
        data = tuple(local_data(matrix))
        for signs in SIGNS:
            reason, local = local_filter(matrix, signs, data)
            if reason:
                counts[reason] += 1
            elif contradiction([*triple_bounds(matrix, signs), *local, *extra], limited=limited):
                counts["signed"] += 1
            else:
                counts["remaining"] += 1
                yield matrix, signs
