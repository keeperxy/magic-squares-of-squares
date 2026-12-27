"""Verify the additional fourth roots obtained by combining the two local equations."""

import json
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path

from checks import powers, sieve, v2
from cover import beta, tangent, triples
from poles import OFFSETS, RAYS, determinant, edge, lift


def exceptional(case):
    return case[0] in (4, 5) and case[1] == -1


def parameters(case, target):
    """u, c, q for R = X^u Y^(1-u), C = (X/Y^w)^c, multiplier (1+i)^q."""
    index, sigma, _ = case
    assert not exceptional(case)
    if index in (4, 5):
        return 1, 2 if target == 0 else -1, 1
    if target == 0:
        return 1, int(sigma == 1), 0
    return 0, 0, 0


def weight(case, w):
    return 2 if w else int(case[0] in (4, 5))


class Ring:
    """Power series in 1/Y with coefficients in the binomial edge algebra."""

    def __init__(self, case, w):
        self.case = case
        self.w = w
        self.d, self.root = edge(determinant(*case), w)[2:]
        self.power = lift(case, w)

    def shift(self, source, exponent=0, factor=1):
        out = {}
        for k, value in source.items():
            n, r = divmod(k + exponent, self.d)
            if value:
                out[r] = factor * value * self.root**n
        return out

    def add_product(self, out, left, right, factor=1):
        for k, value in left.items():
            for r, term in self.shift(right, k, factor * value).items():
                out[r] += term

    def multiply(self, left, right, factor=1):
        @cache
        def term(n):
            out = defaultdict(Fraction)
            for i in range(n + 1):
                self.add_product(out, left(i), right(n - i), factor)
            return self.shift(out)

        return term

    def square_root(self, source, initial):
        (k, value), = initial.items()
        assert {abs(value.numerator), value.denominator} <= {1, 2, 3, 4, 6, 8, 12}

        @cache
        def term(n):
            out = defaultdict(Fraction, source(n))
            if n == 0:
                assert self.shift(initial, k, value) == out
                return initial
            for i in range(1, n):
                self.add_product(out, term(i), term(n - i), -1)
            return self.shift(out, -k, Fraction(1, 2) / value)

        term(0)
        return term

    def scaled_beta(self, sign):
        m, j = weight(self.case, self.w), abs(self.w)

        @cache
        def term(n):
            out = defaultdict(Fraction)
            for (a, b), value in beta(self.case).items():
                drop = m + sign * (j - self.w * a - b)
                if value:
                    assert drop >= -1
                    if n >= drop:
                        for k, coeff in self.power(2 * sign * a, n - drop).items():
                            out[k] += value * coeff
            return self.shift(out)

        assert not term(-1)
        return term

    def factors(self):
        u, c, q = parameters(self.case, self.w)
        assert self.w * u + 1 - u == abs(self.w)
        a, b = self.scaled_beta(1), self.scaled_beta(-1)
        z = self.square_root(
            self.multiply(a, b, (-1)**q),
            self.shift(a(0), -4 * c - 2 * u, Fraction(1, 2**q)),
        )
        plus = self.square_root(
            self.multiply(a, self.multiply(z, lambda n: self.power(2 * u, n)), 2**q),
            self.shift(a(0), -2 * c),
        )
        minus = self.square_root(
            self.multiply(b, self.multiply(z, lambda n: self.power(-2 * u, n)), (-2)**q),
            self.shift(b(0), 2 * c, 2**q),
        )

        @cache
        def combined(exponent, column, sign):
            factor = z if column == 1 else (plus if sign == 1 else minus)
            return self.multiply(lambda n: self.power(2 * sign * exponent, n), factor)

        return combined

    def exceptional_factors(self):
        """Expansion when the normalized residue is D' Y L M / (1+i)."""
        assert (self.w, self.d, self.root) == (-1, 4, -1)
        a, b = self.scaled_beta(1), self.scaled_beta(-1)
        rho = 1 - OFFSETS[self.case[0]][0]
        assert a(0) == {0: 1} and b(0) == {0: rho} and abs(rho) == 2
        z = self.square_root(self.multiply(a, b, Fraction(1, rho)), {0: Fraction(1)})

        @cache
        def combined(exponent, column):
            k = 2 * exponent + column

            def normalized(n):
                result = self.shift(self.power(k, n), -k)
                assert set(result) <= {0}
                return result

            scale = (rho // 2)**(exponent % 2)
            if column:
                return self.multiply(normalized, z, 2 * scale)
            return lambda n: self.shift(normalized(n), 0, scale)

        return combined


def check_poles(case, target, terms):
    special = exceptional(case)
    if not special:
        u, c, q = parameters(case, target)
    ring = Ring(case, target)
    combined = ring.exceptional_factors() if special else ring.factors()

    for w in RAYS:
        totals = defaultdict(Fraction)
        for a, b, column, coeff in terms:
            for sign in (1, -1):
                if special:
                    # Conjugating Z L M / (1+i) changes (a,b) to (-a-1,-b-1).
                    x, y = (a, b) if sign == 1 else (-a - column, -b - column)
                    order = 2 * (w * x + y) + column * (2 * weight(case, w) + w + 1)
                    if w == target:
                        part = (2 * x + column) % 4
                        factor = sign
                        series = combined(x, column)
                    else:
                        part = (column, x % 2)
                        factor = sign * (-1)**((-x // 2) % 2)
                        series = lambda n: lift(case, w)(2 * x, n)
                else:
                    order = 2 * sign * (w * a + b)
                    if column:
                        order += 2 * weight(case, w)
                    if column == 2:
                        order += sign * (abs(w) + w * u + 1 - u)
                    part = (0, 2, sign % 4)[column]
                    factor = 1 if column == 1 and q else sign
                    if w == target and column:
                        series = combined(a, column, sign)
                    else:
                        series = lambda n: lift(case, w)(2 * sign * a, n)
                for n in range((order + 1) // 2):
                    for k, v in series(n).items():
                        totals[order - 2 * n, k, part] += coeff * factor * v
        if w == target:
            for j, k, _ in list(totals):
                assert all(totals[j, k, r] == totals[j, k, 0] for r in (1, 2, 3))
        else:
            assert not any(totals.values())


def expanded(case, target, terms, tau, e):
    """Return sine and cosine terms in the original L, M, N coordinates."""
    for a, b, column, coeff in terms:
        if exceptional(case):
            j = int(tau < 0)
            k = j - e
            value = coeff * (-1)**((k * a) % 2)
            phase = -a + column * (k + j)
            phases = (phase, phase - 1) if column else (phase,)
            shift_x, shift_y, shift_n = column, column, 2 * column
        else:
            u, c, q = parameters(case, target)
            value = coeff
            if column == 1:
                value *= tau**(1 - u) * (-1)**e
            if column == 2:
                phases = (-e, 1 - e) if q else (-e,)
                shift_x, shift_y, shift_n = u, 1 - u, 1
            else:
                phases = (column * q,)
                shift_x, shift_y, shift_n = 0, 0, 2 * column
        for (x, y), z in (beta(case) if column else {(0, 0): 1}).items():
            for phase in phases:
                v = value * z * tau**((b + y) % 2) * (-1)**((phase // 2) % 2)
                yield (2 * (a + x) + shift_x, 2 * (b + y) + shift_y,
                       shift_n, 1 - phase % 2, v)


def dyadic(case, target, terms):
    divisors = []
    for tau, e in product((1, -1), range(4)):
        x, y, d, k = tangent((*case[:2], tau))
        m = 2 if case[:2] == (7, -1) else 3
        assert k <= 1
        if m == 3:
            assert (x + y) % 2
        linear = quadratic = const = 0
        for a, b, j, kind, v in expanded(case, target, terms, tau, e):
            slope = a * x + b * y + j * d
            if kind:
                linear += slope * v
            else:
                quadratic += slope**2 * v
                const += v
        assert const == 0
        assert v2(linear) < min(5 - k, 2 * m - 1, m - 1 + v2(quadratic))
        divisors.append(2**(m + v2(linear)))
    return min(divisors)


def residues(case, target, terms, p):
    table = powers(p)
    size = p + 1
    unit_i = table.index((0, 1))
    special = exceptional(case)
    if not special:
        u, c, q = parameters(case, target)
    result = set()
    for x, y, d in triples(case, p):
        z = sum(c * table[(a * x + b * y + d) % size][0]
                for (a, b), c in beta(case).items()) % p
        square = x + y if special else d + u * x + (1 - u) * y
        assert square % 2 == 0
        for root in (square // 2, (square + size) // 2):
            value = 0
            for a, b, column, coeff in terms:
                exponent = a * x + b * y
                if special:
                    exponent += column * root - a * unit_i
                    re, im = table[exponent % size]
                    coord = im - column * re
                else:
                    if column == 2:
                        exponent += root - d
                    re, im = table[exponent % size]
                    coord = re if q and column == 1 else im
                    if q and column == 2:
                        coord += re
                value += coeff * (z if column else 1) * coord
            result.add(value % p)
    return result


def verify(record):
    key, terms, divisors, filters = record
    case, target = tuple(key[:3]), key[3]
    assert len(set(divisors + filters)) == len(divisors) + len(filters)
    assert all(type(v) is int for v in [*key, *divisors, *filters])
    for a, b, column, coeff in terms:
        assert all(type(v) is int for v in (a, b, column, coeff))
        assert coeff and 0 <= column <= 2 - int(exceptional(case))
    check_poles(case, target, terms)
    multiple = dyadic(case, target, terms)
    for p in divisors:
        assert residues(case, target, terms, p) == {0}, (key, p)
        multiple *= p
    height = sum(abs(v) for a, b, j, kind, v in expanded(case, target, terms, 1, 0))
    sieve(height, multiple, filters, lambda p: residues(case, target, terms, p))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all proof checks are active.")
    expected = [
        [4, 1, 1, 0], [5, 1, 1, 0], [4, 1, 1, 1], [5, 1, 1, 1],
        [4, -1, 1, -1], [5, -1, 1, -1], [7, 1, 1, 0], [7, -1, 1, 0],
        [7, 1, 1, 1], [7, -1, 1, -1],
    ]
    records = [json.loads(row) for row in Path(__file__).with_suffix(".jsonl").read_text().splitlines()]
    assert [row[0] for row in records] == expected
    for record in records:
        verify(record)
    print(f"Verified {len(records)} additional witnesses for fourth roots.")
