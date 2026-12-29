"""Finite descent and mod-nine checks for the vertex of denominator class five.

All arithmetic uses a+b*sqrt(2) as the integer pair (a,b).
No third-party packages are needed.
"""

from functools import cache
from itertools import combinations, product


ZERO, ONE, R = (0, 0), (1, 0), (0, 1)
UNITS = ((-1, 0), (1, 1))
PRIMES = (R, (5, 0), (3, 1))
C = (25, -15)
ROOTS = ((30, -25), (-30, 25), C)
POINT = ((-18, 15), (-240, 172))


def require(condition):
    if not condition:
        raise ArithmeticError("vertex five verification failed")


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def sub(z, w):
    return z[0]-w[0], z[1]-w[1]


def mul(z, w):
    a, b = z
    c, d = w
    return a*c+2*b*d, a*d+b*c


def norm(z):
    return z[0]*z[0]-2*z[1]*z[1]


def conj(z):
    return z[0], -z[1]


def prod(items):
    ans = ONE
    for z in items:
        ans = mul(ans, z)
    return ans


def remove(z, p):
    require(z != ZERO)
    q = norm(p)
    j = 0
    while True:
        a, b = mul(z, conj(p))
        if a % q or b % q:
            return j, z
        z = a//q, b//q
        j += 1


@cache
def square_class(z, p):
    if p in (-1, 1):
        a, b = z[0], p*z[1]
        if a*a > 2*b*b:
            return 1 if a > 0 else -1
        return 1 if b > 0 else -1
    v, (a, b) = remove(z, p)
    if p == R:
        # Modulo R^5 = 4 sqrt(2), odd unit squares are 1 and 3+2R.
        symbol = min((a % 8, b % 4), ((3*a+4*b) % 8, (2*a+3*b) % 4))
    else:
        require(p == (5, 0))
        symbol = pow(a*a-2*b*b, 2, 5)
    return v % 2, symbol


def local_images(p):
    """Enumerate local descent images by nearest-root distances."""
    def cls(row):
        return tuple(square_class(x, p) for x in row)

    images = {cls((ONE, ONE, ONE))}
    for j, e in enumerate(ROOTS):
        row = [sub(e, u) for u in ROOTS]
        row[j] = prod(x for x in row if x != ZERO)
        images.add(cls(row))
    if p in (-1, 1):
        return images
    if p == R:
        k = 5
        units = list(product(range(1, 8, 2), range(4)))
    else:
        require(p == (5, 0))
        k = 1
        units = [z for z in product(range(5), repeat=2) if z != ZERO]
    bound = max(remove(sub(e, u), p)[0] for e, u in combinations(ROOTS, 2))
    for j in range(1-k, bound+k):
        den = prod([p]*max(0, -j))
        num = prod([p]*max(0, j))
        for e, u in product(ROOTS if j >= 0 else (ZERO,), units):
            # Clear denominators in X-root by den squared.
            row = [mul(den, add(mul(den, sub(e, t)), mul(num, u))) for t in ROOTS]
            if ZERO not in row and square_class(prod(row), p) == square_class(ONE, p):
                images.add(cls(row))
    return images


def rank_bound():
    for e, t in combinations(ROOTS, 2):
        u = sub(e, t)
        for p in PRIMES:
            u = remove(u, p)[1]
        require(abs(norm(u)) == 1)
    gens = UNITS+PRIMES
    classes = [prod(z for z, b in zip(gens, bits) if b)
               for bits in product(range(2), repeat=len(gens))]
    pairs = list(product(classes, repeat=2))
    for p, local_size, count in ((1, 2, 512), (-1, 2, 256), (R, 16, 16), ((5, 0), 4, 8)):
        images = local_images(p)
        pairs = [(u, v) for u, v in pairs
                 if tuple(square_class(z, p) for z in (u, v, mul(u, v))) in images]
        require(len(images) == local_size and len(pairs) == count)
        print("place", p, "local images", len(images), "remaining", len(pairs))
    require(len(pairs) == 8)


def mod9(z):
    return z[0] % 9, z[1] % 9


def div9(z, w):
    a, b = mul(z, conj(w))
    d = pow(norm(w), -1, 9)
    return mod9((a*d, b*d))


def check_three():
    x, y = POINT
    require(ROOTS == (mul(C, (0, -1)), mul(C, R), C))
    require(mul(y, y) == prod(sub(x, e) for e in ROOTS))
    slope_num = ZERO
    for e, t in combinations(ROOTS, 2):
        slope_num = add(slope_num, mul(sub(x, e), sub(x, t)))
    slope = div9(slope_num, add(y, y))
    X = mod9(add(C, sub(mul(slope, slope), add(x, x))))
    Y = mod9(sub(mul(slope, sub(x, X)), y))
    require((mod9(x), mod9(y)) == ((0, 6), (3, 1)))
    require((X, Y) == ((6, 6), (6, 2)))
    require(div9(sub(x, X), add(y, y)) == (0, 3))
    print("2P modulo 9", (X, Y), "formal parameter of 3P modulo 9", (0, 3))


if __name__ == "__main__":
    rank_bound()
    check_three()
