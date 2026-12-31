"""Rational rank bounds, local classes and pole depths for single-side curves."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt

from rotations import N, STAGES, mul, power, prime, require


# (G, u, sign): optional extra abscissa, good primes for the reduction matrix.
ROWS = {
    (17, 33, 1): (None, [59, 191, 197]),
    (17, 33, -1): (None, [31, 37, 131, 601, 1201]),
    (17, 19, 1): (None, [227, 337, 797]),
    (17, 19, -1): (None, [73, 151, 269, 311]),
    (23, 27, 1): (None, [743, 883, 1009, 2141]),
    (23, 27, -1): (None, [179, 911, 1091, 2551]),
    (23, 41, 1): (None, [191, 199, 1303]),
    (23, 41, -1): (None, [307, 461, 743, 1009, 1361]),
    (31, 67, 1): (-3870, [1709, 2143, 2243, 7951]),
    (31, 67, -1): (None, [113, 1637, 2861, 4283]),
    (31, 33, 1): (Fraction(-1216, 25), [4157, 9539, 11719, 15401]),
    (31, 33, -1): (None, [71, 191, 1361, 2699]),
    (41, 57, 1): (-1445, [313, 953, 1009, 2521, 2699]),
    (41, 57, -1): (114, [71, 1871, 5407, 10069, 38039]),
    (41, 59, 1): (None, [797, 1361, 2161]),
    (41, 59, -1): (None, [1801, 3709, 4591, 8009]),
    (47, 51, 1): (None, [4241, 4591, 20521]),
    (47, 51, -1): (None, [269, 2789, 11287, 23099]),
    (47, 97, 1): (54, [179, 379, 4241, 6007]),
    (47, 97, -1): (None, [937, 10601, 13681, 23321]),
    (49, 51, 1): (-4, [761, 6271, 27299, 161201, 270271]),
    (49, 51, -1): (None, [1907, 2281, 3989, 8009]),
    (49, 193, -1): (Fraction(8579236, 529), [409, 601, 937, 3709, 4549, 6271]),
    (49, 113, 1): (None, [181, 2309, 2969]),
    (49, 113, -1): (21218, [181, 271, 409, 463, 1871]),
}


def reduce(x, p):
    return x.numerator*pow(x.denominator, -1, p) % p


def pair(x, p):
    return reduce(x[0], p), reduce(x[1], p)


def norm_test(t, eps, ell):
    """Same two midpoint tests as in rotations.py, with variable t."""
    roots = {i*i % ell: i for i in range((ell+1)//2)}
    c, d = mul(t, t, ell)
    h = (ell+1)//2

    def allowed(T):
        a, b = T
        f = (1+b*(b+eps*(c*b-d*a))) % ell
        if f not in roots:
            return False
        V = mul((a, -b), (a, -b), ell)
        u, v = c+eps*(1-V[0]), -d-eps*V[1]
        n = (u*u-2*v*v) % ell
        if not n:
            return True
        inv = pow(n, -1, ell)
        for y in (roots[f], -roots[f]):
            L = mul((3, 2*y), (u*inv, -v*inv), ell)
            I = (L[0]-1)*h % ell
            J = (mul(L, V, ell)[0]-1)*h % ell
            Z = (mul(L, (c, -d), ell)[0]-1)*h % ell
            if (I in roots and (L[0]+1) % ell in roots and (I+J)*h % ell in roots
                    and (Z+(J if eps == 1 else I))*h % ell in roots):
                return True
        return False

    return allowed


def period(ell):
    return ell-(1 if ell % 8 in (1, 7) else -1)


def exponent_classes(p, alpha, t, eps):
    modulus, kept = 1, {(0, 0)}
    for step, _ in STAGES:
        kept = {(i+a*modulus, j+b*modulus) for i, j in kept
                for a in range(step) for b in range(step)}
        modulus *= step
        for ell in range(3, 3000, 2):
            h = period(ell)
            if ell == p or modulus % h or (modulus//step) % h == 0 or not prime(ell):
                continue
            test = norm_test(pair(t, ell), eps, ell)
            x, y, z = [(1, 0)], [(1, 0)], pair(alpha, ell)
            for _ in range(h):
                x.append(mul(x[-1], mul(z, z, ell), ell))
                y.append(mul(y[-1], (3, 2), ell))
            require(x[h] == y[h] == (1, 0))
            new, memo = set(), {}
            for i, j in kept:
                T = mul(x[i % h], y[j % h], ell)
                if T not in memo:
                    memo[T] = test(T)
                if memo[T]:
                    new.add((i, j))
            kept = new
    require(modulus == 4*N)
    return {(i % N, j % N) for i, j in kept}


def compare(classes, alpha, t, eps, G, u, v, c, points, places):
    for i, j in classes:
        possible = set(range(3))
        for ell in places:
            require(N % period(ell) == 0)
            T2 = mul(power(pair(alpha, ell), 4*i, ell), power((3, 2), 2*j, ell), ell)
            R, S = mul(T2, pair((t[0], -t[1]), ell), ell)
            X = (c+G*(u*R if eps == 1 else 2*v*S)) % ell
            possible = {h for h in possible if reduce(points[h][0], ell) == X}
        require(possible)


@lru_cache(None)
def squares(n):
    return {i*i % n for i in range(n)}


def local(a, b, d, p):
    n = 512 if p == 2 else p*p
    sq = squares(n)
    return (any((d*x**4+a*x*x+b//d) % n in sq for x in range(n))
            or any((d+a*x*x+(b//d)*x**4) % n in sq for x in range(0, n, p)))


def image_bound(a, b):
    candidates = [1]
    if b < 0 or (a > 0 and a*a > 4*b):
        candidates.append(-1)
    n, p = abs(b), 2
    while n > 1:
        if p*p > n:
            p = n
        if n % p == 0:
            candidates.extend([p*d for d in candidates])
            while n % p == 0:
                n //= p
        p += 1
    for p in range(2, 114):
        if (2*b*(a*a-4*b)) % p == 0 and prime(p):
            candidates = [d for d in candidates if local(a, b, d, p)]
    return len(candidates)


def point(X, a, b):
    X = Fraction(X)
    f = X*(X*X+a*X+b)
    Y = Fraction(isqrt(f.numerator), isqrt(f.denominator))
    require(Y*Y == f)
    return X, Y


def smooth_after_four(P, a, b, p):
    x = P[0]
    for _ in range(2):
        x = (x*x-b)**2/(4*x*(x*x+a*x+b))
    return x.denominator % p == 0 or (2*reduce(x, p)+a) % p != 0


def cardinality(a, b, ell):
    require(prime(ell) and 2*b*(a*a-4*b) % ell != 0)
    sq = {i*i % ell for i in range((ell+1)//2)}
    return 1+sum(1 if z == 0 else 2*(z in sq)
                 for z in (x*(x*x+a*x+b) % ell for x in range(ell)))


def row(a, b, M, ell, points):
    """Column images in a cyclic group of order M, with M at most 49."""
    def add(P, Q):
        if P is None or Q is None:
            return Q if P is None else P
        x, y = P
        u, v = Q
        if x == u:
            if (y+v) % ell == 0:
                return None
            slope = (3*x*x+2*a*x+b)*pow(2*y, -1, ell) % ell
        else:
            slope = (v-y)*pow(u-x, -1, ell) % ell
        z = (slope*slope-a-x-u) % ell
        return z, (slope*(x-z)-y) % ell

    def multiple(P, n):
        out = None
        while n:
            if n & 1:
                out = add(out, P)
            P = add(P, P)
            n //= 2
        return out

    n, rem = divmod(cardinality(a, b, ell), M)
    require(rem == 0)
    images = [multiple(pair(P, ell), n) for P in points]
    for Q in images:
        z, table = None, {}
        for i in range(M):
            table[z] = i
            z = add(z, Q)
        if len(table) == M:
            require(z is None and all(P in table for P in images))
            return [table[P] for P in images]
    raise ArithmeticError("no cyclic coordinate")


def invert(rows, r, M):
    matrix = [row[:r]+[int(i == j) for j in range(r)] for i, row in enumerate(rows)]
    for i in range(r):
        pivot = next((j for j in range(i, r) if gcd(matrix[j][i], M) == 1), None)
        if pivot is None:
            return None
        matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
        u = pow(matrix[i][i], -1, M)
        matrix[i] = [x*u % M for x in matrix[i]]
        for j in range(r):
            if j != i:
                matrix[j] = [(x-matrix[j][i]*y) % M for x, y in zip(matrix[j], matrix[i])]
    return [line[r:] for line in matrix]


def signed_classes(rows, r, M):
    def dot(x, y):
        return sum(i*j for i, j in zip(x, y)) % M

    for chosen in combinations(rows, r):
        inverse = invert(chosen, r, M)
        if inverse:
            break
    require(inverse)
    for j in range(r, r+3):
        rhs = [line[j] for line in chosen]
        target = [dot(line, rhs) for line in inverse]
        require(all(dot(line, target) == line[j] for line in rows))
        for signs in product((-1, 1), repeat=r):
            vector = [x*y for x, y in zip(rhs, signs)]
            w = [dot(line, vector) for line in inverse]
            if all(dot(line, w) in (line[j], -line[j] % M) for line in rows):
                require(w == target or w == [-x % M for x in target])


def check(p, G, u, v, eps):
    t = Fraction(u, G), Fraction(v, G)
    alpha = t
    if G == 49:
        h, j = {51: (6, -1), 193: (6, 0), 113: (-6, 2)}[u]
        alpha = Fraction(11, 7), Fraction(h, 7)
        unit = (1, 0)
        for _ in range(abs(j)):
            unit = mul(unit, (3, 2 if j > 0 else -2))
        require(mul(mul(alpha, alpha), unit) == t)
    c = 2*G*G-u*u if eps == 1 else G*G+u*u
    a = -2*c
    b = c*c-G*G*(u*u if eps == 1 else -2*v*v)
    extra, places = ROWS[G, u, eps]
    points = [point(2*G*G, a, b)]
    for j in [1, -1]:
        y = j+eps*mul(mul(t, t), (3, 2*j))[1]
        points.append(point(2*(G*y)**2, a, b))
    basis = points[:2]
    if eps == -1:
        basis.append(point(2*(G-v)**2, a, b))
    if extra is not None:
        basis.append(point(extra, a, b))
    r = len(basis)
    require(image_bound(a, b)*image_bound(-2*a, a*a-4*b) <= 4*2**r)
    require(any(cardinality(a, b, q) % p for q in [3, 5, 7, 11, 13, 17, 19, 23, 29]
                if q != p and b*(a*a-4*b) % q))
    M = p if r == 2 else G
    if r > 2:
        require(all(smooth_after_four(P, a, b, p) for P in basis))
    signed_classes([row(a, b, M, ell, basis+points) for ell in places], r, M)
    classes = exponent_classes(p, alpha, t, eps)
    compare(classes, alpha, t, eps, G, u, v, c, points, places)
    print("G, u, sign, rank, modulus, classes", G, u, eps, r, M, len(classes))


if __name__ == "__main__":
    covered = set()
    for p in range(7, 50):
        if p % 8 not in (1, 7) or not prime(p):
            continue
        G = p*p if p == 7 else p
        for v in range(1, 3*G):
            n = G*G+2*v*v
            u = isqrt(n)
            if u*u != n or gcd(u, v) > 1:
                continue
            for eps in (1, -1):
                if u < (3 if eps == 1 else 4)*G:
                    check(p, G, u, v, eps)
                    covered.add((G, u, eps))
    require(covered == set(ROWS))
    print(len(covered), "models excluded")
