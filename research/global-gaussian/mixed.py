"""Simultaneous lifting for one corner and one edge. See mixed.md."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import prod

import numpy as np
from flint import fmpz_mat

import dyadic_sections as D
import half_lift as H
from dyadic_charts import low_reduction, noncentral, translated
from midpoint import SWITCHES, require
from sections import orbits, terms, twist
from split_sections import split_basis


def parse(pattern):
    return tuple(tuple('-0+'.index(c)-1 for c in r) for r in pattern.split('/'))


@cache
def table(degree):
    """The root jet for 8U, 8V follows by rescaling that for 16U, 16V."""
    rows = np.zeros((len(terms(degree)),len(D.EXP)), dtype=np.uint64)
    for j, (J,r,s) in enumerate(terms(degree)):
        h = H.root_jet(J)
        for k in range(D.N+1-r-s):
            n = k+r+s
            start = n*(n+1)//2+r
            v = h[k]//(1 << k)
            require(v*(1 << k) == h[k])
            rows[j,start:start+len(v)] = [(int(x) << (3*(r+s))) & H.MASK
                                           for x in v.coeffs()]
    return rows


def project(U, degree):
    """Group columns with identical responses to the six available switches."""
    coeff = H.low(U)
    B = table(degree)
    blocks = {}
    for j, (J,r,s) in enumerate(terms(degree)):
        key = tuple(J[k] >> 1 for k in range(1,4))
        key += tuple(J[k].bit_count() % 2 for k in range(1,4))
        blocks.setdefault(key,[]).append(j)
    return {key: np.ascontiguousarray(coeff[:,ix])@B[ix] for key,ix in blocks.items()}


def covered(records, Q, U, degree, s, z):
    linear = [(f.get((1,0),0), f.get((0,1),0)) for _,f,_,_ in records]
    minor = min((D.valuation(x*v-y*u) for (x,y),(u,v) in combinations(linear,2)),
                default=D.DEPTH)
    div = {}
    if minor >= D.DEPTH:
        rows = twist(Q*U,s,z,degree).tolist()
        for i, (_,f,v,c) in enumerate(records):
            for line in D.FORMS:
                if D.on_line(rows[v],c,line,degree):
                    div[i] = D.quotient(div.get(i,f),line)
    return D.lift(records, minor, div)


def away(records, Q, U, degree, s, z, u, v):
    """In a nonzero residue class, a repeated-entry line may still be present."""
    if v:
        return D.lift(records,D.DEPTH,{})
    rows = None
    div = {}
    for i, (bound,f,idx,c) in enumerate(records):
        if any(x and not y and w for (x,y),w in f.items()):
            continue
        if rows is None:
            rows = twist(Q*U,s,z,degree).tolist()
        row = rows[idx]
        center = sum(int(a) for a,(_,r,p) in zip(row,terms(degree),strict=True)
                     if not r and not p)
        if D.on_line(row,center,(1,0),degree):
            delta, remainder = divmod(center-c, 1 << D.SHIFT)
            require(not remainder)
            require((f.get((0,0),0)-delta) & D.MASK == 0)
            g = {k:x for k,x in f.items() if k != (0,0) and x}
            records[i] = (bound+abs(delta),g,idx,center)
            div[i] = D.quotient(g,(1,0))
    return D.lift(records,D.DEPTH,div)


def signed_jets(blocks, transforms):
    for s,z in product(SWITCHES,transforms):
        jets = np.zeros_like(next(iter(blocks.values())))
        for key, values in blocks.items():
            if prod(x**n for x,n in zip(s[1:]+z[1:],key)) == 1:
                jets += values
            else:
                jets -= values
        yield s,z,jets & H.MASK


FIRST = '----/--0+/-0+-/-+-+'
SECOND = '----/--++/-0-+/-+0-'


def allowed(pattern, s, u, v):
    """Congruences in mixed.md. The other cases need no additional conditions."""
    if pattern == FIRST and (v-2*int(s[2] == 1)*u) % 4:
        return False
    if u % 2:
        if pattern == FIRST and s[2:] != (-1,1):
            return False
        if pattern == SECOND and s[2:] != (1,-1):
            return False
    return True


def prove(pattern, degree, take, shift, depth, power, expected):
    H.precision(shift,depth)
    table.cache_clear()
    reduction = low_reduction if shift == 36 else D.combinations_at_two
    matrix = parse(pattern)
    total = Counter()
    for b,transforms in orbits(matrix).items():
        full = split_basis(matrix,b,degree)
        U = fmpz_mat(full.tolist()[:take])
        W = H.weighted([(v,0) for v in terms(degree)], U)
        gram = W*W.transpose()
        for s,z,jets in signed_jets(project(U,degree),transforms):
            for u,v in product(range(1 << power),range(0,1 << power,2)):
                if not allowed(pattern,s,u,v):
                    continue
                T = translated(jets,u,v,power)
                if u or v:
                    Q,records = noncentral(W,gram,T,transform=True,reduction=reduction)
                    result = away(records,Q,U,degree,s,z,u,v)
                else:
                    Q,records = H.bounded(W,gram,T,reduction=reduction)
                    result = covered(records, Q, U, degree, s, z)
                if not result:
                    print('Unresolved', pattern, s, z, u, v, flush=True)
                total[result] += 1
    print('Certificates', pattern, total, flush=True)
    require(sum(total.values()) == expected)
    require(None not in total)


if __name__ == '__main__':
    prove('----/--0+/-0-+/-++-', 12, 40, 16, 40, 0, 64)
    prove('----/--0+/-0++/-+-+', 16, 40, 16, 24, 0, 64)
    prove('----/--++/-0-+/-+-0', 16, 40, 28, 24, 1, 128)
    prove(SECOND, 16, 41, 36, 24, 2, 320)
    prove(FIRST, 16, 41, 36, 24, 3, 640)
