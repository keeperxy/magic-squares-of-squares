"""Exact width-four certificates. AI-generated, unrefereed. Python 3.11+."""

from fractions import Fraction
from functools import cache
from itertools import combinations, product
import json
from math import gcd, isqrt, lcm
from pathlib import Path


# Markers 2 and 1 designate an extreme and an intermediate magnitude.
P = (-2, -2, 1, 2)
Q = (-2, 1, -2, 2)
R = (-2, 1, 2, -2)
PATTERNS = ((P, Q), (P, R), (R, P), (P, (-2, 2, -1, 2)))
PAIRS = tuple(combinations(range(4), 2))
SIGNS = tuple((1,) + s for s in product((1, -1), repeat=3))
COLUMNS = ((1, 1), (1, -1), (-1, 0), (0, -1))


def require(test, reason):
    if not test:
        raise ArithmeticError(reason)


def simplify(c):
    return c.numerator if c.denominator == 1 else c


def add(p, t, c):
    v = p.get(t, 0) + c
    if v:
        p[t] = simplify(v)
    else:
        p.pop(t, None)


def accumulate(p, q, scale=1):
    scale = simplify(scale)
    for t, c in q.items():
        add(p, t, c * scale)


def multiply(p, q):
    out = {}
    for (i, j), c in p.items():
        for (u, v), d in q.items():
            add(out, (i+u, j+v), c*d)
    return out


def star(p):
    return {(-i, -j): c for (i, j), c in p.items()}


def setup(pattern, corners, signs):
    order = corners + tuple(i for i in range(4) if i not in corners)
    vectors = [COLUMNS[order.index(i)] for i in range(4)]
    powers = [(int(x > 0), int(x == -1) - int(x == 1),
               8*int(y > 0) + int(y == -1) - int(y == 1))
              for x, y in zip(*pattern)]
    h = {}
    for i, j in PAIRS:
        a, b = vectors[i]
        c, d = vectors[j]
        t = tuple(x-y for x, y in zip(powers[i], powers[j]))
        add(h, t, signs[i]*signs[j]*(a*d-b*c))
        add(h, tuple(-x for x in t), -signs[i]*signs[j]*(a*d-b*c))
    f = {(i, j): c for (a, i, j), c in h.items() if a == 1}
    g = {(i, j): c for (a, i, j), c in h.items() if a == 0}
    require(len(h) == 12 and len(f) == len(g) == 4, "Projection")
    return h, f, g


def expansion(f, g, s):
    """The actual square root at Q through Y^(1-s)."""
    rad = multiply(g, g)
    accumulate(rad, multiply(f, star(f)), 4)
    high, low = max(j for i, j in f), min(j for i, j in f)
    require(max(high, -low) == 8 and high != -low, "Branch")
    w = {t: (-c if high == 8 else c) for t, c in g.items() if t[1] == 8}
    ((u, _), v), = w.items()
    require(abs(v) in (1, 2) and rad[(2*u, 16)] == v*v, "Leading term")
    for j in range(7, -s, -1):
        diff = {i: c for (i, k), c in rad.items() if k == j+8}
        for (a, b), c in w.items():
            for (x, y), d in w.items():
                if b+y == j+8:
                    add(diff, a+x, -c*d)
        for i, c in diff.items():
            w[i-u, j] = simplify(Fraction(c, 2*v))
    return w


def reduction(h, f, g):
    """Reduce at P. Each use of H/A lowers 8a+i or moves j towards [0,d)."""
    face = {j: c for (i, j), c in f.items() if not i}
    lo, hi = min(face), max(face)
    d = hi-lo
    require(len(face) == 2 and d in (7, 8), "Face")
    require(all(abs(c) in (1, 2) for c in face.values()), "Face units")
    require(all(8*(a-1)+i < 0 or (a, i) == (1, 0) for a, i, j in h), "Weight")

    @cache
    def term(a, i, j):
        if 8*a+i < 0:
            return {}
        if 0 <= j < d:
            return {(a, i, j): 1}
        pivot = lo if j < 0 else hi
        out = {}
        for (x, y, z), c in h.items():
            if (x, y, z) != (1, 0, pivot):
                accumulate(out, term(a+x-1, i+y, j+z-pivot), Fraction(-c, face[pivot]))
        return out

    def reduce(a, b):
        out = {}
        # W = -g + 2 f*/A
        for powers, factor, degree in ((b, 1, 0), (multiply(a, g), -1, 0),
                                       (multiply(a, star(f)), 2, -1)):
            for (i, j), c in powers.items():
                accumulate(out, term(degree, i, j), c*factor)
        return out

    return reduce, d, Fraction(-face[lo], face[hi])


