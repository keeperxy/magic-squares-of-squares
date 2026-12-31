"""Axial obstruction at a positive intermediate edge. Requires python-flint."""

from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_mpoly_ctx, fmpz_poly

from edge_intermediate import candidates, edge_primes

ctx.threads = 1
SIGNS = ((1, 1), (-1, -1), (1, -1), (-1, 1))
POWER = 40
SMALL = (2857, 4201, 4657)
ring = fmpz_mpoly_ctx.get(("x", "y"))


def substitute(polys, h, num, den):
    n = len(polys[0])-1
    hp = [h**i for i in range(n+1)]
    factors = [num**j * den**(n-j) for j in range(n+1)]
    return [sum(f * sum(c * p for c, p in zip(row, hp))
                for f, row in zip(factors, poly)) for poly in polys]


def boundary(polys):
    n = len(polys[0])-1
    h, t = ring.gens()
    C, E = (t + 1)**2, t*t - 1
    a = 4*t - h*C
    F = h*(h*(C+4*t)-4*t)*a*(64*h*(1-h)**2*t*t + (1-2*h)**2*C*a)
    B = 16*t*t*(1-h)
    v = substitute(polys, h, C*a, B)
    P = B*(16*t*t*v[0] + 4*t*h*C*v[1] + 4*t*h*E*v[2] + E*a*v[3])
    Q = 16*t*t*v[4] + 4*t*C*v[5] + 4*t*E*v[6] + h*C*E*v[7]
    M = 256*t**4*(1-h)*B**n
    norm = P**2 - F*Q**2
    orders = []
    for u, w, lead in ((-1, 0, 2*h**3*E*(t*t+6*t+1)),
                       (0, 1, (2*h-1)*h**2), (-1, 10, 2*h**3)):
        def order(poly):
            return min(u*i+w*j for i, j in poly.to_dict())

        def first(poly):
            deg = order(poly)
            return ring.from_dict({(i, j): c for (i, j), c in poly.to_dict().items()
                                   if u*i+w*j == deg})

        assert first(F) == lead**2 and first(P) == -first(Q)*lead
        g = int(order(norm) - order(P) - order(M))
        assert g >= 0
        orders.append(g)
    assert orders == [0, 0, 8]

    # The last weights (-1, 10) give the first part of (P-Q*z)*M.
    # Work in characteristic zero before reducing the quotient.
    c, d = int(P.to_dict()[27, 44]), int(M.to_dict()[27, 56])
    assert c*d and first(P) == c*h**27*t**44 and first(M) == d*h**27*t**56
    lead = Fraction(int(norm.to_dict()[46, 100]), 2*c*d)
    assert lead.denominator & (lead.denominator-1) == 0
    assert all(lead.numerator % p == 0 for p in SMALL)
    return orders, lead


def root2(n, bits):
    """Lift the square root congruent to one modulo four."""
    assert n % 8 == 1
    v = 1
    for i in range(2, bits):
        if (n-v*v) % (1 << (i+2)):
            v += 1 << i
    assert (v*v-n) % (1 << (bits+1)) == 0
    return v


def local(polys, pair, a, b):
    i, j = pair
    modulus = 1 << POWER
    A = root2((1+root2(1-a*a, POWER+4))//2, POWER+2)
    rc = root2(1-(a+b)**2, POWER+4)
    rd = root2(1-(a-b)**2, POWER+4)
    w, D = (rc+rd)//2, (rc-rd)//2
    ra = 2*A*A-1
    plus = i*root2(ra+D, POWER+1)
    minus = j*root2(ra-D, POWER+1)
    V, U = (plus+minus)//2, (plus-minus)//2
    x, rho = A*A % modulus, A*V % modulus
    h, W = (x-V*V) % modulus, (a*a+w*w) % modulus
    q = root2(1-b*b, POWER)*U*w*pow(A*(1-2*h), -1, modulus) % modulus
    s = rho*(1-h)*W*pow(x, -1, modulus) % modulus
    factors = (1, x, rho, s, h*q, x*q, rho*q, x*rho*q)
    total = 0
    for poly, factor in zip(polys, factors):
        value = 0
        for row in reversed(poly):
            r = 0
            for c in reversed(row):
                r = (r*h+c) % modulus
            value = (value*W+r) % modulus
        total += value*factor
    return total % modulus


def dyadic(polys, pair):
    degree = (POWER-1)//2
    for i in range(degree+1):
        for j in range(degree+1-i):
            assert local(polys, pair, 16*i, 16*j) == 0
    return (degree+1)*(degree+2)//2


def at_three(polys):
    residues = []
    for V, U in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        h = 1 - V*V
        q = U*(1-2*h)
        factors = (1, 1, V, V*(1-h), h*q, q, V*q, V*q)
        value = sum(b*c*h**i for b, poly in zip(factors, polys)
                    for row in poly for i, c in enumerate(row))
        residues.append(value % 3)
    assert all(residues)
    return residues


@lru_cache(None)
def transform(n, start, scale):
    z = fmpz_poly([0, 1])
    return fmpz_mat([((start+(start+1)*z)**j * (scale*(1+z))**(n-j)).coeffs()
                     for j in range(n+1)]).transpose()


def positive(poly):
    n = int(max(poly.degrees()))
    coeff = poly.to_dict()
    mat = fmpz_mat([[coeff.get((i, j), 0) for j in range(n+1)] for i in range(n+1)])
    for i in (0, 1):
        for j in (0, 1):
            box = transform(n, i, 4)*mat*transform(n, j, 2).transpose()
            assert min(box.entries()) > 0


def real_bound(polys, bound):
    n = len(polys[0])-1
    l, y = ring.gens()
    u = 1-l
    x = 1-l*y
    for h in (l, u):
        p = substitute(polys, h, x*y, u)
        a = u*(p[0] + x*p[1])
        b = u*p[2] + (u if h == l else l)*y*p[3]
        c = u*(h*p[4] + x*p[5])
        d = u*(p[6] + x*p[7])
        rho2 = x*(x-h)
        z2num = (x+h-1)*y*(4*h*u*(1-h) + (1-2*h)**2*x*y)
        sq = u**2*(a*a + rho2*b*b) + z2num*(c*c + rho2*d*d)
        positive(bound**2*u**(2*n+4) - 4*sq)


def main():
    edge_primes()
    assert tuple(p for p, _, _ in candidates(73**2-1, True)) == SMALL
    assert min(SMALL)**9 > 73**16
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert len(data) == len(SIGNS)
    for pair, polys in zip(SIGNS, data):
        assert len(polys) == 8 and all(len(p) == 27 for p in polys)
        assert all(len(row) == 27 for p in polys for row in p)
        assert all(type(x) is int for p in polys for row in p for x in row)
        orders, lead = boundary(polys)
        real_bound(polys, (1 << POWER)*73**16)
        print(pair, orders, lead, dyadic(polys, pair), at_three(polys))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
