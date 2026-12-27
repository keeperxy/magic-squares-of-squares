"""Enumerate normalized width-six rows and prove the preliminary exclusions."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import gcd, isqrt

SHAPES = ((3, 2, 1), (2, 2, 2))
SIGNS = tuple((1,) + s for s in product((-1, 1), repeat=3))
COLUMNS = tuple(a + b for a, b in product(permutations((0, 1)), permutations((2, 3))))
TRIPLES = tuple(tuple(j for j in range(4) if j != o) for o in range(4))
FORMS = ((1, 0), (0, 1), (1, 1), (1, -1))
RELATIONS = ((0, 2, -1, 1), (2, 0, -1, -1), (1, -1, 0, -1), (1, 1, -1, 0))


def orient(row):
    return row if next(x for x in row if x) < 0 else tuple(-x for x in row)


def rows(k):
    for a in range(k):
        if gcd(a, k) == 1:
            for o in range(4):
                yield tuple(-k if j != o else -a for j in range(4))
    if k == 1:
        yield (-1,) * 4


def choices(k):
    return sorted({orient(tuple(x * y for x, y in zip(r, t)))
                   for r in rows(k) for t in SIGNS})


def normal(matrix, cols, pivot, equal_widths):
    first = matrix[pivot]
    top = tuple(-abs(first[j]) for j in cols)
    others = tuple(orient(tuple(row[j] if first[j] < 0 else -row[j] for j in cols))
                   for i, row in enumerate(matrix) if i != pivot)
    return (top,) + (tuple(sorted(others)) if equal_widths else others)


def matrices(shape):
    equal = len(set(shape)) == 1
    pivots = range(3) if equal else (0,)
    for m in product(rows(shape[0]), choices(shape[1]), choices(shape[2])):
        if len(set(zip(*m))) < 4:
            continue
        if all(m <= normal(m, cols, i, equal) for cols in COLUMNS for i in pivots):
            yield m


def exceptions(m):
    for i, row in enumerate(m):
        k = max(map(abs, row))
        for o, x in enumerate(row):
            if abs(x) < k:
                yield i, o, k - abs(x)


def triple_bounds(m, signs=None):
    """Emit (a, n, d) for strict inequalities product(P_i**a_i) < n/d."""
    for o, cols in enumerate(TRIPLES):
        for s, t in product((-1, 1), repeat=2):
            orientation = (1, s, t)
            a = []
            for row in m:
                j = tuple(row[c] * u for c, u in zip(cols, orientation))
                v = 2 * max(min(j), -max(j))
                if o < 2 and min(j) == max(j):
                    v += 4 * (abs(j[0]) - abs(row[o]))
                a.append(v)
            divisor = 1
            if signs:
                val = sum(signs[j] * RELATIONS[o][j] * u
                          for j, u in zip(cols, orientation))
                divisor = (abs(val) // 2 or 16) if o < 2 else abs(val)
            yield tuple(a), 2 if o < 2 else 3, divisor


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def short_vectors():
    for u in range(7):
        for v in range(-6, 7):
            if (u or v > 0) and abs(u + v) <= 6 and gcd(u, v) == 1:
                yield u, v, -u - v


def local_data(m):
    """For every exceptional row, represent unit offsets in the reference basis."""
    for i, o, h in exceptions(m):
        cols = TRIPLES[o]
        base = FORMS[cols[0]]
        div = det(base, FORMS[o])
        if abs(div) != 1:
            raise ValueError("Invalid reference column")
        a = tuple(det(FORMS[c], FORMS[o]) // div for c in cols)
        b = tuple(det(base, FORMS[c]) // div for c in cols)
        eps = tuple(1 if m[i][c] > 0 else -1 for c in cols)
        for t in short_vectors():
            d = tuple(sum(row[c] * z * e for c, z, e in zip(cols, t, eps))
                      for row in m)
            # Absolute value of the constant ratio is 2**w.
            w = sum(z for z, x in zip(t, a) if abs(x) == 2)
            if w and any(d):
                continue
            yield i, o, h, cols, eps, a, b, t, d


def local_filter(m, s, data):
    bounds = set()
    for i, o, h, cols, eps, a, b, t, d in data:
        sign = (-1) ** (sum(z for c, e, x, z in zip(cols, eps, a, t)
                             if s[c] * e * x < 0) % 2)
        if any(d):
            exponents = tuple(2*h if j == i else -abs(x) for j, x in enumerate(d))
            bounds.add((exponents, 1, 4 if sign == 1 else 1))
            continue
        w = sum(z for z, x in zip(t, a) if abs(x) == 2)
        ratio = sign * Fraction(2)**w
        if ratio != 1:
            n = abs((ratio - 1).numerator)
            stage = "constant"
        elif m[i][o]:
            slope = sum(Fraction(z * y, x) for z, x, y in zip(t, a, b))
            n = abs(slope.numerator)
            stage = "linear"
        else:
            continue
        # A nonzero integer divisible by P_i**(2h) must have a square factor.
        if n and all(n % (p*p) for p in range(5, isqrt(n) + 1, 4)):
            return stage, ()
    return None, sorted(bounds)


def contradiction(bounds, *, limited=False):
    """Search by elimination. Certify the selected product from the original cuts."""
    bounds = list(bounds)
    cuts = {}

    def add(target, a, n, d, weights):
        # The unknowns here are P_i/5 >= 1. Only a strictly impossible
        # combination can return True, after a separate multiplication below.
        if n <= d and min(a) >= 0:
            verify_product(bounds, weights)
            return True
        if max(a) <= 0 and n >= d:
            return False
        div = gcd(*a)
        ray = tuple(x // div for x in a)
        if ray in target:
            p, q, e, _ = target[ray]
            if n**e * q**div >= d**e * p**div:
                return False
        target[ray] = n, d, div, weights
        return False

    for j, (a, n, d) in enumerate(bounds):
        n *= 5**max(-sum(a), 0)
        d *= 5**max(sum(a), 0)
        if add(cuts, a, n, d, {j: 1}):
            return True

    dimension = len(bounds[0][0])
    variables = list(range(dimension))
    while variables:
        # Keep a small set of non-dominated directions. Missing a contradiction
        # here only sends a case to the signed certificate stage.
        live = {}
        for a in sorted(cuts, key=sum, reverse=True):
            n, d, e, weights = cuts[a]
            if any(all(x <= y for x, y in zip(a, b)) and p**e * d**f <= q**e * n**f
                   for b, (p, q, f, _) in live.items()):
                continue
            live[a] = n, d, e, weights
        for i in variables:
            floor = tuple(-int(j == i) for j in range(dimension))
            live.setdefault(floor, (1, 1, 1, {}))
        k = min(variables, key=lambda j: sum(a[j] > 0 for a in live)
                * sum(a[j] < 0 for a in live))
        variables.remove(k)
        cuts = {a: b for a, b in live.items() if not a[k]}
        for a, (n, d, e, left) in live.items():
            if a[k] <= 0:
                continue
            for b, (p, q, f, right) in live.items():
                if b[k] >= 0:
                    continue
                common = gcd(e * a[k], f * b[k])
                s, t = -b[k] * f // common, a[k] * e // common
                new = tuple(s * e * x + t * f * y for x, y in zip(a, b))
                # In higher dimensions discard expensive search directions.
                # This cannot certify a contradiction. Every successful
                # combination still has to pass verify_product.
                if limited and (max(map(abs, new)) > 300 or
                                s * max(n, d).bit_length() + t * max(p, q).bit_length() > 2048):
                    continue
                weights = {j: s * left.get(j, 0) + t * right.get(j, 0)
                           for j in left.keys() | right.keys()}
                if add(cuts, new, n**s * p**t, d**s * q**t, weights):
                    return True
    return False


def verify_product(bounds, weights):
    v = [0] * len(bounds[0][0])
    n = d = 1
    for j, power in weights.items():
        if power <= 0:
            raise ValueError("Expected a positive integer power")
        a, b, c = bounds[j]
        for i in range(len(v)):
            v[i] += power * a[i]
        n *= b**power
        d *= c**power
    if not weights or min(v) < 0 or n > d * 5**sum(v):
        raise ValueError("Invalid product of inequalities")


def census(shape):
    stats = Counter()
    residual = []
    for m in matrices(shape):
        stats["matrices"] += 1
        if contradiction(triple_bounds(m)):
            stats["unsigned"] += 1
            continue
        data = tuple(local_data(m))
        for s in SIGNS:
            reason, local = local_filter(m, s, data)
            if reason:
                stats[reason] += 1
            elif contradiction([*triple_bounds(m, s), *local]):
                stats["signed"] += 1
            else:
                residual.append((m, s))
    stats["signed systems"] = len(residual)
    stats["remaining matrices"] = len({m for m, s in residual})
    return stats, residual
