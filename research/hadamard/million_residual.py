"""Three remaining parameters in the two-nonsquare-axis sieve below one million."""

from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod

from block_1217 import add, norm, times
from common_parts import ROWS, chi, power, require
from composite_blocks import center, targets
from signed_blocks import certify, classes, local_images, marks

RESIDUAL = ((142561, 369, 80), (277841, 521, 80), (456913, 73, 672))


def tuples(x, y):
    a, b = power((x, y), 8)
    l, r = a-b, a+b
    return {(ROWS[1], (l, 1, r, 1)), (ROWS[1], (1, r, 1, l)),
            (ROWS[2], (1, l, r, 1)), (ROWS[2], (r, 1, 1, l))}


def filter_at(block, p, cases):
    i, data = center((*block, ()), p)
    matches = set()
    for row, g in cases:
        signature = tuple(chi(z, p) for z in g)
        matches.update((row, g, t) for t, ch in data[row] if ch == signature)
    return i, matches


def check_456913():
    block = RESIDUAL[2]
    cases = tuples(*block[1:])
    for q in (37, 53):
        _, good = filter_at(block, q, cases)
        cases = {(row, g) for row, g, _ in good}
        print(456913, "at", q, "remaining", len(cases))
    require(not cases)


def check_277841():
    b, x, y = block = RESIDUAL[1]
    p = 109
    i, good = filter_at(block, p, tuples(x, y))
    require({t for _, _, t in good} == {4, 27})
    ks = (14143, 2038721, 1736330901036799, 540764592336727807)
    factors = ((13, -12), (13, -12), (33, 8), (15132, 4613), (1402216, -227551),
               (32682412, 10144997), (2, -1), (3, 2), (13, -2), (19, -6),
               (77, 20), (269, 116), (10264896, 4893119), (50726243, 8210410))
    n = b**4
    other, imag = power((x, y), 8)
    a = -imag
    D = n*n+a*a
    h, c = 2*(2*D-3*a*n), 2*abs(other*other-a*a)
    require(c == 2*prod(ks) and c*(h*h+c*c) % p)
    marks(p, 1, n, a, other, h, c, False)
    values, kernel = classes(b, h, c, ks, factors)
    require(len(values) == 16 and kernel == [(1, 0)])
    allowed = local_images(p, h, c, values, i, False)
    wanted = set().union(*(targets(p, i, t, D) for _, _, t in good))
    require(allowed == {3, 22, 35, 36, 71, 80} and wanted == {16, 87})
    print(b, "possible doubled abscissas", sorted(allowed), "targets", sorted(wanted))


def check_142561():
    b, x, y = RESIDUAL[0]
    ks = (31, 1249, 1708513, 7039214177, 352681416027288000001)
    factors = ((2, 1),)*3 + (
        (7179539674, -5121987725), (43996553281, 15322178880), (3, -2),
        (41, 14), (6129, 310), (19370, -14341), (7223323969, 3064435776))
    n = b**4
    A, B = power((x, y), 8)
    K = A*A-B*B
    h, c = 3*n*n, 4*K
    M = h*h+c*c
    require(b == 37*3853 and abs(K) == prod(ks) and gcd(c, M) == 1 and M % 2)
    values, _ = classes(b, h, c, ks, factors)
    require(sum(norm(z) % 2 for z in values) == 8)

    def mark(a, other):
        u = Fraction((5*n*n+8*a*a-12*n*a)*(n+a), n-a)
        v = 2*K*u/other
        require(v*v == u*((u-h)**2+c*c))
        return u, v

    P, Q = mark(A, B), mark(B, A)
    for bits in product(range(2), repeat=3):
        value = prod(u for u, t in zip((P[0], Q[0], M), bits) if t)
        m = value.numerator*value.denominator
        require(not any(bits) or isqrt(m)**2 != m)

    # j = 0,...,4 denotes (1:j) and j = 5 denotes (0:1).
    todo = set(range(6))
    for q, size in ((37, 40), (11, 10), (59, 60)):
        certify(q)
        require(M*c % q and all(u.denominator % q for u in P+Q))
        require(q+1+sum(chi(u*((u-h)**2+c*c), q) for u in range(q)) == size)

        def reduce_point(R):
            return tuple(u.numerator*pow(u.denominator, -1, q) % q for u in R)

        X, Y = reduce_point(P), reduce_point(Q)
        if q == 37:
            require(times(2, X, q, h, M) == times(2, Y, q, h, M) == (0, 0))
            require(X[0] == -8*A*A % q and Y[0] == -8*B*B % q)
            continue
        U, V = [times(size//5, W, q, h, M) for W in (X, Y)]
        todo = {j for j in todo if (V if j == 5 else
                add(U, times(j, V, q, h, M), q, h, M)) is None}
        print(b, "at", q, "remaining projective relations", sorted(todo))
    require(not todo)


def verify():
    for b, x, y in RESIDUAL:
        require(x*x+y*y == b and x % 2 and y % 8 == 0 and gcd(x, y) == 1)
    check_456913()
    check_277841()
    check_142561()


if __name__ == "__main__":
    verify()
