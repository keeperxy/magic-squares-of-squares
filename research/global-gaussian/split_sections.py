"""Smaller kernel calculations for several full rows.

Each full-row constraint uses only one squarefree mask and one parity
of the number of y factors. Solve those blocks separately before
imposing the remaining constraints. See two-full.md.
"""

from collections import defaultdict
from functools import cache
from math import gcd, lcm, prod

from flint import fmpz_mat

from midpoint import COLUMNS, require
from sections import ONES, integer_kernel, principal_parts, terms


@cache
def sparse(omitted, degree):
    """Use one reference row and retain only nonzero entries."""
    row = tuple(-int(j != omitted) for j in COLUMNS)
    values = []
    for eq in principal_parts(row,ONES,degree).values():
        d = lcm(*(x.denominator for x in eq.values()))
        v = {i: int(d*x) for i,x in eq.items()}
        g = gcd(*v.values())
        values.append({i:x//g for i,x in v.items() if x})
    return values


def changes(row, branch, degree):
    """Signs of x and y relative to the reference expansion."""
    return [prod((branch[j] if bit in (1,2) else 1) *
                 ((-row[j] or 1) if bit & 2 else 1)
                 for j, bit in enumerate(J))
            for J, a, b in terms(degree)]


def group(J):
    return tuple(bit in (1,2) for bit in J), sum(bit >> 1 for bit in J) % 2


@cache
def full_basis(rows, degree):
    cols = defaultdict(list)
    equations = defaultdict(list)
    monomials = terms(degree)
    for i, (J, a, b) in enumerate(monomials):
        cols[group(J)].append(i)
    for eq in sparse(None, degree):
        key = group(monomials[next(iter(eq))][0])
        require(all(group(monomials[j][0]) == key for j in eq))
        equations[key].append(eq)
    signs = [changes(r, ONES, degree) for r in rows]
    result = []
    for key, indices in cols.items():
        matrix = [[v[i]*eq.get(i,0) for i in indices]
                  for v in signs for eq in equations[key]]
        if matrix:
            block = integer_kernel(matrix).tolist()
        else:
            block = [[int(i == j) for j in indices] for i in indices]
        for short in block:
            row = [0]*len(monomials)
            for i, value in zip(indices, short):
                row[i] = value
            result.append(row)
    require(result)
    return fmpz_mat(result)


def split_basis(matrix, representative, degree):
    U = full_basis(tuple(row for row in matrix if 0 not in row), degree)
    transposed = U.transpose()
    equations = []
    for row, branch in zip(matrix, representative):
        if 0 not in row:
            continue
        signs = changes(row, branch, degree)
        conditions = []
        for eq in sparse(row.index(0), degree):
            v = [0]*len(signs)
            for j, a in eq.items():
                v[j] = a*signs[j]
            conditions.append(v)
        equations.extend((fmpz_mat(conditions)*transposed).tolist())
    W = integer_kernel(equations, reduce=False)
    require(W.nrows() > 0)
    # Verify the integer transformation even if the choice of short
    # combinations in LLL changes.
    _, T = (W*U).lll(transform=True)
    return T*W*U
