"""Conjugate-paired polynomials for a repeated matching block."""
import json
from math import gcd, isqrt
from pathlib import Path
from split_y_13 import ring, HALF


def terms(coeff, sign):
    for (i, j, m), v in coeff.items():
        yield i, j, m, v, 0
        yield sign-i, -1-j, m, v, 1


def radicand(t, l):
    return 1+4*t+6*t**2*l**2+(4+t)*t**3*l**4


def square_s(t, l, y):
    return 1+t*l+HALF*(-t*(1+y)*l**2+t**2*(5+y)*l**3-t**3*l**4+t**4*l**5)


def check_zero(coeff, sign):
    # w = z, r = q. Clear w^16, including poles of the conjugate terms.
    mon, _ = ring(18)
    t, l = -mon(2), mon(0, -2)
    y = -radicand(t, l)**HALF
    s = sign*square_s(t, l, y)**HALF
    tau = (y-(1-t*l)**2)*(1+t**2*l**3)**(-1)
    v = tau*s
    # Compute w^3 times the conjugate of S, then of V.
    g = HALF*((1+y)*(1-l*t)+5*l**2*t**2+(2*l**4-l**3)*t**3+2*l**5*t**4)
    assert all(n >= 2 and not h for n, j, h in g)
    sb = mon(0, 5)*sum(mon(n-2, j, c=a) for (n, j, h), a in g.items())**HALF
    vb = tau*sb*l
    real = [s*sb, v*sb*mon(0, -1), v*vb]
    basis = [[mon(), y, s, v, *real], [mon(), y*mon(0, 4), sb, vb, *real]]
    shift = [[0, 0, 0, 0, 3, 3, 3], [0, 4, 3, 3, 3, 3, 3]]
    p = sum(mon(16+i-shift[b][m], j, c=c)*basis[b][m]
            for i, j, m, c, b in terms(coeff, sign))
    assert all(n >= 17 for n, j, h in p)


def check_pole(coeff, sign):
    # 1/r = z, w = q. Retain Y formally and separate the coefficient of bar S.
    mon, rel = ring(23)
    t, l = -mon(0, 2), mon(2)
    rel.update(radicand(t, l))
    y = mon(0, 0, 1)
    s = square_s(t, l, y)**HALF
    tau = (y-(1-t*l)**2)*(1+t**2*l**3)**(-1)
    v = tau*s
    real = [s, v*mon(1), v*tau*l]
    basis = [[mon(), y, s, v, *real], [mon(), y*mon(0, -4), mon(), tau*l, *real]]
    pieces = [mon(c=0), mon(c=0)]
    for i, j, m, c, b in terms(coeff, sign):
        block = int(m >= 4 or (b and m in (2, 3)))
        shift = 4 if b and m == 1 else 0
        pieces[block] += mon(16-j-shift, i, c=c)*basis[b][m]
    assert all(n >= 17 for n, i, h in pieces[0])
    assert all(n >= 22 for n, i, h in pieces[1])


def power(x, y, k):
    a, b = 1, 0
    for _ in range(k):
        a, b = a*x-b*y, a*y+b*x
    return a, b


def params(cap):
    for a in range(1, isqrt(cap)+1, 2):
        for b in range(2, isqrt(cap-a*a)+1, 2):
            if gcd(a, b) == 1:
                yield a*a+b*b, a, b


def remaining(sign, bound):
    count = 0
    exponent = 2-sign
    for m, a, b in params(bound//5 if sign == 1 else isqrt(bound//5)):
        if m < 17 or m % 8 != 1 or 5*m**exponent > bound:
            continue
        u, v = power(a, b, 4)
        h, k = power(a, b, 8)
        for n, c, d in params(bound//m**exponent):
            if gcd(m, n) != 1:
                continue
            x, y = power(c, d, 8)
            for e in [1, -1]:
                r1 = m*m*(u*x+e*v*y)
                r2 = h*x+e*k*y
                value = 4*r1**2+r2**2-(m*n)**8
                assert value < 0 or isqrt(value)**2 != value, (m, n, a, b, c, d, e)
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    for sign, target in [(1, 374), (-1, 11451764)]:
        coeff = {}
        for tag, i, j, m, vals in data:
            if tag != sign:
                continue
            for n, c in enumerate(vals):
                if not c:
                    continue
                assert (i, j+n, m) not in coeff and type(c) is int and 0 <= m <= 6
                coeff[i, j+n, m] = c
        check_zero(coeff, sign)
        check_pole(coeff, sign)
        assert sum(c for (i, j, m), c in coeff.items() if not m) % 2 == 1
        limit = 2*sum(abs(c)*[1, 4, 4, 7, 16, 28, 49][m]
                      for (i, j, m), c in coeff.items())
        assert limit == target
        print(sign, len(coeff), limit, remaining(sign, limit))
