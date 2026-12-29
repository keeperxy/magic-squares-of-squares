"""Finite part of the balanced-prime exclusion. See README.md."""

import argparse
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from pathlib import Path
import sys

from flint import fmpz_mat
import numpy as np

RESEARCH = Path(__file__).resolve().parents[1]
sys.path[1:1] = [str(RESEARCH / name) for name in ("global-gaussian", "rank-three")]

from models import edge_bounds
from census import contradiction, triple_bounds
from patterns import census
from half_diagonals import monomial
from midpoint import MULT, require
from mixed import D, H, low_reduction, project, signed_jets, table
from sections import orbits, terms, twist
from split_sections import split_basis


def endpoints(matrix):
    for row in matrix[:2]:
        yield tuple(1 if x > 0 else -1 for x in row)
        yield tuple(x//2 if abs(x) == 2 else 0 for x in row)
    yield matrix[2]


def comparisons(rows):
    for i, row in enumerate(rows):
        if 0 not in row:
            continue
        mult = MULT[row.index(0)]
        for j, k in combinations(range(4), 2):
            if not mult[j] or abs(mult[j]) != abs(mult[k]):
                continue
            sign = row[j]*row[k]
            yield tuple(4 if u == i else -abs(r[j]-sign*r[k])
                        for u, r in enumerate(rows)), 2, 1


def remaining():
    patterns = [m for m in census((2, 2, 1)) if 0 in m[2]]
    require(len(patterns) == 162)
    for m in patterns:
        rows = tuple(endpoints(m))
        if all(r.index(0) < 2 for r in rows if 0 in r):
            continue  # Three corners, by intermediate-roots.
        bounds = [*triple_bounds(rows), *comparisons(rows), *edge_bounds(rows)]
        if not contradiction(bounds, limited=True):
            yield m


# Search parameters (degree, number of rows, shift, depth), by census index.
GROUPS = {
    (8, 20, 16, 18): (8, 11, 12, 13, 14, 19, 20, 24, 45, 49),
    (8, 33, 16, 18): (44,),
    (10, 25, 18, 20): (0, 4, 6, 7, 15, 16, 21, 22, 26, 27, 30, 33, 34, 37, 43, 51),
    (10, 40, 18, 20): (36, 42, 48),
    (12, 32, 22, 22): (1, 2, 3, 5, 10, 18, 28, 29, 31, 32, 35, 38, 39),
    (14, 36, 24, 24): (9, 17, 23, 25, 46, 47, 50),
    (14, 48, 30, 24): (40, 41),
}


@cache
def restriction(degree, line, order):
    """Coefficient of a transverse variable, in the squarefree radical basis."""
    a, b = line
    basis = terms(degree)
    rows = defaultdict(lambda: [0]*len(basis))
    for i, (J, r, s) in enumerate(basis):
        if not a:
            # Exchange the corners. The last offset changes sign.
            J = (J[1], J[0], J[2], (0, 2, 1, 3)[J[3]])
            r, s = s, r
        mask, poly = monomial((J, r, s), b if a else 0)
        for t, x in enumerate(poly[order].coeffs()):
            if x:
                rows[mask, t][i] = x
        if not order and not r+s:
            rows[0, 0][i] -= 1
    return fmpz_mat(list(rows.values())).transpose()


def divide(f, line):
    """Use U = c V, swapping the variables first for the direction (1, ±2)."""
    a, b = line
    if abs(b) <= 1:
        return D.quotient(f, line)
    rev = D.quotient({(j, i): x for (i, j), x in f.items()}, (b, a))
    return {(j, i): x for (i, j), x in rev.items()}


def cover(records, Q, U, degree, s, z, scales):
    linear = [(f.get((1, 0), 0), f.get((0, 1), 0)) for _, f, _, _ in records]
    minor = min((D.valuation(x*v-y*u) for (x, y), (u, v) in combinations(linear, 2)),
                default=D.DEPTH)
    div = {}
    if minor >= D.DEPTH:
        R = twist(U, s, z, degree)
        h, k = scales
        for a, b in D.FORMS:
            line = (a << k, b << h) if a*b and h != k else (a, b)
            live = set(range(len(records)))
            for n in range(3):
                A = (Q*(R*restriction(degree, (a, b), n))).tolist()
                live = {i for i in live if not any(A[records[i][2]])}
                if not live:
                    break
                for i in live:
                    div[i] = divide(div.get(i, records[i][1]), line)
    return D.lift(records, minor, div, limit=4096)


def verify(matrix, degree, take):
    rows = tuple(endpoints(matrix))
    omissions = [r.index(0) for r in rows if 0 in r]
    corners = {j for j in omissions if j < 2}
    scales = tuple(int(not corners or corners == {j}) for j in (0, 1))
    shifts = np.array([scales[0]*i+scales[1]*j for i, j in D.EXP], dtype=np.uint64)
    stats = Counter()
    for rep, signs in orbits(rows).items():
        basis = split_basis(rows, rep, degree)
        U = fmpz_mat(basis.tolist()[:take])
        W = H.weighted([(t, 0) for t in terms(degree)], U)
        gram = W*W.transpose()
        for s, z, jets in signed_jets(project(U, degree), signs):
            jets = (jets << shifts) & H.MASK
            Q, records = H.bounded(W, gram, jets, reduction=low_reduction)
            status = cover(records, Q, U, degree, s, z, scales)
            if not status:
                raise ArithmeticError((matrix, rep, s, z))
            stats[status] += 1
    require(sum(stats.values()) == 8*2**(3+sum(j < 2 for j in omissions)))
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", type=int, nargs="+", help="check only these census indices")
    only = parser.parse_args().only
    active = list(remaining())
    require(len(active) == 52)
    indices = sorted(i for group in GROUPS.values() for i in group)
    require(indices == list(range(len(active))))
    require(not only or set(only) <= set(indices))
    totals = Counter()
    failures = []
    for (degree, take, shift, depth), group in GROUPS.items():
        H.precision(shift, depth)
        table.cache_clear()
        for i in group:
            if only and i not in only:
                continue
            print("Checking", i, active[i], flush=True)
            try:
                result = verify(active[i], degree, take)
            except ArithmeticError as exc:
                print("Unresolved", i, exc, flush=True)
                failures.append(i)
                continue
            totals.update(result)
            print("Verified", i, sum(result.values()), "branches, maximum depth",
                  max(h for h, kind in result), flush=True)
    print("Certificates by depth and method", sorted(totals.items()))
    if failures:
        raise ArithmeticError(("Unresolved patterns", failures))
    if not only:
        require(sum(totals.values()) == 8000)
    print("Verified", sum(totals.values()), "branches")


if __name__ == "__main__":
    main()
