"""Half-angle sections regular at two full rows and two marked edge rows."""

from collections import defaultdict
from fractions import Fraction
from functools import cache, lru_cache
from math import gcd, lcm

from flint import fmpz_mat, nmod_mat

from midpoint import MULT, require
from sections import N, ONES, integer_kernel, multiply, principal_parts, root, with_constant
from split_sections import changes, group


@cache
def full_conditions(degree):
    """Include T^0. The multiplying phase can have a simple pole."""
    conditions = principal_parts((-1,)*4, ONES, degree, True)
    table = defaultdict(list)
    terms = with_constant(degree)
    for (_, _, _, _, power), sparse in conditions.items():
        den = lcm(*(x.denominator for x in sparse.values()))
        row = {j: int(x*den) for j, x in sparse.items()}
        key = group(terms[next(iter(row))][0])
        require(all(group(terms[i][0]) == key for i in row))
        table[key].append((power, row))
    return table


@cache
def full_basis(rows, degree, phase):
    """Use separate bases for G and for the two phase coefficients."""
    labels = defaultdict(list)
    terms = with_constant(degree)
    for j, (J, a, b) in enumerate(terms):
        if phase or any(J) or a or b:
            labels[group(J)].append(j)
    signs = [changes(r, ONES, degree)+[1] for r in rows]
    basis = []
    for key, indices in labels.items():
        equations = []
        for r, sign in zip(rows, signs):
            order = int(phase and r[0] == r[1])
            for power, eq in full_conditions(degree)[key]:
                if power < order:
                    equations.append([eq.get(i,0)*sign[i] for i in indices])
        if equations:
            block = integer_kernel(equations).tolist()
        else:
            block = [[int(i == j) for i in indices] for j in indices]
        for short in block:
            v = [0]*len(terms)
            for i, x in zip(indices, short):
                v[i] = int(x)
            basis.append(v)
    return fmpz_mat(basis) if basis else fmpz_mat(0, len(terms))


def power_series(u, exponent):
    """Power of a unit series by differentiating f = u^exponent."""
    require(u[0] == 1)
    f = [1]
    for n in range(1, len(u)):
        f.append(sum(((exponent+1)*k-n)*u[k]*f[n-k] for k in range(1,n+1))/n)
    return f


