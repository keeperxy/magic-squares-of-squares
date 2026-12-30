"""Laurent and dyadic certificates for the (1,-3) midpoint exponents."""
from fractions import Fraction
from functools import lru_cache
import json
from math import gcd, isqrt
from pathlib import Path


def ring(cap, total=False):
    """Exact truncated polynomials in z, q, and optionally H with H^2=relation.

    In one-variable truncations q can have negative powers. In the dyadic
    truncation use total degree in z and q. All negative powers of a series
    below are expanded at constant 1.
    """
    relation = {}

    class Poly(dict):
        def __add__(self, other):
            out = Poly(self)
            if not isinstance(other, Poly):
                other = mon(c=other)
            for k, v in other.items():
                out[k] = out.get(k, 0) + v
                if not out[k]:
                    del out[k]
            return out

        __radd__ = __add__

        def __neg__(self):
            return self * (-1)

        def __sub__(self, other):
            return self + (-other)

        def __rsub__(self, other):
            return (-self) + other

        def __mul__(self, other):
            if not isinstance(other, Poly):
                return Poly({k: v*other for k, v in self.items()}) if other else Poly()
            out = {}
            for (i, j, h), v in self.items():
                for (p, q, g), w in other.items():
                    n, m = i+p, j+q
                    if n + (m if total else 0) > cap:
                        continue
                    if h+g < 2:
                        key = (n, m, h+g)
                        out[key] = out.get(key, 0) + v*w
                    else:
                        assert relation and not total
                        for (a, b, t), c in relation.items():
                            if n+a <= cap:
                                key = (n+a, m+b, t)
                                out[key] = out.get(key, 0) + v*w*c
            return Poly({k: v for k, v in out.items() if v})

        __rmul__ = __mul__

        def __pow__(self, n):
            if n == 0:
                return mon()
            if isinstance(n, int) and n > 0:
                if n == 1:
                    return self
                p = self ** (n//2)
                return p*p if n%2 == 0 else p*p*self
            t = self - 1
            assert all(i + (j if total else 0) > 0 for i, j, h in t)
            term = out = mon()
            for j in range(1, cap+1):
                term = term*t*Fraction(n+1-j, j)
                out = out + term
            return out

    def mon(i=0, j=0, h=0, c=1):
        assert i >= 0 and h in (0, 1)
        if i+(j if total else 0) > cap or not c:
            return Poly()
        return Poly({(i, j, h): c})

    return mon, relation


HALF = Fraction(1, 2)


def radicands(a, inv_r2, y=None):
    """Y and S radicands for the origin, the pole of r and the dyadic place."""
    l = inv_r2
    d = 1+4*a+6*a**2*l**2+(4+a)*a**3*l**4
    if y is None:
        return d
    s2 = 1+a*l + HALF*(-a*(1+y)*l**2+a**2*(5+y)*l**3-a**3*l**4+a**4*l**5)
    return s2


def check_poles(coeff, sign):
    # At u=0, z=a, q=r. At r=infinity, z=1/r, q=a.
    for site, cap in [('u0', 4), ('rinf', 23), ('uinf', 11)]:
        mon, rel = ring(cap)
        z, q = mon(1), mon(0, 1)
        if site == 'uinf':
            # z=1/a, q=r. The last three basis elements here have
            # been multiplied by z^2 times q^4, q^5, q^3 respectively.
            y = (1+4*z+6*q**4*z**2+(4+z)*q**8*z**3)**HALF
            s = (HALF*((1+y)*(1-q**2*z)+5*q**4*z**2
                       +(2*q**8-q**6)*z**3+2*q**10*z**4))**HALF
            v = (y-(1-q**2*z)**2)*s*(1+q**6*z**2)**(-1)
        else:
            a, l = (z, mon(0, -2)) if site == 'u0' else (q, z**2)
            d = radicands(a, l)
            if site == 'rinf':
                rel.update(d)
                y = mon(0, 0, 1)
            else:
                y = d**HALF
            s = radicands(a, l, y)**HALF
            if site == 'u0':
                s = sign*s
            v = (y-(1-a*l)**2)*s*(1+a**2*l**3)**(-1)
        blocks = [mon(c=0) for _ in range(4)]
        for (i, j, m), c in coeff.items():
            if site == 'u0':
                n, p = 5+i, j
            elif site == 'rinf':
                n, p = 22-j, i
            else:
                n, p = 11-i-2*(m != 0), j-[0, 4, 5, 3][m]
            blocks[m] += mon(n, p, c=c)
        assert not sum(block*item for block, item in zip(blocks, [mon(), y, s, v]))


def check_section(coeff, eps, mult):
    # At r=eps*(1+t), Y=(1+a)^2 and S=eps*(1+a^2) at t=0.
    # After clearing a^5*(1+a)*(1+a^2), the constant and linear
    # coefficients in t are polynomials of degree less than 30.
    for a0 in range(1, 31):
        a = Fraction(a0)
        y, s, v = (1+a)**2, eps*(1+a*a), eps*4*a
        dy = -4*a*a*(a+3)/(a+1)
        ds = (-2*a+2*a*(1+y)-3*a*a*(5+y)+4*a**3-5*a**4
              +(a*a-a)*dy/2)/(2*s)
        dv = eps*(dy-4*a*(1-a))+4*a*(ds+6*eps*a*a)/(1+a*a)
        base, der = [1, y, s, v], [0, dy, ds, dv]
        f = df = 0
        for (i, j, m), c in coeff.items():
            w = c*a**i*eps**j
            f += w*base[m]
            df += w*(j*base[m]+der[m])
        assert f == 0 and (mult == 1 or df == 0)


def v2(v):
    assert v.denominator == 1 and v
    n = abs(v.numerator)
    return (n & -n).bit_length()-1


def check_two(coeff):
    mon, _ = ring(10, total=True)
    a, r = 1+16*mon(1), 1+8*mon(0, 1)
    l = r**(-2)
    d = radicands(a, l)
    branches = []
    for y0 in (4, -4):
        y = y0*((d*Fraction(1, 16))**HALF)
        s2 = radicands(a, l, y)
        for s0 in (2, -2):
            s = s0*((s2*Fraction(1, 4))**HALF)
            v = (y-(1-a*l)**2)*s*((HALF*(1+a**2*l**3))**(-1))*HALF
            branches.append((mon(), y, s, v))

    @lru_cache(None)
    def power(i, j):
        return a**i*r**j

    orders = []
    for eps in (1, -1):
        blocks = [mon(c=0) for _ in range(4)]
        for (i, j, m), c in coeff.items():
            blocks[m] += power(i, j)*(c*eps**j)
        for branch in branches:
            poly = sum(t*f for t, f in zip(blocks, branch))
            b = min(j for i, j, h in poly)
            assert b in (0, 1, 2)
            if b:
                assert branch[1][0, 0, 0] == 4 and branch[2][0, 0, 0] == 2*eps
                check_section(coeff, eps, b)
            v = v2(poly.pop((0, b, 0)))
            assert v <= 10 and all(v2(c) > v for c in poly.values())
            orders.append((b, v))
    return orders


def verify():
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    for sign, bound in [(1, 2763920), (-1, 48774437446874)]:
        coeff = {}
        for tag, i, start, m, row in data:
            assert tag in (1, -1) and 0 <= m <= 3
            if tag != sign:
                continue
            for j, c in enumerate(row, start):
                assert type(c) is int and (i, j, m) not in coeff
                assert -5 <= i <= 9 and [0, 4, 5, 3][m] <= j <= 22
                if c:
                    coeff[i, j, m] = c
        assert sum(abs(v)*[1, 4, 4, 7][m] for (i,j,m),v in coeff.items()) == bound
        check_poles(coeff, sign)
        orders = check_two(coeff)
        print("sign", sign, "bound", bound, "orders", orders, flush=True)
        assert bound < (1 << min(v for b, v in orders))*1250000**2


def parameters(cap):
    for x in range(1, isqrt(cap)+1, 2):
        for y in range(2, isqrt(cap-x*x)+1, 2):
            if gcd(x, y) == 1:
                yield x*x+y*y, x**4-6*x*x*y*y+y**4, 4*x*y*(x*x-y*y)


def remaining():
    limit = 1250000
    values = sorted(parameters(limit//5))
    pairs = nonnegative = squares = 0
    for m, a, b in values:
        for n, c, d in values:
            if m*n > limit:
                break
            if gcd(m, n) != 1:
                continue
            pairs += 1
            r = c*c-d*d
            for s in (2*c*d, -2*c*d):
                v = (m*m*(a*r+b*s))**2-(a*b*r-(a*a-b*b)*(s//2))**2
                if v >= 0:
                    nonnegative += 1
                    squares += isqrt(v)**2 == v
    result = len(values), pairs, nonnegative, squares
    print("counts", *result)
    assert result == (39788, 284640, 453534, 0)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    verify()
    remaining()
