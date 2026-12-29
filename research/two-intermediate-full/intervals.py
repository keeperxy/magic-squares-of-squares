"""Verify the finite parts of intervals.md. Standard library, Python 3.11+.

AI-generated and unrefereed. All proof checks are explicit, also under -O.
"""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from math import gcd, isqrt
from pathlib import Path

from corners import PAIRS, PATTERNS, SIGNS, require, support


SHIFTS = ((1, 1), (0, 1), (1, 0), (0, 0))
FLOOR = 2**20
SLOPE = 11
# Each open interval in h_x is split at one value of h_y.
BANDS = ((7, 10, 15), (9, 13, 18), (12, 17, 24), (16, 21, 32))


def projection(pattern, corners, signs):
    """H in (U,V,t), using the orientation from slopes.md."""
    i, j = SHIFTS[pattern]
    h = {}
    markers = support(PATTERNS[pattern], PAIRS[corners], signs)
    for (a, b, c, d), v in markers.items():
        require(b+i*a == d+j*c, "Gap exponents differ")
        h[a, c, -b-i*a] = v
    require(len(h) == 12 and all(max(map(abs, key)) == 1 for key in h),
            "Projection support")
    require(all(h.get((-a, -b, -c)) == -v for (a, b, c), v in h.items()),
            "Reciprocity")
    return h


def swap(h):
    return {(b, a, c): v for (a, b, c), v in h.items()}


def representatives():
    """Check that the 24 representatives include both possible orders."""
    cases = {}
    ordered = []
    for p, q in product(range(4), range(6)):
        h = projection(p, q, SIGNS[0])
        cases[p, q] = h
        twists = [{(a, b, c): v*x**abs(a)*y**abs(b)*z**abs(c)
                   for (a, b, c), v in h.items()}
                  for x, y, z in product((-1, 1), repeat=3)]
        for signs in SIGNS:
            other = projection(p, q, signs)
            require(other in twists, "Sign substitution")
            ordered.append((p, other))
    for p, h in ordered:
        i, j = SHIFTS[p]
        other = swap(h)
        require(any(SHIFTS[r] == (j, i) and
                    all(other.get(key) == s*v for key, v in g.items())
                    for r, g in ordered for s in (-1, 1)),
                "Exchanging groups")
    return cases


def face(h, i, j):
    """Normalize the coefficient of V by t^j, listing its four terms."""
    sign = 2*i-1
    order = ((0, -j), (sign, -j), (0, 1-j), (-sign, 1-j))
    f = {(a, c): v for (a, b, c), v in h.items() if b == 1}
    require(f.keys() == set(order), "Unexpected face")
    require(min(c for a, b, c in h if b == 0) == -1, "Middle order")
    row = tuple(f[u] for u in order)
    return tuple(x if row[0] > 0 else -x for x in row)