def blocks(g, w, r, s, d):
    """Ordered columns for the compressed certificates."""
    sign = next(u for u in (1, -1) if all((u*i+j) % d == 0 for i, j in g))
    for mode in range(d//2+1):
        block = []
        for j in range(s+1):
            for i in range(-r if j else 0, r+1):
                if (sign*i+j) % d not in (mode, -mode % d):
                    continue
                a = {(i, j): 1, (-i, -j): 1}
                b = {t: -v for t, v in multiply(a, w).items() if t[1] > 0}
                b.update(star(b))
                block.append((a, b))
        for i in range(1, r+s+9):
            if i % d in (mode, -mode % d):
                block.append(({}, {(i, 0): 1, (-i, 0): 1}))
        yield block


def dependencies(block, reduce):
    """Each dependent column contributes one free coefficient."""
    basis = {}
    for k, (a, b) in enumerate(block):
        col = {t: v for t, v in reduce(a, b).items() if t[:2] != (0, 0)}
        combo = {k: 1}
        while col:
            t = max(col)
            if t not in basis:
                basis[t] = col, combo
                break
            prev, vec = basis[t]
            scale = Fraction(-col[t], prev[t])
            accumulate(col, prev, scale)
            accumulate(combo, vec, scale)
        else:
            yield combo


def decode(vectors, groups, reduce):
    streams = [iter(v) for v in vectors]
    polynomials = [({}, {}) for _ in vectors]
    for block in groups:
        combos = [{} for _ in vectors]
        for vec in dependencies(block, reduce):
            for stream, combo in zip(streams, combos):
                n = next(stream)
                require(type(n) is int, "Expected integer")
                accumulate(combo, vec, n)
        for combo, (a, b) in zip(combos, polynomials):
            for k, c in combo.items():
                accumulate(a, block[k][0], c)
                accumulate(b, block[k][1], c)
    require(all(not list(stream) for stream in streams), "Excess data")
    return polynomials


def determinant(mat):
    """Fraction-free elimination."""
    last = 1
    for i in range(len(mat)):
        k = next((k for k in range(i, len(mat)) if mat[k][i]), None)
        if k is None:
            return 0
        mat[i], mat[k] = mat[k], mat[i]
        for j in range(i+1, len(mat)):
            for u in range(i+1, len(mat)):
                x = mat[i][i]*mat[j][u] - mat[j][i]*mat[i][u]
                require(x % last == 0, "Inexact division")
                mat[j][u] = x // last
        last = mat[i][i]
    return abs(last)


def residue_index(remainder, d, root):
    require(all(t[:2] == (0, 0) for t in remainder), "Uncancelled P term")
    mat = []
    for k in range(d):
        row = [0]*d
        for (_, _, j), c in remainder.items():
            row[(k+j) % d] += c*root**((k+j)//d)
        den = lcm(*(x.denominator for x in row))
        require(den & (den-1) == 0, "Non-dyadic denominator")
        mat.append([int(x*den) for x in row])
    return determinant(mat)


def circle(t, modulus):
    u = 4*t
    inv = pow(1+u*u, -1, modulus)
    return (1-u*u)*inv % modulus, 2*u*inv % modulus


def times(x, y, modulus):
    a, b = x
    c, d = y
    return (a*c-b*d) % modulus, (a*d+b*c) % modulus


def powers(z, limit, modulus):
    row = [(1, 0)]
    for _ in range(limit):
        row.append(times(row[-1], z, modulus))
    return row + [(a, -b) for a, b in reversed(row[1:])]


def lifts(pattern, corners, h, bits):
    """Solve the projected sine equation on a triangular interpolation grid."""
    edge = [next(i for i, t in enumerate(row) if abs(t) == 1) not in corners
            for row in pattern]
    scales = (4 if edge[0] else 2, 2 if edge[0] else 1, 2 if edge[1] else 1)
    terms = [(t, c) for t, c in h.items() if t > (0, 0, 0)]

    def linear(scales):
        return [s * sum(c*t[i] for t, c in terms) for i, s in enumerate(scales)]

    if all(v % 4 == 0 for v in linear(scales)):
        scales = (1, 1, 1)
    row = linear(scales)
    divisor = 2 if all(v % 2 == 0 for v in row) else 1
    pivot = next(i for i, v in enumerate(row) if v//divisor % 2)
    mod = 1 << bits
    big = 8*divisor*mod
    inv = pow(row[pivot]//divisor, -1, mod)
    degree = max(d for d in range(bits) if 3*((d+1)//2)+2 +
                 min(d-i.bit_count()-(d-i).bit_count() for i in range(d+1)) < bits)

    for total in range(degree+1):
        for i in range(total+1):
            t = [i, total-i]
            t.insert(pivot, 0)
            for _ in range(bits+1):
                u, b, y = [circle(s*v, big) for s, v in zip(scales, t)]
                a1, b1, y1 = [powers(z, n, big) for z, n in ((u, 1), (b, 1), (y, 8))]
                residual = w = 0
                for (j, k, l), c in terms:
                    x, v = times(times(a1[j], b1[k], big), y1[l], big)
                    residual += c*v
                    w += 2*j*c*x
                require(residual % (8*divisor) == 0, "Inexact sine division")
                if residual % big == 0:
                    yield b, y, w % mod
                    break
                t[pivot] = (t[pivot] - inv*(residual//(8*divisor))) % mod
            else:
                raise ArithmeticError("Unsolved grid point")


def check_grid(pattern, corners, h, bits, polynomials):
    mod = 1 << bits
    # Inversion pairs have the same real part. Retain one per pair.
    short = []
    for a, b in polynomials:
        short.append([[(i, j, int(c) * (1 if (i, j) == (0, 0) else 2))
                       for (i, j), c in p.items() if (i, j) >= (0, 0)] for p in (a, b)])
    limits = [max(abs(term[n]) for pair in short for p in pair for term in p)
              for n in (0, 1)]
    for b, y, w in lifts(pattern, corners, h, bits):
        bs = powers(b, limits[0], mod)
        ys = powers(y, limits[1], mod)
        for a, c in short:
            values = [sum(v*(bs[i][0]*ys[j][0]-bs[i][1]*ys[j][1]) for i, j, v in p)
                      for p in (a, c)]
            require((w*values[0]+values[1]) % mod == 0, "Interpolation failure")


def verify(record):
    m, c, sg, r, s, bits, vectors = record
    pattern, corners = PATTERNS[m], PAIRS[c]
    h, f, g = setup(pattern, corners, SIGNS[sg])
    w = expansion(f, g, s)
    reduce, d, root = reduction(h, f, g)
    polys = decode(vectors, blocks(g, w, r, s, d), reduce)
    common = 0
    for a, b in polys:
        for p in (a, b):
            require(star(p) == p and all(x.denominator == 1 for x in p.values()),
                    "Symmetry or integrality")
        require(all(abs(j) <= s for i, j in a), "Short expansion")
        q = multiply(a, w)
        accumulate(q, b)
        require(all(j <= 0 for i, j in q), "Uncancelled Q term")
        require(10*sum(map(abs, a.values())) + sum(map(abs, b.values())) < 1 << bits,
                "Height")
        common = gcd(common, residue_index(reduce(a, b), d, root))
    require(common, "Zero determinants")
    while common % 2 == 0:
        common //= 2
    require(all(common % (p*p) for p in range(5, isqrt(common)+1, 4)), "Possible P")
    check_grid(pattern, corners, h, bits, polys)
    return len(polys)


def main():
    count = 0
    with Path(__file__).with_name("four.jsonl").open(encoding="ascii") as data:
        for key in product(range(4), range(6), range(8)):
            record = json.loads(next(data))
            require(tuple(record[:3]) == key, "Missing or out-of-order record")
            count += verify(record)
        require(not data.read(), "Extra records")
    print(f"Verified 192 signed cases using {count} integers.")


if __name__ == "__main__":
    main()
