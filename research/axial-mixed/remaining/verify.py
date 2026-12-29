"""Finite checks for the proposed mixed axial obstruction in five cases.

AI-generated, unrefereed. Run with assertions enabled and python-flint.
"""

from functools import lru_cache
from math import comb
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_mpoly_ctx, fmpz_poly

ctx.threads = 1
ring = fmpz_mpoly_ctx.get(("x", "y"))
x, y = ring.gens()
S, N = 1-x*y, 4-(x+y)**2
R, D = x+y, x-y  # Twice the coordinates R, D of the proof.
Z, C = x*(2+R), x*y*N
r = fmpz_poly([0, 1])
one = r**0
weights = [1]*4 + [3]*4 + [6]*4 + [4]*4 + [1]*8 + [3]*8
cases = ("a1", "d1", "d-1", "e", "f")


def read():
    polys = None
    for line in Path(__file__).with_name("coefficients.txt").read_text().splitlines():
        if line.startswith("#"):
            if polys is not None:
                yield (*header, polys)
            name, *numbers = line[1:].split()
            header = (name, *map(int, numbers))
            polys = [{} for _ in weights]
        else:
            k, j, *row = map(int, line.split())
            assert 0 <= k < len(polys) and j >= 0 and row
            for i, c in enumerate(row):
                if c:
                    assert (i, j) not in polys[k]
                    polys[k][i, j] = c
    yield (*header, polys)


def clear(polys):
    """Clear the denominator 4S(4S)^L and return the eight polynomial parts."""
    L = max(j for p in polys for _, j in p)
    keys = {key for p in polys for key in p}
    powers = [S**j for j in range(max(a+L for a, _ in keys)+1)]
    n = [N**i * 4**(L-i) for i in range(L+1)]
    frames = {(a, b): powers[a+L-b]*n[b] for a, b in keys}
    v = [sum((c*frames[k] for k, c in p.items()), x*0) for p in polys]

    def plain(k):
        return 2*S*(2*v[k]+R*v[k+1]+D*v[k+2]) + R*D*S*v[k+3]

    def rad(k):
        return 2*S*(2*v[k]+R*v[k+1]+D*v[k+2]) + D*(2-R)*v[k+3]

    def inv(k):
        return 2*(2+R)*v[k] + 4*S*v[k+1] + 2*D*v[k+2] + R*D*v[k+3]

    g = 4*v[12] + 2*R*v[13] + 2*D*v[14] + R*D*v[15]
    return 2*L+2, (plain(0), rad(4), inv(8), g,
                   plain(16), plain(20), 2*inv(24), rad(28))


def check(terms, limit, mode):
    """Bound the pole degree of a sum of P(x,y) times radical products / t^shift."""
    def degree(i, j):
        if mode == "X":
            return i+j
        return i-j if mode == "Y+" else j-i

    n = int(max(degree(i, j)+k for p, k, _, _ in terms for i, j in p.to_dict()))
    length = n-limit
    if length <= 0:
        return
    scale = 4*r*(1-r*r) if mode == "X" else 4*r

    def mul(a, b):
        return [sum((a[i]*b[j-i] for i in range(max(j+1-len(b), 0), min(j+1, len(a)))),
                    one*0) for j in range(length)]

    def root(a, b, base):
        # Coefficients of sqrt(a/b) in the scaled parameter.
        out, sq = [base], [base**2]
        assert a[0] == b[0]*sq[0]
        for k in range(1, length):
            v = (a[k] if k < len(a) else 0) - sum(
                (b[j]*sq[k-j] for j in range(1, min(k+1, len(b)))), one*0)
            ss = v // b[0]
            assert ss*b[0] == v
            sq.append(ss)
            delta = ss - sum((out[j]*out[k-j] for j in range(1, k)), one*0)
            term = delta // (2*base)
            assert term*(2*base) == delta
            out.append(term)
        return out

    if mode == "X":
        a = [-r*(1+r)**2, 0, 4*r*scale**2]
        b = [-r, 0, scale**2]
        q = [4*v for v in mul(b, b)]
        for j, u in enumerate(a[:length]):
            q[j] += u
        series = {"w": root(a, b, one+r), "b": root(q, b, one-r)}
    else:
        z = [one, 2*scale, r*scale**2]
        a = [-r, 0, r*(4-2*r)*scale**2, 0, -r**3*scale**4]
        b = a[:]
        b[2] += 4*(1-r)**2*scale**2
        series = {"v": root(b, a, one)}
        if mode == "Y+":
            series["z"] = root(z, [one], one)

    result = [one*0 for _ in range(length)]
    for p, shift, word, scalar in terms:
        a = [one*0 for _ in range(length)]
        for (i, j), val in p.to_dict().items():
            u = n-int(degree(i, j))-shift
            if u < length:
                a[u] += scalar*val*r**int(i if mode == "Y-" else j)
        a = [v*scale**j for j, v in enumerate(a)]
        for letter in word:
            a = mul(a, series[letter])
        result = [v+w for v, w in zip(result, a)]
    assert not any(result)


