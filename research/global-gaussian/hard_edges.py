"""Half-angle sections for the other two-edge patterns. See hard-edges.md."""

from collections import Counter
import sys

from flint import fmpz_mat

import half_lift as H
from dyadic_charts import translated
from half_sections import section_basis
from midpoint import require
from sections import orbits, with_constant
from two_edges import normalized


COMMON = '----/--0+/-+-+/-+0-'
DIFFERENT = '----/--0+/-+-0/-++-'


def reversed_sign(U, terms, m):
    """Simultaneously switch both d roots and multiply P by (-1)^m."""
    factors = [(-1)**(J[3].bit_count()+m*int(kind != 0)) for (J,r,s),kind in terms]
    return fmpz_mat([[x*f for x,f in zip(row,factors,strict=True)] for row in U.tolist()])


def check(U, parts, m, power):
    terms = [(v,k) for d,k in parts for v in with_constant(d)]
    W = H.weighted(terms,U)
    gram = W*W.transpose()
    total = Counter()
    for choice,J in H.signed_jets(parts,U,(-1)**m):
        jets = translated(J,0,0,power)
        Q,records = H.bounded(W,gram,jets)
        result = H.certificate(U,terms,choice,Q,records)
        if result is None:
            result = H.certificate(U,terms,choice,Q,records,use_quotients=True)
        total[result] += 1
        if result is None:
            print('Unresolved',choice,flush=True)
    return total


def prove(pattern, m, j):
    matrix = normalized(pattern)
    representatives = list(orbits(matrix))
    require(len(representatives) == 2)
    representative = representatives[j]
    reflected = pattern == COMMON or m == 1
    limit = 55 if reflected else None
    degree = 14 if reflected else 12
    power = int(pattern == COMMON)
    H.precision(28 if reflected else 16,24)
    status = Counter()
    for epsilon in (1,-1):
        if epsilon == -1 and reflected:
            terms = [(v,k) for d,k in parts for v in with_constant(d)]
            U = reversed_sign(U,terms,m)
        else:
            parts,U = section_basis(matrix,representative,degree,m,epsilon,limit)
        counts = check(U,parts,m,power)
        print(pattern,'m',m,'mark',j,'epsilon',epsilon,counts,flush=True)
        status.update(counts)
    require(sum(status.values()) == 32)
    require(None not in status)


if __name__ == '__main__':
    label, m, j = sys.argv[1:]
    require(label in ('common','different') and m in ('0','1') and j in ('0','1'))
    prove(COMMON if label == 'common' else DIFFERENT, int(m), int(j))
