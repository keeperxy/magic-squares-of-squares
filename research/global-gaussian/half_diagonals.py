"""Exact multiplicities on b = ±a for the lifted half-angle sections."""

from functools import cache, lru_cache
from math import comb, factorial

from flint import fmpz_poly

from midpoint import require


# Substitute a=t, b=d*t+4*DELTA*u, d in {1,-1}. RADICALS refers to
# the four possible nonconstant square roots sqrt(1+c*t) at u=0.
V = fmpz_poly([0,1])
RADICALS = (-2, -1, 1, 2)
DELTA = (1-V**2)*(1-4*V**2)
ORDER = 5


def bit(c):
    return 0 if not c else 1 << RADICALS.index(c)


@cache
def paired(mask):
    f = 1+0*V
    for c in RADICALS:
        if mask & bit(c):
            f *= 1+c*V
    return f


def multiply(x, y):
    return tuple(sum(x[j]*y[i-j] for j in range(i+1)) for i in range(ORDER))


@cache
def radical(c, slope, inverse=False):
    """Expand a root relative to its value at u=0."""
    q = DELTA // (1+c*V)
    require(q*(1+c*V) == DELTA)
    seed = -1 if inverse else 1
    out = [1+0*V]
    for i in range(1, ORDER):
        coefficient = 2*(seed-2*(i-1))*slope
        f = out[-1]*q*coefficient
        g = f//i
        require(i*g == f)
        out.append(g)
    return tuple(out)


@cache
def phases(d, sign):
    """Return n! times the u^n coefficients of 2 Re(P0), 2 Im(P0)."""
    if d == sign:
        u, v = bit(1), bit(-1)
        cos = [{u: 1+0*V, v: 1+0*V}]
        sin = [{u: 1+0*V, v: -1+0*V}]
    else:
        cos, sin = [{0: 2+0*V}], [{}]
    # DELTA/(x_b*y_b) = sqrt(1-t^2)*(1-4t^2) times the product
    # of the two reciprocal normalized root series.
    mask = bit(1) | bit(-1)
    inverse = multiply(radical(d, 1, True), radical(-d, -1, True))
    for n in range(ORDER-1):
        for target, source, direction in ((cos, sin, -sign), (sin, cos, sign)):
            entry = {}
            for j in range(n+1):
                scale = direction*(factorial(n)//factorial(j))
                f = scale*(1-4*V**2)*inverse[n-j]
                for m, g in source[j].items():
                    val = f*g*paired(mask & m)
                    entry[m ^ mask] = entry.get(m ^ mask, 0) + val
            target.append(entry)
    return cos, sin


@cache
def root_mask(J, d):
    mask = 0
    values = (1+0*V,) + (0*V,)*(ORDER-1)
    for bits, c, slope in zip(J, (1,d,1+d,1-d), (0,1,1,-1)):
        for s in (1, -1):
            if bits & (1 if s == 1 else 2):
                k = bit(s*c)
                h = paired(mask & k)
                values = tuple(x*h for x in multiply(values, radical(s*c,s*slope)))
                mask ^= k
    return mask, values


@lru_cache(maxsize=24000)
def monomial(term, d):
    J, a, b = term
    mask, roots = root_mask(J, d)
    powers = tuple(V**a*comb(b,k)*(d*V)**(b-k)*(4*DELTA)**k if k <= b else 0
                   for k in range(ORDER))
    return mask, multiply(roots, powers)


def multiplicity(terms, row, center, choice, d):
    """Certify a lower bound for the multiplicity at the signed diagonal."""
    sign, z, s, t, eta = choice
    cos, sin = phases(d, sign)
    groups = ({}, {}, {})
    for (term, kind), x in zip(terms, row, strict=True):
        if not x:
            continue
        J, a, b = term
        factor = sign**(J[1] >> 1)*s**(J[2] >> 1)*t**(J[3] >> 1)
        factor *= (-1)**(z*J[1].bit_count())
        if kind:
            factor *= eta
            if z:
                if kind == 1:
                    factor *= -1
                kind = 3-kind
        mask, values = monomial(term, d)
        A = groups[kind].setdefault(mask, [0]*ORDER)
        for k, v in enumerate(values):
            A[k] += factor*x*v
    for n in range(ORDER):
        result = {0: -center} if n == 0 else {}
        for j, g in groups[0].items():
            result[j] = result.get(j,0) + factorial(n)*g[n]
        for group, phase in zip(groups[1:], (cos,sin)):
            for m, h in group.items():
                for j in range(n+1):
                    f = (factorial(n)//factorial(j))*h[n-j]
                    for q, g in phase[j].items():
                        k = m ^ q
                        result[k] = result.get(k,0) + paired(m & q)*f*g
        if any(result.values()):
            return n
    return ORDER
