"""Pole cancellation for three-variable triangles and projected plane equations."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from models import drop
from dyadic import dot, primitive
from faces import cancel, equations, require, sub
from patterns import orient, scale
from integrality import insert, reduces


def triangles(basis, signs, coords, terms, parity):
    """Make the degree along each supporting row the last coordinate."""
    eq = equations(basis, signs)
    for v in coords:
        j = next(i for i, t in enumerate(v) if t)

        def transform(n):
            return drop(n, j) + (dot(n, v),)

        new_eq = {transform(n): pair for n, pair in eq.items()}
        new_terms = [(transform(n), c) for n, c in terms.items()]
        cancel(new_eq, new_terms, 2, parity)


def eliminate(basis, signs):
    """Form H = A B* - B A* after orienting the last variable positively."""
    require(all(abs(t) == 1 for t in basis[2]), "Last row must be full")
    a, b = Counter(), Counter()
    for (x, y, z), s, u, v in zip(zip(*basis), signs, (1, 1, -1, 0), (1, -1, 0, -1)):
        a[x*z, y*z] += z*s*u
        b[x*z, y*z] += z*s*v
    h = Counter()
    for e, c in a.items():
        for f, d in b.items():
            h[sub(e, f)] += c*d
            h[sub(f, e)] -= c*d
    require(any(h.values()), "Elimination produced the zero polynomial")
    return {e: c for e, c in h.items() if c}


def remove_factors(h, factors):
    """Cancel exact factors Y_j + sign, nonzero by phase independence."""
    require(type(factors) is list, "Expected a list of factors")
    for j, sign in factors:
        require(type(j) is int and j in (0, 1) and type(sign) is int and abs(sign) == 1,
                "Invalid factor")
        step = (1, 0) if j == 0 else (0, 1)
        low = min(e[j] for e in h)
        work = Counter(h)
        quotient = {}
        while work:
            e = max(work, key=lambda n: n[j])
            c = work.pop(e)
            if c:
                require(e[j] > low, "Nonzero remainder in division")
                t = sub(e, step)
                quotient[t] = c
                work[t] -= sign*c
        require(quotient, "Empty quotient")
        h = quotient
    return h


def single_head(h, coords):
    for v in rays(coords):
        d = max(dot(e, v) for e in h)
        face = [c for e, c in h.items() if dot(e, v) == d]
        if len(face) == 1 and abs(face[0]).bit_count() == 1:
            return True
    return False


def rays(coords):
    return Counter(orient(primitive(row[:2])) for row in coords if any(row[:2]))


def top(h, v):
    degree = max(dot(e, v) for e in h)
    j = 1 if v[0] else 0
    face = sorted((e for e in h if dot(e, v) == degree), key=lambda e: e[j])
    require(len(face) >= 2, "Expected a positive-length leading edge")
    return j, face


def split_edges(h, coords):
    """Use only binomial edges coming from exactly one supporting row."""
    choices = {}
    for v, count in sorted(rays(coords).items()):
        _, face = top(h, v)
        if count == 1 and len(face) == 2:
            e, f = face
            if abs(h[e]) == abs(h[f]):
                # i**r is a square root of -h[e]/h[f].
                r = int(h[e] == h[f])
                choices[v] = (r, r+2)
    return choices


def dyadic(q):
    d = q.denominator
    require(d & (d-1) == 0, "Reduction introduced an odd denominator")
    return q


def positive(values, v):
    """Gaussian coefficients of polar terms of twice a real witness."""
    result = Counter()
    for e, kind, c in values:
        degree = dot(e, v)
        if degree > 0:
            result[e, kind] += -c if kind else c
        elif degree < 0:
            result[scale(-1, e), kind] += c
    return result


def multiply_by_unit(target, delta, root, v):
    """Multiply by (monomial(delta) + i**root)**N, of degree zero."""
    require(not dot(delta, v), "The proposed multiplier has nonzero degree")
    power = max((dot(t, v) for t, kind in target), default=0)
    result = Counter()
    for j in range(power+1):
        turn = root*(power-j)
        coefficient = comb(power, j)
        shift = scale(-j, delta)
        for (t, kind), c in target.items():
            n = sub(t, shift)
            phase = (turn+kind) % 4
            result[n, phase % 2] += coefficient * (c if phase < 2 else -c)
    return result


def projected(h, coords, values, branches=None):
    """Divide each positive layer by the leading edge, over dyadic rationals."""
    factor = 2 if branches is not None else 1
    for v in rays(coords):
        j, face = top(h, v)
        low, high = face[0], face[-1]
        width = factor*(high[j]-low[j])
        target = positive(values, v)
        if branches and v in branches:
            root = branches[v]
            require(len(face) == 2 and (-1)**root * h[high] == -h[low],
                    "Unjustified square-root choice")
            # The leading coefficient must be a unit at the supporting prime.
            dyadic(Fraction(1, h[high]))
            target = multiply_by_unit(target, sub(high, low), root, v)
        rules = {}
        for pivot in low, high:
            rules[pivot] = {scale(factor, sub(t, pivot)): dyadic(Fraction(-c, h[pivot]))
                            for t, c in h.items() if t != pivot}
        layers = {}

        def add(t, kind, c):
            degree = dot(t, v)
            if degree > 0 and c:
                layers.setdefault(degree, Counter())[t, kind] += c

        for (t, kind), c in target.items():
            add(t, kind, c)
        while layers:
            degree = max(layers)
            layer = layers[degree]
            residual = Counter()
            while layer:
                (n, kind), c = layer.popitem()
                if not c:
                    continue
                if 0 <= n[j] < width:
                    residual[n, kind] += c
                    continue
                pivot = high if n[j] >= width else low
                for (x, y), d in rules[pivot].items():
                    add((n[0]+x, n[1]+y), kind, c*d)
            require(not any(residual.values()), f"Uncancelled pole at {v} in layer {degree}")
            del layers[degree]


def face_root(eq, v, delta):
    """Derive a unit ratio from two leading equations on a triangular face."""
    degree = max(dot(n, v) for n in eq)
    face = [n for n in eq if dot(n, v) == degree]
    require(len(face) == 3, "Need a triangular head for a local root")
    for omit in face:
        a, b = eq[omit]
        rel = {t: b*eq[t][0] - a*eq[t][1] for t in face if t != omit}
        e, f = rel
        if sub(f, e) != scale(2, delta):
            e, f = f, e
        if sub(f, e) == scale(2, delta):
            require(abs(rel[f]) == abs(rel[e]) in (1, 2), "Invalid leading ratio")
            return int(rel[f] == rel[e])
    raise ValueError("The chosen exponent does not bisect a leading edge")


def full(eq, target):
    """Express the positive layer in the ideal of the two heads."""
    degree = max(t[2] for t in eq)
    require(degree in (1, 2) and all(abs(t[2]) == degree for t in eq),
            "Expected a full last row")
    require(all(t[2] == degree for t, kind in target), "Unexpected positive degree")
    radius = max((max(map(abs, t[:2])) for t, kind in target), default=0)
    span = {}
    for u in product(range(-radius, radius+1), repeat=2):
        for j in range(2):
            insert(span, {sub(t[:2], u): z[j] for t, z in eq.items() if t[2] == degree and z[j]})
    for part in (0, 1):
        layer = {t[:2]: c for (t, k), c in target.items() if k == part and c}
        require(reduces(span, layer), "Insufficient full-row cancellation")


def lifted(eq, coords, values, selections):
    """Cancel each pole after selecting roots on the specified triangles."""
    for i, v in enumerate(coords):
        target = positive(values, v)
        if i in selections:
            delta, root = selections[i]
            target = multiply_by_unit(target, delta, root, v)
        if v == (0, 0, 1) and len({abs(t[2]) for t in eq}) == 1:
            full(eq, target)
            continue
        j = next(k for k, x in enumerate(v) if x)

        def transform(n):
            return drop(n, j) + (dot(n, v),)

        new_eq = {transform(n): pair for n, pair in eq.items()}
        for part in (0, 1):
            terms = [(transform(t), c) for (t, k), c in target.items() if k == part and c]
            cancel(new_eq, terms, 2)
