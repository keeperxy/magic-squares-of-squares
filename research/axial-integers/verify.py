"""Finite checks for the proposed axial integer obstruction. Requires python-flint."""

from functools import lru_cache
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_mpoly_ctx, fmpz_poly

ctx.threads = 1
ring = fmpz_mpoly_ctx.get(("x", "y"))
signs = ((1, 1), (-1, -1), (1, -1), (-1, 1))


def certificates():
    lines = iter(Path(__file__).with_name("coefficients.txt").read_text().splitlines())
    for pair in signs:
        i, j, power = map(int, next(lines).split())
        assert (i, j) == pair and power > 0
        polys = []
        for _ in range(8):
            rows = [list(map(int, next(lines).split())) for _ in range(21)]
            assert all(1 <= len(row) <= 21 for row in rows)
            polys.append(rows)
        yield pair, power, polys
    assert next(lines, None) is None


def substitute(polys, h, num, den):
    """Return den^20 P(h, num/den) for each P."""
    hp = [h**i for i in range(21)]
    factors = [num**j * den**(20-j) for j in range(21)]
    return [sum(f * sum(c * p for c, p in zip(row, hp))
                for f, row in zip(factors, poly)) for poly in polys]


def boundary(polys):
    h, t = ring.gens()
    C, E = (t + 1)**2, t*t - 1
    a = 4*t - h*C
    F = h*(h*(C+4*t)-4*t)*a*(64*h*(1-h)**2*t*t + (1-2*h)**2*C*a)
    B = 16*t*t*(1-h)
    v = substitute(polys, h, C*a, B)
    P = B*(16*t*t*v[0] + 4*t*h*C*v[1] + 4*t*h*E*v[2] + E*a*v[3])
    Q = 16*t*t*v[4] + 4*t*C*v[5] + 4*t*E*v[6] + h*C*E*v[7]
    M = 256*t**4*(1-h)*B**20
    norm = P**2 - F*Q**2
    orders = []
    for axis, lead in enumerate((2*h**3*E*(t*t+6*t+1), (2*h-1)*h**2)):
        def order(poly):
            return min((2*axis-1)*k[axis] for k in poly.to_dict())

        def first(poly):
            deg = order(poly)
            return ring.from_dict({k: c for k, c in poly.to_dict().items()
                                   if (2*axis-1)*k[axis] == deg})

        assert first(F) == lead**2 and first(P) == -first(Q)*lead
        assert order(norm) >= order(P) + order(M)
        orders.append(tuple(int(order(u)) for u in (P, Q, M, norm)))
    return orders


def evaluate(polys, h, W, factors, modulus=None):
    total = 0
    for p, f in zip(polys, factors):
        val = 0
        for row in reversed(p):
            x = 0
            for c in reversed(row):
                x = x*h + c
                if modulus:
                    x %= modulus
            val = val*W + x
            if modulus:
                val %= modulus
        total += f*val
    return total if modulus is None else total % modulus


def root2(n, bits):
    """Return the root congruent to 1 mod 4, to the requested precision."""
    assert n % 8 == 1
    v = 1
    for i in range(2, bits):
        if (n - v*v) % (1 << (i+2)):
            v += 1 << i
    assert (v*v - n) % (1 << (bits+1)) == 0
    return v


def local(polys, pair, a, b, power=None):
    i, j = pair
    if power is None:
        m = 27
        assert a % 3 == b % 3 == 0

        def root(n, extra):
            assert (n-1) % 9 == 0
            return (1 + 14*(n-1)) % m

        def half(n):
            return (14*n) % m
    else:
        m = 1 << power

        def root(n, extra):
            return root2(n, power + extra)

        def half(n):
            assert n % 2 == 0
            return n // 2

    A = root(half(1 + root(1-a*a, 4)), 2)
    rc = root(1-(a+b)**2, 4)
    rd = root(1-(a-b)**2, 4)
    w, D = half(rc+rd), half(rc-rd)
    ra = 2*A*A-1
    plus = i*root(ra+D, 1)
    minus = j*root(ra-D, 1)
    V, U = half(plus+minus), half(plus-minus)
    h, W = (A*A - V*V) % m, (a*a + w*w) % m
    x, rho = A*A % m, A*V % m
    z = root(1-b*b, 0)*U*w*pow(A*(1-2*h), -1, m) % m
    s = rho*(1-h)*W*pow(x, -1, m) % m
    return evaluate(polys, h, W, (1, x, rho, s, h*z, x*z, rho*z, rho*x*z), m)


def dyadic(polys, pair, power):
    degree = (power-1)//4
    for i in range(degree+1):
        for j in range(degree+1-i):
            assert local(polys, pair, 64*i, 64*j, power) == 0
    return (degree+1)*(degree+2)//2


def at_three(polys, pair):
    for i, j in signs:
        V, U = (i+j)//2, (i-j)//2
        h = 1-V*V
        z = U*(1-2*h)
        c = evaluate(polys, h, 1, (1, 1, V, V*(1-h), h*z, z, V*z, V*z))
        if (i, j) == pair:
            assert c == 0
        else:
            assert c % 3
    jet = [local(polys, pair, a, b) for a, b in ((3, 0), (0, 3), (3, 3), (3, -3))]
    assert all(v in (9, 18) for v in jet)
    return [v//9 for v in jet]


@lru_cache(None)
def transform(n, start, scale):
    """Column j gives (start+(start+1)z)^j (scale(1+z))^(n-j)."""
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


def real_bound(polys, power):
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
        positive(2**(2*power)*u**44 - 4*sq)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for pair, power, polys in certificates():
        print(f"Signs {pair}, exponent {power}")
        print("  Boundary orders", boundary(polys))
        print("  Dyadic evaluations", dyadic(polys, pair, power))
        print("  Quadratic values mod 3", at_three(polys, pair))
        real_bound(polys, power)
        print("  Strict real bound verified")
