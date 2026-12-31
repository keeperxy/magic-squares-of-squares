"""Check signed polynomial obstructions at the second intermediate edge."""

import json
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

from flint import fmpz_poly

ZERO = fmpz_poly([])
ONE = fmpz_poly([1])
T = fmpz_poly([0, 1])

CASES = {
    "N": (15, 1, [(1, 1, 0)], 4, 73**8),
    "D": (13, -1, [(1, 1, 2), (3, 1, 4), (7, 2, 0)], 0, min(73**14, 2857**12, 73**16)),
    "L": (17, 1, [(1, 1, 0), (2, 1, 6)], 0, 73**12),
    "U": (17, 1, [(2, 1, 2), (3, 1, 5), (7, 2, 0)], 0,
          min(73**22, 2857**13, 2857**15, 73**20)),
    "R": (15, 1, [(7, 3, 7)], 0, min(2857**7, 73**14)),
    "S": (16, 1, [(5, 2, 7)], 0, 73**14),
}


def indices(N):
    """Order the terms by g, r, s, u, v, total offset degree, degree in y."""
    for g, r, s, u, v in product(range(4), range(2), range(2), range(2), range(2)):
        cost = r+s+u+v+(g != 0)
        for d in range(0, N-cost+1, 2):
            for j in range(d+1):
                yield g, r, s, u, v, d-j, j, N-cost-d


def divide(polynomial, divisor):
    quotient, remainder = divmod(polynomial, ONE*divisor)
    assert not remainder
    return quotient


def multiply(x, y):
    """Truncated product in the local parameter."""
    return [sum((x[k]*y[j-k] for k in range(j+1)), ZERO) for j in range(len(x))]


def root(x, seed):
    assert x[0] == ONE*seed**2
    y = [ONE*seed]
    for j in range(1, len(x)):
        v = x[j]-sum((y[k]*y[j-k] for k in range(1, j)), ZERO)
        y.append(divide(v, 2*seed))
    return y


def quotient(x, y, seed):
    assert y[0] == ONE*seed
    q = []
    for j in range(len(x)):
        v = x[j]-sum((q[k]*y[j-k] for k in range(j)), ZERO)
        q.append(divide(v, seed))
    return q


