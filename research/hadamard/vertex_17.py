"""Finite checks for the exceptional signed vertex. Standard library only."""
from fractions import Fraction
from functools import cache
from itertools import combinations, product

from common_parts import require


# Gaussian arithmetic. Local enumeration uses integer coordinates.
ZERO, ONE, I = (0, 0), (1, 0), (0, 1)
RAM, INERT = (1, 1), (3, 0)
PRIMES = ((1, 4), (1, -4), (2, -1), (2, 1), INERT, RAM)
EVEN = (ZERO, (87, 9), (119, 17))
ODD = (ZERO, (-9, 87), (-17, 119))


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c - b*d, a*d + b*c


def prod(values):
    z = ONE
    for v in values:
        z = mul(z, v)
    return z


def conj(x):
    return x[0], -x[1]


def norm(x):
    return x[0]**2 + x[1]**2


def divrem(x, y):
    a, b = mul(x, conj(y))
    q = a // norm(y), b // norm(y)
    return q, sub(x, mul(y, q))


def remove(x, p):
    require(x != ZERO)
    v = 0
    while True:
        q, r = divrem(x, p)
        if r != ZERO:
            return v, x
        x, v = q, v + 1


@cache
def square_class(x, p):
    v, u = remove(x, p)
    if p == RAM:
        h = prod([RAM]*5)
        symbol = min(divrem(w, h)[1] for w in (u, sub(ZERO, u)))
    elif p == INERT:
        symbol = norm(u) % 3
    else:
        q = norm(p)
        residue = u[0] - u[1]*p[0]*pow(p[1], -1, q)
        symbol = pow(residue, (q-1)//2, q)
    return v % 2, symbol


def units(p, k):
    if p == INERT:
        digits = list(product(range(3), repeat=2))
    else:
        digits = [(a, 0) for a in range(norm(p))]
    for coeffs in product(digits, repeat=k):
        if coeffs[0] == ZERO:
            continue
        z = ZERO
        for c in reversed(coeffs):
            z = add(mul(p, z), c)
        yield z


def local_images(p, roots):
    def classes(row):
        return tuple(square_class(x, p) for x in row)

    allowed = {classes((ONE, ONE, ONE))}
    for j, r in enumerate(roots):
        row = [sub(r, t) for t in roots]
        row[j] = prod(x for x in row if x != ZERO)
        allowed.add(classes(row))

    k = 5 if p == RAM else 1
    bound = max(remove(sub(r, s), p)[0] for r, s in combinations(roots, 2))
    for j in range(1-k, bound+k):
        den = prod([p]*max(0, -j))
        num = prod([p]*max(0, j))
        for r in roots if j >= 0 else (ZERO,):
            for u in units(p, k):
                # X = r + num*u/den. Clear denominators by den squared.
                row = [mul(den, add(mul(den, sub(r, t)), mul(num, u)))
                       for t in roots]
                if ZERO in row:
                    continue
                if square_class(prod(row), p) == square_class(ONE, p):
                    allowed.add(classes(row))
    return allowed


def rank_bound(roots, counts):
    for r, s in combinations(roots, 2):
        z = sub(r, s)
        for p in PRIMES:
            z = remove(z, p)[1]
        require(norm(z) == 1)
    basis = (I,) + PRIMES
    classes = [prod(g for bit, g in zip(mask, basis) if bit)
               for mask in product((0, 1), repeat=len(basis))]
    pairs = list(product(classes, repeat=2))
    for p, count in zip(PRIMES, counts):
        allowed = local_images(p, roots)
        pairs = [(x, y) for x, y in pairs
                 if tuple(square_class(z, p) for z in (x, y, mul(x, y)))
                 in allowed]
        print(p, len(allowed), len(pairs))
        require(len(allowed) == (16 if p == RAM else 4) and len(pairs) == count)


def reduce_pair(x, p):
    return (x[0] % p, x[1] % p) if p else x


def divide(x, y, p=0):
    a, b = mul(x, conj(y))
    if p:
        z = pow(norm(y), -1, p)
        return a*z % p, b*z % p
    return Fraction(a, norm(y)), Fraction(b, norm(y))


def cubic(x, roots):
    return prod(sub(x, r) for r in roots)


def plus(P, Q, roots, p=0):
    if P is None or Q is None:
        return Q if P is None else P
    x, y = P
    u, v = Q
    if x == u and reduce_pair(add(y, v), p) == ZERO:
        return None
    if P == Q:
        slope = ZERO
        for r, s in combinations(roots, 2):
            slope = add(slope, mul(sub(x, r), sub(x, s)))
        slope = divide(slope, add(y, y), p)
    else:
        slope = divide(sub(y, v), sub(x, u), p)
    X = sub(add(mul(slope, slope), add(*roots[1:])), add(x, u))
    Y = sub(mul(slope, sub(x, X)), y)
    require(reduce_pair(sub(mul(Y, Y), cubic(X, roots)), p) == ZERO)
    return reduce_pair(X, p), reduce_pair(Y, p)


def residue(v, mod):
    return v.numerator * pow(v.denominator, -1, mod) % mod


def candidates(p):
    squares = {j*j % p for j in range(p)}
    xs = [x for x in sorted(squares) if 17*(1+x*x) % p in squares
          and 17*(25*x*x-6*x+1) % p in squares]
    if 17 % p in squares:
        xs.append(None)  # m divisible by p
    return xs


def check_eleven():
    require(candidates(11) == [3])
    P = (Fraction(425, 4), 0), (Fraction(425, 8), Fraction(-425, 2))
    require(mul(P[1], P[1]) == cubic(P[0], EVEN))
    Q = P
    for _ in range(4):
        Q = plus(plus(Q, Q, EVEN), P, EVEN)
    X, Y = Q  # 31P
    require(any(v.denominator % 11 == 0 for v in X))
    t = divide(sub(ZERO, X), Y)
    require(tuple(residue(v, 121) for v in t) == (55, 66))
    print("x mod 11", candidates(11), "parameter of 31P mod 121", (55, 66))


def check_odd(p, order):
    def times(j, point):
        result = None
        for _ in range(j):
            result = plus(result, point, ODD, p)
        return result

    # Work in F_p[i] at inert primes. Collect every possible ordinate.
    field = list(product(range(p), repeat=2))
    ys = {}
    for y in field:
        ys.setdefault(reduce_pair(mul(y, y), p), []).append(y)

    def ordinates(X):
        return ys.get(reduce_pair(cubic(X, ODD), p), [])

    require(1 + sum(len(ordinates(X)) for X in field) == order)
    if p == 11:
        return
    U, V = (24, 6), (240, -450)
    require(mul(V, V) == cubic(U, ODD))
    point = reduce_pair(U, p), reduce_pair(V, p)
    factor = order // 13
    base = times(factor, point)
    require(base is not None and times(13, base) is None)
    allowed = set()
    for x in candidates(p):
        if x is None:
            images = {None}
        else:
            X = reduce_pair(mul((100, 25), (x, 1)), p)
            images = {times(factor, (X, y)) for y in ordinates(X)}
        js = {j for j in range(13) if times(j, base) in images}
        print(p, x, sorted(js))
        allowed.update(js)
    return allowed


if __name__ == "__main__":
    rank_bound(EVEN, (4096, 1024, 256, 128, 32, 8))
    rank_bound(ODD, (4096, 1024, 256, 64, 16, 8))
    check_eleven()
    check_odd(11, 124)
    js7 = check_odd(7, 52)
    js19 = check_odd(19, 364)
    require(js7 == {2, 3, 10, 11} and js19 == {0, 4, 5, 8, 9})
    require(js7.isdisjoint(js19))
