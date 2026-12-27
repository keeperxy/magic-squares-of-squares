"""Verify exclusions of subsets of the fourth roots on the common-phase cover."""

from collections import defaultdict
from fractions import Fraction
from itertools import product

from checks import powers, sieve, v2
from cover import base, beta, tangent, target_factor, triples, weight
from poles import RAYS, lift


def check_poles(case, target, terms, shape):
    for w in RAYS:
        totals = defaultdict(Fraction)
        x, y = base(case)
        for a, b, column, value in terms:
            for sign in (1, -1):
                order = 2 * sign * (a * w + b)
                if column:
                    order += 2 * weight(case, w)
                if column == 2:
                    order += sign * (abs(w) + w * x + y)
                for n in range((order + 1) // 2):
                    if w == target and column:
                        selector = sign if column == 2 else 0
                        terms_at_n = target_factor(case, w)(sign * a, n, selector)
                    else:
                        terms_at_n = lift(case, w)(2 * sign * a, n)
                    part = (0, 2, sign % 4)[column]
                    multiplier = 1 if shape == "adjacent" and column == 1 else sign
                    for k, v in terms_at_n.items():
                        totals[order - 2 * n, k, part] += multiplier * value * v
        if w == target:
            for j, k, part in list(totals):
                c0, c1, c2, c3 = (totals[j, k, r] for r in range(4))
                if shape == "opposite":
                    assert c0 + c2 == 0 and c1 == c3 == 0
                elif shape == "adjacent":
                    assert c0 + c1 + c3 == c2 - c1 + c3 == 0
                else:
                    assert c0 == c1 == c2 == c3
        else:
            assert not any(totals.values())


def expanded(case, terms, tau, e, shape):
    """Expand the rotations at the original 2-adic origin."""
    u, v = base(case)
    for a, b, column, coeff in terms:
        for (x, y), z in (beta(case) if column else {(0, 0): 1}).items():
            value = coeff * z * tau ** ((b + y) % 2)
            if column == 1:
                value *= (-1) ** e * tau ** v
            if column == 2 and shape == "adjacent":
                # Imaginary and real coordinates of (1-i) i^(-e) times the monomial.
                for kind, factor in ((1, (1, -1, -1, 1)), (0, (-1, -1, 1, 1))):
                    yield 2 * (a + x) + u, 2 * (b + y) + v, 1, kind, value * factor[e]
            elif column == 2:
                # Im(i^(-e) Z).
                value *= (1, -1, -1, 1)[e]
                yield 2 * (a + x) + u, 2 * (b + y) + v, 1, 1 - e % 2, value
            else:
                kind = int(shape != "adjacent" or column == 0)
                yield 2 * (a + x), 2 * (b + y), 2 * column, kind, value


def dyadic(case, terms, shape):
    divisors = []
    for tau, e in product((1, -1), range(4)):
        x, y, d, k = tangent((*case[:2], tau))
        assert k == 0
        linear = quadratic = const = 0
        for a, b, j, kind, v in expanded(case, terms, tau, e, shape):
            slope = a * x + b * y + j * d
            if kind:
                linear += slope * v
            else:
                quadratic += slope**2 * v
                const += v
        assert const == 0
        assert v2(linear) < min(5, 2 + v2(quadratic))
        divisors.append(2 ** (3 + v2(linear)))
    return min(divisors)


def residues(case, terms, p, shape):
    table = powers(p)
    size = p + 1
    u, v = base(case)
    result = set()
    for x, y, d in triples(case, p):
        z = sum(c * table[(a * x + b * y + d) % size][0] for (a, b), c in beta(case).items()) % p
        r = u * x + v * y
        for w in ((r + d) // 2, (r + d + size) // 2):
            # beta W = Z W/D'.
            value = 0
            for a, b, column, coeff in terms:
                exponent = a * x + b * y
                if column == 2:
                    exponent += w - d
                real, imag = table[exponent % size]
                if shape == "adjacent" and column:
                    coordinate = real if column == 1 else imag - real
                else:
                    coordinate = imag
                value += coeff * (z if column else 1) * coordinate
            result.add(value % p)
    return result


def verify_fourth(record):
    key, terms, divisors, filters = record
    case = tuple(key[:3])
    assert key[2] == 1
    shape = ("opposite", "adjacent")[key[4]] if key[0] == 1 else "single"
    assert all(type(v) is int for v in [*key, *divisors, *filters])
    assert len(set(divisors + filters)) == len(divisors) + len(filters)
    for a, b, j, coeff in terms:
        assert all(type(v) is int for v in (a, b, j, coeff)) and j in (0, 1, 2)
        assert shape != "opposite" or j != 2
    check_poles(case, key[3], terms, shape)
    multiple = dyadic(case, terms, shape)
    for p in divisors:
        assert residues(case, terms, p, shape) == {0}, (key, p)
        multiple *= p
    height = sum(abs(v) for a, b, j, kind, v in expanded(case, terms, 1, 0, shape))
    sieve(height, multiple, filters, lambda p: residues(case, terms, p, shape))
