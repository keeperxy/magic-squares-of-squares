"""Exact Laurent checks for the (1, 3) exponents at a balanced edge."""
from itertools import product
import json
from pathlib import Path

from split_y_13 import HALF, ring


def terms(coeff, eps):
    for (i, j, m), c in coeff.items():
        yield i, j, m, c, 0
        yield -1-i, -1-j, m, eps*c, 1


def check_zero(coeff, eps, sigma):
    # The variable of truncation is t. Each basis entry is scaled to
    # order zero by the corresponding power in shifts.
    cap = 12
    mon, _ = ring(cap)
    t, r, l = mon(1), mon(0, 1), mon(0, -2)
    y2 = t**6*(1+4*t**2) + 6*t**4*l**2 + (t**2+4)*l**4
    y = 2*l**2*(y2*r**8*HALF**2)**HALF
    yb = y*r**4
    # s=t^4 S, sb=conjugate(S), q=t^(-2) V/S.
    s2 = t**8 + t**7*l + HALF*l**2*(
        -t**4 - t*y + 5*t**3*l + y*l - t**2*l**2 + t*l**3)
    s = mon(0, -5)*(r**10*s2)**HALF
    h = t*r**2
    sb2 = 1+h+HALF*r**4*(
        -t**4 - t**3*yb + (5*t**4+t**3*yb)*h - t**4*h**2 + t**4*h**3)
    sb = sigma*sb2**HALF
    q = (y-t*(t-l)**2)*r**6*(1+t**5*r**6)**(-1)
    v, vb = s*q, sb*q*l
    mixed = [s*sb, v*sb*mon(0, -1), v*vb]
    basis = [[mon(), y, s, v, *mixed], [mon(), yb, sb, vb, *mixed]]
    shifts = [[0, 3, 4, 2, 4, 3, 3], [0, 1, 0, 1, 4, 4, 3]]
    value = sum(mon(cap+i-shifts[b][m], j, c=c)*basis[b][m]
                for i, j, m, c, b in terms(coeff, eps))
    assert not value


def check_pole(coeff, eps):
    # z=1/r. Do not select either root of the monic relation for Y.
    cap = 14
    mon, relation = ring(cap+5)
    z, t, ti, y = mon(1), mon(0, 1), mon(0, -1), mon(0, 0, 1)
    l, h = z**2, z**2*ti
    relation.update(1+4*t**2+6*h**2+h**4+4*l**4*ti**6)
    s = (1+h+HALF*ti**4*l**2*(-1-y+(5+y)*h-h**2+h**3))**HALF
    tau = (y-(1-h)**2)*(1+ti**5*l**3)**(-1)
    v = s*tau
    # In the second piece factor out conjugate(S), of pole order at most 5.
    middle = v*z*ti
    last = v*tau*l*ti**3
    basis = [[mon(), y, s, v, s, middle, last],
             [mon(), y*t**2, mon(), tau*l*ti**3, s, middle*ti, last]]
    pieces = [mon(c=0), mon(c=0)]
    for i, j, m, c, b in terms(coeff, eps):
        block = int(m >= 4 or (b and m in (2, 3)))
        shift = 4 if b and m == 1 else 0
        pieces[block] += mon(cap-j-shift, i, c=c)*basis[b][m]
    assert all(n > cap for n, _, _ in pieces[0])
    assert not pieces[1]


def verify(data):
    cases = {(s, e): {} for s, e in product((1, -1), repeat=2)}
    for sigma, eps, i, j, m, values in data:
        assert all(type(v) is int for v in (sigma, eps, i, j, m, *values))
        assert 0 <= m <= 6
        coeff = cases[sigma, eps]
        for offset, c in enumerate(values):
            if c:
                key = (i, j+offset, m)
                assert key not in coeff
                coeff[key] = c
    weights = (1, 4, 4, 7, 16, 28, 49)
    for (sigma, eps), coeff in cases.items():
        check_zero(coeff, eps, sigma)
        check_pole(coeff, eps)
        basic = sum(c for (_, _, m), c in coeff.items() if m == 0)
        bound = 2*sum(abs(c)*weights[m] for (_, _, m), c in coeff.items())
        assert basic % 2 and bound < 1201**3
        print(sigma, eps, len(coeff), basic, bound)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    verify(json.loads(Path(__file__).with_suffix(".json").read_text()))
