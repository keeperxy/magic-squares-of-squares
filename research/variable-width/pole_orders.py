"""Exact Laurent subtraction at each of the three prime supports."""

from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product

from families import phases
from census import FORMS, TRIPLES, det
from dyadic import dot
from faces import require
from patterns import scale


ZERO = (0, 0, 0, 0)


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def minus(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def collect(p, term, value):
    c = p.get(term, 0) + value
    if c:
        p[term] = c
    else:
        p.pop(term, None)


def translated(p, q, amount):
    for t, c in q.items():
        collect(p, t, c * amount)


def expand(terms, parity):
    """Twice a centered cosine sum or twice i times a sine sum."""
    p = {}
    for t, c in terms.items():
        collect(p, t, c)
        collect(p, scale(-1, t), c * parity)
        if parity == 1:
            collect(p, ZERO, -2*c)
    return p


def projection(matrix, s):
    """Eliminate the common factor Z after orienting the last row positively."""
    z = matrix[2]
    require(all(abs(a) == 1 for a in z), "Expected a full third row")
    u = [scale(a, t) for t, a in zip(zip(*phases(matrix)), z, strict=True)]
    f = (1, 1, -1, 0)
    g = (1, -1, 0, -1)
    h = {}
    for i, j in permutations(range(4), 2):
        c = (f[i]*g[j] - f[j]*g[i]) * s[i]*z[i] * s[j]*z[j]
        collect(h, minus(u[i], u[j]), c)
    require(h and all(t[0] in (-2, 0, 2) and t[3] == 0 for t in h),
            "Unexpected projected equation")
    return h


def remove_positive_t(poly, matrix, signs):
    """Certify removal of T^2 by exact Laurent division at the first pole."""
    if all(t[0] <= 0 for t in poly):
        return poly
    h = projection(matrix, signs)
    face = {t for t in h if t[0] == 2}
    lead = max(face)
    require(abs(h[lead]) in (1, 2), "Expected a dyadic division")
    terms = {t for t in poly if t[0] > 0}
    require(all(t[0] == 2 for t in terms), "Unexpected positive T power")
    box = [(min(x)-min(y), max(x)-max(y))
           for x, y in zip(zip(*terms), zip(*face), strict=True)]
    p = dict(poly)
    while terms:
        top = max(terms)
        offset = minus(top, lead)
        require(all(a <= n <= b for n, (a, b) in zip(offset, box, strict=True)),
                "T^2 coefficient is not a Laurent multiple of the projected face")
        factor = Fraction(-p[top], h[lead])
        for t, c in h.items():
            n = plus(offset, t)
            collect(p, n, factor * c)
            if n[0] == 2:
                if n in p:
                    terms.add(n)
                else:
                    terms.discard(n)
    return p


def endpoint_weights(index, interval):
    a, b, c, d = interval
    if index == 0:
        return (b, a, 0, 0), (d, c, 0, 0)
    w = (0, 0, int(index == 1), int(index == 2))
    return w, w


def minor(x, y, i, j):
    return x[i]*y[j] - x[j]*y[i]


class Face:
    """A triangular leading face, its lattice, and two binomial reductions."""

    def __init__(self, matrix, s, index, interval):
        self.weights = endpoint_weights(index, interval)
        row = matrix[index]
        width = max(map(abs, row))
        o, = (i for i in range(4) if abs(row[i]) < width)
        base, j, l = TRIPLES[o]
        v = tuple(zip(*phases(matrix)))
        sign = tuple(1 if x >= 0 else -1 for x in row)
        u = [scale(a, t) for a, t in zip(sign, v, strict=True)]
        self.differences = tuple(minus(u[i], u[base]) for i in (j, l))
        self.pair = max(combinations(range(4), 2),
                        key=lambda ij: abs(minor(*self.differences, *ij)))
        self.area = minor(*self.differences, *self.pair)
        require(self.area, "Dependent leading differences")
        divisor = det(FORMS[base], FORMS[o])
        require(abs(divisor) == 1, "Invalid reference column")

        self.rules = {}
        self.constants = []
        for axis, i in enumerate((j, l)):
            # The physical offset equation is D_i = a D_base + b D_o.
            a = det(FORMS[i], FORMS[o]) // divisor
            b = det(FORMS[base], FORMS[i]) // divisor
            relation = {}
            for k, coeff in ((i, 1), (base, -a), (o, -b)):
                factor = coeff * s[k] * sign[k]
                collect(relation, u[k], factor)
                collect(relation, scale(-1, u[k]), -factor)
            for w in self.weights:
                top = dot(u[base], w)
                require(dot(u[i], w) == top and
                        all(dot(t, w) <= top for t in relation), "Incorrect leading face")
            for direction, pivot in ((1, u[i]), (-1, u[base])):
                require(abs(relation[pivot]) in (1, 2), "Invalid pivot coefficient")
                self.rules[axis, direction] = [
                    (minus(t, pivot), Fraction(-value, relation[pivot]))
                    for t, value in relation.items() if t != pivot]
            self.constants.append(Fraction(-relation[u[base]], relation[u[i]]))

    def coordinates(self, term):
        a, b = self.differences
        return (minor(term, b, *self.pair) // self.area,
                minor(a, term, *self.pair) // self.area)

    def constant(self, term):
        """Reduce a unit using just the two leading binomials."""
        a, b = self.differences
        r, t = self.coordinates(term)
        rep = minus(minus(term, scale(r, a)), scale(t, b))
        return rep, self.constants[0]**r * self.constants[1]**t

    def reduce(self, poly):
        """Cancel positive terms and retain the residue on the open interval."""
        @cache
        def visit(term):
            left, right = (dot(term, w) for w in self.weights)
            if max(left, right) <= 0 and min(left, right) < 0:
                return {}
            n, m = self.coordinates(term)
            if not (n or m):
                return {term: 1}
            axis = 0 if n else 1
            sign = 1 if (n or m) > 0 else -1
            result = {}
            for shift, c in self.rules[axis, sign]:
                translated(result, visit(plus(term, shift)), c)
            return result

        result = {}
        for term, c in poly.items():
            translated(result, visit(term), c)
        visit.cache_clear()
        require(all(dot(t, w) == 0 for t in result for w in self.weights),
                "A pole has not been cancelled over the whole interval")
        return result

    def multiplication(self, residue):
        """Matrix of multiplication on the quotient for the first prime group."""
        d = abs(self.area)
        require(self.pair == (2, 3) and all(t[:2] == (0, 0) for t in residue),
                "Expected remaining variables Y and Z")
        reps = sorted({self.constant((0, 0, i, j))[0] for i, j in product(range(d), repeat=2)})
        require(len(reps) == d, "Incorrect quotient size")
        result = []
        for r in reps:
            row = {}
            for term, c in residue.items():
                rep, factor = self.constant(plus(term, r))
                collect(row, rep, c * factor)
            result.append([row.get(t, 0) for t in reps])
        return result
