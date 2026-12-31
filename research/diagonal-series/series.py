"""Exact bivariate Taylor coefficients over the Gaussian integers.

X=4x, W=4w. The rectangle discarded during multiplication is an ideal.
Each real polynomial is a dict from exponent pairs to integers.
"""

from math import comb


def branches(nx, ny):
    """Return real and imaginary parts for all eight columns, inclusive bounds."""
    def add(*parts):
        result = {}
        for scale, part in parts:
            for ij, v in part.items():
                result[ij] = result.get(ij, 0) + scale * v
        return {ij: c for ij, c in result.items() if c}

    def product(a, b):
        result = {}
        for (i, j), c in a.items():
            for (u, v), d in b.items():
                if i + u <= nx and j + v <= ny:
                    ij = i + u, j + v
                    result[ij] = result.get(ij, 0) + c*d
        return {ij: c for ij, c in result.items() if c}

    one = {(0, 0): 1}
    zero = {}

    def real(a):
        return a, zero

    def total(*parts):
        return tuple(add(*((c, f[k]) for c, f in parts)) for k in (0, 1))

    def mul(a, *others):
        r, s = a
        for u, v in others:
            r, s = (add((1, product(r, u)), (-1, product(s, v))),
                    add((1, product(r, v)), (1, product(s, u))))
        return r, s

    def expand(f, square_root):
        # For f=1+4h, coeff of h^m in sqrt(f) is
        # 2*(-1)^(m-1)*Catalan(m-1). For 1/f use a geometric series.
        e = total((1, f), (-1, real(one)))
        assert all((0, 0) not in part for part in e)
        if square_root:
            assert all(c % 4 == 0 for part in e for c in part.values())
            e = tuple({ij: c//4 for ij, c in part.items()} for part in e)
        result = real(one)
        power = e
        m = 1
        while any(power):
            scale = (-1)**m
            if square_root:
                scale *= -2 * (comb(2*m-2, m-1) // m)
            result = total((1, result), (scale, power))
            power = mul(power, e)
            m += 1
        if square_root:
            assert mul(result, result) == f
        else:
            assert mul(result, f) == real(one)
        return result

    x2 = real({(2, 0): 16})
    w2 = real({(0, 2): 16})
    v = real({(1, 1): 16})
    v2 = mul(v, v)
    unit = real(one)
    a = total((1, unit), (-1, x2), (1, v2))
    b = total((1, unit), (-1, w2), (1, v2))
    radicand = total((1, mul(a, b)), (-9, v2))
    ell = mul((zero, one), expand(radicand, True))
    plus = total((3, v), (1, ell))
    minus = total((3, v), (-1, ell))
    assert mul(plus, minus) == mul(a, b)

    def midpoint(d, t, h, k):
        return expand(total(
            (1, mul(d, d, total((1, unit), (1, h)))),
            (1, mul(t, t, total((1, v2), (1, k)))),
            (-4, mul(v, d, t))), True)

    yi = midpoint(b, minus, x2, w2)
    yj = midpoint(a, plus, w2, x2)
    yi_prime = mul(plus, yi, expand(b, False))
    yj_prime = mul(minus, yj, expand(a, False))
    z = mul(yi, yj)
    assert mul(yi_prime, yj_prime) == z
    return unit, ell, yi, yi_prime, yj, yj_prime, z, mul(ell, z)


def check_order(form, lo, hi, order, series):
    """Check all rational weights in [lo,hi] at once."""
    i0 = min(i for i, j, k, c in form)
    j0 = min(j for i, j, k, c in form)
    remainders = [{}, {}]
    for i, j, k, coefficient in form:
        # The same nonzero scalar 4^(-i0-j0) multiplies the whole form.
        scale = coefficient * 4**(i+j-i0-j0)
        for part, remainder in zip(series[k], remainders):
            for (a, b), value in part.items():
                h, t = a+i, b+j
                if h + min(lo*t, hi*t) < order:
                    remainder[h, t] = remainder.get((h, t), 0) + scale*value
    assert all(v == 0 for part in remainders for v in part.values())


def bounds(forms, lo, hi, order):
    i0 = min(i for form in forms for i, j, k, c in form)
    j0 = min(j for form in forms for i, j, k, c in form)
    # A violating term must violate the test at one endpoint.
    return (max(order-1-i0-r*j0 for r in (lo, hi)),
            max((order-1-i0)//r-j0 for r in (lo, hi)))
