"""Check the fixed Laurent sums at a corner or edge of a vertex cube."""
from fractions import Fraction as F
from functools import cache
from math import gcd, prod
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'hadamard'))
from cube_balance import DIRECTIONS, series


def require(ok, message):
    if not ok:
        raise ValueError(message)


class Q:
    """An exact element a + b sqrt(3)."""

    def __init__(self, a, b=0):
        self.a, self.b = a, b

    def __bool__(self):
        return bool(self.a or self.b)

    def __add__(self, x):
        if isinstance(x, Q):
            return Q(self.a + x.a, self.b + x.b)
        return Q(self.a + x, self.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, x):
        return self + (-x)

    def __mul__(self, x):
        if isinstance(x, Q):
            return Q(self.a*x.a + 3*self.b*x.b, self.a*x.b + self.b*x.a)
        return Q(self.a*x, self.b*x)

    __rmul__ = __mul__

    def inverse(self):
        return Q(self.a, -self.b) * (F(1)/(self.a**2 - 3*self.b**2))


ROOT = Q(0, 1)


def const(n, x=1):
    return [Q(x)] + [Q(0)]*(n-1)


def scale(x, factor):
    return [v*factor for v in x]


def add(*args):
    return [sum(a) for a in zip(*args)]


def mul(x, y):
    return [sum(x[j]*y[k-j] for j in range(k+1)) for k in range(min(len(x), len(y)))]


def norm_root(x, initial):
    """Solve r^2 = 1 - x^2 with the specified initial value."""
    return root(add(const(len(x)), scale(mul(x, x), -1)), initial)


def root(x, initial):
    require(not (initial*initial - x[0]), "Wrong initial square root")
    inv = (initial*2).inverse()
    y = [initial]
    for k in range(1, len(x)):
        y.append((x[k] - sum(y[j]*y[k-j] for j in range(1, k))) * inv)
    return y


def complex_product(a, b):
    x, y = a
    z, w = b
    return add(mul(x, z), scale(mul(y, w), -1)), add(mul(x, w), mul(y, z))


def corner(n, outer):
    """Use k as parameter on the residual branch and z on the outer branch."""
    length = n+5
    one = const(length)
    param = [Q(0)] + one[:-1]
    if outer:
        z = param
        w = norm_root(z, Q(-1))
        k = [Q(0), Q(0), ROOT*F(1, 8)] + [Q(0)]*(length-3)
    else:
        k = param
        w = const(length, F(1, 2))

    def equation():
        m = norm_root(k, Q(1))
        z = param if outer else norm_root(w, ROOT*F(1, 2))
        a = scale(mul(k, m), 2)
        rho = add(mul(k, z), scale(mul(m, w), -1))
        plus = add(one, rho)
        left = mul(add(one, scale(rho, -1)), add(plus, scale(mul(w, w), -2)))
        return add(left, scale(mul(mul(a, a), plus), -2)), a, z

    if outer:
        for j in range(3, n+2):
            k[j] = equation()[0][j+2] * ROOT * F(1, 12)
    else:
        for j in range(1, n):
            w[j] = equation()[0][j] * F(2, 9)
    residual, a, z = equation()
    require(not any(residual[:n]), "Inconsistent corner expansion")
    phases = [(z[:n], w[:n])]
    for sign in (1, -1):
        y = add(a, scale(w, sign))
        if outer:
            rad = add(one, scale(mul(y, y), -1))
            require(not any(rad[:2]), "Outer root has smaller order")
            x = [Q(0)] + root(rad[2:], (Q(-sign) - ROOT)*F(1, 2))
        else:
            x = norm_root(y, ROOT*F(sign, 2))
        phases.append((x[:n], y[:n]))
    return phases


