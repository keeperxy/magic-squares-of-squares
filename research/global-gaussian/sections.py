"""Find regular functions at the specified signed boundary components.

This is the section-construction part of one-full.md. Checks of the sections
use exact identities. The modular pivot selection and lattice reductions
only choose candidate vectors.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache, lru_cache
from itertools import product
from math import gcd, lcm, prod

from flint import fmpz_mat, nmod_mat

from midpoint import COLUMNS, MULT, SIGNS, SWITCHES, require


# Write D = M H + N h at a midpoint with exceptional offset h.
N = ((1,0,1,1), (0,1,1,-1), (0,1,1,-1), (0,-1,-1,1))


def monomials(degree):
    """J uses bit 0 for x_j, bit 1 for y_j. Last powers are for a and b."""
    for J in product(range(4), repeat=4):
        weight = sum(v.bit_count() for v in J)
        for a in range((degree-weight)//2 + 1):
            for b in range((degree-weight)//2 + 1 - a):
                d = weight + 2*(a+b)
                if d and d % 2 == degree % 2:
                    yield J, a, b


@cache
def terms(degree):
    return tuple(monomials(degree))


ONES = (1,)*4


def active(row):
    if 0 not in row:
        return []
    return [j for j, v in enumerate(MULT[row.index(0)]) if abs(v) == 1]


def branches(row):
    """Possible signs up to common negation and conjugation of sqrt(2)."""
    tail = active(row)[1:]
    for signs in product(SIGNS, repeat=len(tail)):
        t = list(ONES)
        for j, s in zip(tail, signs):
            t[j] = s
        yield tuple(t)


def orbits(matrix):
    """Group by simultaneous sign changes of both roots in each slot."""
    result = defaultdict(list)
    for choices in product(*(branches(r) for r in matrix)):
        images = []
        for z in SWITCHES:
            target = []
            for row, choice in zip(matrix, choices):
                slots = active(row)
                b = list(ONES)
                for j in slots:
                    k = slots[0]
                    b[j] = choice[j]*z[j]*choice[k]*z[k]
                target.append(tuple(b))
            images.append((tuple(target), z))
        representative, transform = min(images)
        result[representative].append(transform)
    return result


def twist(basis, signs, z, degree=6):
    """Return to the roots all congruent to 1 modulo 4."""
    multipliers = [prod(z[j]**J[j].bit_count() * signs[j]**(J[j] >> 1)
                        for j in COLUMNS) for J, a, b in terms(degree)]
    return fmpz_mat([[x*y for x, y in zip(row, multipliers)] for row in basis.tolist()])


def multiply(a, b, n):
    c = [0]*(n+1)
    for j, u in enumerate(a):
        if u:
            for k, v in enumerate(b[:n+1-j]):
                if v:
                    c[j+k] += u*v
    return c


@cache
def root(v, n):
    """sqrt(1 + v T) modulo T^(n+1)."""
    b = [1]
    for k in range(1, n+1):
        b.append(b[-1]*v*Fraction(3-2*k, 2*k))
    return tuple(b)


ZERO = ((0,)*4, 0, 0)


@cache
def with_constant(degree):
    return terms(degree) + ((ZERO,) if degree % 2 == 0 else ())


def principal_parts(row, branch, degree, through_zero=False):
    """Expand the monomials through T^-1 or include T^0 as well."""
    basis = with_constant(degree) if through_zero else terms(degree)
    rows = defaultdict(dict)
    o = row.index(0) if 0 in row else None
    samples = range(degree+1) if o is not None else range(2, 2*degree+6)
    for t in samples:
        if o is None:
            D, E = (1,t,1+t,1-t), (0,)*4
        else:
            D, E = MULT[o], tuple(t*a for a in N[o])
        for idx, (J, a, b) in enumerate(basis):
            m = sum(q.bit_count() for j, q in enumerate(J) if j != o) + 2*(a+b)
            n = (m-int(not through_zero))//2
            if n < 0:
                continue
            f, factor, ip, twos, mask = [1], 1, 0, 0, 0
            for j, bit in enumerate(J):
                if not bit or j == o:
                    continue
                x = root(Fraction(E[j]+1, D[j]), n)
                y = root(Fraction(E[j]-1, D[j]), n)
                if bit == 3:
                    factor *= -row[j]*D[j]
                    ip += 1
                    f = multiply(f, multiply(x, y, n), n)
                else:
                    if o is None:
                        mask |= 1 << j
                    else:
                        ip += int(D[j] < 0)
                        twos += int(abs(D[j]) == 2)
                        factor *= branch[j]
                    if bit == 2:
                        factor *= -row[j]
                        ip += 1
                    f = multiply(f, x if bit == 1 else y, n)
            for k, power in enumerate((a,b)):
                for _ in range(power):
                    f = multiply(f, [D[k], E[k]], n)
            factor *= 2**(twos//2)*(-1)**(ip//2)
            for j, w in enumerate(f):
                if w:
                    key = (t, mask if o is None else J[o], twos % 2, ip % 2, 2*j-m)
                    rows[key][idx] = w*factor
    return rows


@lru_cache(maxsize=24)
def constraints(row, branch, degree=6):
    """Return the integer coefficient matrix for all negative powers."""
    rows = principal_parts(row, branch, degree)
    result = []
    for sparse in rows.values():
        d = lcm(*(x.denominator for x in sparse.values()))
        r = [0]*len(terms(degree))
        for j, x in sparse.items():
            r[j] = int(d*x)
        g = gcd(*r)
        result.append([v//g for v in r])
    return result


def regular_functions(matrix, representative, degree=6):
    """Compute an integral basis and verify every original constraint."""
    coeff = [c for r, b in zip(matrix, representative) for c in constraints(r, b, degree)]
    basis = integer_kernel(coeff)
    require(basis.nrows() > 0)
    return basis


def integer_kernel(coeff, reduce=True):
    """Select integer vectors and check them against the whole matrix."""
    width = len(coeff[0])
    echelon, rank = nmod_mat(coeff, 10007).transpose().rref()
    pivots = [next(j for j in range(len(coeff)) if echelon[i,j]) for i in range(rank)]
    kernel, h = fmpz_mat([coeff[j] for j in pivots]).nullspace()
    if not h:
        return fmpz_mat(0, width)
    # Saturate in the ambient integer lattice using the row lattice of R.
    rows = []
    for j in range(h):
        r = [int(kernel[i,j]) for i in range(width)]
        g = gcd(*r)
        rows.append([x//g for x in r])
    R = fmpz_mat(rows).transpose()
    H = R.hnf()
    G = fmpz_mat([[H[i,j] for j in range(h)] for i in range(h)])
    U = (R*G.inv()).transpose()
    basis = fmpz_mat([[int(x) for x in r] for r in U.tolist()])
    if reduce:
        basis = basis.lll()
    require((fmpz_mat(coeff)*basis.transpose()).is_zero())
    return basis
