"""Finite, exact height reduction for a single intermediate row of any width."""

from collections import Counter
from itertools import product
from math import gcd

SIGNS = tuple((1,) + s for s in product((-1, 1), repeat=3))
TRIPLES = tuple(tuple(j for j in range(4) if j != o) for o in range(4))
LOCAL = ((0, 1, 1, -1), (1, 0, 1, 1), (1, -1, 0, 2), (1, 1, 2, 0))


def orient(row):
    return row if next(t for t in row if t) < 0 else tuple(-t for t in row)


def patterns():
    """Orient the wide row positively. Use 2 and 1 only as order markers."""
    rows = sorted({orient(tuple(0 if i == o else t for i, t in enumerate(s)))
                   for s in SIGNS for o in range(5)})
    for o in (0, 2):
        top = tuple(1 if j == o else 2 for j in range(4))
        swap = (0, 1, 3, 2) if o == 0 else (1, 0, 2, 3)
        for q, r in product(rows, repeat=2):
            if q > r or len(set(zip(top, q, r))) < 4:
                continue
            other = tuple(sorted(orient(tuple(row[j] for j in swap)) for row in (q, r)))
            if (q, r) > other:
                continue
            if any(all(min(row[j] for j in t) >= 0 or max(row[j] for j in t) <= 0
                       for row in (q, r)) for t in TRIPLES):
                continue
            # Put the full row first when there is exactly one.
            yield (o, *sorted((q, r), key=lambda row: 0 in row))


def name(case):
    o, f, b = case
    return str(o) + "/" + "/".join("".join("-0+"[i + 1] for i in row) for row in (f, b))


def cuts(case, prime_powers):
    """Yield (v, n, d) for (P^m, P^(k-m), Q, R)^v < n/d."""
    o, q, r = case
    gap = tuple(int(j != o) for j in range(4))
    rows = ((1, 1, 1, 1), gap, q, r)
    for left, indices in enumerate(TRIPLES):
        for pair in product((-1, 1), repeat=2):
            powers = []
            for row in rows:
                a = [row[j] * s for j, s in zip(indices, (1, *pair))]
                e = 2 * max(min(a), -max(a))
                if left < 2 and min(a) == max(a) and abs(a[0]) > abs(row[left]):
                    e += 4
                powers.append(e)
            yield tuple(powers), 2 if left < 2 else 3, 1

    for i, row in enumerate((gap, q, r), start=1):
        if 0 not in row:
            continue
        left = row.index(0)
        t = TRIPLES[left]
        for a, b in product(range(-2, 3), repeat=2):
            if (a, b) <= (0, 0) or abs(a + b) > 2 or gcd(a, b) != 1:
                continue
            u = a, b, -a - b
            power = abs(sum(x for j, x in zip(t, u) if abs(LOCAL[left][j]) == 2))
            delta = [sum(v[j] * row[j] * x for j, x in zip(t, u)) for v in rows]
            if not any(delta):
                if power:
                    yield (0, 0, 0, 0), 1, 1
                continue
            # Require a constant sign for the wide exponent on the positive cone.
            if delta[0] * delta[1] < 0 or power > 1:
                continue
            if power == 1:
                coeff = [-2 * abs(x) for x in delta]
                coeff[i] = 2
                yield tuple(coeff), 9, 73
            else:
                coeff = [-abs(x) for x in delta]
                coeff[i] = 4 if prime_powers else 2
                yield tuple(coeff), 2 if prime_powers else 1, 1


def impossible(case, prime_powers):
    """Multiply necessary inequalities. All comparisons use integer powers."""
    o, q, r = case
    p0 = 5 if o == 0 else 17
    floors = (p0, p0, *(17 if 0 in row[2:] else 5 for row in (q, r)))

    def insert(out, v, n, d):
        if min(v) >= 0 and n <= d:
            return True
        if max(v) <= 0 and n >= d:
            return False
        # Keep the strongest multiple of each primitive direction.
        g = gcd(*v)
        a = tuple(x // g for x in v)
        if a in out:
            p, q, h = out[a]
            if n**h * q**g >= d**h * p**g:
                return False
        out[a] = n, d, g
        return False

    current = {}
    for v, n, d in cuts(case, prime_powers):
        for x, floor in zip(v, floors):
            n *= floor**max(0, -x)
            d *= floor**max(0, x)
        if insert(current, v, n, d):
            return True
    variables = [0, 1, 2, 3]
    while variables:
        for i in variables:
            current.setdefault(tuple(-int(j == i) for j in range(4)), (1, 1, 1))
        k = min(variables, key=lambda i: sum(v[i] > 0 for v in current)
                * sum(v[i] < 0 for v in current))
        variables.remove(k)
        out = {v: x for v, x in current.items() if not v[k]}
        for v, (n, d, g) in current.items():
            if v[k] <= 0:
                continue
            for w, (p, q, h) in current.items():
                if w[k] >= 0:
                    continue
                common = gcd(g * v[k], h * w[k])
                a, b = -h * w[k] // common, g * v[k] // common
                u = tuple(a * g * x + b * h * y for x, y in zip(v, w))
                if insert(out, u, n**a * p**b, d**a * q**b):
                    return True
        current = out
    return False


def remaining(prime_powers):
    return {case for case in patterns() if not impossible(case, prime_powers)}


def partition(cases):
    return Counter(int(0 not in f) + int(0 not in b) for _, f, b in cases)


if __name__ == "__main__":
    print("Preliminary patterns", len(set(patterns())))
    for single in (True, False):
        cases = remaining(single)
        print("Prime powers" if single else "Groups", len(cases), "by full rows", partition(cases))
        for case in sorted(cases):
            print(name(case))
