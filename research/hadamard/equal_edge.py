"""Verify the integer polynomial at the three full directions and one balanced edge."""
from itertools import product
from math import comb, gcd, isqrt
from pathlib import Path

from flint import fmpz_poly

N, GAIN = 13, 2
ZERO = fmpz_poly([])
ONE = fmpz_poly([1])
T = fmpz_poly([0, 1])


def indices():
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
    y = [ONE*seed]
    for j in range(1, len(x)):
        v = x[j]-sum((y[k]*y[j-k] for k in range(1, j)), ZERO)
        y.append(divide(v, 2*seed))
    assert multiply(y, y) == x
    return y


def quotient(x, y, seed):
    assert y[0] == ONE*seed
    q = []
    for j in range(len(x)):
        v = x[j]-sum((q[k]*y[j-k] for k in range(j)), ZERO)
        q.append(divide(v, seed))
    assert multiply(q, y) == x
    return q


def boundary(terms, axis):
    """All arrays are coefficients of the variable z / scale, starting at degree zero."""
    length = N+GAIN if axis == 'p' else N
    one = [ONE]+[ZERO]*(length-1)
    if axis == 'p':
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

    sums = [[ZERO]*length for _ in range(4)]
    powers = [one]
    for _ in range(N):
        powers.append(multiply(powers[-1], t))
    reduced = {}
    for coeff, (g, r, s, u, v, i, j, n) in terms:
        if n >= length:
            continue
        key = (r, s, u, v, j)
        if key not in reduced:
            series = powers[j]
            for bit, factor in zip(key[:4], (A, B, C, D)):
                if bit:
                    series = multiply(series, factor)
            reduced[key] = series
        factor = coeff*scale**n
        for k, term in enumerate(reduced[key][:length-n]):
            sums[g][n+k] += term*factor
    if axis == 'X':
        assert not any(any(line) for line in sums)
        return
    if axis == 'Z':
        C, D = D, C
        sums[1], sums[2] = sums[2], sums[1]
    E = A.copy()
    E[1] += scale
    seed = 2 if axis == 'p' else -2
    K = root(multiply(E, [2*a+c-d for a, c, d in zip(A, C, D)]), seed)
    ratio = quotient([2*e for e in E], K, seed)
    assert all(x+y == 0 for x, y in zip(sums[0], multiply(K, sums[1])))
    cut = length if axis == 'p' else length-1
    assert all(x+y == 0 for x, y in zip(sums[3][:cut], multiply(ratio, sums[2])))


def origin(terms, A, B, C, D, K, L, H):
    return sum(coeff*A**r*B**s*C**u*D**v*(1, K, L, H)[g]
               for coeff, (g, r, s, u, v, i, j, n) in terms if i+j == 0)


def verify(terms):
    for axis in 'XYZp':
        boundary(terms, axis)
    for e in (-1, 1):
        for i, j in product((-1, 1), repeat=2):
            assert origin(terms, 1, -1, e, e, 2*i, 2*j, i*j) % 3
        assert origin(terms, -1, 1, -e, e, 0, 0, 0) % 3
    # Bound four times the absolute value using |ab| <= 1/4.
    bound = sum(abs(c)*(1, 3, 3, 1)[g]*(1 if i and j else 4)
                for c, (g, r, s, u, v, i, j, n) in terms)
    limit = isqrt(isqrt(bound//4))
    assert 4*limit**4 <= bound < 4*(limit+1)**4
    print(N, GAIN, len(terms), bound, limit)
    return limit


def prime_power(n):
    p = next((q for q in range(2, isqrt(n)+1) if n % q == 0), n)
    while n % p == 0:
        n //= p
    return n == 1


def disks(limit):
    count = points = squares = survivors = 0
    for s in range(2, isqrt(limit)+1, 2):
        for r in range(1, isqrt(limit-s*s)+1, 2):
            P = r*r+s*s
            if gcd(r, s) != 1 or not prime_power(P):
                continue
            # Map i to its image modulo rho = r + i*s.
            i = -r*pow(s, -1, P) % P
            assert (i*i+1) % P == 0
            roots = [t for t in range(P) if (2*t*t-1) % P == 0]
            if not roots:
                continue
            assert len(roots) == 2 and sum(roots) == P
            # Replacing w by -w preserves both tests.
            c = roots[0]*pow(r-i*s, 2, P) % P
            D = P*P
            A, B = r*r-s*s, 2*r*s
            count += 1
            for b in range(1-2*P, 2*P):
                radius = isqrt(4*D-1-b*b)
                start = (c-i*b+radius) % P - radius
                for a in range(start, radius+1, P):
                    points += 1
                    F, G = a*A-b*B, b*A+a*B
                    U = a*a+b*b
                    R, I = (D-U)*F, -G*U
                    norm = R*R+I*I
                    if norm and isqrt(norm//P)**2*P == norm:
                        squares += 1
                        if 2*norm > P**7*gcd(R, I)**2:
                            survivors += 1
    print(count, points, squares, survivors)
    assert survivors == 0


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    data = Path(__file__).with_suffix('.txt').read_text().split()
    limit = verify(list(zip(map(int, data), indices(), strict=True)))
    disks(limit)
