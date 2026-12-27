"""Optional witness search with PARI/GP and fpylll. Write JSON lines to stdout."""

import json
import subprocess
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd

from fpylll import IntegerMatrix, LLL

from census import FORMS, SHAPES, TRIPLES, census, det, exceptions


def scale(m, s):
    return tuple(s * u for u in m)


def add(m, n):
    return tuple(u + v for u, v in zip(m, n))


def directions(m, s, i, o):
    j, left, right = TRIPLES[o]

    def phase(c):
        eps = 1 if m[i][c] >= 0 else -1
        return tuple(eps * row[c] for row in m), eps * s[c]

    base, v = phase(j)
    extra, w = phase(o)
    for c in (left, right):
        other, z = phase(c)
        d = det(FORMS[j], FORMS[o])
        if abs(d) != 1:
            raise ArithmeticError("Unimodular basis required")
        a = det(FORMS[c], FORMS[o]) // d
        b = det(FORMS[j], FORMS[c]) // d
        # z*(U-1/U) = a*v*(B-1/B) + b*w*(W-1/W).
        # Solve for U/B as a constant plus strictly lower terms.
        r = add(other, scale(base, -1))
        terms = ((scale(other, -1), 1), (scale(base, -1), -a*v*z),
                 (extra, b*w*z), (scale(extra, -1), -b*w*z))
        yield r, a*v*z, tuple((add(t, scale(base, -1)), u) for t, u in terms)


def expansion(m, s, i, o):
    """Expand one monomial into positive layers of lattice representatives."""
    u, v = directions(m, s, i, o)

    def project(t):
        return t[:i] + t[i+1:]

    r, t = map(project, (u[0], v[0]))
    delta = det(r, t)
    if not delta:
        raise ArithmeticError("Dependent face directions")

    @cache
    def reduce(n):
        if n[i] <= 0:
            return ()
        p = project(n)
        a, b = det(p, t) // delta, det(r, p) // delta
        if not a and not b:
            return ((n, 1),)
        d, c, tail = u if a else v
        terms = Counter()
        if (a or b) > 0:
            q = add(n, scale(d, -1))
            for key, value in reduce(q):
                terms[key] += c*value
            for z, k in tail:
                for key, value in reduce(add(q, z)):
                    terms[key] += k*value
        else:
            for key, value in reduce(add(n, d)):
                terms[key] += value
            for z, k in tail:
                for key, value in reduce(add(n, z)):
                    terms[key] -= k*value
            for key in terms:
                terms[key] = Fraction(terms[key], c)
        return tuple((key, val) for key, val in terms.items() if val)

    return reduce


def linear(m, s):
    return tuple(tuple(sum(c * t * w for c, t, w in zip(row, s, rel)) for row in m)
                 for rel in ((1, 1, -1, 0), (1, -1, 0, -1)))


