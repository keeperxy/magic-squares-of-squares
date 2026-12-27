"""Check the first-order certificates when both narrow rows have a zero."""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import gcd
from pathlib import Path

from projected import add, require, subtract_multiple, verify_leading
from reduction import SIGNS, TRIPLES, name, remaining

FORMS = ((1, 0), (0, 1), (1, 1), (1, -1))
RELATIONS = ((1, 1, -1, 0), (1, -1, 0, -1))
DEGENERATE = "0/--0+/-+0-"


def det(v, w):
    return v[0]*w[1] - v[1]*w[0]


def dot(v, w):
    return sum(a*b for a, b in zip(v, w))


def diff(v, w):
    return tuple(a - b for a, b in zip(v, w))


def projection(case, signs):
    """Eliminate T, the common X^k. Variables are B, Y and Z."""
    o, q, r = case
    cols = [(-int(j == o), q[j], r[j]) for j in range(4)]
    u, v = RELATIONS
    h = {}
    for j, l in product(range(4), repeat=2):
        add(h, diff(cols[j], cols[l]), (u[j]*v[l] - u[l]*v[j])*signs[j]*signs[l])
    return h


def regular(h, anti, axis):
    """Use the binomial top face at Y or Z to remove positive powers."""
    poly = dict(anti)
    face = [e for e in h if e[axis] == 2]
    require(len(face) == 2, "expected two terms")
    left, right = sorted(face)
    i = next(i for i in range(3) if left[i] != right[i])
    width = right[i] - left[i]
    for _ in range(500):
        top = max((e[axis] for e in poly), default=0)
        if top <= 0:
            return
        terms = [e for e in poly if e[axis] == top and not 0 <= e[i] < width]
        require(terms, "uncancelled pole")
        key = max(terms)
        subtract_multiple(poly, h, key, left if key[i] < 0 else right)
    raise ArithmeticError("pole cancellation did not finish")


def zero_at_infinity(case, signs, poly, anti):
    """Check that the integer Im(poly) is too small to be nonzero."""
    o, q, r = case
    cols = [(1, -int(j == o), q[j], r[j]) for j in range(4)]
    linear = [tuple(sum(x*y*z for x, y, z in zip(line, signs, row)) for row in zip(*cols))
              for line in RELATIONS]
    gradient = (0, *(sum(e[i]*c for e, c in poly.items()) for i in range(3)))
    # Components are the four imaginary parts divided by 8, taken modulo 4.
    options = [range(4), range(4)]
    for row in (q, r):
        options.append((0, 2) if 0 in row[2:] else range(4))
    divisor = 4
    for v in product(*options):
        if all(dot(w, v) % 4 == 0 for w in linear):
            divisor = gcd(divisor, dot(gradient, v))
    step = 24 * divisor
    if sum(map(abs, poly.values())) < step:
        return False

    # In four sign choices use the one-norm of (poly - poly*)^4.
    power = anti
    for _ in range(2):
        square = {}
        for (u, a), (v, b) in product(power.items(), repeat=2):
            add(square, tuple(x+y for x, y in zip(u, v)), a*b)
        power = square
    require(sum(map(abs, power.values())) < (2*step)**4, "insufficient archimedean bound")
    return True


def obstruction(case, signs, anti):
    """Compute J modulo the square of a wide-row pole prime."""
    o, q, r = case
    v = list(zip(q, r))
    base, j, l = TRIPLES[o]
    den = det(FORMS[base], FORMS[o])
    require(abs(den) == 1, "unexpected form basis")
    directions = []
    for t in (j, l):
        a = det(FORMS[t], FORMS[o]) // den
        b = det(FORMS[base], FORMS[t]) // den
        c = signs[t] * signs[base] * a
        d = signs[t] * signs[o] * b
        require(abs(c) in (1, 2), "unexpected leading unit")
        directions.append((diff(v[t], v[base]), Fraction(c), Fraction(d, c)))
    (u, c, f), (w, d, g) = directions
    index = det(u, w)
    require(index, "dependent directions")

    def split(e):
        a, b = det(e, w) // index, det(u, e) // index
        rep = tuple(x - a*y - b*z for x, y, z in zip(e, u, w))
        return rep, c**a * d**b, a*f + b*g

    pole, residue = {}, {}
    correction = diff(v[o], v[base])
    for (power, y, z), value in anti.items():
        require(-1 <= power <= 1, "large B exponent")
        if power < 0:
            continue
        rep, scale, linear = split((y, z))
        if power == 0:
            add(residue, rep, value*scale)
        else:
            add(pole, rep, value*scale)
            e = tuple(x + t for x, t in zip(rep, correction))
            rem, factor, _ = split(e)
            add(residue, rem, value*scale*linear*factor)
    require(not pole, "uncancelled B term")
    if len(residue) == 1:
        result = next(iter(residue.values()))
    else:
        require(len(residue) == 2 and abs(index) == 3, "unexpected residue shape")
        (e, a), (h, b) = residue.items()
        rem, factor, _ = split(tuple(3*x for x in diff(h, e)))
        require(rem == (0, 0), "failed cubic reduction")
        result = a**3 + factor*b**3
    verify_leading(result.numerator, 0, o)
    return len(residue)


def variants(case, signs, terms):
    """Expand seeds by negating B, Y and Z. Check every signed equation."""
    o, q, r = case
    seen = set()
    for change in product((0, 1), repeat=3):
        s = tuple(t * (-1)**(dot(change, (-int(j == o), q[j], r[j])) % 2)
                  for j, t in enumerate(signs))
        s = tuple(t*s[0] for t in s)
        if s in seen:
            continue
        seen.add(s)
        poly = {(a, b, d): x * (-1)**(dot(change, (a, b, d)) % 2) for a, b, d, x in terms}
        yield s, poly


def verify(cases):
    wanted = {name(c): c for c in cases if 0 in c[1] and 0 in c[2]}
    del wanted[DEGENERATE]  # The separate product identity is given in the note.
    records = json.loads(Path(__file__).with_name("balanced.json").read_text())
    checked = set()
    stats = Counter()
    for label, signature, terms in records:
        case = wanted[label]
        signs = tuple(1 if t == "+" else -1 for t in signature)
        for s, poly in variants(case, signs, terms):
            require((label, s) not in checked, "duplicate sign choice")
            anti = dict(poly)
            for e, v in poly.items():
                add(anti, tuple(-t for t in e), -v)
            h = projection(case, s)
            regular(h, anti, 1)
            regular(h, anti, 2)
            stats["fourth powers"] += zero_at_infinity(case, s, poly, anti)
            stats["residue terms " + str(obstruction(case, s, anti))] += 1
            checked.add((label, s))
    require(checked == set(product(wanted, SIGNS)), "incomplete coverage")
    print(f"{len(wanted)} patterns, {len(checked)} signed systems")
    print(dict(stats))


if __name__ == "__main__":
    verify(remaining(False))
