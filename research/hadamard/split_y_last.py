"""Conjugate-paired certificates for the last deficient midpoint sign."""
from fractions import Fraction
from functools import lru_cache
import json
from math import gcd, isqrt
from pathlib import Path
from split_y_13 import HALF, parameters, ring, v2
from split_y_31 import radicands


def paired(coeff, eps):
    for (i, j, m), v in coeff.items():
        yield i, j, m, v, 0
        yield 1-i, -1-j, m, eps*v, 1


def check_t(coeff, eps):
    # t = z, r = q. Clear t^8. t^2 multiplies the conjugates of Y,V.
    mon, _ = ring(8)
    z, q, qi = mon(1), mon(0, 1), mon(0, -1)
    y = -(radicands(z, qi**2)**HALF)
    h = z*qi**2
    e = (1-h)**2-z*q**4*(1+h)**2
    g = 1-5*h+h**2-h**3-2*z*q**4*(1+h)-(1-h)*y
    inv = -e**HALF*(HALF*g)**(-HALF)
    s = (1+qi**6)*inv
    v = (y-(1-h)**2)*inv
    # Substitute 1/r in the expansion from the other place over M.
    eb = (1+h)**2-z*q**4*(1-h)**2
    gb = 1-h+5*h**2-h**3+2*z*qi**8*(1+h)-(1-h)*y
    ib = eb**HALF*(HALF*gb)**(-HALF)
    sb = (q**3+qi**3)*ib
    vb = q*(y-(1-h)**2)*ib
    real = [s*sb, qi*v*sb, v*vb]
    basis = [[mon(), y, s, v, *real], [mon(), q**4*y, sb, vb, *real]]
    shift = [[0, 0, 0, 0, 0, 1, 2], [0, 2, 0, 2, 0, 1, 2]]
    p = sum(mon(8+i-shift[b][m], j, c=c)*basis[b][m]
            for i, j, m, c, b in paired(coeff, eps))
    assert not p


def check_r(coeff, eps):
    # 1/r = z, t = q. Clear z^20 and separate the coefficient of bar S.
    mon, rel = ring(25)
    z, q, qi = mon(1), mon(0, 1), mon(0, -1)
    l = z**2
    rel.update(radicands(q, l))
    y = mon(0, 0, 1)
    s = (1+q*l+HALF*(-qi*(1+y)*l**2+(5+y)*l**3
                      -q*l**4+q**2*l**5))**HALF
    tau = (y-(1-q*l)**2)*(1+l**3)**(-1)
    v = s*tau
    real = [s, v*z*qi, v*tau*l*qi**2]
    basis = [[mon(), y, s, v, *real], [mon(), y*qi**2, mon(), tau*l*qi**2, *real]]
    blocks = [mon(c=0), mon(c=0)]
    for i, j, m, c, b in paired(coeff, eps):
        h = int(m >= 4 or (b and m in (2, 3)))
        shift = 4 if b and m == 1 else 0
        blocks[h] += mon(20-j-shift, i, c=c)*basis[b][m]
    assert all(n > 20 for n, i, h in blocks[0]) and not blocks[1]


def check_two(coeff, eps, orders):
    mon, _ = ring(7, total=True)
    t, r = 1+16*mon(1), 1+8*mon(0, 1)

    @lru_cache(None)
    def power(i, j):
        return t**i*r**j

    blocks = [[mon(c=0) for _ in range(7)] for b in range(2)]
    for i, j, m, c, b in paired(coeff, eps):
        blocks[b][m] += power(i, j)*(c*eps**(j % 2))

    def triple(t0, l, y0, s0):
        y = y0*((radicands(t0, l)*HALF**4)**HALF)
        s = s0*((radicands(t0, l, y)*HALF**2)**HALF)
        v = (y-(1-t0*l)**2)*s*((HALF*(1+l**3))**(-1))*HALF
        return y, s, v

    for idx, (y0, s0) in enumerate([(4, 2), (4, -2), (-4, 2), (-4, -2)]):
        y, s, v = triple(t, r**(-2), y0, s0)
        yb, sb, vb = triple(t**(-1), r**2, y0, s0)
        real = [s*sb, v*sb*power(-1, -1)*eps, v*vb]
        basis = [[mon(), y, s, v, *real], [mon(), yb, sb, vb, *real]]
        poly = sum(w*f for block, row in zip(blocks, basis) for w, f in zip(block, row))
        k = 2 if eps == -1 and idx == 3 else 0
        assert all(j >= k for i, j, h in poly)
        assert v2(poly.pop((0, k, 0))) == orders[idx]
        assert all(v2(c) > orders[idx] for c in poly.values())


def section(t):
    # At r = -R and R = 1. Return the three values and R-derivatives.
    y, s, v = -(1+t)**2, -2, 2*(1+t**2)
    dy = (12*t**2+4*t**4+16*t)/(1+t)**2
    ds = (-2*t + HALF*(4*(1+y)/t-6*(5+y)+8*t-10*t**2+(1-1/t)*dy))/(2*s)
    dv = HALF*((dy-4*t*(1-t))*s + (y-(1-t)**2)*(ds+3*s))
    return (y, s, v), (dy, ds, dv)


def check_section(coeff):
    for sample in range(1, 49):
        t = Fraction(sample)
        (y, s, v), (dy, ds, dv) = section(t)
        (yb, sb, vb), (dyb, dsb, dvb) = section(1/t)
        real = [s*sb, -v*sb/t, v*vb]
        dr = [ds*sb-s*dsb, -(dv*sb-v*dsb-v*sb)/t, dv*vb-v*dvb]
        basis = [[1, y, s, v, *real], [1, yb, sb, vb, *real]]
        deriv = [[0, dy, ds, dv, *dr], [0, -dyb, -dsb, -dvb, *dr]]
        value = slope = 0
        for i, j, m, c, b in paired(coeff, -1):
            w = c*t**i*(-1)**(j % 2)
            value += w*basis[b][m]
            slope += w*(j*basis[b][m]+deriv[b][m])
        assert value == slope == 0


def verify():
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    for eps, bound, orders in [(-1, 150983626, (4, 4, 5, 7)),
                               (1, 102813512, (5, 5, 7, 7))]:
        coeff = {}
        for tag, i, start, m, row in data:
            assert tag in (-1, 1) and 0 <= m <= 6
            if tag != eps:
                continue
            for j, c in enumerate(row, start):
                assert type(c) is int and (i, j, m) not in coeff
                assert -5 <= i <= 6 and -16 <= j <= 15
                coeff[i, j, m] = c
        assert 2*sum(abs(c)*[1, 4, 4, 7, 16, 28, 49][m]
                     for (i, j, m), c in coeff.items()) == bound
        assert bound < (1 << min(orders))*10000000
        check_t(coeff, eps)
        print(eps, "t passed", flush=True)
        check_r(coeff, eps)
        print(eps, "r passed", flush=True)
        if eps == -1:
            check_section(coeff)
        check_two(coeff, eps, orders)
        print(eps, "dyadic passed", bound, orders, flush=True)


def remaining():
    limit = 2000000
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
                v = (m*m*(a*r-b*s))**2-(a*b*r-(a*a-b*b)*(s//2))**2
                if v >= 0:
                    nonnegative += 1
                    squares += isqrt(v)**2 == v
    result = len(values), pairs, nonnegative, squares
    print("counts", *result)
    assert result == (63669, 475504, 749816, 0)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    verify()
    remaining()