def cross(u, v):
    return tuple(u[j] * v[k] - u[k] * v[j] for j, k in ((1, 2), (2, 0), (0, 1)))


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def primitive(v):
    d = gcd(*v)
    return [x // d for x in v] if d else v


def valuation(x):
    return (x & -x).bit_length() - 1


def box_matrix(poles, box):
    columns = [e for e in product(*(range(-k, k+1) for k in box)) if e > (0, 0, 0)]
    rows = {}
    for j, e in enumerate(columns):
        for i, k in enumerate(e):
            if k:
                sign = 1 if k > 0 else -1
                for r, t in poles[i](scale(e, sign)):
                    rows.setdefault((i, r), {})[j] = sign*t
    out = []
    for row in rows.values():
        denominator = max(t.denominator for t in row.values())
        data = [0]*len(columns)
        for j, t in row.items():
            data[j] = int(denominator*t)
        out.append(primitive(data))
    return columns, out


def candidates(rows):
    a = 'Mat([' + ','.join(str(r) + '~' for r in rows) + '])~'
    cmd = f'k=matkerint({a});print(vector(matsize(k)[2],j,Vec(k[,j])))\n'
    kernel = json.loads(subprocess.check_output(
        ['gp', '-fq', '-s', '128M'], input=cmd, text=True))
    if kernel:
        matrix = IntegerMatrix.from_matrix(kernel)
        LLL.reduction(matrix)
        for j in range(matrix.nrows):
            yield primitive(list(matrix[j]))


@cache
def square_sines(p):
    for a, b in product(range(p), repeat=2):
        if (a*a + b*b) % p != 1:
            continue
        r, s = (a*a - b*b) % p, 2*a*b % p
        u, v = 1, 0
        out = []
        while not out or (u, v) != (1, 0):
            out.append(v)
            u, v = (u*r - v*s) % p, (u*s + v*r) % p
        if len(out) == (p+1)//2:
            return tuple(out)
    raise ArithmeticError("No generator")


def points(m, s, p):
    sine = square_sines(p)
    n = len(sine)
    a, b, c, d = m[2]
    base = tuple((a*t, b*t, c*t, d*t) for t in range(n))
    sb, sc, sd = s[1:]
    for i, j in product(range(n), repeat=2):
        x, y, z, t = (i*u + j*v for u, v in zip(m[0], m[1]))
        for k, (u, v, w, r) in enumerate(base):
            left = sine[(x+u) % n]
            right = sb*sine[(y+v) % n]
            if ((left+right-sc*sine[(z+w) % n]) % p == 0 and
                    (left-right-sd*sine[(t+r) % n]) % p == 0):
                yield (i, j, k)


def sieve(m, s, terms, seen):
    length = sum(abs(c) for e, c in terms)
    if length > 500000:
        return None
    values = list(range(24, length, 24))
    used = []
    for p in (7, 11, 19, 23, 31, 43, 47, 59, 67, 71, 79, 83, 103, 107, 127, 131):
        if not values:
            break
        if p not in seen:
            seen[p] = list(points(m, s, p))
        sine = square_sines(p)
        n = len(sine)
        residues = {sum(c*sine[dot(e, x) % n] for e, c in terms) % p for x in seen[p]}
        surviving = [v for v in values if v % p in residues]
        if len(surviving) < len(values):
            used.append(p)
            values = surviving
    return used if not values else None


def solve(m, s):
    u, v = linear(m, s)
    axis = cross(u, v)
    if any(axis) and any(dot(axis, n) == 0 for n in list(zip(*m))[:2]):
        gap = valuation(gcd(*axis)) - valuation(gcd(*u, *v))
        if gap < 5:
            return {"tangent": gap}

    poles = {i: expansion(m, s, i, o) for i, o, h in exceptions(m)}
    if 2 not in poles:
        boxes = [(7, 5, 0), (8, 6, 0)]
    elif max(map(abs, m[0])) == 3:
        boxes = [(3, 3, 2), (4, 3, 2), (4, 4, 2)]
    else:
        boxes = [(3, 3, 3), (4, 3, 3), (4, 4, 3), (4, 4, 4)]
    seen = {}
    for box in boxes:
        columns, rows = box_matrix(poles, box)
        for c in sorted(candidates(rows), key=lambda row: sum(map(abs, row))):
            terms = [(e, t) for e, t in zip(columns, c) if t]
            w = tuple(dot(c, e) for e in zip(*columns))
            d = dot(axis, w)
            if not d or valuation(d) >= 5 + valuation(gcd(*axis, *cross(v, w), *cross(w, u))):
                continue
            used = sieve(m, s, terms, seen)
            if used is not None:
                return dict(terms=[list(e)+[z] for e, z in terms], primes=used)
    raise ValueError(f"No certificate found for {m}, {s}")


if __name__ == "__main__":
    for shape in SHAPES:
        for m, s in census(shape)[1]:
            record = dict(matrix=m, signs=s, proof=solve(m, s))
            print(json.dumps(record, separators=(",", ":")), flush=True)
