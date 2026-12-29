"""Marker matrices for three strictly intermediate rows and exact height cuts."""

from functools import cache
from itertools import combinations, permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[1:1] = [str(HERE.parent / folder) for folder in
                 ("laurent-certificates", "width-six", "rank-three")]

from census import contradiction, triple_bounds
from models import edge_bounds
from patterns import SIGNS, census as generate, orient


def require(condition):
    if not condition:
        raise ArithmeticError("Invalid repeated-direction certificate")


def signs(row):
    return tuple(1 if x > 0 else -1 for x in row)


def omitted(row):
    return next(j for j, x in enumerate(row) if abs(x) == 1)


def ordered(matrix):
    for order in permutations(range(4)):
        for switch in SIGNS:
            strict = False
            for row in matrix:
                a = [row[j] * switch[j] for j in order]
                if a[0] > a[-1]:
                    a = [-v for v in a]
                if a != sorted(a):
                    break
                strict |= len(set(a)) == 3
            else:
                if strict:
                    return True
    return False


@cache
def inequalities(matrix):
    """Use one column each for the m and n powers of a group base."""
    rows = []
    for row in matrix:
        f = signs(row)
        rows.extend((f, tuple(v - s for v, s in zip(row, f))))
    result = [*triple_bounds(rows), *edge_bounds(rows)]
    for i, row in enumerate(matrix):
        slot = omitted(row)
        for j, k in combinations(range(4), 2):
            if slot in (j, k) or (slot >= 2 and k >= 2):
                continue
            sign = 1 if row[j] * row[k] > 0 else -1
            powers = [-abs(r[j] - sign*r[k]) for r in rows]
            require(powers[2*i:2*i+2] == [0, 0])
            powers[2*i + 1] = 2
            result.append((tuple(powers), 1, 1))
    return result


@cache
def matrices():
    # The markers 2 and 1 retain equality, order and signs for all m,n > 0.
    all_rows = generate((2, 2, 2))
    repeated = [a for a in all_rows if len({orient(c) for c in zip(*map(signs, a))}) < 4]
    unordered = [a for a in repeated if not ordered(a)]
    left = [a for a in unordered if not contradiction(inequalities(a), limited=True)]
    require(list(map(len, (all_rows, repeated, unordered, left))) == [130, 110, 80, 56])
    return left


# An open sector is bounded by two adjacent primitive rays (m,n).
# Its mediant gives the ray separating the two smaller sectors.
RAYS = {"Z": ((0, 1), (1, 0))}
SPLITS = {"Z": "LEH", "H": "BFD"}
for parent, (left, point, right) in SPLITS.items():
    u, v = RAYS[parent]
    w = (u[0]+v[0], u[1]+v[1])
    RAYS[left], RAYS[point], RAYS[right] = (u, w), (w,), (w, v)


def excluded(matrix, sectors):
    def specialize(powers):
        return tuple(a * powers[2*i] + b * powers[2*i+1]
                     for i, sector in enumerate(sectors) for a, b in RAYS[sector])

    return contradiction([(specialize(powers), num, den)
                          for powers, num, den in inequalities(matrix)], limited=True)
