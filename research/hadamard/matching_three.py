"""The balanced power fills the missing matching direction."""
import json
from math import gcd, isqrt
from pathlib import Path
from other_axis import power, params
from split_y_13 import ring, HALF
from split_y_31 import radicands

BOUND = 2103691872


def terms(coeff):
    for (i, j, m), v in coeff.items():
        yield i, j, m, v, 0
        yield -1-i, -1-j, m, v, 1


def check_zero(coeff):
    # At w = 0 represent r by the Laurent variable of the truncated ring.
    mon, _ = ring(16)
    r, l, t = mon(0, 1), mon(0, -2), -mon(2)
    h = t*l
    y = radicands(t, l)**HALF
    # s = w S and sb = w^2 bar S, with prescribed leading terms.
    g = -t*r**4*(1+h)+HALF*(1+y-h*(5+y)+h**2-h**3)
    gb = t**2*l**5+t*l**4+HALF*(1+y-h*(1+y)+5*h**2-h**3)
    s, sb = l*g**HALF, r**5*gb**HALF
    q = 2*(l+t**2)*(HALF*(y+(1-h)**2))**(-1)
    v, vb = -s*q, -sb*l*q
    real = [s*sb, s*sb*q*mon(0, -1), s*sb*l*q**2]
    basis = [[mon(), y, s, v, *real], [mon(), y*r**4, sb, vb, *real]]
    shift = [[0, 0, 1, -1, 3, 3, 3], [0, 4, 2, 4, 3, 3, 3]]
    p = sum(mon(16+i-shift[b][m], j, c=c)*basis[b][m]
            for i, j, m, c, b in terms(coeff))
    assert not p


def check_pole(coeff):
    # At z = 1/r = 0 keep Y as a formal root and bar S as a separate factor.
    mon, rel = ring(23)
    z, t, ti, y = mon(1), -mon(0, 2), -mon(0, -2), mon(0, 0, 1)
    l = z**2
    rel.update(radicands(t, l))
    s = (1+t*l+HALF*(-ti*(1+y)*l**2+(5+y)*l**3-t*l**4+t**2*l**5))**HALF
    tau = (y-(1-t*l)**2)*(1+l**3)**(-1)
    v = s*tau
    real = [s, v*z*ti, v*tau*l*ti**2]
    basis = [[mon(), y, s, v, *real], [mon(), y*ti**2, mon(), tau*l*ti**2, *real]]
    pieces = [mon(c=0), mon(c=0)]
    for i, j, m, c, b in terms(coeff):
        block = int(m >= 4 or (b and m in (2, 3)))
        shift = 4 if b and m == 1 else 0
        pieces[block] += mon(18-j-shift, i, c=c)*basis[b][m]
    assert all(n >= 19 for n, i, h in pieces[0])
    assert not pieces[1]


def remaining():
    count = 0
    cap = 1
    while 5*(cap+1)**3 <= BOUND:
        cap += 1
    for m, a, b in params(cap):
        if m < 17 or m % 8 != 1:
            continue
        u, v = power(a, b, 4)
        h, k = power(a, b, 8)
        for n, c, d in params(BOUND//m**3):
            if gcd(m, n) != 1:
                continue
            x, y = power(c, d, 8)
            for e in [1, -1]:
                r1 = m*m*(u*x-e*v*y)
                r2 = h*x+e*k*y
                value = 4*r1**2+r2**2-(m*n)**8
                assert value < 0 or isqrt(value)**2 != value, (m, n, a, b, c, d, e)
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    coeff = {}
    for i, j, m, vals in data:
        for n, c in enumerate(vals):
            if not c:
                continue
            assert (i, j+n, m) not in coeff and type(c) is int and 0 <= m <= 6
            coeff[i, j+n, m] = c
    check_zero(coeff)
    check_pole(coeff)
    basic = sum(c for (i, j, m), c in coeff.items() if not m)
    assert basic % 2 == 1
    assert 2*sum(abs(c)*[1, 4, 4, 7, 16, 28, 49][m]
                 for (i, j, m), c in coeff.items()) == BOUND
    print(len(coeff), basic, BOUND, remaining())
