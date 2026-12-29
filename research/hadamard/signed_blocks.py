"""Finite Gaussian descents for four more fixed Hadamard blocks."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod

from block_1217 import chi, mul, norm, prime
from common_parts import BLOCKS, ROWS, power, require
from outer_classes import at_center
from residual_slopes import slopes_for_prime

# (p, coordinate type, sign): Gaussian factors of the odd part of h + i*c.
FACTORS = {
    (2113, 2, -1): ((2, 1), (2, 1), (5, 2), (11, 4), (13, 10), (53, -20),
                    (240, -79), (1220, 37), (994, -335), (2655, 1504),
                    (6908, -4117), (783479, -324374)),
    (2113, 2, 1): ((8, -7), (11, -4), (45, -14), (53, 20), (195, 148),
                   (1220, -37), (2655, -1504), (16965, -11468),
                   (6361, -4546), (6908, 4117)),
    (2593, 1, 1): ((2, 1), (5, -4), (13, 2), (22, 5), (191, 104),
                   (516, -115), (395, 166), (118, -43), (458, 163),
                   (6898, -5327), (66283088, 621777)),
    (3089, 1, -1): ((2, -1), (5, 4), (25, 24), (132, 5), (19148, 2165),
                    (18415841, -5211360), (164020, 144339), (10077665, 1042272)),
    (3089, 2, 1): ((3, 2), (23, 8), (20, 19), (2250, 757),
                   (18415841, -5211360), (63889983320641, -27158273049600)),
    (4993, 1, -1): ((2, 1), (2, 1), (3, -2), (8, -7), (183, -88),
                    (173010, 128411), (11620874, -5557071),
                    (2925140988376, -1989589815111)),
    (4993, 2, -1): ((2, 1), (2, 1), (2, 1), (5, 2), (10, 3), (8, -7),
                    (11, -4), (388, -85), (593, -528), (550589, -330684),
                    (148, 125), (173010, 128411), (373035, 111284)),
}
LARGE = {
    61567175786358635137: (2, 3, 17, 3143748763600829),
    3143748763600829: (2, 359, 14327, 152805199),
    2170465866238589919361: (2, 3, 5, 17, 127, 174533112860779),
    174533112860779: (2, 3, 7, 19, 2647, 9180757),
    77780548185590701901: (2, 5, 1913, 32303, 12586737421),
    352681416027288000001: (2, 3, 5, 17, 29, 31, 181, 1770773),
    1736330901036799: (2, 3, 11, 17, 211, 7334274869),
    540764592336727807: (2, 3, 47, 13619, 47951, 2936407),
    1171061018267753: (2, 23, 6364462055803),
    129310703438977: (2, 3, 10589, 10600517),
    2640562561263149: (2, 660140640315787),
    660140640315787: (2, 3, 7, 853, 18426300461),
    27444093740666155790311489: (2, 3, 142937988232636228074539),
    142937988232636228074539: (2, 157, 14293, 106241299, 299779031),
    5532970108960193: (2, 19, 2111, 2155442867),
    4819501763748414865076810881: (2, 3, 5, 67, 197, 66721, 2850344408452841),
    2850344408452841: (2, 5, 13, 2243, 2443794719),
    12514917434270745331059697: (2, 3, 86909148849102398132359),
    86909148849102398132359: (2, 3, 11, 53, 24845382747027558071),
    24845382747027558071: (2, 5, 2484538274702755807),
    2484538274702755807: (2, 3, 191, 3049, 9437, 75347647),
}


def certify(q):
    if q not in LARGE:
        prime(q)
        return
    n = q-1
    for r in LARGE[q]:
        if r != 2:
            certify(r)
        require(n % r == 0)
        while n % r == 0:
            n //= r
    require(n == 1 and any(pow(a, q-1, q) == 1 and
                         all(pow(a, (q-1)//r, q) != 1 for r in LARGE[q])
                         for a in range(2, 200)))


def solution_masks(generators, conditions):
    """Intersect kernels of characters on the subset products over F_2."""
    basis = [1 << i for i in range(len(generators))]
    for f in conditions:
        signs = [f(g) for g in generators]
        require(set(signs) <= {-1, 1})
        row = sum(1 << i for i, t in enumerate(signs) if t < 0)
        good, bad = [], []
        for v in basis:
            (good, bad)[(v & row).bit_count() % 2].append(v)
        basis = good + [v ^ bad[0] for v in bad[1:]]
    masks = [0]
    for v in basis:
        masks += [u ^ v for u in masks]
    return masks


def classes(p, h, c, k_factors, gaussians, *, prove=certify):
    m = h*h+c*c
    counts = Counter(gaussians)
    qs = list(map(norm, counts))
    common = gcd(c, m)
    require(len(set(qs)) == len(qs) and (common & (common-1)) == 0)
    require(m == (m & -m)*prod(map(norm, gaussians)))
    require(len(set(k_factors)) == len(k_factors))
    for q in qs + list(k_factors):
        prove(q)
        require(q != p)
    generators = [(0, 1), (1, 1), *counts, *((q, 0) for q in k_factors)]
    tests = []
    for (x, y), exponent in counts.items():
        q = norm((x, y))
        i = h*pow(c, -1, q) % q
        require(i*i % q == q-1 and (x-i*y) % q == 0)
        if exponent % 2 == 0 and chi(-2*h, q) == -1:
            tests.append(lambda g, q=q: -1 if norm(g) % q == 0 else 1)
        else:
            tests.append(lambda g, q=q, i=i: chi(g[0]+i*g[1], q) *
                         (chi(-2*h, q) if norm(g) % q == 0 else 1))
    for q in k_factors:
        if c % (q*q) == 0:
            continue  # Keep the generator and omit the simple-prime restriction.
        tests.append(lambda g, q=q: chi(norm(g), q) if norm(g) % q else chi(h, q))
    masks = solution_masks(generators, tests)
    # Each norm class is recorded by the bits for 1+i and the split factors.
    norm_mask = (1 << (len(counts)+2))-2
    square_norms = []
    values = []
    for mask in masks:
        g = (1, 0)
        for j, z in enumerate(generators):
            if (mask >> j) & 1:
                g = mul(g, z)
        values.append(g)
        if not (mask & norm_mask):
            square_norms.append(g)
    return values, square_norms


def marks(p, d, n, a, b, h, c, recursive):
    D = n*n+a*a
    xs = [Fraction(4*d*D*(n-a), n), Fraction(2*d*D*n, n+a),
          Fraction(2*d*(n-a)*(3*n-2*a+2*b))]
    require(xs[0].denominator % p == 0)
    for j, x in enumerate(xs):
        f = x*((x-h)**2+c*c)
        y = Fraction(isqrt(f.numerator), isqrt(f.denominator))
        require(y*y == f)
        if j:
            require(y.denominator % p and y.numerator % p == 0)
    norms = [D, 2*D, 2*(3*n-2*a+2*b), h*h+c*c]
    for x, u in zip(xs, norms):
        t = x.numerator*x.denominator*u
        require(isqrt(t)**2 == t)
    if recursive:
        for bits in product(range(2), repeat=4):
            t = prod(k for k, e in zip(norms, bits) if e)
            require(chi(t, p) == 1 and (not any(bits) or isqrt(t)**2 != t))


def local_images(p, h, c, values, i, recursive):
    """Compute possible finite abscissas of the reduction of R."""
    pairs = [(chi(x+i*y, p), chi(x-i*y, p)) for x, y in values]
    r, s = (h+i*c) % p, (h-i*c) % p
    require(r*s*(r-s) % p and all(0 not in pair for pair in pairs))
    if recursive:
        require(len(values) == 32 and sum(u*v == 1 for u, v in pairs) == 16)
    allowed = set()
    for x in range(p):
        f = x*(x-r)*(x-s) % p
        if chi(f, p) == -1:
            continue
        signs = (chi(x-r if x != r else r*(r-s), p),
                 chi(x-s if x != s else s*(s-r), p))
        take = signs in pairs and (not recursive or prod(signs) == -1)
        for _ in range(11 if recursive else 1):
            if not f:
                break  # doubling gives infinity
            x = (x*x-h*h-c*c)**2*pow(4*f, -1, p) % p
            f = x*(x-r)*(x-s) % p
            if take:
                allowed.add(x)
        else:
            require(not recursive)  # all points killed by 2^11 in the recursive case
    return allowed


def check_auxiliary(q, i, a, b, n, h, c):
    """Check that R and P1 have the same two characters for 3089."""
    prime(q)
    require((i*i+1) % q == 0 and h*c*(h*h+c*c) % q)
    target = (a+i*b)*pow(n, -1, q) % q
    # Residual assignments all have product a^2-b^2. Rule out q dividing e.
    forced = chi(a*a-b*b, q)
    for row in ROWS:
        require(all(prod(t) != forced for t in at_center(q, i).get((row, target), ())))

    units = range(1, q)
    offset = {z: (z*z-pow(z, -2, q)) % q for z in units}
    by_value = [[] for _ in range(q)]
    for z in units:
        by_value[offset[z]].append(z)
    seen = set()
    for x, y in product(units, repeat=2):
        for z, w in product(by_value[(offset[x]+offset[y]) % q],
                            by_value[(offset[x]-offset[y]) % q]):
            if len({chi(t, q) for t in (x, y, z, w)}) != 1:
                continue
            for _, sb, sc, sd in ROWS:
                if x*pow(y, sb, q)*pow(z, sc, q)*pow(w, sd, q) % q != target:
                    continue
                u = x*pow(y, -sb, q)*pow(z, -sc, q)*pow(w, sd, q) % q
                seen.add(-sd*(u+pow(u, -1, q))*pow(2, -1, q) % q)

    def pair(v):
        x = 8*(n*n+a*a)*(1-v)
        result = tuple(chi(x-h+s*i*c, q) for s in (-1, 1))
        require(0 not in result)
        return result

    require(seen == ({0} if q == 17 else {19, 23}))
    require(all(pair(v) == pair(a*pow(n, -1, q)) for v in seen))


def verify(key):
    p, d, sign = key
    recursive = key == (2113, 2, -1)
    _, x, y, ks = next(block for block in BLOCKS if block[0] == p)
    prime(p)
    require(x*x+y*y == p and x % 2 and y % 8 == 0)
    b, a = power((x, y), 8)
    if d == 2:
        a, b = b, a
    a *= sign
    n = p**4
    D = n*n+a*a
    h, c = 2*d*(2*D-3*a*n), 2*d*abs(a*a-b*b)
    require(c == 2*d*prod(ks) and h*h+c*c == 4*d*d*D*(5*n*n+8*a*a-12*a*n))
    slopes = slopes_for_prime(p)
    marks(p, d, n, a, b, h, c, recursive)
    values, square_norms = classes(p, h, c, ks, FACTORS[key])
    if key == (3089, 2, 1):
        for q, j in ((17, 4), (37, 6)):
            check_auxiliary(q, j, a, b, n, h, c)
            square_norms = [(u, v) for u, v in square_norms
                            if chi(u+j*v, q) == chi(u-j*v, q) == 1]
    require(square_norms == [(1, 0)])
    i = next(i for i in range(p) if i*i % p == p-1)
    allowed = local_images(p, h, c, values, i, recursive)
    roots = {u*u % p: u for u in range(1, p)}
    left = set()
    for t in slopes:
        w = t*(1-t)*pow(1+t, -1, p) if d == 1 else t*(1+t)*pow(1-t, -1, p)
        u = roots[w % p]
        v = ((u-pow(u, -1, p))*pow(2*i, -1, p) if d == 1 else
             (u+pow(u, -1, p))*pow(2, -1, p))
        if any(4*d*D*(1-j*v) % p in allowed for j in (1, -1)):
            left.add(t)
    print(key, len(values), sorted(left))
    return left


if __name__ == "__main__":
    left = {p: set(slopes_for_prime(p)) for p in (2113, 2593, 3089, 4993)}
    for key in FACTORS:
        left[key[0]] &= verify(key)
    require(not any(left.values()))