def boundary(terms, N, axis, checks, gain, sign):
    """Expand in the specified parameter and enforce the principal parts."""
    if axis == 'p':
        length = max((N*(a+b)+g-1)//(2*min(a,b))+1 for a,b,g in checks)
    elif axis == 'T':
        length = N+gain
    else:
        length = N
    one = [ONE]+[ZERO]*(length-1)
    if axis == 'T':
        # Here T in the code denotes the note's t, an indeterminate.
        t = [T]+[ZERO]*(length-1)
        w = 16*T*(1+T)
        z = [2*(T-1)*w**j if j%2 else ZERO for j in range(length)]
        D = [(T-1)*w**j*(1 if not j else 2) if not j%2 else ZERO
             for j in range(length)]

        def radical(unit):
            a = [divide(x, unit) for x in z]
            r = multiply(a, a)
            r[0] += ONE
            return [unit*x for x in root(r, 1)]

        A, B, C = [radical(u) for u in (ONE, T, T+1)]
    elif axis == 'p':
        scale = 32*T
        t = [ONE, 16*(1-T**2)]+[ZERO]*(length-2)
        D = [ZERO, 16*(1+T**2)]+[ZERO]*(length-2)

        def radical(x, seed):
            radicand = multiply(x, x)
            radicand[2] += scale**2
            return root(radicand, seed)

        A = radical(one, 1)
        B = radical(t, 1)
        C = radical([x+y for x, y in zip(one, t)], 2)
    else:
        scale = 32*T*(1-T**2)
        t = [T]+[ZERO]*(length-1)

        def radical(x, sign):
            ratio, remainder = divmod(scale, x)
            assert not remainder
            # The coefficient of X^(2k) in sqrt(1+X^2) is
            # (-1)^k * binom(2k,k) / (4^k * (1-2k)).
            a = [ZERO]*length
            for k in range((length+1)//2):
                den = 4**k*(1-2*k)
                a[2*k] = sign*x*divide((-1)**k*comb(2*k, k)*ratio**(2*k), den)
            return a

        A = radical(ONE, 1)
        B = radical(T, 1 if axis == 'X' else -1)
        C = radical(1+T, 1 if axis == 'Y' else -1)
        D = radical(1-T, 1 if axis == 'Z' else -1)

    if axis != 'T':
        z = [ZERO, scale]+[ZERO]*(length-2)
    sums = [[ZERO]*length for _ in range(4)]
    powers = [one]
    z_powers = [one]
    for _ in range(N):
        powers.append(multiply(powers[-1], t))
        z_powers.append(multiply(z_powers[-1], z))
    reduced = {}
    for coeff, (g, r, s, u, v, i, j, n) in terms:
        if not coeff or n >= length:
            continue
        key = (r, s, u, v, j)
        if key not in reduced:
            series = powers[j]
            for bit, factor in zip(key[:4], (A, B, C, D)):
                if bit:
                    series = multiply(series, factor)
            reduced[key] = series
        if axis == 'T':
            for k, term in enumerate(multiply(z_powers[n], reduced[key])):
                sums[g][k] += term*coeff
        else:
            factor = coeff*scale**n
            for k, term in enumerate(reduced[key][:length-n]):
                sums[g][n+k] += term*factor
    if axis == 'X':
        assert not any(any(line) for line in sums)
        return
    if axis == 'Z':
        C, D = D, C
        sums[1], sums[2] = sums[2], sums[1]
    E = [a+b for a,b in zip(A,z)]
    seed = 2*sign if axis in ('p', 'T') else -2
    K = root(multiply(E, [2*a+c-d for a, c, d in zip(A, C, D)]), seed)
    ratio = quotient([2*e for e in E], K, seed)
    for l, left, right in ((0, sums[0], multiply(K, sums[1])),
                           (1, sums[3], multiply(ratio, sums[2]))):
        for r, (x, y) in enumerate(zip(left, right)):
            if axis == 'p':
                assert (x+y).degree() <= 2*r
                for j, c in enumerate((x+y).coeffs()):
                    if c:
                        assert all(a*(2*r-j-N)+b*(j+l-N) >= g
                                   for a,b,g in checks)
            elif r+l < length:
                assert x+y == 0


def real_weight(col):
    g, r, s, u, v, i, j, n = col
    return Fraction(i**i*j**j*(1, 3, 3, 1)[g], (i+j)**(i+j))


def taylor(terms, N, e, h, i, j):
    """Expand at a=0, b=2T/(1+T^2) to order four."""
    D, U, V = 1+T*T, 1-T*T, 2*T
    P = 8*U**2
    one = [ONE]+[ZERO]*4
    A = root([ONE, ZERO, -P*P, ZERO, ZERO], 1)

    def edge(sign):
        return root([U*U, -sign*2*V*D*P, -P*P*D*D, ZERO, ZERO], U)

    C, E = edge(1), edge(-1)
    delta = [divide(h*(x-y), 2*D) for x,y in zip(C,E)]
    M = root([divide(x+y, 2) for x,y in zip(A,one)], 1)
    L1 = root([x+y for x,y in zip(A,delta)], 1)
    L2 = root([x-y for x,y in zip(A,delta)], 1)
    factors = (one, multiply(M,L1), multiply(M,L2), multiply(L1,L2))
    basis = {}
    out = [ZERO]*5
    for c, (g,r,s,u,v,a,b,n) in terms:
        if not c or a>4:
            continue
        key = (g,r,u,v)
        if key not in basis:
            row = factors[g]
            for bit, factor in zip((r,u,v), (A,C,E)):
                if bit:
                    row = multiply(row, factor)
            basis[key] = row
        sign = (-1)**((a+b)//2)*e**s*h**(u+v)*(1,2*i,2*j,i*j)[g]
        scale = c*sign*P**a*V**b*U**s*D**(N-b-s-u-v)
        for k, poly in enumerate(basis[key][:5-a]):
            out[a+k] += scale*poly
    return out


def at_three(terms, N):
    """Check all sixteen local choices of the signed roots at three."""
    counts = [0, 0, 0, 0]
    for e, h, i, j in product((-1, 1), repeat=4):
        const = sum(c*e**s*h**(u+v)*(1, 2*i, 2*j, i*j)[g]
                    for c,(g,r,s,u,v,a,b,n) in terms if a+b == 0)
        if const % 3:
            counts[0] += 1
        elif const % 9:
            counts[1] += 1
        else:
            row = taylor(terms, N, e, h, i, j)
            assert row[0][0] == const
            if const % 27:
                assert not any(c % 3 for c in (row[0][2], row[1][1], row[2][0]))
                counts[2] += 1
            else:
                assert not any(row[:4]) and row[4][0] % 3
                counts[3] += 1
    return counts


def verify(name, coeff, degree, sign, checks, gain, lower):
    assert all(type(c) is int for c in coeff)
    terms = list(zip(coeff, indices(degree), strict=True))
    for axis in ('XYZpT' if gain else 'XYZp'):
        boundary(terms, degree, axis, checks, gain, sign)
    counts = at_three(terms, degree)
    weight = sum(abs(c)*real_weight(key) for c,key in terms)
    assert weight < lower
    print(name, degree, len(terms), counts, weight.numerator//weight.denominator+1)


def main():
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    assert len(data) == len(CASES)
    for name, spec in CASES.items():
        verify(name, data[name], *spec)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
