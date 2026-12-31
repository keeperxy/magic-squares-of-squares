"""Verify the partial-diagonal forms and the finite residual norm conditions."""

import json
from functools import cache
from itertools import product
from math import isqrt
from pathlib import Path

from series import bounds, branches, check_order


def extend(half):
    """Include each reflected monomial, taking a fixed one only once."""
    full = []
    for i, j, k, coefficient in half:
        assert all(type(a) is int for a in (i, j, k, coefficient)) and 0 <= k < 8
        c = (0, 2, 3, 3, 3, 3, 6, 8)[k]
        sign = -1 if k in (1, 7) else 1
        mirror = (-i-c, -j-c, (0, 1, 3, 2, 5, 4, 6, 7)[k])
        full.append((i, j, k, coefficient))
        if mirror == (i, j, k):
            assert sign == 1
        else:
            full.append((*mirror, sign*coefficient))
    return full


def height(form):
    total = 0
    for i, j, k, coefficient in form:
        c = (0, 2, 3, 3, 3, 3, 6, 8)[k]
        a, b = 2*i+c, 2*j+c
        common = min(abs(a), abs(b)) if a*b > 0 else 0
        h = 6**common * 8**(abs(a)+abs(b)-2*common)
        factor = (1, 9, 138, 138, 138, 138, 756, 6804)[k]
        total += abs(coefficient) * factor * (isqrt(h-1)+1)
    return total


def mul(u, v):
    """Product in Z[sqrt(2)]."""
    a, b = u
    c, d = v
    return a*c + 2*b*d, a*d + b*c


def plus(*terms):
    return tuple(sum(part) % 5 for part in zip(*terms))


def times(*terms):
    u = (1, 0)
    for v in terms:
        a, b = mul(u, v)
        u = a % 5, b % 5
    return u


@cache
def power(t, n):
    # Only used on nonzero field elements.
    return times(*([t] * (n % 24)))


def residue_points():
    """Reduce all three norm-minus-one elements and the two extra midpoints."""
    units = [(a, b) for a, b in product(range(5), repeat=2) if (a*a-2*b*b) % 5 == 4]
    assert len(units) == 6

    def mids(s, t):
        return [(0, 2*r % 5) for r in range(5) if (2*r*r-s[0]**2-t[0]**2) % 5 == 0]

    points = set()
    for i, j, b in product(units, repeat=3):
        if (i[0]**2 + j[0]**2 - b[0]**2 - 1) % 5:
            continue
        x = times(b, power(i, -1))
        w = times(j, power(b, -1))
        v = times(x, w)
        one = (1, 0)
        minus = (-1, 0)
        a0 = plus(one, times(v, v), times(minus, x, x))
        b0 = plus(one, times(v, v), times(minus, w, w))
        ell = times(v, plus(times(i, i), times(j, j), times(minus, b, b), (-3, 0)))
        for ei, ej in product(mids(i, b), mids(j, b)):
            yi = times(b0, ei, power(i, -1))
            yp = times(v, a0, ei, i)
            yj = times(a0, ej, j)
            yq = times(v, b0, ej, power(j, -1))
            z = times(yi, yj)
            points.add((x, w, (one, ell, yi, yp, yj, yq, z, times(ell, z))))
    return points


def value(form, x, w, columns):
    return plus(*(times((c, 0), power(x, i), power(w, j), columns[k])
                  for i, j, k, c in form))


def generators(limit):
    """One oriented generator per prime, with an independent coverage check."""
    sieve = bytearray([1])*limit
    for n in range(2, isqrt(limit-1)+1):
        if sieve[n]:
            for m in range(n*n, limit, n):
                sieve[m] = 0
    primes = {p for p in range(17, limit, 8) if sieve[p]}
    result = {}
    for r in range(1, isqrt(3*limit)+1, 2):
        for s in range(1, isqrt((3*limit-r*r)//2)+1):
            p = abs(r*r-2*s*s)
            if p in primes and r*r+2*s*s < 3*p:
                result[p] = mul((r, s), (r, s))
    assert primes == result.keys()
    return result


def translates(p, generator, exponent):
    """Numerators of alpha^exponent times all admissible positive units."""
    denominator = p**exponent
    a = (1, 0)
    for _ in range(exponent):
        a = mul(a, generator)
    while a[1] > 0:
        a = mul(a, (3, -2))
    assert denominator <= a[0] < 3*denominator
    # a/denominator is in ((3+2 sqrt(2))^-1, 1].
    for direction in ((3, 2), (3, -2)):
        t = a if direction[1] > 0 else mul(a, direction)
        while t[0] < 4*denominator:
            yield t
            t = mul(t, direction)


def residual(lo, hi, limit, table):
    powers = pairs = 0
    for p, generator in table.items():
        g, denominator = 1, p
        while denominator < limit:
            xs = list(translates(p, generator, g))
            for k in range(g, (hi+1)*g//2+1):
                if 2*k-g < lo*g:
                    continue
                powers += 1
                pp = p**(2*k)
                for w in translates(p, generator, 2*k-g):
                    for x in xs:
                        a, _ = mul(x, w)
                        if a >= 3*pp:
                            continue
                        pairs += 1
                        n = pp**2 - 2*a*x[1]*w[1]
                        assert n < 0 or isqrt(n)**2 != n, (p, g, k, x, w)
            g += 1
            denominator *= p
    return powers, pairs


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    data = json.loads(Path(__file__).with_name("forms.json").read_text())
    table = generators(max(record[3] for record in data))
    points = residue_points()
    assert len(points) == 160
    print("interval  order  strict G bound  forms  (p,g,k)  norm checks")
    last = 1
    for lo, hi, order, limit, halves in data:
        assert all(type(n) is int for n in (lo, hi, order, limit))
        assert 1 <= lo <= last < hi and order > 0 and limit > 1
        forms = [extend(half) for half in halves]
        assert max(map(height, forms)) < limit**order
        series = branches(*bounds(forms, lo, hi, order))
        for form in forms:
            check_order(form, lo, hi, order, series)
        assert all(any(value(f, *pt) != (0, 0) for f in forms) for pt in points)
        powers, pairs = residual(lo, hi, limit, table)
        print(f"{lo:2}..{hi:2}    {order:3}      {limit:8}    {len(forms):3}    {powers:5}     {pairs:8}")
        last = hi
    assert last >= 29
    print("Every interval certified. No residual squares.")


if __name__ == "__main__":
    main()
