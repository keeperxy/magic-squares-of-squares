"""Three full directions of both parities, one balanced row. See three-full.md."""

from collections import Counter
from itertools import combinations, product
from math import prod

from flint import fmpz_mat

import dyadic_sections as D
import half_diagonals as diagonal
import half_lift as H
from direction_bounds import excluded, minors, patterns
from dyadic_charts import low_reduction, noncentral, translated
from midpoint import SWITCHES, require
from mixed import away, project, signed_jets, table
from one_full import name
from sections import orbits, terms, twist
from split_sections import full_basis, split_basis
from two_full import canonical


def matrices():
    for m in patterns(3):
        if not canonical(m):
            continue
        full = [r for r in m if 0 not in r]
        if len({prod(t) for t in full}) != 2:
            continue
        minors.cache_clear()
        switches = [s for s in SWITCHES if not excluded(m,s)]
        if switches:
            require(switches == SWITCHES)
            yield m


def order(row,degree,line):
    """Lower bound for the multiplicity after confirming order zero separately."""
    a,b = line
    parts = [{} for _ in range(diagonal.ORDER)]
    for x,t in zip(row,terms(degree),strict=True):
        if not x:
            continue
        if not a:
            J,r,p = t
            J = (J[1],J[0],J[2],(0,2,1,3)[J[3]])
            t = J,p,r
        mask,values = diagonal.monomial(t,b if a else 0)
        for k in range(1,diagonal.ORDER):
            h = parts[k]
            h[mask] = h.get(mask,0)+x*values[k]
    return next((k for k in range(1,diagonal.ORDER)
                 if any(parts[k].values())), diagonal.ORDER)


def multiple(records, Q, U, degree, s, z, limit=400000):
    """At the origin, remove all verified powers of the four linear factors."""
    linear = [(f.get((1,0),0), f.get((0,1),0)) for _,f,_,_ in records]
    minor = min((D.valuation(x*v-y*u) for (x,y),(u,v) in combinations(linear,2)),
                default=D.DEPTH)
    divisors = {}
    if minor >= D.DEPTH:
        rows = twist(Q*U,s,z,degree).tolist()
        for i,(_,f,v,c) in enumerate(records):
            row = rows[v]
            for line in D.FORMS:
                if D.on_line(row,c,line,degree):
                    for _ in range(order(row,degree,line)):
                        divisors[i] = D.quotient(divisors.get(i,f),line)
    return D.lift(records,minor,divisors,limit=limit)


def off_center(records,Q,U,degree,s,z,u,v):
    """The translated chart with v=0 can meet b=0 to high multiplicity."""
    require(u and not v)
    rows = twist(Q*U,s,z,degree).tolist()
    divisors = {}
    for i,(bound,f,idx,c) in enumerate(records):
        row = rows[idx]
        center = sum(int(a) for a,(_,r,p) in zip(row,terms(degree),strict=True)
                     if not r and not p)
        line = (1,0)
        if D.on_line(row,center,line,degree):
            delta,remainder = divmod(center-c, 1 << D.SHIFT)
            require(not remainder)
            require((f.get((0,0),0)-delta) & D.MASK == 0)
            g = {k:x for k,x in f.items() if k != (0,0) and x}
            records[i] = (bound+abs(delta),g,idx,center)
            for _ in range(order(row,degree,line)):
                divisors[i] = D.quotient(divisors.get(i,g),line)
    return D.lift(records,D.DEPTH,divisors)


def charts(row,s,power):
    if not power:
        return [(0,0)]
    if 0 in row[2:]:
        step = 2
    else:
        require(row[1] == 0)
        step = 1 if row[0] == row[2]*s[2] == row[3]*s[3] else 2
    return product(range(0,1 << power,step),range(0,1 << power,2))


def prove(matrix,degree,take,parameters,expected):
    full_basis.cache_clear()
    row = next(r for r in matrix if 0 in r)
    total = Counter()
    for b,transforms in orbits(matrix).items():
        U = fmpz_mat(split_basis(matrix,b,degree).tolist()[:take])
        for shift,depth,power,start,stop in parameters:
            H.precision(shift,depth)
            table.cache_clear()
            W = H.weighted([(t,0) for t in terms(degree)],U)
            gram = W*W.transpose()
            for j,(s,z,J) in enumerate(signed_jets(project(U,degree),transforms)):
                if not start <= j < stop:
                    continue
                classes = charts(row,s,power)
                if name(matrix) == '----/---+/--+0/-+--' and power == 3:
                    classes = [(u,v) for u,v in classes if (s[2]*(u+v)-u) % 8 == 0]
                for u,v in classes:
                    jets = translated(J,u,v,power)
                    if u or v:
                        Q,R = noncentral(W,gram,jets,transform=True,reduction=low_reduction)
                        if name(matrix) == '----/---+/-0+-/-+++':
                            result = off_center(R,Q,U,degree,s,z,u,v)
                        else:
                            result = away(R,Q,U,degree,s,z,u,v)
                    else:
                        Q,R = H.bounded(W,gram,jets,reduction=low_reduction)
                        result = multiple(R,Q,U,degree,s,z)
                    total[result] += 1
                    if result is None:
                        print('Unresolved',name(matrix),s,z,u,v,flush=True)
    print(name(matrix),degree,total,flush=True)
    require(sum(total.values()) == expected)
    require(None not in total)


def main():
    whole = [(16,36,0,0,32)]
    halves = [(32,28,1,0,32)]
    cases = {
        '----/---+/--+-/-0++': (16,40,whole,32),
        '----/---+/-0+-/-+--': (16,40,whole,32),
        '----/---+/-0+-/-+-+': (16,40,halves,40),
        '----/---+/-0+-/-+++': (16,40,halves,40),
        '----/--++/-0-+/-+--': (16,40,whole,32),
        '----/---+/--+0/-+--': (18,40,[(28,30,3,0,6),(16,24,1,6,16)],34),
    }
    incident = {'----/---0/--+-/-+-+', '----/---0/-+--/-++-'}
    remaining = {'----/---+/--+-/-+-0','----/---+/-+--/-+0+',
                 '----/---+/-+--/-++0','----/--0+/-+--/-+++'}
    inputs = {name(m):m for m in matrices()}
    require(set(inputs) == set(cases) | incident | remaining)
    for pattern,args in cases.items():
        prove(inputs[pattern],*args)


if __name__ == '__main__':
    main()
