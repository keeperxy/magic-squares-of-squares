"""Verify the uniform bivariate certificates. Only the standard library is needed."""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import gcd, isqrt
from pathlib import Path

from reduction import SIGNS, name, remaining

ZERO = Fraction(0)
SPLIT = Fraction(2, 3)
ONE = Fraction(1)


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def add(poly, key, value):
    if value:
        poly[key] = poly.get(key, 0) + value
        if not poly[key]:
            del poly[key]


def projection(case, signs):
    """Compute H=A B* - B A* after aligning the full row."""
    o, f, b = case
    u, v = (1, 1, -1, 0), (1, -1, 0, -1)
    cols = [(t, -t * int(j == o), t * b[j]) for j, t in enumerate(f)]
    s = [w * t for w, t in zip(signs, f)]
    h = {}
    for j, l in product(range(4), repeat=2):
        e = tuple(x - y for x, y in zip(cols[j], cols[l]))
        add(h, e, (u[j] * v[l] - u[l] * v[j]) * s[j] * s[l])
    return h


def subtract_multiple(poly, h, monomial, pivot):
    """Replace poly by poly minus a dyadic Laurent multiple of H."""
    require(abs(h[pivot]) in (1, 2), "non-dyadic division")
    c = Fraction(poly[monomial], h[pivot])
    a, b, d = (x - y for x, y in zip(monomial, pivot))
    for (i, j, l), value in h.items():
        add(poly, (a + i, b + j, d + l), -c * value)


def regular(h, anti, axis, low, high):
    """Reconstruct a polynomial with every exponent nonpositive at the chosen pole."""
    poly = dict(anti)
    for _ in range(500):
        if axis == "Z":
            order = max((d for _, _, d in poly), default=0)
            if order <= 0:
                return
            face = [e for e in h if e[2] == 2]
            layer = [e for e in poly if e[2] == order]
            index = 0
        else:
            if low == ZERO:
                # The leading T layer can use both powers of B when T has a pole.
                a, b = max(((i, j) for i, j, _ in poly), default=(0, 0))
                if (a, b) <= (0, 0):
                    break
                face = [e for e in h if e[0] == 2 and (a or e[1] == 0)]
                layer = [e for e in poly if e[0] == a and (a or e[1] == b)]
            else:
                bad = [(i, j) for i, j, _ in poly if max(i + low*j, i + high*j) > 0]
                if not bad:
                    break
                key = max(bad)
                face = [e for e in h if e[:2] == (2, 0)]
                layer = [e for e in poly if e[:2] == key]
            index = 2
        left = min(face, key=lambda e: e[index])
        right = max(face, key=lambda e: e[index])
        width = right[index] - left[index]
        terms = [e for e in layer if e[index] < 0 or e[index] >= width]
        require(terms, "uncancelled coefficient")
        top = max(terms)
        subtract_multiple(poly, h, top, left if top[index] < 0 else right)
    else:
        raise ArithmeticError("pole cancellation did not finish")
    require(axis == "X" and all(max(a + low*b, a + high*b) <= 0 for a, b, _ in poly),
            "positive power remains in the specified interval")


def resultant(h, anti, j):
    """Sylvester determinant in Z, with keys (T exponent, B exponent, i exponent mod 2)."""
    def vector(poly, delta):
        zmin = min(d for _, _, d in poly)
        zmax = max(d for _, _, d in poly)
        require(zmin < 0 < zmax, "missing Laurent end")
        out = [{} for _ in range(zmax - zmin + 1)]
        for (a, b, d), value in poly.items():
            out[d - zmin][a, b, 0] = value
        add(out[-zmin], (0, 0, 1), -2 * delta)
        return out

    u, v = vector(h, 0), vector(anti, j)
    # A mask records which columns were used in the preceding rows.
    states = {0: {(0, 0, 0): 1}}
    for coeffs, count in ((u, len(v) - 1), (v, len(u) - 1)):
        for offset in range(count):
            nxt = {}
            for mask, part in states.items():
                for col, entry in enumerate(coeffs, offset):
                    if not entry or (mask >> col) & 1:
                        continue
                    target = nxt.setdefault(mask | (1 << col), {})
                    sign = (-1)**((mask >> (col + 1)).bit_count() % 2)
                    for (a, b, c), x in entry.items():
                        for (r, s, t), y in part.items():
                            add(target, (a + r, b + s, c ^ t), (-1 if c*t else 1) * sign*x*y)
            states = nxt
    return states.get((1 << (len(u) + len(v) - 2)) - 1, {})


