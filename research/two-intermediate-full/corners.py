"""End expansions and fiber discriminants. AI-generated, unrefereed."""

from fractions import Fraction
from itertools import product

from verify import COLUMNS, PAIRS, PATTERNS, SIGNS, require


def support(pattern, corners, signs):
    """Coordinates are the coefficients of M,n,N,r after orienting Y."""
    order = corners + tuple(i for i in range(4) if i not in corners)
    vectors = [COLUMNS[order.index(i)] for i in range(4)]

    def marker(x):
        return int(x > 0), int(x == -1) - int(x == 1)

    flip = 1 if pattern == PATTERNS[0] else -1
    powers = [marker(x) + tuple(flip*t for t in marker(y)) for x, y in zip(*pattern)]
    terms = {}
    for i, j in PAIRS:
        a, b = vectors[i]
        c, d = vectors[j]
        t = tuple(x-y for x, y in zip(powers[i], powers[j]))
        terms[t] = signs[i]*signs[j]*(a*d-b*c)
        terms[tuple(-x for x in t)] = -terms[t]
    require(len(terms) == 12, "Collapsed support")
    return terms


def sub(x, y):
    return tuple(i-j for i, j in zip(x, y))


def coefficients(h):
    # Lexicographic order agrees with evaluation for M >= 8n, N >= 8r.
    require(all(a in (0, 1, -1) for t in h for a in t), "Unexpected degrees")
    require(sum(t[:2] == (0, 1) for t in h) == 1, "Missing monomial coefficient")
    require(all(t[:2] in ((1, 0), (1, -1)) or t[:2] <= (0, 1) for t in h),
            "Unexpected horizontal level")

    def layer(t):
        (lo, b), (hi, a) = sorted((k[2:], v) for k, v in h.items() if k[:2] == t)
        return lo, hi, a, b

    lo, hi, a, b = layer((1, 0))
    ll, hh, c, e = layer((1, -1))
    d = sub(hi, lo)
    require(d == sub(hh, ll) and d in ((1, 0), (1, -1)), "Face lengths")
    delta = sub(ll, lo)
    u = delta[0]
    require(abs(u) == 1 and delta == (u, u*d[1]-1), "Shift")
    root = Fraction(-b, a)
    A = Fraction(c, a)*root**u
    B = Fraction(e, a)*root**(u-1)
    require(A+B != 0, "Zero first coefficient")
    # Coefficients of t and t^2 in the discriminant of the unit root.
    disc = (2*B+4*A, B*B) if u == 1 else (-2*A-4*B, A*A)
    require(disc in ((0, 4), (0, Fraction(1, 4)), (-6, 1), (6, 1)),
            "Unexpected splitting field")
    return (1-2*u)*(A+B)-2*A


def fiber_discriminant(h, i, j):
    """Discriminant in U of the V discriminant of t U V H."""
    terms = []
    for (a, b, c, d), v in h.items():
        require(b+i*a == d+j*c and abs(b+i*a) <= 1, "Torus coordinates")
        terms.append((a+1, c+1, 1-b-i*a, v))
    # Degree at most 24 in t. Use 25 distinct integer arguments.
    for t in range(-12, 13):
        coeff = [[0]*3 for _ in range(3)]
        for u, v, k, value in terms:
            coeff[v][u] += value*t**k
        low, middle, high = coeff
        disc = [0]*5
        for u in range(3):
            for v in range(3):
                disc[u+v] += middle[u]*middle[v]-4*low[u]*high[v]
        e, d, c, b, a = disc
        first = 12*a*e-3*b*d+c*c
        second = 72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3
        expected = 4096*t**6*(1+t*t)**4*(4+t*t)*(1+4*t*t)
        require(4*first**3-second**2 == 27*expected, "Singular fiber formula")


def main():
    for pattern, corners, signs in product(PATTERNS, PAIRS, SIGNS):
        h = support(pattern, corners, signs)
        rev = {t[2:] + t[:2]: v for t, v in h.items()}
        require(coefficients(h) != coefficients(rev), "Compatible corner expansions")
        shifts = ((1, 1), (0, 1), (1, 0), (0, 0))
        fiber_discriminant(h, *shifts[PATTERNS.index(pattern)])
    print("Incompatible logarithmic coefficients and verified discriminants in all 192 signed cases.")


if __name__ == "__main__":
    main()
