"""Six multipliers for a second slope of two. Proposed, AI-generated and unrefereed."""

from fractions import Fraction as Q
from itertools import product

from verify import CORNER, EDGE, MIXED, TYPES, check_numerators, require


def square(kind, d):
    """Terms of W^2 in s and v, using Xi = v/s^d."""
    half = {
        MIXED: [(0, 2, 1), (1, 2, -6), (2, 2, 1), (0, 1, 12), (1, 1, -12), (1, 0, -6)],
        CORNER: [(0, 2, 1), (2, 2, 4)],
        EDGE: [(0, 2, 4), (2, 2, 1)],
    }[kind]
    terms = {((i-d*j)*k, j*k): c for i, j, c in half for k in (-1, 1)}
    terms[0, 0] = 24 if kind == MIXED else 6
    return terms


def multiplier(kind, d):
    """Return A, its inversion sign and the required order at Q."""
    if kind == MIXED and not d:
        a = {(0, 0): -8088, (0, 1): 3124, (0, -1): 3124}
        for i, row in enumerate(((-1005, 3426, -4707), (154, -260, 3090),
                                 (-9, -27, -639)), 1):
            for j, c in enumerate(row, -1):
                a[i, j] = a[-i, -j] = c
        return a, 1, 2
    if kind == MIXED:
        return {(0, 0): 48, (1, 0): -11, (-1, 0): -11}, 1, 1
    sign = 1 if kind == CORNER and not d else -1
    c = 64 if kind == EDGE else 1
    return {(1, 0): c, (-1, 0): c*sign}, sign, 1


def multiply(p, q):
    out = {}
    for (i, j), c in p.items():
        for (u, w), e in q.items():
            t = i+u, j+w
            out[t] = out.get(t, 0) + c*e
    return {t: c for t, c in out.items() if c}


def verify(kind, d):
    def degree(t):
        i, j = t
        return (4-d)*j-i

    a, sign, order = multiplier(kind, d)
    rad = square(kind, d)
    lead = Q(2 if kind == EDGE else 1)
    w = {(-d, 1): lead}
    # Each step of the square-root recursion solves one homogeneous degree.
    for k in range(3, -max(map(degree, a))-order, -1):
        sq = multiply(w, w)
        for t in rad.keys() | sq.keys():
            if degree(t) == k+4:
                val = (rad.get(t, 0)-sq.get(t, 0))/(2*lead)
                if val:
                    w[t[0]+d, t[1]-1] = val
    u = multiply(a, w)
    b = {t: c for t, c in u.items() if degree(t) >= 0}
    b.update({(-i, -j): c*sign for (i, j), c in b.items()})
    for poly in (a, b):
        require(all(poly.get((-i, -j)) == sign*c and c.denominator == 1
                    for (i, j), c in poly.items()), "Inversion or integrality")
    require(all(b.get(t, 0) == u.get(t, 0) for t in b.keys() | u.keys()
                if degree(t) > -order), "Missing cancellation")
    require(b.get((0, 0), 0) % 2 == 0, "Odd constant")
    h = max(1+max(i for i, _ in a), max(i for i, _ in b))

    def coefficient(poly, power, v):
        return sum(c*v**j for (i, j), c in poly.items() if i == power)

    for value, orientation in product((Q(1), Q(2), Q(1, 2)), (-1, 1)):
        v = orientation*value
        # The leading coefficient of W at a pole of s is determined up to sign.
        root = (lead/v if d else (2 if kind == CORNER else 1)*v)
        require(coefficient(rad, 2, v) == root**2, "Incorrect leading square")
        for branch in (-1, 1):
            z = branch*root*coefficient(a, h-1, v) - coefficient(b, h, v)
            check_numerators([z])

    size = ((10 if kind == MIXED else 4)*sum(map(abs, a.values()))
            + sum(map(abs, b.values())))/2
    base = 17 if kind == EDGE and not d else 5
    require(60*order > 14*h and base**(60*order - 14*h) > 25**order * size**7,
            ("Final height", kind, d))
    print(TYPES[kind], "d =", d, "order =", order, "h =", h, "bound =", size)


if __name__ == "__main__":
    for kind, d in product((MIXED, CORNER, EDGE), (0, 1)):
        verify(kind, d)
