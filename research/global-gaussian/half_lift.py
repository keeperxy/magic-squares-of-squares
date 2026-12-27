"""Dyadic series, real bounds and exact lifting for the half-angle cover."""

from functools import cache
from itertools import combinations, product

import numpy as np
from flint import fmpz_mat, fmpz_poly

import dyadic_sections as D
from half_diagonals import multiplicity
from midpoint import SIGNS, require
from sections import with_constant


MASK = (1 << D.N)-1
X = fmpz_poly([0,16])
Y = fmpz_poly([16])
FORMS = (X, Y, X+Y, X-Y)


def precision(shift, depth):
    """Set the jet size and the size of the residue search together."""
    global MASK
    D.precision(shift, depth)
    MASK = (1 << D.N)-1
    for func in (root_jet, phase_jet, mask_jet, table):
        func.cache_clear()


def half(f):
    g = f//2
    require(2*g == f)
    return g


def product_jet(x, y):
    return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(D.N+1)]


@cache
def root_jet(J):
    """Homogenize each coefficient of degree n by its degree index n.

    The polynomial variable is U with V set to one. The homogeneous
    coefficient of U^j V^(n-j) is recovered as the coefficient of U^j.
    """
    poly = [fmpz_poly([1])]
    for bit, t in zip(J, FORMS):
        for k in (0,1):
            if bit & (1 << k):
                w = (-1)**k*t
                poly = [x+y*w for x,y in zip(poly+[0], [0]+poly)]
    h = [poly[0]]
    for n in range(1,D.N+1):
        p = poly[n] if n < len(poly) else fmpz_poly()
        h.append(half(p-sum(h[j]*h[n-j] for j in range(1,n))))
    return h


