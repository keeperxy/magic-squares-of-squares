"""Recheck the final sections in signed roots, independently of the search.

AI-generated, unrefereed. All series coefficients are polynomials in h over Z.
See README.md for the change of variable and the two orientations of P.
"""

from collections import defaultdict
from functools import cache
from math import comb, prod

from flint import fmpz_mat, fmpz_poly

from midpoint import MULT, require
from sections import N


def product_series(f, g):
    return [sum(f[j] * g[k - j] for j in range(k + 1)) for k in range(len(f))]


def half(poly):
    answer = poly // 2
    require(2 * answer == poly)
    return answer


def square_root(f):
    require(f[0] == 1)
    g = [f[0]]
    for k in range(1, len(f)):
        g.append(half(f[k] - sum(g[j] * g[k - j] for j in range(1, k))))
    return g


def inverse(f):
    require(f[0] == 1)
    g = [f[0]]
    for k in range(1, len(f)):
        g.append(-sum(f[j] * g[k - j] for j in range(1, k + 1)))
    return g


def degree(term, omit=None):
    _, mask, a, b = term
    return 2 * (a + b) + sum(k.bit_count() for j, k in enumerate(mask) if j != omit)


def expansions(omit, bound, edge_sign=None):
    """Polynomial series with T^2 replaced by 4 B X in the unit factors."""
    h = fmpz_poly([0, 1])
    one = h**0
    full = omit is None
    if full:
        lead = (one, h, 1 + h, 1 - h)
        extra = (0 * h,) * 4
        B = prod(lead)
    else:
        lead = tuple(one * v for v in MULT[omit])
        extra = tuple(h * v for v in N[omit])
        B = 2 * one
    n = bound // 2
    base = [one] + [0 * h] * n
    radicals = {}
    for j in range(4):
        if j == omit:
            continue
        quotient = B // lead[j]
        require(quotient * lead[j] == B)
        for bit, sign in ((1, 1), (2, -1)):
            v = quotient * (extra[j] + sign)
            radicals[j, bit] = [one] + [
                2 * (-1)**(k - 1) * (comb(2*k - 2, k - 1) // k) * v**k
                for k in range(1, n + 1)
            ]

    powers = {0: base}
    if not full:
        Q = [[half(x + y) for x, y in zip(radicals[j, 1], radicals[j, 2])]
             for j in (0, 1)]
        factor = Q[1] if edge_sign == 1 else inverse(Q[1])
        powers[1] = square_root(product_series(Q[0], factor))
        powers[-1] = inverse(powers[1])

    @cache
    def unit(mask, side):
        f = powers[side]
        for j, k in enumerate(mask):
            if j == omit:
                continue
            for bit in (1, 2):
                if k & bit:
                    f = product_series(f, radicals[j, bit])
        factor = prod(lead[j] for j, k in enumerate(mask) if k == 3 and j != omit)
        return [v * factor for v in f]

    @cache
    def shifted(mask, b, side):
        f = unit(mask, side)
        if full:
            return [x * h**b for x in f]
        if not b:
            return f
        g = shifted(mask, b - 1, side)
        return [lead[1] * x + (4 * B * extra[1] * g[k-1] if k else 0)
                for k, x in enumerate(g)]

    # m is the pole before expanding the units. A term with residual pole
    # p=m-2k has been scaled by (4B)^floor((bound-p)/2).
    def parts(term, side=0, shift=0):
        _, mask, _, b = term
        m = degree(term, omit) + shift
        f = shifted(mask, b, side)
        scale = (4 * B)**((bound - m) // 2)
        for k in range((m + int(full) + 1) // 2):
            if f[k]:
                yield m - 2*k, (scale * f[k]).coeffs()

    return parts


def phase(mask, row):
    """The ordinary y roots contribute (-i r_j) each."""
    return prod(-r for r, k in zip(row, mask) if r and k & 2)


def matrix(rows, width):
    return fmpz_mat([[row.get(i, 0) for i in range(width)] for row in rows])


def check_full(directions, tab, vectors, bound):
    """Check G and the two coefficients of P and 1/P at the full rows."""
    parts = expansions(None, bound)
    groups = defaultdict(list)
    for i, (kind, mask, _, _) in enumerate(tab):
        single = tuple(k in (1, 2) for k in mask)
        ip = sum(k >> 1 for k in mask) - int(kind == 2)
        groups[single, bool(kind), ip % 2].append((i, (-1)**((ip // 2) % 2)))

    for (_, lifted, _), columns in groups.items():
        equations = defaultdict(dict)
        for j, (i, _) in enumerate(columns):
            for pole, coeff in parts(tab[i]):
                for k, value in enumerate(coeff):
                    if value:
                        equations[pole, k][j] = value
        for threshold in (-1, 0, 1):
            rows = [eq for (p, _), eq in equations.items() if p + threshold > 0]
            tests = []
            for direction in directions:
                q = (1 + direction[1]) // 2
                for side in ((1, -1) if lifted else (0,)):
                    if side * q != threshold:
                        continue
                    # For side +1 test H-iK, for side -1 test H+iK.
                    signs = [z * phase(tab[i][1], direction) *
                             (side if tab[i][0] == 2 else 1) for i, z in columns]
                    tests.extend([v[i] * sign for (i, _), sign in zip(columns, signs)]
                                 for v in vectors)
            if rows and tests:
                require((matrix(rows, len(columns)) * fmpz_mat(tests).transpose()).is_zero())


def check_edge(row, m, tab, vectors, bound):
    """Check both G + P(H-iK) and G + (H+iK)/P at the marked edge."""
    omit = row.index(0)
    other = 5 - omit
    q = (1 + row[1]) // 2
    alpha = m + row[1] * int(omit == 2)
    parts = expansions(omit, bound, row[1])
    for omitted_mask in range(4):
        columns = [i for i, term in enumerate(tab) if term[1][omit] == omitted_mask]
        if not columns:
            continue
        block = fmpz_mat([[v[i] for i in columns] for v in vectors]).transpose()
        for side in (1, -1):
            equations = defaultdict(dict)
            for j, i in enumerate(columns):
                kind, mask, _, _ = term = tab[i]
                t = side if kind else 0
                z = alpha * t
                # sqrt(-1)=i at slot b when the omitted edge is c.
                ip = sum(k >> 1 for l, k in enumerate(mask) if l != omit)
                ip += int(omit == 2 and mask[1] in (1, 2))
                ip += z // 2 - (side if kind == 2 else 0)
                twos = int(mask[other] in (1, 2)) + q*t - (z % 2)
                factor = phase(mask, row) * 2**(1 + twos // 2)
                for p, coeff in parts(term, t, q*t):
                    for k, value in enumerate(coeff):
                        if not value:
                            continue
                        for r in range(ip, ip + 1 + z % 2):
                            key = (p, k, r % 2, twos % 2)
                            equations[key][j] = value * factor * (-1)**((r // 2) % 2)
            if equations:
                require((matrix(equations.values(), len(columns)) * block).is_zero())


def verify(rows, m, tab, vectors):
    require(len(rows) == 4 and len(tab) > 0 and len(vectors) > 0)
    require(all(len(v) == len(tab) for v in vectors))
    require(all(row[0] == -1 for row in rows))
    require(all(kind in (0, 1, 2) and len(mask) == 4 and all(k in range(4) for k in mask)
                and min(a, b) >= 0 for kind, mask, a, b in tab))
    directions = [row for row in rows if 0 not in row]
    edge, = [row for row in rows if 0 in row]
    require(edge.index(0) in (2, 3) and len(directions) == 3)
    bound = max(map(degree, tab)) + 1
    check_full(directions, tab, vectors, bound)
    check_edge(edge, m, tab, vectors, bound)