def sample_slopes(poly, low, high):
    # Discard only terms strictly dominated at every interior slope, for choosing
    # the cuts. The leading coefficient computation below still uses every term.
    possible = []
    best = None
    for a, b in sorted({(x, y) for x, y, _ in poly}, reverse=True):
        if best is None or b > best:
            possible.append((a, b))
            best = b
    points = {low, high}
    for (a, b), (u, v) in product(possible, repeat=2):
        if v > b:
            r = Fraction(a - u, v - b)
            if low < r < high:
                points.add(r)
    edges = sorted(points)
    return sorted((points - {ZERO, ONE}) | {(u + v)/2 for u, v in zip(edges, edges[1:])})


def leading(poly, slope):
    t = Counter()
    for (a, b, i), x in poly.items():
        t[a * slope.denominator + b * slope.numerator, i] += x
    orders = [a for (a, _), v in t.items() if v]
    require(orders, "identically zero resultant after substitution")
    top = max(orders)
    return t[top, 0], t[top, 1]


def verify_leading(u, v, o):
    g = gcd(u, v)
    require(g, "zero leading coefficient")
    n = g * ((u // g)**2 + (v // g)**2)
    step = 4 if o == 0 else 8
    for p in range(step + 1, isqrt(n) + 1, step):
        if n % (p*p) == 0 and all(p % i for i in range(2, isqrt(p) + 1)):
            raise ArithmeticError(f"possible prime {p} in leading coefficient {(u, v)}")


def variants(case, signs, first, second):
    """Expand the sign compression. Each resulting polynomial is checked directly."""
    o, f, b = case
    seen = set()
    for u, v, w in product((0, 1), repeat=3):
        s = tuple(t * (-1)**(u*int(f[j] < 0) + v*int(o == j) + w*abs(b[j]))
                  for j, t in enumerate(signs))
        s = tuple(t * s[0] for t in s)
        if s in seen:
            continue
        seen.add(s)

        def expand(terms):
            require(all(a % 2 == 0 for a, _, _, _ in terms), "odd exponent in compressed data")
            return {(a, c, d): x * (-1)**((u*(a//2) + v*c + w*d) % 2)
                    for a, c, d, x in terms}

        if second:
            yield s, [(expand(first), ZERO, SPLIT), (expand(second), SPLIT, ONE)]
        else:
            yield s, [(expand(first), ZERO, ONE)]


def verify(cases):
    wanted = {name(c): c for c in cases if 0 not in c[1] and 0 in c[2]}
    records = json.loads(Path(__file__).with_name("projected.json").read_text())
    checked = set()
    stats = Counter()
    for label, signature, first, second in records:
        case = wanted[label]
        signs = tuple(1 if t == "+" else -1 for t in signature)
        for s, intervals in variants(case, signs, first, second):
            require((label, s) not in checked, "duplicate sign choice")
            h = projection(case, s)
            for p, low, high in intervals:
                anti = dict(p)
                for (a, b, d), x in p.items():
                    add(anti, (-a, -b, -d), -x)
                regular(h, anti, "X", low, high)
                regular(h, anti, "Z", low, high)
                stats["polynomials"] += 1
                for j in range(0, sum(map(abs, p.values())) + 1, 24):
                    res = resultant(h, anti, j)
                    stats["resultants"] += 1
                    for slope in sample_slopes(res, low, high):
                        verify_leading(*leading(res, slope), case[0])
                        stats["leading coefficients"] += 1
            checked.add((label, s))
    require(checked == set(product(wanted, SIGNS)), "incomplete coverage")
    print(f"{len(wanted)} patterns, {len(checked)} signed systems")
    print(dict(stats))


if __name__ == "__main__":
    verify(remaining(False))
