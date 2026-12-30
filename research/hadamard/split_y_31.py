"""One relative sign in the (3,-1) deficient midpoint case."""
from collections import Counter
from functools import lru_cache
import json
from math import gcd, isqrt
from pathlib import Path
from split_y_13 import HALF, parameters, ring, v2


def radicands(t, l, y=None):
    if y is None:
        return 1+4*t**3+6*t**2*l**2+(t**4+4*t)*l**4
    return 1+t*l + HALF*(-t**(-1)*(1+y)*l**2+(5+y)*l**3-t*l**4+t**2*l**5)


def check_poles(coeff):
    for site, cap in [('t0', 13), ('tinf', 11), ('rinf', 43)]:
        mon, rel = ring(cap)
        z, q, qi = mon(1), mon(0, 1), mon(0, -1)
        if site == 'rinf':
            # Reduce formally modulo the monic equation for Y.
            l = z**2
            rel.update(radicands(q, l))
            y = mon(0, 0, 1)
            s = (1+q*l + HALF*(-qi*(1+y)*l**2+(5+y)*l**3
                               -q*l**4+q**2*l**5))**HALF
            v = (y-(1-q*l)**2)*s*(1+l**3)**(-1)
        else:
            if site == 't0':
                y = -(radicands(z, qi**2)**HALF)
                h = z*qi**2
                e = (1-h)**2-z*q**4*(1+h)**2
                g = 1-5*h+h**2-h**3-2*z*q**4*(1+h)-(1-h)*y
            else:
                y = -(radicands(z, q**2)**HALF)
                h = z*q**2
                e = (1+h)**2-z*qi**4*(1-h)**2
                g = 1-h+5*h**2-h**3+2*z*q**8*(1+h)-(1-h)*y
            j0 = e**HALF*(HALF*g)**(-HALF)
            s = (1+qi**6)*j0
            v = (y-(1-h)**2)*j0
        blocks = [mon(c=0) for _ in range(4)]
        for (i, j, m), c in coeff.items():
            if site == 't0':
                n, p = 14+i, j
            elif site == 'tinf':
                n, p = 11-i-2*(m%2), j-4*(m%2)+3*(m//2)
            else:
                n, p = 42-j, i
            blocks[m] += mon(n, p, c=c)
        assert not sum(block*item for block, item in zip(blocks, [mon(), y, s, v]))
        print("verified", site, flush=True)


def check_section(coeff):
    # At r=1, substitute [1,-(1+t)^2,2,-2(1+t^2)] identically.
    terms = Counter()
    for (i, j, m), c in coeff.items():
        for h, v in enumerate([[1], [-1, -2, -1], [2], [-2, 0, -2]][m]):
            terms[i+h] += c*v
    assert not any(terms.values())


def check_two(coeff):
    mon, _ = ring(13, total=True)
    t, r = 1+16*mon(1), 1+8*mon(0, 1)
    l = r**(-2)
    d = radicands(t, l)
    branches = []
    for y0 in (4, -4):
        y = y0*((d*HALF**4)**HALF)
        s2 = radicands(t, l, y)
        for s0 in (2, -2):
            s = s0*((s2*HALF**2)**HALF)
            v = (y-(1-t*l)**2)*s*((HALF*(1+l**3))**(-1))*HALF
            branches.append((mon(), y, s, v))

    @lru_cache(None)
    def power(i, j):
        return t**i*r**j

    for eps in (1, -1):
        blocks = [mon(c=0) for _ in range(4)]
        for (i, j, m), c in coeff.items():
            blocks[m] += power(i, j)*(c*eps**j)
        for h, branch in enumerate(branches):
            poly = sum(t*f for t, f in zip(blocks, branch))
            b = int(eps == 1 and h == 2)
            assert all(j >= b for i, j, k in poly)
            assert v2(poly.pop((0, b, 0))) == 13
            assert all(v2(c) > 13 for c in poly.values())
    print("verified all eight dyadic branches", flush=True)


def verify():
    data = json.loads(Path(__file__).with_suffix('.json').read_text())
    coeff = {}
    for i, start, m, row in data:
        assert 0 <= m <= 3
        for j, c in enumerate(row, start):
            assert type(c) is int and (i, j, m) not in coeff
            assert -14 <= i <= 11-2*(m%2) and [0, 4, 5, 3][m] <= j <= 42
            coeff[i, j, m] = c
    bound = sum(abs(v)*[1, 4, 4, 7][m] for (i, j, m), v in coeff.items())
    assert bound == 18653361771229973882 < (1 << 13)*48000000**2
    check_poles(coeff)
    check_section(coeff)
    check_two(coeff)


def remaining():
    limit = 48000000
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
    assert result == (1527899, 14679862, 23164101, 0)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    verify()
    remaining()
