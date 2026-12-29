"""Exact local coefficients, computed from the four defining quadratics."""

from collections import defaultdict
from functools import cache, lru_cache
from itertools import product
from math import prod

from cases import RAYS, omitted, require, signs


@cache
def basis(d, parity):
    """(radical indicators, degree in a, degree in b), in file order."""
    return [(J, u, n-u)
            for J in product(range(2), repeat=4) if sum(J) % 2 == parity
            for n in range(d-sum(J)+1) if (n+sum(J)-d) % 2 == 0
            for u in range(n+1)]


def linear(o, j):
    """D_j = A L + B D_o. Use a corner for L, distinct from o."""
    forms = ((1, 0), (0, 1), (1, 1), (1, -1))
    r = int(o == 0)

    def det(i, k):
        a, b = forms[i]
        c, d = forms[k]
        return a*d - b*c

    require(abs(det(r, o)) == 1)
    return det(j, o) // det(r, o), det(r, j) // det(r, o)


@cache
def omitted_root(d):
    """Coefficients of sqrt(1 - 4 Z^2), indexed by half the Z degree."""
    c = [1]
    for k in range(1, 2*d+3):
        value = -4*int(k == 1) - sum(c[j]*c[k-j] for j in range(1, k))
        require(value % 2 == 0)
        c.append(value // 2)
    return c


def radical(A, B, cap):
    """Square to (A + 2 B V)^2 - 16 Z^2 V^2. Divide by 2(A + 2 B V) in V."""
    require(abs(A) in (1, 2))
    result = {(0, 0): A, (0, 1): 2*B}
    rows = {}
    for x in range(2, cap+1, 2):
        numerator = defaultdict(int)
        if x == 2:
            numerator[2] = -16
        for a in range(2, x, 2):
            for b, u in rows[a].items():
                for c, v in rows[x-a].items():
                    if b+c <= cap:
                        numerator[b+c] -= u*v
        rows[x] = {}
        last = 0
        for y in range(x, cap+1):
            last, rem = divmod(numerator[y] - 4*B*last, 2*A)
            require(rem == 0)
            if last:
                rows[x][y] = result[x, y] = last
    return result


def multiply(p, q, cap):
    r = defaultdict(int)
    for (x, y), u in p.items():
        for (z, w), v in q.items():
            if y+w <= cap:
                r[x+z, y+w] += u*v
    return {k: v for k, v in r.items() if v}


@lru_cache(maxsize=4)
def expansions(d, o):
    """Both parities. Leave the omitted square root separate until summation."""
    cap = 4*d + 2
    forms = [linear(o, j) for j in range(4)]
    factors = [{(0, 0): A, (0, 1): 2*B} for A, B in forms]
    roots = [radical(A, B, cap) if j != o else factors[j]
             for j, (A, B) in enumerate(forms)]
    all_terms = {}
    for J in product(range(2), repeat=4):
        base = {(0, 0): 1}
        for j in range(4):
            if J[j]:
                base = multiply(base, roots[j], cap)
        for u in range(d-sum(J)+1):
            if u:
                base = multiply(base, factors[0], cap)
            p = base
            for v in range(d-sum(J)-u+1):
                if v:
                    p = multiply(p, factors[1], cap)
                h = u + v + sum(J)
                if (d-h) % 2 == 0:
                    # Before multiplication by the omitted root, x <= y.
                    # Positive x-h above 2 cannot affect a required coefficient.
                    all_terms[J, u, v] = [(x-h, y-h, n*4**(d-h)) for (x, y), n in p.items()
                                          if x-h <= 2 and y-h <= 3*d+2 and n]
    return all_terms


def leading(sector, d):
    """Componentwise minimal positive weights in the prescribed parity."""
    rays = RAYS[sector]
    if len(rays) == 1:
        a, b = rays[0]
        return [(s, t) for s in range(-d, 3*d+3, 2) for t in range(-d, 3*d+3)
                if a*s+b*t == 1]
    (a, b), (c, e) = rays
    require(b*c - a*e == 1)
    candidates = [(x, y) for x, y in product(range(3), repeat=2)
                  if x+y and (b*y-e*x-d) % 2 == 0]
    return [(b*y-e*x, c*x-a*y) for x, y in candidates
            if not any(u <= x and v <= y and (u, v) != (x, y) for u, v in candidates)]


def coefficients(row, sector, d, parity, vector, target):
    """Require positive weight, then return the requested leading coefficients."""
    o, f = omitted(row), signs(row)
    data = expansions(d, o)
    pair = (defaultdict(int), defaultdict(int))
    for (J, u, v), coeff in zip(basis(d, parity), vector, strict=True):
        if not coeff:
            continue
        sign = prod(f[j] for j in range(4) if J[j])
        result = pair[J[o]]
        for x, y, z in data[J, u, v]:
            result[x, y] += sign*coeff*z

    rays = RAYS[sector]
    raw, times_root = pair
    if rays[0][0] == 0:
        require(all(not value for p in pair for (_, y), value in p.items() if y < 0))
    for (x, y), value in times_root.items():
        if not value:
            continue
        for k, z in enumerate(omitted_root(d)):
            s = x + 2*k
            if s > 3*d+2 or (s > 2 and y > 0):
                break
            raw[s, y] += value*z
    for (s, t), value in raw.items():
        if value:
            weights = [a*s + b*t for a, b in rays]
            require(min(weights) >= 0 and max(weights) > 0)
    return [raw[key] for key in leading(sector, d)] if target else []
