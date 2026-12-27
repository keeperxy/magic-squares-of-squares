"""Exact dyadic and real checks for the sections in one-full.md."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import comb, isqrt

import numpy as np
from flint import fmpz_mat

from midpoint import require
from sections import terms


SHIFT = 16
DEPTH = 24
N = SHIFT + DEPTH
MASK = (1 << DEPTH) - 1
EXP = tuple((j, k-j) for k in range(N+1) for j in range(k+1))
FORMS = ((1,0), (0,1), (1,1), (1,-1))


def precision(shift, depth):
    """Choose one precision before computing the certificate in a process."""
    global SHIFT, DEPTH, N, MASK, EXP
    require(shift > 0 and depth > 0 and shift+depth < 64)
    SHIFT, DEPTH = shift, depth
    N = SHIFT+DEPTH
    MASK = (1 << DEPTH)-1
    EXP = tuple((j,k-j) for k in range(N+1) for j in range(k+1))
    expansions.cache_clear()


def binomial_root(a, b):
    """Truncated positive-at-zero square root of 1 + 8(aU+bV)."""
    out = {}
    for d in range(N+1):
        m = 1 if d == 0 else (-1)**(d-1) * (1 << (d+1)) * (comb(2*d-2, d-1)//d)
        for i in range(d+1):
            v = m*comb(d,i)*a**i*b**(d-i)
            if v:
                out[i,d-i] = v
    return out


@cache
def expansions(degree):
    """Squarefree root products, truncated to total degree N."""
    roots = [binomial_root(s*a, s*b) for a, b in FORMS for s in (1, -1)]

    @cache
    def expand(mask):
        if not mask:
            return {(0,0): 1}
        bit = mask & -mask
        f = expand(mask-bit)
        g = roots[bit.bit_length()-1]
        h = Counter()
        for (x,y), u in f.items():
            for (p,q), v in g.items():
                if x+y+p+q > N:
                    break  # g is in nondecreasing degree
                h[x+p,y+q] += u*v
        return h

    rows = []
    for J, a, b in terms(degree):
        f = expand(sum(bit << (2*j) for j, bit in enumerate(J)))
        rows.append([f.get((x-a,y-b), 0) << (3*(a+b)) for x,y in EXP])
    expand.cache_clear()
    return fmpz_mat(rows)


def real_weight(term):
    """Round 100 times a uniform bound up to the next integer."""
    J, a, b = term
    singles = sum(bit in (1,2) for bit in J)
    numerator = (100*a**a*b**b)**2 << singles
    denominator = (a+b)**(2*(a+b))
    return 1 + isqrt((numerator-1)//denominator)


@cache
def weights(degree):
    return [real_weight(t) for t in terms(degree)]


def combinations_at_two(jets):
    """Choose section combinations whose nonconstant jets vanish mod 2^SHIFT."""
    r = len(jets)
    C = [[int(i == j) for j in range(r)] for i in range(r)]
    for _ in range(SHIFT):
        pivots = {}
        for i in range(r):
            while True:
                k = next((j for j, a in enumerate(jets[i]) if a % 2), None)
                if k is None:
                    break
                if k not in pivots:
                    pivots[k] = i
                    break
                ref = pivots[k]
                jets[i] = [a-b for a,b in zip(jets[i], jets[ref])]
                C[i] = [a-b for a,b in zip(C[i], C[ref])]
        for i in range(r):
            if i in pivots.values():
                C[i] = [a*2 for a in C[i]]
            else:
                jets[i] = [a//2 for a in jets[i]]
    return fmpz_mat(C)


def sections(U, degree=6):
    """Return records (integer bound, 2-adic coefficients, section, constant)."""
    table = expansions(degree)
    J = U*table
    jets = [[int(J[i,j]) for j in range(1, SHIFT*(SHIFT+1)//2)]
            for i in range(U.nrows())]
    C = combinations_at_two(jets)
    W = C*U
    constant = C*fmpz_mat([[J[i,0]] for i in range(U.nrows())])
    lattice = fmpz_mat([[100*int(constant[i,0])] +
                        [w*x for w,x in zip(weights(degree), r)]
                        for i, r in enumerate(W.tolist())])
    # LLL is only a way to select an integer transformation.
    _, T = lattice.lll(transform=True)
    F = T*W
    series = T*C*J
    out = []
    for row, jet in zip(F.tolist(), series.tolist()):
        coeff = list(map(int,row))
        center = int(jet[0])
        b = 100*abs(center) + sum(w*abs(x) for w,x in zip(weights(degree), coeff))
        bound = b//(100 << SHIFT)
        values = list(map(int, jet[1:]))
        require(all(x % (1 << SHIFT) == 0 for x in values))
        f = {e: ((x >> SHIFT) & MASK) for e, x in zip(EXP[1:], values)
             if (x >> SHIFT) & MASK}
        out.append((bound, f, coeff, center))
    return sorted(out, key=lambda row: row[0])


def on_line(coeff, center, line, degree=6):
    """Evaluate F-F(0) on a signed repeated-entry line as a formal identity."""
    a, b = line
    ds = (a, b, a+b, a-b)
    remainder = Counter({((), 0): -center})
    for c, (J, r, s) in zip(coeff, terms(degree)):
        if not c:
            continue
        factors = Counter()
        for bit, m in zip(J, ds):
            if m and bit & 1:
                factors[m] += 1
            if m and bit & 2:
                factors[-m] += 1
        mask = tuple(sorted(x for x, k in factors.items() if k % 2))
        poly = [c*a**r*b**s]
        for x, k in factors.items():
            for _ in range(k//2):
                poly = [w+x*z for w,z in zip(poly+[0], [0]+poly)]
        for i, w in enumerate(poly):
            remainder[mask, r+s+i] += w
    return not any(remainder.values())


def quotient(f, line):
    """Divide each homogeneous part by the corresponding primitive linear form."""
    require(f.get((0, 0), 0) == 0)
    a, b = line
    if b == 0:  # V=0
        require(all(y > 0 for x,y in f))
        return {(x,y-1):v for (x,y),v in f.items()}
    # U = c V
    c = a*b
    out = {}
    for n in range(1, N+1):
        q = 0
        for j in range(n, 0, -1):
            q = (f.get((j,n-j),0) + c*q) & MASK
            if q:
                out[j-1,n-j] = q
        require((f.get((0,n),0) + c*q) & MASK == 0)
    return out


def evaluate(f, points, mask):
    """Unsigned 64-bit arithmetic projects to the required power of two."""
    u, v = points.T
    result = np.zeros(len(u), dtype=np.uint64)
    for (a,b), c in f.items():
        if c & mask:
            result += (c & mask)*u**a*v**b
    return result & mask


def valuation(x):
    return (abs(x) & -abs(x)).bit_length()-1 if x else DEPTH


def isolation_order(records, degree, power):
    """Certify a local bound by integral row operations on jets up to power."""
    exps = [(j, d-j) for d in range(1, power+1) for j in range(d+1)]
    table = expansions(degree)
    low = fmpz_mat([[table[i,j] for j in range(1, len(exps)+1)]
                    for i in range(table.nrows())])
    exact = fmpz_mat([row for _, _, row, _ in records])*low
    shifts = [(0,0)] + exps[:-(power+1)]
    matrix = []
    for row in exact.tolist():
        require(all(int(v) % (1 << SHIFT) == 0 for v in row))
        jet = {e: int(v) >> SHIFT for e, v in zip(exps, row)}
        for a,b in shifts:
            matrix.append([jet.get((x-a,y-b),0) for x,y in exps])
    H = fmpz_mat(matrix).hnf()
    k = power+1
    top = [r[-k:] for r in H.tolist() if not any(r[:-k]) and any(r[-k:])]
    if len(top) != k:
        return DEPTH+1
    d = valuation(int(fmpz_mat(top).det()))
    return max(1+d, records[-1][0].bit_length())


def certify(records, degree=6, max_order=1):
    """Cover every residue pair by exact exclusion or local uniqueness."""
    linear = [(f.get((1,0),0), f.get((0,1),0)) for _, f, _, _ in records]
    minor = min((valuation(x*v-y*u) for (x,y),(u,v) in combinations(linear,2)),
                default=DEPTH)
    divisors = {}
    isolation = DEPTH+1
    if max_order > 1 and minor >= DEPTH:
        isolation = min(isolation_order(records, degree, p) for p in range(2, max_order+1))
    if minor >= DEPTH:
        for i, (_, f, row, center) in enumerate(records):
            for line in FORMS:
                if on_line(row, center, line, degree):
                    divisors[i] = quotient(divisors.get(i, f), line)
                    if max_order == 1:
                        break
    return lift(records, minor, divisors, isolation)


def lift(records, minor, divisors, isolation=None, limit=400000):
    """Check all dyadic lifts, given verified quotients and local bounds."""
    if isolation is None:
        isolation = DEPTH+1
    offsets = np.array([[0,0], [1,0], [0,1], [1,1]], dtype=np.uint64)
    points = offsets[:1]
    for depth in range(1, DEPTH+1):
        mod = 1 << depth
        points = (points[:,None,:] + (mod//2)*offsets).reshape(-1,2)
        for i, (bound, f, _, _) in enumerate(records):
            if bound >= mod or (2*bound+1 >= mod and i not in divisors):
                continue
            v = evaluate(f, points, mod-1)
            if i in divisors:
                # A zero residue with bound < mod is an exact zero. The
                # corresponding linear factor is nonzero at a proper grid.
                q = evaluate(divisors[i], points, mod-1)
                points = points[((v+bound) % mod <= 2*bound) & ((v != 0) | (q == 0))]
            else:
                points = points[(v+bound) % mod <= 2*bound]
            if not len(points):
                return depth, "empty"
            if len(points) == 1 and not points.any() and depth > minor and mod > records[-1][0]:
                return depth, "isolated"
        if depth >= isolation and not (points & ((1 << isolation)-1)).any():
            return depth, "higher"
        if len(points) > limit:
            break
    return None