def times(x, y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


@cache
def phase_jet(sign):
    """Positive-at-zero square root of z_a z_b^sign."""
    u, v = [], []
    for j, (a,b) in enumerate(zip(root_jet((1,0,0,0)), root_jet((0,1,0,0)))):
        zero = fmpz_poly()
        u.append((a,zero) if j % 2 == 0 else (zero,a))
        v.append((b,zero) if j % 2 == 0 else (zero,sign*b))
    p = [u[0]]
    for n in range(1, D.N+1):
        x, y = fmpz_poly(), fmpz_poly()
        for j in range(n+1):
            a,b = times(u[j],v[n-j])
            x += a
            y += b
        for j in range(1,n):
            a,b = times(p[j],p[n-j])
            x -= a
            y -= b
        p.append((half(x),half(y)))
    return [[2*q[k] for q in p] for k in (0,1)]


@cache
def mask_jet(J, kind, sign):
    if not kind:
        return root_jet(J)
    return product_jet(root_jet(J), phase_jet(sign)[kind-1])


@cache
def table(degree, kind, sign):
    terms = with_constant(degree)
    values = np.zeros((len(terms),len(D.EXP)), dtype=np.uint64)
    for j, (J, r, s) in enumerate(terms):
        coeff = mask_jet(J,kind,sign)
        for k in range(D.N+1-r-s):
            n = k+r+s
            start = n*(n+1)//2+r
            v = coeff[k]*16**(r+s)
            require(len(v) <= k+1)
            values[j, start:start+len(v)] = [int(x) & MASK for x in v.coeffs()]
    return values


def low(A):
    return np.array([[int(x) & MASK for x in r] for r in A.tolist()], dtype=np.uint64)


def signed_jets(parts, U, sign):
    """Evaluate every root switch and the two choices of the global lift."""
    tmp = np.zeros((2,2,2,2,U.nrows(),len(D.EXP)), dtype=np.uint64)
    matrix = low(U)
    start = 0
    for degree, kind in parts:
        terms = with_constant(degree)
        M = matrix[:,start:start+len(terms)]
        start += len(terms)
        for z in (0,1):
            # Multiplication of P by i sends (C,S) to (-S,C).
            k = 3-kind if z and kind else kind
            jets = table(degree, k, sign if k else 0)
            signs = [((-1)**(z*(J[1].bit_count()+int(kind == 1))) *
                      sign**(J[1] >> 1)) & MASK for J, a, b in terms]
            A = M*np.array(signs, dtype=np.uint64)
            for i,j in product((0,1), repeat=2):
                indices = [h for h,(J,a,b) in enumerate(terms)
                           if J[2] >> 1 == i and J[3] >> 1 == j and np.any(M[:,h])]
                if indices:
                    tmp[z,int(kind>0),i,j] += np.ascontiguousarray(A[:,indices])@jets[indices]
    require(start == U.ncols())
    for z in (0,1):
        for s,t,eta in product(SIGNS, repeat=3):
            values = np.zeros_like(tmp[0,0,0,0])
            for p,i,j in product((0,1), repeat=3):
                if eta**p*s**i*t**j == 1:
                    values += tmp[z,p,i,j]
                else:
                    values -= tmp[z,p,i,j]
            yield (sign,z,s,t,eta), values & MASK


def weighted(terms, U):
    weights = [(2 if kind else 1)*D.real_weight(term) for term,kind in terms]
    # The chosen representatives have unambiguous exact constants modulo 2^N.
    rows = U.tolist()
    require(all(sum(2*abs(int(x)) for x in r) < 1 << (D.N-1) for r in rows))
    return fmpz_mat([[v*x for v,x in zip(weights,r,strict=True)] for r in rows])


def bounded(W, gram, jets, reduction=D.combinations_at_two):
    """Select short combinations, check divisibility and bound their values."""
    middle = 1 << (D.N-1)
    centers = [((int(x)+middle) & MASK)-middle for x in jets[:,0]]
    C = reduction(jets[:,1:D.SHIFT*(D.SHIFT+1)//2].tolist())
    c = fmpz_mat([[100*x] for x in centers])
    matrix = C*(gram+c*c.transpose())*C.transpose()
    _, T = matrix.lll(rep='gram', gram='exact', transform=True)
    Q = T*C
    rows = (Q*W).tolist()
    values = low(Q)@jets & MASK
    constants = (Q*c).tolist()
    records = []
    for i, (row, jet, center) in enumerate(zip(rows,values,constants,strict=True)):
        size = sum(abs(int(x)) for x in row)+abs(int(center[0]))
        bound = size//(100 << D.SHIFT)
        require(not np.any(jet[1:] & ((1 << D.SHIFT)-1)))
        f = {e: int(x) >> D.SHIFT for e,x in zip(D.EXP[1:],jet[1:]) if x}
        records.append((bound, f, i, int(center[0])//100))
    return Q, sorted(records, key=lambda a: a[0])


def axis_value(terms, row, choice, degree):
    """Exact coefficient of U^degree at V=0 before dyadic normalization."""
    sign, z, s, t, eta = choice
    value = 0
    for ((J,r,p), kind), x in zip(terms,row,strict=True):
        if not x or p or r > degree:
            continue
        factor = sign**(J[1] >> 1)*s**(J[2] >> 1)*t**(J[3] >> 1)
        factor *= (-1)**(z*J[1].bit_count())
        if kind:
            factor *= eta
            if z:
                if kind == 1:
                    factor *= -1
                kind = 3-kind
        n = degree-r
        h = mask_jet(J,kind,sign if kind else 0)
        value += x*factor*16**r*h[n][n]
    return value


def certificate(U, terms, choice, Q, records, use_quotients=False):
    linear = [(f.get((1,0),0), f.get((0,1),0)) for _, f, _, _ in records]
    minor = min((D.valuation(x*v-y*u) for (x,y),(u,v) in combinations(linear,2)),
                default=D.DEPTH)
    divisors = {}
    if minor >= D.DEPTH:
        rows = (Q*U).tolist()
        for i, (bound, f, idx, center) in enumerate(records):
            degree = 0
            for d in (1,-1):
                order = multiplicity(terms, rows[idx], center, choice, d)
                degree += order
                for _ in range(order):
                    divisors[i] = D.quotient(divisors.get(i,f), (1,d))
            if (use_quotients and degree and degree <= D.N and
                    not axis_value(terms,rows[idx],choice,degree)):
                h = divisors[i]
                require(not h.get((0,0),0))
                linear.append((h.get((1,0),0),h.get((0,1),0)))
            if i in divisors and bound <= 1:
                residues = np.array([[0,0],[1,0],[0,1],[1,1]], dtype=np.uint64)
                v = D.evaluate(f,residues,1)
                q = D.evaluate(divisors[i],residues,1)
                if np.all((v == 0) & (q == 1)):
                    return 1, 'empty'
    if use_quotients:
        minor = min((D.valuation(x*v-y*u) for (x,y),(u,v) in combinations(linear,2)),
                    default=D.DEPTH)
    return D.lift(records, minor, divisors)