def boundary(parts, case, alpha):
    limit, (a, b, c, d, e, f, g, h) = parts
    x_signs = [(1, 1)]
    if case == "a1":
        x_signs.extend([(-1, -1), (1, -1)])
    if case == "d1":
        x_signs.append((1, -1))
    if case == "d-1":
        x_signs.append((-1, 1))
    for i, j in x_signs:
        i, j = alpha*i, alpha*j
        check([(2*a, 0, "", 1), (2*S*d, 2, "wb", i*j),
               (e, 1, "w", i), (f, 1, "b", j)], limit, "X")
        check([(2*Z*b, 0, "", 1), (2*S*c, 2, "wb", i*j),
               (S*g, 1, "w", i), (Z*h, 1, "b", j)], limit+1, "X")

    plus = [(-1, -1)]
    if case == "e":
        plus.extend([(-1, 1), (1, 1)])
    for i, j in plus:
        check([(Z*a, 0, "", 1), (Z*b, 1, "z", i),
               (C*c, 1, "zv", i*j), (Z*C*d, 0, "v", j)], 2, "Y+")
        check([(Z*e, 0, "", 1), (Z*f, 0, "v", j),
               (S*g, 1, "z", i), (Z*h, 1, "zv", i*j)], 1, "Y+")

    minus = [] if case == "a1" else [1, -1] if case == "f" else [1]
    for j in minus:
        check([(a, 0, "", 1), (C*d, 0, "v", j)], 0, "Y-")
        check([(Z*b, 0, "", 1), (C*c, 0, "v", j)], 0, "Y-")
        check([(e, 0, "", 1), (f, 0, "v", j)], -1, "Y-")
        check([(S*g, 0, "", 1), (Z*h, 0, "v", j)], -1, "Y-")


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
    j = w*pow(A*p, -1, mod) % mod
    factors = [1, R, D, R*D, z, R*z, D*z, v*D,
               h*(1+R), h*S, h*D, h*R*D, g, g*R, g*D, g*R*D,
               w, w*R, w*D, w*R*D, B, B*R, B*D, B*R*D,
               j*(1+R), j*S, j*D, j*R*D, B*z, B*R*z, B*D*z, B*v*D]
    powers = {}
    for poly in polys:
        for key in poly:
            if key not in powers:
                i, j = key
                powers[key] = pow(S, i, mod)*pow(W, j, mod) % mod
    return sum(f*sum(c*powers[k] for k, c in poly.items())
               for poly, f in zip(polys, factors)) % mod


