"""Generate and exclude signed four-direction patterns by integer products."""

from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import gcd, prod

from midpoint import COLUMNS, MULT, PERMS, SIGNS, SWITCHES, determinant, orient


def rank_four(m):
    return sum(
        (-1)**j * m[0][j] * determinant(*(r[:j]+r[j+1:] for r in m[1:]))
        for j in COLUMNS) != 0


def patterns(full=1):
    """The first full row can be fixed. The remaining switches are permutations."""
    first = (-1,)*4
    rows = sorted({orient(t) for t in product((-1, 0, 1), repeat=4)
                   if t.count(0) <= 1} - {first})
    for tail in combinations(rows, 3):
        if sum(0 not in r for r in tail) != full-1:
            continue
        if any(tuple(sorted(orient(tuple(r[j] for j in p)) for r in tail)) < tail
               for p in PERMS):
            continue
        m = (first,) + tail
        if rank_four(m):
            yield m


def bounds(m, s=None):
    """Each pair (u, c) represents the strict inequality B^u < c."""
    for omitted in COLUMNS:
        active = [j for j in COLUMNS if j != omitted]
        for h in product(SIGNS, repeat=2):
            u = []
            for r in m:
                vals = [a*r[j] for j, a in zip(active, (1,)+h)]
                power = 2*max(min(vals), -max(vals))
                if omitted < 2 and r[omitted] == 0 and power == 2:
                    power += 4
                u.append(power)
            yield tuple(u), 2 if omitted < 2 else 3

    groups = {}
    for i, r in enumerate(m):
        if 0 not in r:
            continue
        weights = MULT[r.index(0)]
        for j, k in combinations([j for j in COLUMNS if r[j]], 2):
            sigma = r[j]*r[k]
            v = [-abs(t[j]-t[k]*sigma) for t in m]
            if abs(weights[j]*weights[k]) == 2:
                v[i] = 1
                yield tuple(v), 3
                continue
            positive = s and s[j]*s[k]*sigma*weights[j]*weights[k] == 1
            if positive and all(x % 2 == 0 for x in v):
                v[i] = 8
                yield tuple(v), 4
            v[i] = 4
            yield tuple(v), 1 if positive else 2
            v[i] = 2
            yield tuple(v), 1
            if s:
                groups.setdefault((j, k, sigma, positive), []).append(i)
    for (j, k, sigma, positive), indices in groups.items():
        if len(indices) > 1:
            v = [2 if i in indices else -abs(t[j]-t[k]*sigma)
                 for i, t in enumerate(m)]
            yield tuple(v), Fraction(1, 2) if positive else 1


@cache
def minors(rows, cols):
    """Signed maximal minors of the restriction to the chosen columns."""
    d = len(cols)
    if d == 0:
        return (1,)
    if d == 1:
        j, = cols
        return rows[1][j], -rows[0][j]
    cut = [tuple(r[j] for j in cols) for r in rows]
    if d == 2:
        a, b, c = cut
        return (b[0]*c[1]-b[1]*c[0], c[0]*a[1]-c[1]*a[0], a[0]*b[1]-a[1]*b[0])
    return tuple((-1)**i * determinant(*(cut[:i]+cut[i+1:])) for i in COLUMNS)


def excluded(m, s=None):
    floors = [17 if 0 in t[2:] else 5 for t in m]
    raw = set(bounds(m, s))
    pairs = sorted((v, b) for v, b in raw if max(v) > 0 and not any(
        c <= b and (v != w or c < b) and all(x >= y for x, y in zip(w, v))
        for w, c in raw))
    for n in range(1, 5):
        sets = list(combinations(COLUMNS, n-1))
        for block in combinations(pairs, n):
            rows, rhs = zip(*block)
            for cols in sets:
                a = minors(rows, cols)
                if min(a) <= 0 <= max(a):
                    continue
                g = gcd(*a)
                a = [abs(x)//g for x in a]
                # Check the proposed product from scratch.
                v = [sum(x*y for x, y in zip(col, a)) for col in zip(*rows)]
                if min(v) >= 0 and prod(b**e for b, e in zip(floors, v)) >= prod(
                        c**e for c, e in zip(rhs, a)):
                    return True
    return False


def residual(full=1):
    for m in patterns(full):
        if excluded(m):
            continue
        for s in SWITCHES:
            if not excluded(m, s):
                yield m, s


if __name__ == "__main__":
    from collections import Counter

    census = list(patterns())
    print("Rank-four matrices", len(census))
    print("After unsigned products", sum(not excluded(m) for m in census))
    counts = Counter(m for m, s in residual())
    for m, n in sorted(counts.items()):
        print("/".join("".join("-0+"[v+1] for v in r) for r in m), n)
    print("Signed cases", sum(counts.values()))
