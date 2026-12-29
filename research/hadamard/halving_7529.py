"""Finite local checks for a chain of rational halvings at block 7529."""

from collections import defaultdict
from functools import cache
from itertools import product
from math import gcd, isqrt, prod

from block_1217 import add, norm
from common_parts import BLOCKS, ROWS, certify_prime, chi, power, require
from outer_classes import at_center, characters
from residual_slopes import slopes_for_prime
from signed_blocks import classes

P = 7529
N = P**4
B, A = power((77, 40), 8)
K = B*B-A*A
C = 5*N*N+8*A*A-12*A*N
H = 3*N*N
D = 4*K
M = H*H+D*D
SPLIT = ((2, 1),)*3 + (
    (5, 2), (5, 4), (11, -4), (15, 2), (17, -2), (19, 6), (143, 80),
    (121, 104), (350, 101), (1175, -1144), (816167, -260728), (87461201, 53333280))
LEVELS = (
    (P, 13, 17, 257),
    (37, 109, 173, 181, 257),
    (173, 257, 349, 433),
    (173, 257, 797, 1877),
)


def images(q, i, row, roots, vertex, gcds, slopes):
    """Possible oriented points R via the two transformed mixed vertices."""
    N, B, A = vertex
    C = 5*N*N+8*A*A-12*A*N

    def re(z):
        return (z+pow(z, -1, q))*half % q

    def im(z):
        return (pow(z, -1, q)-z)*i*half % q

    def point(v, w):
        x = im(v)
        if x == 1:
            return None
        nw = (N*(1-x*x)*re(w)-(3*N*x-2*A)*re(v)*im(w)) % q
        return C*(1+x)*pow(1-x, -1, q) % q, 2*C*nw*pow(1-x, -2, q) % q

    half = pow(2, -1, q)
    if slopes is not None:
        result = set()
        for t in slopes:
            vs = roots[t*(1-t)*pow(1+t, -1, q) % q]
            require(len(vs) == 2)
            for v in vs:
                result.add(point(v, t*pow(v, -1, q) % q))
        return result

    signature = tuple(chi(z, q) for z in gcds)
    target = (B+i*A)*pow(N, -1, q) % q
    if signature in at_center(q, i).get((row, target), ()):
        return None  # q could divide e in this row, so skip this test
    _, sb, sc, sd = row
    units = range(1, q)
    inv = {z: pow(z, -1, q) for z in units}
    off = {z: (z*z-inv[z]*inv[z]) % q for z in units}
    char = {z: chi(z, q) for z in units}
    slots = defaultdict(list)
    for z in units:
        slots[off[z], char[z]].append(z)

    result = set()
    for a, b in product(units, repeat=2):
        scale = char[a]
        if char[b] != scale:
            continue
        t = target*inv[a]*(b if sb == -1 else inv[b]) % q
        for c in slots[(off[a]+off[b]) % q, scale]:
            d0 = t*(c if sc == -1 else inv[c]) % q
            d = d0 if sd == 1 else inv[d0]
            if off[d] != (off[a]-off[b]) % q or char[d] != scale:
                continue
            x = [re(z)+im(z) for z in (a, b, c, d)]
            y = [re(z)-im(z) for z in (a, b, c, d)]
            if characters(x, y, scale, q) != signature:
                continue
            v = sc*a*pow(b, -sb, q)*pow(c, sc, q)*pow(d, -sd, q) % q
            w = sd*a*pow(b, -sb, q)*pow(c, -sc, q)*pow(d, sd, q) % q
            result.add(point(v, w))
    return result


def half_images(q, row, vertex, gcds, levels, center=None):
    """Character pairs for halves of R plus its mark at one split prime."""
    N, B, A = vertex
    K = B*B-A*A
    H, D = 3*N*N, 4*K
    M = H*H+D*D
    C = 5*N*N+8*A*A-12*A*N
    certify_prime(q)
    require(q % 4 == 1 and (N-A)*B*C*M*D % q)
    roots = [[] for _ in range(q)]
    for x in range(q):
        roots[x*x % q].append(x)
    if center is None:
        require(N % q)
        i, slopes = roots[-1][0], None
    else:
        i, slopes = center
    require((i*i+1) % q == 0)
    candidates = images(q, i, row, roots, vertex, gcds, slopes)
    if candidates is None:
        return None
    require(candidates)
    u = C*(N+A)*pow(N-A, -1, q) % q
    v = 2*K*u*pow(B, -1, q) % q
    require((v*v-u*((u-H)**2+D*D)) % q == 0)
    targets = set()
    for point in candidates:
        if point is not None:
            x, y = point
            require((y*y-x*((x-H)**2+D*D)) % q == 0)
        total = add(point, (u, v), q, H, M)
        targets.add(None if total is None else total[0])

    r, s = (H+i*D) % q, (H-i*D) % q
    table = {None: {(1, 1)}}
    for x in range(q):
        if roots[x*(x-r)*(x-s) % q]:
            table[x] = {(chi(x-r if x != r else r*(r-s), q),
                         chi(x-s if x != s else s*(s-r), q))}

    def double(x):
        if x is None:
            return None
        v = x*(x-r)*(x-s) % q
        return (x*x-M)**2*pow(4*v, -1, q) % q if v else None

    answers = {}
    for j in range(1, levels+1):
        next_table = defaultdict(set)
        for x, pairs in table.items():
            next_table[double(x)].update(pairs)
        table = next_table
        answers[j] = set().union(*(table.get(x, set()) for x in targets))
    return i, answers


@cache
def sieve(q, row):
    center = (-77*pow(40, -1, P) % P, slopes_for_prime(P)) if q == P else None
    return half_images(q, row, (N, B, A), (1, 1, B+A, B-A), len(LEVELS), center)


def square(z):
    return isqrt(z)**2 == z


def verify():
    _, x, y, factors = next(z for z in BLOCKS if z[0] == P)
    require((x, y) == (77, 40) and prod(factors) == K and gcd(M, D) == 1)
    require(M == C*(5*N*N+8*A*A+12*A*N))
    require(len(set(SPLIT[2:])) == len(SPLIT)-2 and M % 125 == 0 and M % 625 != 0)
    values, kernel = classes(P, H, D, factors, SPLIT)
    values = [g for g in values if norm(g) % 2]
    require(len(values) == 32 and kernel == [(1, 0)])
    torsion = {g for g in values if square(norm(g)) or square(norm(g)*M)}
    require(len(torsion) == 2)
    rows = list(ROWS[:3])
    for j, primes in enumerate(LEVELS, 1):
        for row in rows.copy():
            left = set(values)
            for q in primes:
                data = sieve(q, row)
                if data is None:
                    continue
                i, possible = data
                left = {(x, y) for x, y in left if (chi(x+i*y, q), chi(x-i*y, q)) in possible[j]}
            require(not left or left == torsion)
            if not left:
                rows.remove(row)
        require(rows == list(ROWS[min(2, j):3]))
        print("Halving level", j, "surviving rows", rows)
    require(25*D*D > M and D % 8 == 4 and 100*2**7*5**6 < 10**9)
    require(isqrt(M) > 10**31)
    require(128*N*N*max(C, isqrt(M)+1)**4 < 10**131*isqrt(M))
    exponent = 31
    for _ in LEVELS:
        exponent = 4*exponent-9
    require((exponent-131)//8 == 880)
    # The explicit axial bound when the aligned partner is a prime power.
    require(10**22*P**104 < 10**430 and 2*P**2*10**430 < 10**445)
    print("Mixed block greater than 10 to the power", (exponent-131)//8)


if __name__ == "__main__":
    verify()