def origin(polys, eps, i):
    # i=0 denotes the negative common sign of R_j at five.
    if i == 0:
        values = [1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4*eps, -4*eps, 0, 0,
                  -1, 1, 0, 0, -eps, eps, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    else:
        values = [1, 1, 0, 0, 2*i, 2*i, 0, 0, 4*i*eps, 0, 0, 0, 4*eps, 4*eps, 0, 0,
                  1, 1, 0, 0, eps, eps, 0, 0, 2*i, 0, 0, 0, 2*i*eps, 2*i*eps, 0, 0]
    return sum(c*x for p, x in zip(polys, values) for (a, b), c in p.items() if not a)


def vanish_b(parts, eps):
    """Check that the function vanishes identically at b=0 on the local branch."""
    s = 1-r**2
    z2 = 2*r*(1+r)
    g = 4*s*r*eps

    def diagonal(p):
        return sum((c*r**int(i+j) for (i, j), c in p.to_dict().items()), r*0)

    a, b, c, d, e, f, g0, h = map(diagonal, parts[1])
    return not (a + g*d + r*e + eps*f or z2*b + g*c + s*r*g0 + eps*z2*h)


def vanish_a(polys, eps, i):
    """Check divisibility by a and possibly by a^2 at the local sign i."""
    t = r*r
    const = [1, 1, 0, 0, 2*i, 2*i, 0, 0, 4*i*eps*t, 0, 0, 0, 4*eps*t, 4*eps*t, 0, 0,
             r, r, 0, 0, eps*r, eps*r, 0, 0, 2*i*r, 0, 0, 0, 2*i*eps*r, 2*i*eps*r, 0, 0]
    lin = [0, 0, 1, 1, i, i, 2*i, i*t, -2*i*eps*t, 0, 2*i*eps*t, 2*i*eps*t, 0, 0,
           4*eps*t, 4*eps*t, 0, 0, r, r, 0, 0, eps*r, eps*r, -i*r, 0, i*r, i*r,
           i*eps*r, i*eps*r, 2*i*eps*r, i*eps*r*t]

    def zero(values):
        return sum(c*x*t**j for p, x in zip(polys, values)
                   for (k, j), c in p.items() if not k) == 0

    return 0 if not zero(const) else 1 + int(zero(lin))


def obstruct(polys, parts, eps, power, bound):
    """Return all local classes excluded by this function."""
    assert 1 <= bound <= 405
    directions = [(1, u) for u in range(9)] + [(3*u, 1) for u in range(3)]
    result = 0
    for i in (1, -1):
        c = origin(polys, eps, i)

        def quadratic(u, v):
            difference = (evaluate(polys, 3*u, 3*v, eps, i)-c) % 81
            assert difference % 9 == 0
            return difference // 9

        A, B = quadratic(1, 0), quadratic(0, 1)
        C = quadratic(1, 1)-A-B
        afactor = vanish_a(polys, eps, i) if not c and not B else 0
        bfactor = vanish_b(parts, eps) if not c and not A else False
        for sign5 in (1, -1, 0):
            residue = origin(polys, eps, sign5) % 5
            values = {j*2**power % 81 for j in range(1-bound, bound)
                      if j*2**power % 5 == residue}
            for u, v in directions:
                q = A*u*u + C*u*v + B*v*v
                nonzero = (q % 9 or (bfactor and (C*u+B*v) % 9)
                           or (afactor and (A*u+C*v) % 9) or (afactor == 2 and A))
                for scale in (0, 1, 4, 7):
                    target = (c + 9*scale*q) % 81
                    forced_zero = target == residue == c == 0
                    excluded = target not in values or (forced_zero and nonzero)
                    result = 2*result + int(bool(excluded))
    return result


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


def real_bound(polys, power, bound_limit):
    n = max(max(i, j) for p in polys for i, j in p)
    matrices = [fmpz_mat([[p.get((i, j), 0) for j in range(n+1)] for i in range(n+1)])
                for p in polys]
    limit = [bound_limit*comb(n, i)*comb(n, j)*2**(2*n+power) for i in range(n+1) for j in range(n+1)]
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
    covered = {(case, alpha, eps, sign): 0 for case in cases for alpha in (1, -1)
               for eps in (1, -1) for sign in (1, -1)}
    for case, alpha, eps, sign, power, bound, polys in read():
        parts = clear(polys)
        boundary(parts, case, alpha)
        dyadic(polys, eps, sign, power)
        real_bound(polys, power, bound)
        mask = obstruct(polys, parts, eps, power, bound)
        covered[case, alpha, eps, sign] |= mask
        print(f"{case} {alpha} {eps} {sign}  m={power}, bound={bound}, "
              f"excluded {mask.bit_count()}/288")
    assert all(mask == (1 << 288)-1 for mask in covered.values())
    print("All checks passed.")
