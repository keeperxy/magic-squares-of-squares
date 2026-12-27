"""Principal parts and residue values when retaining the common phase D."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import gcd

from poles import OFFSETS, RAYS, determinant, edge, lift
from checks import allowed, powers, sieve, v2


def beta(case):
    index, sigma, tau = case
    ell, m, _, _ = OFFSETS[index]
    return {(2, 1): sigma * tau, (-2, 1): sigma * tau, (0, -1): -ell * tau, (0, 0): -m}


def base(case):
    # The unit of interest is D' R, with R = X^u Y^v.
    return (0, 1) if case[0] == 1 else (1, 0)


def weight(case, w):
    # Upper bound on the pole order of beta D', measured in powers of Y.
    return 2 if w else int(case[0] != 1)


@cache
def target_factor(case, w):
    """Expand beta D' divided by its Y weight on the D' R = 1 branch."""
    u, v = base(case)
    m, j = weight(case, w), abs(w)
    assert w * u + v == j
    power = lift(case, w)
    d, c = edge(determinant(*case), w)[2:]

    def shift(out, source, exponent, factor):
        for k, z in source.items():
            n, r = divmod(k + exponent, d)
            out[r] += factor * z * c**n

    def multiply(out, left, right, factor=1):
        for k, z in left.items():
            shift(out, right, k, factor * z)

    @cache
    def scaled_beta(sign, n):
        out = defaultdict(Fraction)
        for (a, b), z in beta(case).items():
            drop = m + sign * (j - w * a - b)
            assert drop >= 0 or z == 0
            if z and n >= drop:
                shift(out, power(sign * 2 * a, n - drop), 0, z)
        return {k: z for k, z in out.items() if z}

    # The two leading coefficients must be related by R^2.
    lead = scaled_beta(1, 0)
    other = defaultdict(Fraction)
    shift(other, scaled_beta(-1, 0), 4 * u, 1)
    assert other == lead and len(lead) == 1
    (coeff,) = lead.values()
    assert abs(coeff.numerator) in (1, 2, 3) and coeff.denominator in (1, 2)
    start = defaultdict(Fraction)
    shift(start, lead, -2 * u, 1)

    def square_root(left, right, initial):
        (initial_power, initial_coeff), = initial.items()

        @cache
        def root(n):
            out = defaultdict(Fraction)
            for r in range(n + 1):
                multiply(out, left(r), right(n - r))
            if n == 0:
                check = defaultdict(Fraction)
                multiply(check, initial, initial)
                assert check == out
                return initial
            for r in range(1, n):
                multiply(out, root(r), root(n - r), -1)
            result = defaultdict(Fraction)
            shift(result, out, -initial_power, 1 / (2 * initial_coeff))
            return {k: z for k, z in result.items() if z}

        return root

    root = square_root(lambda r: scaled_beta(1, r), lambda r: scaled_beta(-1, r), start)

    def extra(sign):
        @cache
        def right(n):
            out = defaultdict(Fraction)
            for r in range(n + 1):
                multiply(out, root(r), power(2 * sign * u, n - r))
            return {k: z for k, z in out.items() if z}

        return square_root(lambda r: scaled_beta(sign, r), right, scaled_beta(sign, 0))

    factors = {0: root, 1: extra(1), -1: extra(-1)}

    @cache
    def product(a, n, sign=0):
        out = defaultdict(Fraction)
        for r in range(n + 1):
            multiply(out, power(2 * a, n - r), factors[sign](r))
        return {k: z for k, z in out.items() if z}

    return product


def check_poles(case, target, eta, terms):
    for w in RAYS:
        totals = defaultdict(Fraction)
        for a, b, use_z, coeff in terms:
            for sign in (1, -1):
                order = sign * (a * w + b) + use_z * weight(case, w)
                for n in range(order):
                    if w == target and use_z:
                        expansion = target_factor(case, w)(sign * a, n)
                        group, multiplier = 0, eta
                    else:
                        expansion = lift(case, w)(2 * sign * a, n)
                        group, multiplier = use_z, 1
                    for k, value in expansion.items():
                        totals[order - n, group, k] += coeff * multiplier * value
        assert not any(totals.values()), (case, w, target, eta)


def tangent(case):
    poly = determinant(*case)
    coefficients = beta(case)
    const = sum(coefficients.values())
    assert const % 2
    h1 = sum(a * v for (a, y), v in poly.items()) // 2
    h2 = sum(y * v for (a, y), v in poly.items()) // 2
    g = gcd(h1, h2)
    assert v2(g) < 5
    x, y = h2 // g, -h1 // g
    d = -sum(v * (a * x + b * y) for (a, b), v in coefficients.items())
    return x * const, y * const, d, v2(g)


def expanded(case, terms):
    for a, b, use_z, coeff in terms:
        if use_z:
            for (x, y), v in beta(case).items():
                yield a + x, b + y, 1, v * coeff
        else:
            yield a, b, 0, coeff


@cache
def triples(case, p):
    index, sigma, tau = case
    ell, m, n, k = OFFSETS[index]
    table = powers(p)
    size = p + 1
    out = set()
    for a, b in allowed(case, p):
        u = 4 * a + (sigma < 0) * (size // 2)
        v = 2 * b + (tau < 0) * (size // 2)
        for d in range(0, size, 2):
            A, B, C, D = (table[t % size][1] for t in (d + v + u, d + v - u, d - v, d))
            if (A + B - ell * C - m * D) % p or (A - B - n * C - k * D) % p:
                continue
            out.add((2 * a % size, 2 * b % size, d))
    return sorted(out)


def rotated_terms(case, terms, sign):
    # The formal X is i^(sign) times the actual X.
    for a, b, j, v in expanded(case, terms):
        k = sign * a % 4
        yield a, b, j, k % 2, v if k in (0, 3) else -v


def check_value(case, terms, divisors, filters):
    x, y, d, k = tangent(case)
    assert k == 0
    linear = quadratic = const = height = 0
    for a, b, j, kind, v in terms:
        slope = a * x + b * y + j * d
        height += abs(v)
        if kind:
            linear += v * slope
        else:
            quadratic += v * slope**2
            const += v
    assert v2(linear) < min(5, 2 + v2(quadratic))
    multiple = 2 ** (3 + v2(linear))

    def values(p):
        table = powers(p)
        return {
            sum(
                coeff * (table[(a * u + b * v + j * e) % (p + 1)][kind] + kind - 1)
                for a, b, j, kind, coeff in terms
            ) % p
            for u, v, e in triples(case, p)
        }

    for p in divisors:
        assert values(p) == {0}, (case, p)
        multiple *= p
    sieve(height + abs(const), multiple, filters, values)


def verify_cover(records):
    expected = [(i, 1, t, w) for w in (0, 1) for i in (4, 5) for t in (1, -1)]
    assert [tuple(row[0]) for row in records] == expected
    for key, terms, divisors, filters in records:
        case = tuple(key[:3])
        formal_case = (key[0], -1, key[2])
        assert all(type(v) is int for v in [*key, *divisors, *filters])
        assert len(set(divisors + filters)) == len(divisors) + len(filters)
        for a, b, use_z, coeff in terms:
            assert all(type(v) is int for v in (a, b, use_z, coeff))
            assert use_z in (0, 1) and coeff
        check_poles(formal_case, key[3], 1, terms)
        for sign in (1, -1):
            rotated = list(rotated_terms(formal_case, terms, sign))
            check_value(case, rotated, divisors, filters)