def multiply(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def power(x, n):
    out = (1, 0)
    while n:
        if n & 1:
            out = multiply(out, x)
        x = multiply(x, x)
        n //= 2
    return out


def root_modulus(c, x, y):
    """Image of i modulo (x-iy)^14 and inverse square of (x+iy)/(x-iy)."""
    modulus = c**14
    a, b = power((x, y), 14)
    unit = a*pow(b, -1, modulus) % modulus
    require((unit*unit+1) % modulus == 0, "Gaussian residue map")
    inverse = (x-y*unit)*pow(x+y*unit, -1, modulus) % modulus
    require(gcd(inverse, modulus) == c, "Wrong orientation")
    return unit, inverse**2 % modulus


def small_gaps(cases, *, slope=SLOPE, limit=FLOOR//5):
    """Exclude 4 < k/n <= slope, ell/r > 4 with both gaps <= limit and product <= FLOOR."""
    forms = [defaultdict(set), defaultdict(set)]
    for p, q in cases:
        i, j = SHIFTS[p]
        for signs in SIGNS:
            a, b, c, d = face(projection(p, q, signs), i, j)
            require(abs(a*b) in (1, 2), "Unknown leading binomial")
            forms[i][a, b].add((c, d))

    # Conjugate the entire equation if necessary to fix the sign at P.
    bases = [(a*a+b*b, a, b)
             for a in range(1, isqrt(limit)+1, 2)
             for b in range(2, isqrt(limit-a*a)+1, 2) if gcd(a, b) == 1]
    roots = defaultdict(list)
    for c, x, y in bases:
        for v in (y, -y):
            roots[c].append(root_modulus(c, x, v))
    squares = [(c, c*c) for c in sorted(roots)]

    count = 0
    for p, a, b in bases:
        n = 1
        while p**n <= limit:
            eligible = []
            for c, square in squares:
                if c*p**n > FLOOR:
                    break
                if gcd(p, c) == 1:
                    eligible.append((c, square))
            for i in (0, 1):
                # m = 2k - in. The numerator of U is gamma^(2m).
                low, high = (8-i)*n+2, (2*slope-i)*n
                numerator = power((a, b), 2*low)
                step = power((a, b), 4)
                for m in range(low, high+1, 2):
                    x, y = numerator
                    numerator = multiply(numerator, step)
                    tests = x, y, 9*x*x+y*y, x*x+9*y*y
                    for c, square in eligible:
                        if all(v % square for v in tests):
                            continue
                        modulus = c**14
                        for unit, inverse in roots[c]:
                            z = (a+b*unit)*pow(a-b*unit, -1, modulus) % modulus
                            u = pow(z, (2*i-1)*2*m, modulus)
                            for (a0, b0), tail in forms[i].items():
                                head = a0+b0*u
                                if head % square:
                                    continue
                                t = inverse*pow(z, -2*n, modulus) % modulus
                                v = pow(u, -1, modulus)
                                for c0, d0 in tail:
                                    count += 1
                                    require((head+t*(c0+d0*v)) % modulus != 0,
                                            f"Possible face at {(p, a, b, n, m, c)}")
            n += 1
    return count


def add(poly, key, value):
    total = poly.get(key, 0)+value
    if total:
        poly[key] = total
    else:
        poly.pop(key, None)


def columns(h, radius, degree, projected):
    """Anti-reciprocal generators. A second representation is used at Q."""
    def pair(i, j, k):
        return {(i, j, k): 1, (-i, -j, -k): -1}

    if not projected:
        corner, = (k for i, j, k in h if (i, j) == (1, 1))
        for i in range(degree+1):
            for j in range(-1, 2):
                for k in range(-radius, radius+1):
                    if (i, j, k) <= (0, 0, 0):
                        continue
                    u, v, t = i-1, j-1, k-corner
                    if abs(u) < degree and v == 0 and abs(t) < radius and (u, v, t) >= (0, 0, 0):
                        continue
                    col = pair(i, j, k)
                    yield col, col
        return

    # W = V f + V^-1 f* = W - H on the surface.
    w = {key: key[1]*v for key, v in h.items() if key[1]}
    reduced = w.copy()
    for key, v in h.items():
        add(reduced, key, -v)
    for factor, bound in ((False, degree), (True, degree-1)):
        for i in range(bound+1):
            for k in range(-radius if i else 1, radius+1):
                col = pair(i, 0, k)
                if factor:
                    yield times(col, w), times(col, reduced)
                else:
                    yield col, col


def times(a, b):
    result = {}
    for (i, j, k), c in a.items():
        for (u, v, t), d in b.items():
            add(result, (i+u, j+v, k+t), c*d)
    return result


def normalized(h):
    """Expand the other coordinate as lambda times a series with constant 1.

    Use x=t/16 and y=1/(16*U*t^2). Divide by the derivative at 1.
    """
    shift = -min(k for i, j, k in h if i == 1)
    (j0, a), (j1, b) = sorted((j, v) for (i, j, k), v in h.items()
                              if i == 1 and k == -shift)
    require(j1 == j0+1, "Leading roots")
    root = Fraction(-a, b)
    derivative = j0*a*root**j0 + j1*b*root**j1
    equation = {}
    for (i, j, k), v in h.items():
        m = 1-i
        n = k+shift+2*m
        require(m >= 0 and n >= 0, "Negative chart degree")
        coeff = v*root**j*16**(m+n)/derivative
        require(coeff.denominator == 1, "Nonintegral series recursion")
        equation[m, n, j] = int(coeff)
    return root, equation


def convolution(a, b, m, n):
    return sum(a[i][j]*b[m-i][n-j]
               for i in range(m+1) for j in range(n+1))


@lru_cache(maxsize=8)
def series(h_items, rows, cols, degree):
    """Rectangular tables indexed by (power of y, power of x)."""
    root, eq = normalized(dict(h_items))

    def empty():
        return [[0]*cols for _ in range(rows)]

    tables = {i: empty() for i in (-1, 0, 1)}
    for table in tables.values():
        table[0][0] = 1
    c0 = eq.get((0, 0, -1), 0)
    require(eq.get((0, 0, 1), 0)-c0 == 1, "Unit derivative")
    tail = [(i, j, k, v) for (i, j, k), v in eq.items() if i or j]
    for m in range(rows):
        for n in range(cols):
            if m == n == 0:
                continue
            # The two unknown coefficients are still zero in the convolution.
            total = -convolution(tables[1], tables[-1], m, n)
            rhs = -sum(v*tables[k][m-i][n-j]
                       for i, j, k, v in tail if m >= i and n >= j)
            tables[1][m][n] = rhs-c0*total
            tables[-1][m][n] = total-tables[1][m][n]
    for sign in (-1, 1):
        for k in range(2, degree+1):
            previous = tables[sign*(k-1)]
            tables[sign*k] = [[convolution(previous, tables[sign], m, n)
                               for n in range(cols)] for m in range(rows)]
    return root, tables


def expand(h, expression, low, high, gain, leading):
    """Check both endpoint orders. Return the distinguished coefficient."""
    require(expression and low > 2 and gain > 0, "Bad interval or expression")
    if high == 0:
        require(all(i <= 0 for i, _, _ in expression), "Unbounded pole")
    # x^b y^a has weight b+a(h-2). Keep all terms with weight <= gain
    # at either end. New orders in the unit series are nonnegative.
    def weight(a, b):
        return b+a*((low if a >= 0 else high)-2)

    # For m < i the minimum occurs at the upper endpoint. Retain all
    # such m before using the lower endpoint to bound m >= i.
    m_max = max(i+max(0, gain+2*i-k)//(low-2) for i, _, k in expression)
    n_max = max(gain-weight(-i, k-2*i) for i, _, k in expression)
    if m_max < 0 or n_max < 0:
        require(not leading, "Missing leading term")
        return 0
    degree = max(abs(j) for _, j, _ in expression)
    root, tables = series(tuple(sorted(h.items())), m_max+1, n_max+1, degree)
    coeffs = {}
    scaled = [(i, j, k, v*root**j*Fraction(16)**(k-3*i))
              for (i, j, k), v in expression.items()]
    den = max(v.denominator for _, _, _, v in scaled)
    require(den & (den-1) == 0, "Nondyadic multiplier")
    for i, j, k, value in scaled:
        v = value*den
        require(v.denominator == 1, "Bad common denominator")
        for m, row in enumerate(tables[j]):
            a = m-i
            stop = gain-weight(a, k-2*i)+1
            require(stop <= len(row), "Short series")
            for n in range(stop):
                if row[n]:
                    add(coeffs, (a, k-2*i+n), int(v)*row[n])
    require(all(weight(a, b) >= gain for a, b in coeffs), "Short order")
    return coeffs.get((0, gain), 0)


def record(h, radius, degree, low, high, gain, start, end, rows):
    require(all(type(v) is int for v in (radius, degree, low, high, gain, start, end)),
            "Noninteger parameters")
    basis = list(columns(h, radius, degree, not end))
    div = 0
    for row in rows:
        require(all(type(v) is int for v in row), "Noninteger certificate")
        expr = {}
        other = {}
        for v, (p, q) in zip(row, basis, strict=True):
            for key, c in p.items():
                add(expr, key, c*v)
            for key, c in q.items():
                add(other, key, c*v)
        require(all(expr.get((-i, -j, -k)) == -v for (i, j, k), v in expr.items()),
                "Anti-reciprocity")
        require(sum(map(abs, expr.values())) < 48*FLOOR**(2*gain), "Too large")
        lead = expand(h, expr, low, high, gain, True)
        expand(swap(h), swap(other), start, end, gain, False)
        div = gcd(div, lead)
    require(div > 0, "Missing leading coefficients")
    for p in (2, 3, 7, 11, 19, 23):
        while div % p == 0:
            div //= p
    require(div == 1, "Possible split common factor")


def main():
    cases = representatives()
    required = {(p, q, lo, hi, start, end) for p, q in cases
                for lo, hi, cut in BANDS for start, end in ((lo, cut), (cut, 0))}
    covered = 7
    for lo, hi, cut in BANDS:
        require(lo < cut and lo < hi and (lo == 7 or lo < covered), "Band gap")
        covered = max(covered, hi)
    require(covered == 21 and 2*SLOPE >= covered+1, "Coverage")
    count = 0
    with Path(__file__).with_name("intervals.jsonl").open(encoding="ascii") as f:
        for line in f:
            p, q, t, d, lo, hi, gain, start, end, rows = json.loads(line)
            required.remove((p, q, lo, hi, start, end))
            record(cases[p, q], t, d, lo, hi, gain, start, end, rows)
            count += len(rows)
    require(not required, "Incomplete certificates")
    print(f"Checked {count} expressions for {len(cases)} projections in {len(BANDS)} bands.")
    passes = small_gaps(cases)
    print(f"Excluded gap products up to {FLOOR} using {passes} final face checks.")
    # The T quotient rank argument uses a smaller box and a larger slope.
    passes = small_gaps(cases, slope=25, limit=700)
    print(f"Excluded both gap powers at most 700 up to slope 25 using {passes} final face checks.")


if __name__ == "__main__":
    main()
