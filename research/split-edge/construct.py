"""Find short sections using Laurent monomials on the corner cover.

AI-generated, unrefereed. This is a search only. The proof checks the
returned integer vectors afresh in boundary.py, in different coordinates.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, gcd, lcm, prod

from flint import fmpz_mat, nmod_mat

from midpoint import require


PRIME = 10007
SCALE = 8


def integer(x):
    require(x.denominator == 1)
    return x.numerator


def pivots(matrix):
    echelon, rank = matrix.rref()
    i = 0
    cols = []
    for j in range(rank):
        while not echelon[j, i]:
            i += 1
        cols.append(i)
        i += 1
    return cols


def kernel(rows, width, reduce=True):
    """Use modular pivots and rational solves, then shorten integral rows."""
    chosen = pivots(nmod_mat(rows, PRIME).transpose())
    if len(chosen) == width:
        return None
    cols = pivots(nmod_mat([rows[i] for i in chosen], PRIME))
    free = sorted(set(range(width)) - set(cols))
    left = fmpz_mat([[rows[i][j] for j in cols] for i in chosen])
    right = fmpz_mat([[rows[i][j] for j in free] for i in chosen])
    basis = []
    for j, r in zip(free, left.solve(-right).transpose().tolist(), strict=True):
        scale = lcm(*(int(x.q) for x in r))
        v = [0] * width
        v[j] = scale
        for i, x in zip(cols, r, strict=True):
            if x:
                v[i] = int(x.p) * (scale // int(x.q))
        basis.append(v)
    R = fmpz_mat(basis).transpose()
    h = len(free)
    H = R.hnf()
    G = fmpz_mat([[H[i, j] for j in range(h)] for i in range(h)])
    C = (R * G.inv()).transpose().tolist()
    B = fmpz_mat([[integer(x) for x in r] for r in C])
    if reduce:
        B = B.lll()
    require((fmpz_mat(rows) * B.transpose()).is_zero())
    return B


def groups(degree, q):
    """Group by half-angle bit, exponent mask and pole modulo four."""
    blocks = defaultdict(list)
    for u in (0, 1):
        for k in product(range(-1-u, 3-u), *([range(-1, 3)] * 3)):
            e = tuple(2*j + u*l for j, l in zip(k, (1, -1, 0, 0)))
            if (sum(k) + u*q) % 2:
                continue
            weight = sum(map(abs, e)) // 2
            mask = tuple(j % 2 for j in k)
            for a in range((degree - weight)//2 + 1):
                for b in range((degree - weight)//2 + 1 - a):
                    if a or b or any(e):
                        tag = (u, mask, (sum(k) + 2*a + 2*b) % 4)
                        blocks[tag].append((u, k, a, b, e))
    return blocks


@cache
def choose(t, n):
    return choose(t, n-1) * (t + 1 - n) / n if n else Fraction(1)


@cache
def unit(x, n):
    """Coefficient of X^n in ((1+sqrt(1-4*SCALE^2*X))/2)^(x/4)."""
    if not n:
        return 1
    h = Fraction(x, 4)
    return integer(SCALE**(2*n) * (-1)**n * h/n * choose(h-1-n, n-1))


@cache
def partitions(n, r=4):
    if r == 1:
        return ((n,),)
    return tuple((j,) + t for j in range(n + 1) for t in partitions(n-j, r-1))


@cache
def binomial_product(x, y):
    """Nonzero coefficients of (1+h)^x (1-h)^y."""
    out = []
    for v in range(x+y+1):
        c = sum((-1)**j * comb(y, j) * comb(x, v-j)
                for j in range(max(0, v-x), min(y, v)+1))
        if c:
            out.append((v, c))
    return out


@cache
def full_terms(x, n):
    return [(part, prod(unit(w, k) for k, w in zip(part, x))) for part in partitions(n)]


def full(tab, directions, degree):
    """Clear common powers of h,1+h,1-h separately at each pole."""
    out = []
    for row, sign in product(directions, (-1, 1)):
        pool = defaultdict(list)
        for j, (_, _, a, b, e) in enumerate(tab):
            x = tuple(-sign*r*v for r, v in zip(row, e))
            m = 2*(a+b) + sum(x)//2
            scale = SCALE**((degree-m)//2)
            for n in range((m+3)//4):
                for part, c in full_terms(x, n):
                    if c:
                        pool[m-4*n].append((b + x[1]//4 - 2*part[1],
                                            x[2]//4 - 2*part[2], x[3]//4 - 2*part[3],
                                            j, c*scale))
        for values in pool.values():
            lo, xx, yy = [min(z[i] for z in values) for i in range(3)]
            eq = defaultdict(dict)
            for w, x, y, j, c in values:
                for h, v in binomial_product(x-xx, y-yy):
                    r = eq[h + w - lo]
                    r[j] = r.get(j, 0) + v*c
            out.extend(eq.values())
    rows = []
    for eq in out:
        r = [eq.get(j, 0) for j in range(len(tab))]
        g = gcd(*r)
        if g:
            rows.append([x//g for x in r])
    return rows


@cache
def shifted(b, c, y, n):
    """At the marked edge only b and the ordinary edge have a shift."""
    states = {(0, 0): 1}
    for x, v, lead in ((b, y, 1), (c, 0, 2)):
        sums = defaultdict(int)
        for k in range(n//2 + 1):
            w = integer(Fraction(unit(x, k), lead**(2*k)))
            if not w:
                continue
            for j in range(n + 1 - 2*k):
                h = Fraction(x, 4) - 2*k + v
                z = integer(choose(h, j) * (-SCALE//lead)**j) * w
                if z:
                    for (i, p), t in states.items():
                        if 2*(i+k) + j + p <= n:
                            sums[i+k, p+j] += z*t
        states = sums
    return [(2*i+p, p, t) for (i, p), t in states.items() if t]


@cache
def edge_terms(a, b, c, y, n):
    terms = defaultdict(int)
    for i in range(n//2 + 1):
        for j, p, t in shifted(b, c, y, n-2*i):
            terms[2*i+j, p] += unit(a, i)*t
    return [(z, p, w) for (z, p), w in terms.items() if w]


def edge(tab, row, d, degree):
    omit = row.index(0)
    other = 5 - omit
    eq = defaultdict(dict)
    for sign in (-1, 1):
        for j, (u, k, a, b, e) in enumerate(tab):
            x = tuple(-sign*r*v for r, v in zip(row, e))
            m = 2*(a+b) + sum(x)//2
            if m <= 0:
                continue
            w = x[other]//2 + d*u
            scale = SCALE**((degree-m)//2) * 2**(1 + w//2) * (-1 if omit == 2 and b % 2 else 1)
            for i, h, coeff in edge_terms(x[0], x[1], x[other], b, (m-1)//2):
                eq[sign, k[omit], w % 2, m-2*i, h][j] = coeff*scale
    return eq


def combine(parts):
    """Solve the edge conditions on the direct sum of the full kernels."""
    names = sorted(set(x for keys, _, _, _ in parts for x in keys))
    width = sum(M.ncols() for _, M, _, _ in parts)
    columns = []
    for keys, M, _, _ in parts:
        data = dict(zip(keys, M.tolist(), strict=True))
        columns.extend(zip(*(data.get(k, [0]*M.ncols()) for k in names), strict=True))
    rows = []
    for r in zip(*columns, strict=True):
        h = gcd(*r)
        if h:
            rows.append([x//h for x in r])
    B = kernel(rows, width, reduce=False)
    if B is None:
        return []
    gram = fmpz_mat(B.nrows(), B.nrows())
    ranges = []
    i = 0
    for _, _, U, _ in parts:
        C = fmpz_mat([r[i:i+U.nrows()] for r in B.tolist()]) * U
        i += U.nrows()
        gram += C * C.transpose()
        ranges.append(C)
    _, L = gram.lll(rep='gram', gram='exact', transform=True)
    values = [[] for _ in range(B.nrows())]
    for C, (_, _, _, tab) in zip(ranges, parts, strict=True):
        for v, w in zip(values, (L*C).tolist(), strict=True):
            v.extend((t, int(x)) for t, x in zip(tab, w, strict=True) if x)
    return values


def parity(i):
    return -1 if i % 4 >= 2 else 1


def laurent(rows, degree, bits):
    mid, = [r for r in rows if 0 in r]
    directions = [r for r in rows if 0 not in r]
    q = (1 + mid[1])//2
    omit = mid.index(0)
    other = 5 - omit
    projections = defaultdict(list)
    for (u, mask, _), tab in groups(degree, q).items():
        U = kernel(full(tab, directions, degree), len(tab))
        if U is None:
            continue
        if omit == 2:
            signs = [parity(mid[1] * t[1][1]) for t in tab]
            U = fmpz_mat([[x*y for x, y in zip(row, signs)] for row in U.tolist()])
        for d in bits:
            eq = edge(tab, mid, d, degree)
            M = fmpz_mat([[e.get(i, 0) for i in range(len(tab))] for e in eq.values()])
            key = (d, mask[omit], (mask[other] + u*d) % 2)
            projections[key].append((list(eq), M * U.transpose(), U, tab))
    return projections


@cache
def paired(k, u):
    """Replace squares outside shifted slots by the offset minus i*x*y."""
    parts = [((), 0, 0, 1)]
    for j, w in enumerate(k):
        if abs(w) == 2 and not (u and j < 2):
            steps = [(2, 0, 0, w//2)]
            if j != 1:
                steps.append((0, 1, 0, 1))
            if j != 0:
                steps.append((0, 0, 1, -1 if j == 3 else 1))
        else:
            steps = [(w, 0, 0, 1)]
        parts = [(h+(m,), a+x, b+y, c*v) for h, a, b, c in parts for m, x, y, v in steps]
    return parts


@cache
def expanded(k, u):
    """Expand the monomials in the two roots per slot."""
    parts = [((), 0, 0, 0, 1)]
    for j, w in enumerate(k):
        if abs(w) == 2:
            steps = [(3, 0, 0, -1, w//2)]
            if u and j < 2:
                steps.append((0, int(j == 0), int(j == 1), 0, 1))
        elif w:
            steps = [(1, 0, 0, 0, 1), (2, 0, 0, -w, 1)]
        else:
            steps = [(0, 0, 0, 0, 1)]
        parts = [(h+(m,), a+x, b+y, p+r, c*v)
                 for h, a, b, p, c in parts for m, x, y, r, v in steps]
    return parts


def project(row, delta, m, d, rotation):
    """Add the conjugate and express the result as G + Re(P)*H + Im(P)*K."""
    v = Counter()
    for (u, k, a, b, _), coeff in row:
        p = delta*k[1] + rotation
        for h, x, y, r in paired(k, u):
            value = coeff * r * 2**(a+b)
            v[u, h, a+x, b+y, p % 2] += value * parity(p)
            h2 = list(h)
            p2 = -p + delta*u
            for j, n in enumerate(h):
                if u and j < 2:
                    h2[j] = -n + 2*j - 1
                elif n == 2:
                    p2 += 2
                else:
                    h2[j] = -n
            v[u, tuple(h2), a+x, b+y, p2 % 2] += value * parity(p2)

    result = Counter()
    for (u, k, a, b, j), coeff in v.items():
        if not coeff:
            continue
        singles = sum(n % 2 for n in k)
        exp = -(m + delta)*u
        twos = 4 + d*u - singles - exp % 2
        require(twos >= 0 and twos % 2 == 0)
        for h, x, y, p, r in expanded(k, u):
            w = j + p + exp//2
            for l in range(1 + exp % 2):
                typ = (1 + (w+l) % 2) if u else (3 if (w+l) % 2 else 0)
                c = coeff * r * parity(w+l) * (-1 if typ == 2 else 1)
                result[typ, h, a+x, b+y] += c * 2**(twos//2)
    require(not any(c for t, c in result.items() if t[0] == 3))
    g = gcd(*result.values())
    return {t: c//g for t, c in result.items() if c}


def candidates(rows, degree, bits):
    """Produce one bank per choice of the physical corner switch."""
    mid, = [r for r in rows if 0 in r]
    delta = mid[1] * int(mid.index(0) == 2)
    q = (1 + mid[1])//2
    projections = laurent(rows, degree, bits)
    for d in bits:
        m = (d - q - delta) % 2
        all_rows = []
        for key in sorted(k for k in projections if k[0] == d):
            values = combine(projections[key])
            if not values:
                continue
            bank = [project(v, delta, m, d, r) for v in values for r in (0, 1)]
            terms = sorted(set(t for row in bank for t in row))
            A = [[row.get(t, 0) for t in terms] for row in bank]
            pivot = pivots(nmod_mat(A, PRIME).transpose())
            B = fmpz_mat([A[i] for i in pivot])
            for row in B.lll().tolist():
                g = gcd(*map(int, row))
                all_rows.append({t: int(x)//g for t, x in zip(terms, row) if x})
        all_rows.sort(key=lambda r: sum(map(abs, r.values())))
        yield d, m, all_rows
