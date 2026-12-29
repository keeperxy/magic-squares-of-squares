"""Finite certificate for the proposed mixed axial obstruction. Requires python-flint."""

from functools import lru_cache
from math import comb
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_mpoly_ctx, fmpz_poly

ctx.threads = 1
ring = fmpz_mpoly_ctx.get(("x", "y"))
weights = [1, 1, 1, 1, 3, 3, 3, 3, 6, 6, 6, 6, 4, 4, 4, 4]


def read():
    polys = None
    for line in Path(__file__).with_name("coefficients.txt").read_text().splitlines():
        if line.startswith("#"):
            if polys is not None:
                yield case, int(eps), int(sign), int(power), polys
            case, eps, sign, power = line[1:].split()
            polys = [{} for _ in weights]
        else:
            k, j, *row = map(int, line.split())
            assert 0 <= k < len(polys) and j >= 0 and row
            for i, c in enumerate(row):
                if c:
                    assert (i, j) not in polys[k]
                    polys[k][i, j] = c
    yield case, int(eps), int(sign), int(power), polys


def pair(p, q, square, leading_root, weight, limit):
    def degree(u):
        return max(i + weight*j for i, j in u.to_dict())

    def first(u):
        d = degree(u)
        return ring.from_dict({k: c for k, c in u.to_dict().items()
                               if k[0] + weight*k[1] == d})

    assert first(square) == leading_root**2
    if degree(p) <= limit and degree(q) + degree(leading_root) <= limit:
        return
    assert first(p) == -leading_root * first(q)
    assert degree(p**2 - square*q**2) <= degree(p) + limit


def matching_plus(a, b, c, d):
    """Expand only the selected majority branch at Y+."""
    r = fmpz_poly([0, 1])
    one = r**0
    n = int(max(i-j+h for h, p in zip((0, 1, 1, 2), (a, b, c, d))
                for i, j in p.to_dict()))
    assert n > 0

    def mul(f, g):
        return [sum((f[i]*g[k-i] for i in range(max(k-len(g)+1, 0), min(k+1, len(f)))),
                    one*0) for k in range(n)]

    def root(f):
        assert f[0] == 1
        series = [one]
        for k in range(1, n):
            value = (f[k] if k < len(f) else 0) - sum(
                (series[i]*series[k-i] for i in range(1, k)), one*0)
            term = value // 2
            assert term*2 == value
            series.append(term)
        return series

    scale = 4*r
    z = root([one, 2*scale, r*scale**2])
    h = root(mul([one, -2*scale, r*scale**2],
                 [one, 0, (4-2*r)*scale**2 - 64*r, 0, r**2*scale**4]))

    def terms(p, shift):
        result = [one*0 for _ in range(n)]
        for (i, j), coeff in p.to_dict().items():
            k = n - int(i) + int(j) - shift
            if k < n:
                result[k] += coeff * r**int(j)
        return [v*scale**i for i, v in enumerate(result)]

    series = (terms(a, 0), mul(terms(b, 1), z), mul(terms(c, 1), h),
              mul(terms(d, 2), mul(z, h)))
    assert all(v - w - r*u + r*t == 0 for v, w, u, t in zip(*series))


def boundary(polys, case):
    x, y = ring.gens()
    R, D = x+y, x-y  # Twice the coordinates in the proof.
    S, N = 1-x*y, 4-R**2
    Z = x*(R+2)
    U = y*(2-R)*(4*S**2 + x*y*N)
    F = Z*U
    L = max(j for p in polys for _, j in p)
    frames = {(i, j): 4**(L-j)*S**(L-j+i)*N**j for p in polys for i, j in p}
    v = [sum((c*frames[k] for k, c in p.items()), x*0) for p in polys]
    a = 2*S*(2*v[0] + R*v[1] + D*v[2]) + R*D*S*v[3]
    b = 2*S*(2*v[4] + R*v[5] + D*v[6]) + D*(2-R)*v[7]
    c = 2*(2+R)*v[8] + 4*S*v[9] + 2*D*v[10] + R*D*v[11]
    d = 4*v[12] + 2*R*v[13] + 2*D*v[14] + R*D*v[15]
    g = -x*y*(x*x-y*y)
    pair(a, d, F, g, 1, 2*L+2)
    pair(b*Z, c, F, g, 1, 2*L+3)
    if case == "b":
        pair(a, b, Z, -x, -1, 0)
        pair(c, d, Z, -x, -1, -1)
        pair(a, c, U, -x*x*y, -1, 0)
        pair(b, d, U, -x*x*y, -1, -1)
    else:
        assert case == "c"

        def rev(p):
            return ring.from_dict({(j, i): v for (i, j), v in p.to_dict().items()})

        pair(rev(a), rev(d), rev(F), x**3*y, -1, 0)
        pair(rev(b*Z), rev(c), rev(F), x**3*y, -1, 0)
        matching_plus(a, b, c, d)


