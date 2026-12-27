"""Verify the three corner exceptions theorem. See README.md."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

RESEARCH = Path(__file__).resolve().parents[1]
sys.path[1:1] = [str(RESEARCH / d) for d in
                 ("global-gaussian", "laurent-certificates", "width-six")]

from census import contradiction, triple_bounds
from patterns import COLUMNS, coherent, orient, rows
from midpoint import SWITCHES, require
from mixed import H, covered, low_reduction, project, signed_jets
from sections import orbits, terms
from split_sections import split_basis


def canonical(matrix):
    """Choose either wide row as the positive row and allow the two slot swaps."""
    def variants():
        for i in (0, 1):
            signs = [1 if t > 0 else -1 for t in matrix[i]]
            for perm in COLUMNS:
                yield tuple(orient(tuple(signs[j]*matrix[u][j] for j in perm))
                            for u in (i, 1-i, 2))
    return max(variants())


def matrices():
    def corners(width, anchor=False):
        return [r for r in rows(width, anchor) if min(map(abs, r[:2])) < width]

    return sorted({canonical(m)
                   for m in product(corners(2, True), corners(2), corners(1))
                   if len(set(zip(*m))) == 4 and not coherent(m)})


def endpoints(matrix):
    # For each of the first two primes split p^k into p^m and p^(k-m).
    for r in matrix[:2]:
        yield tuple(1 if a > 0 else -1 for a in r)
        yield tuple(a//2 if abs(a) == 2 else 0 for a in r)
    yield matrix[2]


def comparisons(a):
    for i, row in enumerate(a):
        if 0 not in row:
            continue
        for j, k in combinations([u for u in range(4) if row[u]], 2):
            sign = row[j]*row[k]
            v = tuple(2 if t == i else -abs(r[j]-sign*r[k])
                      for t, r in enumerate(a))
            yield v, 1, 1


def remaining():
    for m in matrices():
        a = tuple(endpoints(m))
        if not contradiction([*triple_bounds(a), *comparisons(a)], limited=True):
            yield m


def prove():
    active = list(remaining())
    print(len(matrices()), "patterns,", len(active), "after inequalities", flush=True)
    require(len(matrices()) == 19 and len(active) == 7)
    H.precision(18, 18)
    d = 8
    totals = Counter()
    for matrix in active:
        a = tuple(sorted(endpoints(matrix)))
        count = 0
        for rep, signs in orbits(a).items():
            U = split_basis(a, rep, d)
            W = H.weighted([(t, 0) for t in terms(d)], U)
            gram = W*W.transpose()
            for s, z, jets in signed_jets(project(U, d), signs):
                Q, records = H.bounded(W, gram, jets, reduction=low_reduction)
                result = covered(records, Q, U, d, s, z)
                if not result:
                    raise ArithmeticError((matrix, rep, s, z))
                totals[result] += 1
                count += 1
        print(matrix, count, "signed branches", flush=True)
        require(count == len(SWITCHES)*4**3)
    print("Certificates by depth and method", sorted(totals.items()))
    print("Verified", sum(totals.values()), "branches")


if __name__ == "__main__":
    prove()
