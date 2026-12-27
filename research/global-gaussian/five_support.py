"""Five marked groups, without a common choice on the half power."""

from collections import Counter
from itertools import product

from flint import fmpz_mat

from dyadic_charts import low_reduction
import half_lift as H
from midpoint import SIGNS, require
from mixed import table
from sections import ONES, constraints, integer_kernel, terms
from three_full import multiple


def marked(edge,sigma,positive,h,z):
    # The sign of the product of multipliers fixes the omitted slot.
    second = sigma*positive == 1
    if edge:
        row = (-1,-sigma,h,0) if second else (-1,-sigma,0,h)
        return [(row,(1,z,1,1))]
    row = (h,0,-1,-sigma) if second else (0,h,-1,-sigma)
    # Impose both leading signs of the third ordinary slot simultaneously.
    return [(row,(t,t,1,z)) for t in SIGNS]


def groups(edge):
    for a,b in product(range(3),(1,2)):
        labels = []
        for s,l,n in [(1,-1,2-a),(1,1,a),(-1,-1,3-b),(-1,1,b)]:
            for i in range(n):
                signs = ((1,-1)[i],) if n == 2 else SIGNS
                labels.append((s,l,signs))
        for z in product(*(t[2] for t in labels)):
            for h in product(SIGNS,repeat=5):
                if not edge and a != 1 and h[0] == h[1]:
                    continue
                rows = []
                for (s,l,_),x,y in zip(labels,h,z,strict=True):
                    rows.extend(marked(edge,s,l,x,y))
                yield rows


def certify(rows,degree,limit):
    equations = [e for row,b in rows for e in constraints(row,b,degree)]
    basis = integer_kernel(equations)
    if not basis.nrows():
        return None
    U = fmpz_mat(basis.tolist()[:24])
    W = H.weighted([(v,0) for v in terms(degree)],U)
    jets = H.low(U)@table(degree) & H.MASK
    Q,records = H.bounded(W,W*W.transpose(),jets,reduction=low_reduction)
    return multiple(records,Q,U,degree,ONES,ONES,limit=limit)


def crossed_relation(rows):
    for sign in SIGNS:
        if all(r[1] == sign*(r[2]+r[3]) for r,b in rows):
            return True
        if all(r[0] == sign*(r[2]-r[3]) for r,b in rows):
            return True
    return False


def prove(edge):
    total = Counter()
    for i,rows in enumerate(groups(edge)):
        for degree,limit in [(4,2000),(6,4000)]:
            result = certify(rows,degree,limit)
            if result is not None:
                total[degree,result] += 1
                break
        else:
            if edge and crossed_relation(rows):
                total['crossed relation'] += 1
            else:
                print('Unresolved',i,rows,flush=True)
    print('Edges' if edge else 'Corners',total,flush=True)
    require(sum(total.values()) == (768 if edge else 640))


if __name__ == '__main__':
    prove(True)
    prove(False)