def root2(n, bits):
    assert n % 8 == 1
    v = 1
    for k in range(2, bits):
        if (v*v-n) % (1 << (k+2)):
            v += 1 << k
    assert (v*v-n) % (1 << (bits+1)) == 0
    return v


def evaluate(polys, a, b, eps, sign, power=None):
    if power:
        mod = 1 << power

        def root(v):
            return root2(v, power+8)

        def half(v):
            assert v % 2 == 0
            return v // 2
    else:
        mod = 81

        def root(v):
            assert v % 9 == 1
            return (1 + 41*(v-1)) % mod

        def half(v):
            return 41*v % mod

    R, B = root(1-a*a), eps*root(1-b*b)
    c, d = root(1-(a+b)**2), root(1-(a-b)**2)
    w, D = half(c+d), half(c-d)
    A, p = root(half(1+R)), sign*root(R+D)
    z = 2*A*p
    W, S = (a*a + w*w) % mod, (a*a + D*D) % mod
    v = W*pow(half(1+R), -1, mod)*A*p % mod
    h = 2*w*B*pow(A*p, -1, mod) % mod
    g = 4*w*B % mod
    factors = [1, R, D, R*D, z, R*z, D*z, v*D,
               h*(1+R), h*S, h*D, h*R*D, g, g*R, g*D, g*R*D]
    powers = {(i, j): pow(S, i, mod)*pow(W, j, mod) % mod
              for poly in polys for i, j in poly}
    return sum(f*sum(c*powers[k] for k, c in poly.items())
               for poly, f in zip(polys, factors)) % mod


def double_zero(polys):
    """The functions on the exceptional branch vanish to order two along a = 0."""
    w = fmpz_poly([0, 1])
    constant = [1, 1, 0, 0, -2, -2, 0, 0, 4*w, 0, 0, 0, -4*w, -4*w, 0, 0]
    linear = [0, 0, 1, 1, -1, -1, -2, -w, -2*w, 0, 2*w, 2*w, 0, 0, -4*w, -4*w]
    for factors in (constant, linear):
        assert sum(c*x*w**j for p, x in zip(polys, factors)
                   for (i, j), c in p.items() if not i) == 0


def at_three(polys, eps, sign, case):
    def origin(i):
        values = [1, 1, 0, 0, 2*i, 2*i, 0, 0, 4*i*eps, 0, 0, 0, 4*eps, 4*eps, 0, 0]
        return sum(c*x for p, x in zip(polys, values) for (a, b), c in p.items() if not a)

    assert origin(sign) == 0
    directions = [(1, u) for u in range(9)] + [(3*u, 1) for u in range(3)]
    passed = [bool(evaluate(polys, 3*a, 3*b, eps, sign)) for a, b in directions]
    if (case, eps, sign) == ("c", -1, -1):
        double_zero(polys)
        assert evaluate(polys, 3, 0, eps, sign) % 27 in (9, 18)
        passed = [True]*12
    passed.append(origin(-sign) % 9 != 0)
    return sum(1 << j for j, success in enumerate(passed) if success)


def dyadic(polys, eps, sign, power):
    assert power > 0
    degree = (power-1)//2
    for u in range(degree+1):
        for v in range(degree+1-u):
            assert evaluate(polys, 16*u, 16*v, eps, sign, power) == 0


@lru_cache(None)
def transform(n, start):
    z = fmpz_poly([0, 1])
    return fmpz_mat([((start+(start+1)*z)**j*(2*(1+z))**(n-j)).coeffs()
                     for j in range(n+1)]).transpose()


def real_bound(polys, power):
    n = max(max(i, j) for p in polys for i, j in p)
    matrices = [fmpz_mat([[p.get((i, j), 0) for j in range(n+1)] for i in range(n+1)])
                for p in polys]
    limit = [comb(n, i)*comb(n, j)*2**(2*n+power) for i in range(n+1) for j in range(n+1)]
    for i in (0, 1):
        for j in (0, 1):
            bound = [0]*len(limit)
            for weight, matrix in zip(weights, matrices):
                table = transform(n, i)*matrix*transform(n, j).transpose()
                for k, entry in enumerate(table.entries()):
                    bound[k] += weight*abs(entry)
            assert all(x < y for x, y in zip(bound, limit))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    covered = {(case, eps, sign): 0 for case in ("b", "c")
               for eps in (1, -1) for sign in (1, -1)}
    for case, eps, sign, power, polys in read():
        boundary(polys, case)
        dyadic(polys, eps, sign, power)
        real_bound(polys, power)
        mask = at_three(polys, eps, sign, case)
        covered[case, eps, sign] |= mask
        print(f"Case {case}, parity {eps}, sign {sign}, exponent {power}, mask {mask:#06x}")
    assert all(mask == 0x1fff for mask in covered.values())
    print("All checks passed.")
