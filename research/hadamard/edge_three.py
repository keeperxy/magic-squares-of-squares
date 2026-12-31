"""Exact Laurent checks for a missing direction with exponents (3, 1)."""
import json
from pathlib import Path

from split_y_13 import HALF, ring


def terms(coeff):
    for (i, j, m), c in coeff.items():
        yield i, j, m, c, 0
        yield -4-i, -j, m, c, 1


def check_zero(coeff):
    cap = 20
    mon, _ = ring(cap)
    w, r, l = mon(1), mon(0, 1), mon(0, -2)
    h = w**2*l
    # y=w^2 Y, s=w^5 S, sb=w conjugate(S), q=w^(-4) V/S.
    y2 = 4*l**4 + w**4*(1+4*w**12+6*h**2+h**4)
    y = -2*l**2*(y2*r**8*HALF**2)**HALF
    s2 = w**10*(1+h)+HALF*l**2*((h-1)*y+w**2*(h**3-h**2+5*h-1))
    s = l**2*(r**8*s2)**HALF
    sb2 = w**2+r**2+HALF*r**4*(
        w**2*r**4*y*(r**2-w**2)+w**4*(r**6-w**2*r**4+5*w**4*r**2-w**6))
    sb = r*(l*sb2)**HALF
    q = (y-w**2*(1-h)**2)*r**6*(1+(w*r)**6)**(-1)
    v, vb = s*q, sb*q*l
    mixed = [s*sb, v*sb*mon(0, -1), v*vb]
    basis = [[mon(), y, s, v, *mixed], [mon(), y*r**4, sb, vb, *mixed]]
    shifts = [[0, 2, 5, 1, 6, 7, 8], [0, 6, 1, 7, 6, 7, 8]]
    value = sum(mon(cap+i-shifts[t][m], j, c=c)*basis[t][m]
                for i, j, m, c, t in terms(coeff))
    assert not value


def check_pole(coeff):
    cap = 20
    # z=1/r. Use the monic relation of Y without a local choice of its sign.
    mon, rel = ring(cap+5)
    z, w, wi, y = mon(1), mon(0, 1), mon(0, -1), mon(0, 0, 1)
    h = (w*z)**2
    rel.update(1+4*w**12+6*h**2+h**4+4*wi**4*z**8)
    s = (1+h+HALF*wi**8*z**4*((h-1)*y+h**3-h**2+5*h-1))**HALF
    tau = (y-(1-h)**2)*(1+(wi*z)**6)**(-1)
    v = tau*s
    # In the second piece factor out conjugate(S), of pole order at most 5.
    mixed = [s, v*wi**5*z, v*tau*wi**10*z**2]
    basis = [[mon(), y, s, v, *mixed],
             [mon(), y*wi**4, mon(), tau*wi**10*z**2, *mixed]]
    pieces = [mon(c=0), mon(c=0)]
    for i, j, m, c, t in terms(coeff):
        block = int(m >= 4 or (t and m in (2, 3)))
        shift = 4 if t and m == 1 else 0
        pieces[block] += mon(cap-j-shift, i, c=c)*basis[t][m]
    assert all(n >= cap for n, _, _ in pieces[0])
    assert all(n >= cap+5 for n, _, _ in pieces[1])


def verify(data):
    coeff = {}
    for i, j, m, values in data:
        assert all(type(v) is int for v in (i, j, m, *values))
        assert 0 <= m <= 6
        for offset, c in enumerate(values):
            if c:
                key = (i, j+offset, m)
                assert key not in coeff
                coeff[key] = c
    check_zero(coeff)
    check_pole(coeff)
    total = sum(c for (_, _, m), c in coeff.items() if not m)
    odd = sum(c for (i, j, m), c in coeff.items() if not m and (i+j) % 2)
    assert total % 2 == 1 and odd % 2 == 0
    weights = (1, 4, 4, 7, 16, 28, 49)
    bound = 2*sum(abs(c)*weights[m] for (_, _, m), c in coeff.items())
    assert bound < 2*73**6
    print(len(coeff), total, odd, bound)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    verify(json.loads(Path(__file__).with_suffix(".json").read_text()))
