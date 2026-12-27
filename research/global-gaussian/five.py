"""Five balanced center primes with all omissions of one kind. See five.md."""

from collections import Counter
from itertools import product

from flint import fmpz_mat

from dyadic_charts import low_reduction
from half_lift import bounded, weighted
from midpoint import SIGNS, require
from mixed import covered, project, signed_jets
from sections import ONES, orbits, regular_functions, terms


def matrices(edge):
    """The five rows are in the order H1, H2, Q, R1, R2 of the proof."""
    for h,g,q,j,k in product(SIGNS,repeat=5):
        if edge:
            yield ((-1,-1,0,h),(-1,-1,0,g),(-1,1,0,q),(-1,1,j,0),(-1,1,k,0))
        elif h != g and j != k:
            yield ((0,h,-1,-1),(0,g,-1,-1),(0,q,-1,1),(j,0,-1,1),(k,0,-1,1))


def markings(matrix, edge):
    """Order the two pairs with negative comparisons by their leading signs."""
    a,b = (0,1) if edge else (2,3)
    chosen = [(0,1),(1,-1),(3,1),(4,-1)]
    for branch,transforms in orbits(matrix).items():
        allowed = [z for z in transforms
                   if all(branch[i][a]*branch[i][b]*z[a]*z[b] == sign
                          for i,sign in chosen)]
        if allowed:
            yield branch,allowed


def prove(edge):
    degree = 6 if edge else 4
    total = Counter()
    for matrix in matrices(edge):
        count = 0
        for branch,transforms in markings(matrix,edge):
            full = regular_functions(matrix,branch,degree)
            U = fmpz_mat(full.tolist()[:24])
            W = weighted([(term,0) for term in terms(degree)], U)
            gram = W*W.transpose()
            for s,z,jets in signed_jets(project(U,degree),transforms):
                if s != ONES:
                    continue
                Q,records = bounded(W,gram,jets,reduction=low_reduction)
                result = covered(records,Q,U,degree,s,z)
                if result is None:
                    print('Unresolved',matrix,branch,z,flush=True)
                total[result] += 1
                count += 1
        require(count == (2 if edge else 64))
    print('Edges' if edge else 'Corners',total,flush=True)
    require(sum(total.values()) == (64 if edge else 512))
    require(None not in total)


if __name__ == '__main__':
    prove(True)
    prove(False)