@cache
def half_angle(row, branch, m, h, n, side):
    """Principal factor of P^(-side) with the positive local square root."""
    o = row.index(0)
    q = side*((row[0]+row[1])//2)
    L = MULT[o]
    tw = side*(m-1+2*sum(x < 0 for x in branch[:2]) +
               sum(row[j] for j in (0,1) if L[j] < 0))
    # sqrt(2)^q * zeta_8^tw in the basis 1, i, sqrt(2), i*sqrt(2).
    shift = q-(tw % 2)
    c = Fraction(2)**(shift//2)
    coefficients = [(tw//2, c)]
    if tw % 2:
        coefficients.append((tw//2+1, c))
    series = [1]
    for j in (0,1):
        require(abs(L[j]) == 1)
        x = root(Fraction(N[o][j]*h+1, L[j]), n)
        y = root(Fraction(N[o][j]*h-1, L[j]), n)
        u = [Fraction(a+b,2) for a,b in zip(x,y)]
        series = multiply(series, power_series(u, Fraction(side*row[j],2)), n)
    return q, shift % 2, coefficients, series


def scale(x, bits):
    value, remainder = divmod(x.numerator << bits, x.denominator)
    require(not remainder)
    return value


@cache
def reference(o, degree):
    row = tuple(-int(j != o) for j in range(4))
    return principal_parts(row, ONES, degree, True)


@lru_cache(maxsize=12)
def projection(full, degree, phase, row, branch):
    """Expand first in the regular basis at the full rows."""
    U = full_basis(full, degree, phase)
    sign = changes(row, branch, degree)+[1]
    matrix, keys = [], []
    for key, sparse in reference(row.index(0), degree).items():
        if key[0] > 7 or (not phase and key[4] >= 0):
            continue
        v = [0]*U.ncols()
        for i, x in sparse.items():
            v[i] = scale(x,24)*sign[i]
        matrix.append(v)
        keys.append(key)
    W = fmpz_mat(matrix)*U.transpose()
    return {key: tuple((j,int(x)) for j,x in enumerate(v) if x)
            for key, v in zip(keys, W.tolist()) if any(v)}


@lru_cache(maxsize=12)
def edge_equations(full, parts, row, branch, m):
    """At an edge the principal parts of G, C H, S K can cancel."""
    equations = defaultdict(dict)
    offset = 0
    for degree, kind in parts:
        require(7 <= degree <= 15)
        table = projection(full, degree, bool(kind), row, branch)
        for (h, mask, twos, ip, power), vector in table.items():
            if kind == 0:
                require(power < 0)
                eq = equations[h,mask,twos,ip,power]
                for i, x in vector:
                    eq[offset+i] = x << 32
                continue
            for side in (-1, 1):
                q, rt, terms, series = half_angle(row, branch, m, h, degree//2+1, side)
                for k, c in enumerate(series):
                    exp = power-q+2*k
                    if exp >= 0:
                        break
                    if not c:
                        continue
                    for alpha, w in terms:
                        j = ip+alpha+int(kind == 2)
                        u = twos+rt
                        factor = scale(c*w,32)*(-1)**((j//2) % 2)*2**(u//2)
                        if kind == 2:
                            factor *= side
                        eq = equations[h,mask,u % 2,j % 2,exp]
                        for i, x in vector:
                            eq[offset+i] = eq.get(offset+i,0)+x*factor
        offset += full_basis(full, degree, bool(kind)).nrows()
    result = []
    for row_dict in equations.values():
        if any(row_dict.values()):
            g = gcd(*row_dict.values())
            result.append({j: x//g for j,x in row_dict.items() if x})
    return result


def block_kernel(rows):
    """Solve independent connected components and verify the assembled vectors."""
    n = len(rows[0])
    parent = list(range(n))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    active = []
    for row in rows:
        nz = [j for j,x in enumerate(row) if x]
        k = root(nz[0]) if nz else None
        active.append(k)
        for j in nz[1:]:
            parent[root(j)] = k
    groups = defaultdict(list)
    for j in range(n):
        groups[root(j)].append(j)
    banks = defaultdict(list)
    for row,k in zip(rows,active,strict=True):
        if k is None:
            continue
        t = root(k)
        banks[t].append([row[j] for j in groups[t]])
    result = []
    for k,cols in groups.items():
        if not banks[k]:
            require(len(cols) == 1)
            block = [[1]]
        else:
            block = integer_kernel(banks[k],reduce=False).tolist()
        for v in block:
            u = [0]*n
            for j,x in zip(cols,v,strict=True):
                u[j] = x
            result.append(u)
    W = fmpz_mat(result)
    require((fmpz_mat(rows)*W.transpose()).is_zero())
    return W


def section_basis(matrix, representative, degree, m, epsilon, limit=None):
    full = tuple(r for r in matrix if 0 not in r)
    parities = {r[0] == r[1] for r in matrix if 0 in r}
    if len(parities) == 1:
        d = degree-int(True in parities)
        parts = ((degree,0), (d,1), (d,2))
    else:
        parts = tuple((d,k) for k in range(3) for d in (degree,degree-1))
    blocks = [full_basis(full, d, bool(k)) for d,k in parts]
    n = sum(block.nrows() for block in blocks)
    ng = sum(U.nrows() for U, (_,k) in zip(blocks, parts) if not k)
    equations = []
    sign = 1
    for row, branch in zip(matrix, representative):
        if 0 in row:
            for eq in edge_equations(full, parts, row, branch, m):
                v = [0]*n
                for j, x in eq.items():
                    v[j] = x if j < ng else sign*x
                equations.append(v)
            sign = epsilon

    # Discard redundant phase columns. The final vectors put zero in
    # every discarded coordinate. No rank conclusion uses this modulus.
    phase = nmod_mat([row[ng:] for row in equations], 10007)
    reduced, rank = phase.rref()
    pivots = [next(j for j in range(phase.ncols()) if reduced[i,j]) for i in range(rank)]
    selected = list(range(ng)) + [ng+j for j in pivots]
    compact = [[v[j] for j in selected] for v in equations]
    del phase, reduced, equations
    W = integer_kernel(compact, reduce=False) if limit is None else block_kernel(compact)
    require(W.nrows() > 0)
    del compact
    if limit is not None:
        _, T = W.lll(transform=True)
        W = T*W
    columns = {v: j for j,v in enumerate(selected)}
    weights = []
    start = 0
    for block in blocks:
        indices = range(start,start+block.nrows())
        weights.append(fmpz_mat([[W[i,columns[j]] if j in columns else 0 for j in indices]
                                 for i in range(W.nrows())]))
        start += block.nrows()
    if limit is not None:
        # Keep the large coefficient table in blocks during reduction.
        gram = fmpz_mat(W.nrows(), W.nrows())
        for A, block in zip(weights, blocks):
            V = A*block
            gram += V*V.transpose()
        _, T = gram.lll(rep='gram', gram='exact', transform=True)
        short = fmpz_mat(T.tolist()[:limit])
        weights = [short*A for A in weights]
    result = [(A*block).tolist() for A,block in zip(weights,blocks)]
    X = fmpz_mat([sum(r,[]) for r in zip(*result, strict=True)])
    if limit is not None:
        return parts, X
    _, T = X.lll(transform=True)
    return parts, T*X