def edge(n, signs):
    """At t near 1 use Im(t) as parameter on one of the three simple branches."""
    m = [Q(0)] + const(n-1)
    k = norm_root(m, Q(1))
    z = mul(m, k)
    w = const(n, 0)
    inv = F(2, 2*signs[0] + signs[1] - signs[2])

    def current():
        offsets = w, add(z, scale(w, F(1, 2))), add(z, scale(w, F(-1, 2)))
        phases = [(norm_root(y, Q(s)), y) for s, y in zip(signs, offsets, strict=True)]
        product = complex_product(complex_product(*phases[:2]), phases[2])
        return add(m, product[1]), phases

    for j in range(1, n):
        w[j] = current()[0][j] * (-inv)
    residual, phases = current()
    require(not any(residual), "Inconsistent edge expansion")
    # The chosen square root of T has real and imaginary parts a, b.
    a = root(scale(add(const(n), k), F(1, 2)), Q(1))
    b = [Q(0)]
    for j in range(1, n):
        b.append(m[j]*F(1, 2) - sum(a[i]*b[j-i] for i in range(1, j)))
    return [*phases, (a, b)]


def integral(x):
    require(x.a.denominator == x.b.denominator == 1, "Series scaling failed")
    return Q(int(x.a), int(x.b))


def check_series(records, phases, d):
    """Multiply the phases by 2 and substitute 6^8 times the parameter."""
    units = [[[integral(x * (2*6**(8*j))) for j, x in enumerate(part)]
              for part in p] for p in phases]

    @cache
    def power(e):
        if not any(e):
            return const(d), const(d, 0)
        j = next(k for k, a in enumerate(e) if a)
        s = 1 if e[j] > 0 else -1
        rest = list(e)
        rest[j] -= s
        x, y = units[j]
        return complex_product((x, scale(y, s)), power(tuple(rest)))

    width = max(sum(map(abs, e)) for e, _, _ in records)
    sums = [const(d, 0) for _ in records[0][2]]
    for e, part, coefficients in records:
        degree = sum(map(abs, e))
        column = power(e)[part]
        for j, c in enumerate(coefficients):
            sums[j] = add(sums[j], scale(column, c << (width-degree)))
    require(not any(any(s) for s in sums), "Insufficient order at a finite branch")


def check(data, name, w, d, bound, row):
    is_corner = name != 'edge'
    count = 2
    v = DIRECTIONS[row]
    leads = series(is_corner, v, 1)[0]
    top = [[F(0), F(0)] for _ in range(count)]
    records = []
    heights = [0]*count
    for record in data[name]:
        require(len(record) == 4+count and all(type(x) is int for x in record),
                "Invalid Laurent term")
        e, bit, coeffs = tuple(record[:3]), record[3], record[4:]
        require(bit in (0, 1), "Invalid term bit")
        part = bit if is_corner else 0
        full = e if is_corner else (*e, bit)
        records.append((full, part, coeffs))

        def order(direction):
            t_order = sum(a*b for a, b in zip(e, direction, strict=True))
            return t_order if is_corner else 2*t_order + bit

        require(all(abs(order(u)) <= w for u in DIRECTIONS), "Excess pole order")
        if not is_corner:
            require(sum(map(abs, full)) <= 6, "Edge exponent too large")
        for j, c in enumerate(coeffs):
            heights[j] += abs(c)
            if abs(order(v)) == w:
                sign = 1 if order(v) < 0 else -1
                value = prod(x**(sign*r) for x, r in zip(leads, e, strict=True))
                top[j][part] += c*value*(sign if part else 1)
    require(max(heights) < bound, "Excess witness height")
    norms = [a*a + b*b for a, b in top]
    require(gcd(*(x.numerator for x in norms)).bit_count() == 1,
            "Shared odd factor in leading norms")
    if is_corner:
        check_series(records, corner(d, name == 'outer'), d)
    else:
        for signs in ((1, 1, 1), (1, -1, -1), (-1, -1, 1)):
            check_series(records, edge(d, signs), d)
    print(name, len(records), "columns, heights", *heights)


def main():
    data = json.loads((HERE / 'fibres.json').read_text(encoding='utf-8'))
    check(data, 'residual', 4, 12, 2*10**10, 0)
    check(data, 'outer', 10, 48, 10**39, 2)
    check(data, 'edge', 12, 32, 10**49, 0)


if __name__ == '__main__':
    main()
