"""Exact finite census for the sign-projection theorem in reverse-signs.md.

Only the Python standard library is needed. Vectors over F_2 are bit masks.
An output row counts cases up to the initial reduction by grid symmetries.
"""

from collections import Counter
from functools import cache
from itertools import combinations

GRID = tuple(range(9))
LINES = tuple(tuple(range(i, i + 3)) for i in (0, 3, 6)) + (
    (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)
)
# Quotient by the all-ones vector in the sign group on nine cells.
CELL = [1 << i for i in range(8)] + [255]
SINGLE = {s: i for i, s in enumerate(CELL)}
PAIR = {s ^ t for s, t in combinations(CELL, 2)}
TRIPLE = {CELL[i] ^ CELL[j] ^ CELL[k] for i, j, k in LINES}


def grid_symmetries():
    """Permutations of the eight lines induced by signed axis permutations."""
    for u, v in [(1, 3), (3, 1)]:
        for i in (1, -1):
            for j in (1, -1):
                cells = [4 + u*i*x + v*j*y for x in (-1, 0, 1) for y in (-1, 0, 1)]
                yield tuple(LINES.index(tuple(sorted(cells[c] for c in line)))
                            for line in LINES)


SYMMETRIES = tuple(grid_symmetries())


def span(vectors):
    values = {0}
    for v in vectors:
        if v not in values:
            values.update([x ^ v for x in values])
    return frozenset(values)


def deck_quotients(m):
    """Columns of a rank-m matrix on seven generators, plus their sum."""
    seen = set()
    for pivots in combinations(range(7), m):
        free = [(i, j) for i, p in enumerate(pivots)
                for j in range(p + 1, 7) if j not in pivots]
        for bits in range(1 << len(free)):
            v = [0]*8
            for i, p in enumerate(pivots):
                v[p] = 1 << i
            for k, (i, j) in enumerate(free):
                if bits >> k & 1:
                    v[j] |= 1 << i
            for x in v[:7]:
                v[7] ^= x

            def row_space(order):
                return span(sum(1 << j for j, p in enumerate(order) if v[p] >> k & 1)
                            for k in range(m))

            if row_space(range(8)) not in seen:
                seen.update(row_space(order) for order in SYMMETRIES)
                yield v


def sign_subspaces(allowed, a, space=(0,)):
    """Unique basis by highest nonzero bits, eliminating earlier pivots."""
    if len(space) >= 4:
        yield space
    if 2*len(space) >= a:
        return
    for s in allowed:
        if s <= max(space):
            continue
        coset = tuple(s ^ t for t in space)
        if min(coset) == s and all(u in allowed for u in coset):
            yield from sign_subspaces(allowed, a, space + coset)


def square(s, v):
    result = 0
    for j, line in enumerate(LINES):
        if sum((s >> i) & 1 for i in line) >= 2:
            result ^= v[j]
    return result


@cache
def cosets(a, W):
    return tuple(sorted({tuple(sorted(x ^ y for y in W)) for x in range(a)}))


def trace_possible(a, b, v, singles, pairs, fixed, W, size):
    """Average traces, allowing all cosets independently. Scale traces by b."""
    choices = []
    for s in singles + pairs:
        coefficient = (-48 if s in SINGLE else 16)*size[s]
        options = cosets(a, W[s])
        if s in SINGLE:
            options = [C for C in options if (0 in C) == (s in fixed)]
        choices.append((coefficient, options))
    choices.sort(key=lambda item: (len(item[1]), -abs(item[0])))
    targets = [-48*b, -12*b, 0, 4*b, 16*b]
    traces = [4*a*v.count(x) for x in range(a)]
    traces[0] += 80*a

    # Ignore coset membership for a cheap necessary condition on each slot.
    valid = [None]*(1 + len(choices))
    sums = {0}
    for i in range(len(choices), -1, -1):
        valid[i] = ({112*b - z for z in sums}, {t - z for z in sums for t in targets})
        if i:
            sums |= {z + choices[i-1][0] for z in sums}

    def possible(i):
        first, rest = valid[i]
        if traces[0] not in first or any(t not in rest for t in traces[1:]):
            return False
        if i == len(choices):
            return True
        c, options = choices[i]
        for C in options:
            for x in C:
                traces[x] += c
            if possible(i + 1):
                return True
            for x in C:
                traces[x] -= c
        return False

    return possible(0)


def census(m):
    a = 1 << m
    counts, survivors = Counter(), Counter()
    for v in deck_quotients(m):
        counts["deck"] += 1
        t = 8 - v.count(0)
        q = [square(s, v) for s in range(256)]
        allowed = {s for s in range(1, 256) if q[s] == 0}
        W = {s: span(q[s ^ i] ^ q[s] ^ q[i] for i in CELL)
             for s in (set(CELL) | PAIR | TRIPLE) & allowed}
        size = {s: a // len(V) for s, V in W.items()}
        active = {s: tuple(j for j, line in enumerate(LINES) if i in line and v[j])
                  for s, i in SINGLE.items()}
        degree = {s: sum(i in line for line in LINES) for s, i in SINGLE.items()}
        for F in sign_subspaces(allowed, a):
            b = len(F)
            counts["spaces"] += 1
            singles = [s for s in F if s in SINGLE]
            pairs = [s for s in F if s in PAIR]
            triples = [s for s in F if s in TRIPLE]
            for r in range(1, len(singles) + 1):
                for fixed in combinations(singles, r):
                    S = sum(size[s] for s in fixed)
                    if 48*S < (112 - 4*t)*a - 112*b:
                        continue
                    if 3*a < S or (3*a - S)**2 < 9*a*b:
                        continue
                    lower = (576*a - 64*sum(size[s] for s in triples)
                             - 32*sum(size[s]*(10 + 2*degree[s] - len(active[s]))
                                      for s in fixed))
                    if lower > 576*b:
                        continue
                    counts["bounds"] += 1
                    if not trace_possible(a, b, v, singles, pairs, fixed, W, size):
                        continue
                    # Record all structural conditions used after the enumeration.
                    entries = [v[j] for s in fixed for j in active[s]]
                    key = (t, b, b == 2**r, len(triples),
                           tuple(sorted(len(active[s]) for s in fixed)),
                           len(span(entries)) == 2**len(entries))
                    survivors[key] += 1
    return counts, survivors


if __name__ == "__main__":
    for m in range(3, 8):
        counts, survivors = census(m)
        print(m, dict(counts), dict(survivors), flush=True)
