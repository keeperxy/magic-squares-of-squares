"""Exact local calculations for the nineteen Hadamard blocks below 10000."""

from functools import cache
from itertools import product
from math import gcd, prod


# B, x, y, and the complete factorization of |Re(x+i y)^16|.
BLOCKS = (
    (1217, 31, 16, (257, 1151, 1206017, 3081673031039)),
    (1249, 15, 32, (191, 7352355649, 3142099616639)),
    (2113, 33, 32, (127, 25759, 112129, 1217407, 863016799)),
    (2593, 17, 48, (223, 673, 14783, 397648961, 1551237313)),
    (3089, 55, 8, (97, 127, 1889, 500376287, 480189194207)),
    (4001, 49, 40, (9281, 11681, 48479, 805279, 646815199)),
    (4657, 39, 56, (449, 3617, 7039, 34337, 537019107966721)),
    (4993, 63, 32, (223, 62303, 10526911, 866690158621439)),
    (5569, 63, 40, (766515029282881, 1123734188274239)),
    (5689, 75, 8, (193, 5441, 271687583201, 496411301663)),
    (6089, 67, 40, (31, 127, 449, 1021778623, 718875770170081)),
    (7529, 77, 40, (31, 127, 191, 193, 1471, 9857, 386047, 2378132959)),
    (9377, 79, 56, (31, 191, 383, 1151, 69151, 303007, 458207, 2156417)),
    (9697, 81, 56, (607, 11743, 842151683167, 12607140416417)),
    (3737, 59, 16, (31, 607, 1153, 1697, 16033, 225697, 130642207)),
    (5809, 25, 72, (31, 191, 1217, 11393, 241537, 1169249, 33162817)),
    (6649, 75, 32, (31, 607, 42017, 69877921, 68152211686529)),
    (6697, 51, 64, (1279, 2081, 5279, 201121, 326777912717279)),
    (8473, 27, 88, (223, 9311, 245407, 754547777, 3509315743)),
)
ROWS = ((1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1))
AUX = (5, 11, 13, 17, 19, 41, 43, 73, 89)


def require(condition):
    if not condition:
        raise ArithmeticError("certificate failure")


@cache
def certify_prime(q):
    """Factor q-1 by trial division and exhibit an element of order q-1."""
    require(q >= 2)
    if q == 2:
        return
    n, d = q - 1, 2
    factors = []
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    require(any(pow(a, q - 1, q) == 1 and
                all(pow(a, (q - 1) // p, q) != 1 for p in factors)
                for a in range(2, 200)))


def chi(a, q):
    return (pow(a, (q - 1) // 2, q) + 1) % q - 1


def mul(z, w):
    x, y = z
    a, b = w
    return x * a - y * b, x * b + y * a


def power(z, n):
    if n == 0:
        return 1, 0
    w = power(z, n // 2)
    w = mul(w, w)
    return mul(w, z) if n % 2 else w


def check_auxiliary(q):
    certify_prime(q)
    if q % 4 == 1:
        powers = {pow(t, 4 if q % 8 == 1 else 2, q) for t in range(1, q)}
        require(not any((1+t) % q in powers and (1-t) % q in powers for t in powers))


@cache
def signs(q):
    """Map (row, T_s) to the possible characters of the signed outer product."""
    check_auxiliary(q)
    classes = {}
    order = q - chi(-1, q)
    for r, t in product(range(q), repeat=2):
        if (r*r + t*t) % q != 1:
            continue
        j = 2*r*t % q
        h = power((r, t), order // 2)[0] % q
        classes.setdefault(h, {}).setdefault(j, set()).add(((r*r-t*t) % q, j))
    result = {}
    half = pow(2, -1, q)
    for slots in classes.values():
        for a, b in product(slots, repeat=2):
            c, d = (a+b) % q, (a-b) % q
            if c not in slots or d not in slots:
                continue
            for z in product(slots[a], slots[b], slots[c], slots[d]):
                for row in ROWS:
                    va, vb, vc, vd = ((r, t*s) for (r, t), s in zip(z, row))
                    x = mul(va, vb)
                    y = mul(vc, vd)
                    ts = tuple(v % q for v in mul(x, y))
                    if ts[0] == 0:
                        continue
                    v = chi(x[0] + half*y[1], q) or chi(x[0] - half*y[1], q)
                    require(v != 0)
                    result.setdefault((row, ts), set()).add(v)
    return result


def signed(q):
    return q if q % 4 == 1 else -q


def check_block(b, x, y, factors):
    require(x*x+y*y == b and y % 8 == 0 and gcd(x, y) == 1)
    k = power((x, y), 16)[0]
    for q in factors:
        certify_prime(q)
    require(prod(factors) == abs(k) and len(factors) == len(set(factors)))
    forced = prod(q for q in factors if chi(3, q) == -1)
    free = [signed(q) for q in factors if chi(3, q) == 1]
    choices = {k // prod(t) for t in product(*[(1, q) for q in free])}
    for row in ROWS:
        left = choices.copy()
        for q in AUX:
            require((k*b) % q != 0)
            ts = tuple(v * pow(b, -8, q) % q for v in power((x, y), 16))
            allowed = signs(q).get((row, ts), set())
            left = {l for l in left if chi(l, q) in allowed}
        require(left == {k})
    print(f"B = {b}, forced part = {forced}, signed outer product = {k}")
    return forced, k


def check_1249():
    p = 1249
    certify_prime(p)
    factors = next(f for b, x, y, f in BLOCKS if b == p)
    require(all(chi(q, p) == 1 for q in factors))
    fourth = {pow(x, 4, p) for x in range(1, p)}
    eighth = {pow(x, 8, p) for x in range(1, p)}
    require({2, -1 % p} <= fourth)
    require(all(x in fourth for x in range(p) if x*x % p == p-1))
    roots = {}
    for x in range(1, p):
        roots.setdefault(x*x % p, set()).add(x)

    def possible(t):
        return any(chi(2+r+s, p) == 1
                   for r in roots[(1+t) % p] for s in roots[(1-t) % p])

    slopes = [t for t in fourth if (1+t) % p in fourth and (1-t) % p in fourth
              and t*(1-t*t) % p in eighth]
    require(len(slopes) == 18)
    require(not any(possible(t) and possible(pow(t, -1, p)) for t in slopes))
    print("B = 1249 excluded by the two outer progressions.")


if __name__ == "__main__":
    parts = [check_block(*row) for row in BLOCKS]
    require(len(parts) == 19 and len(set(k for d, k in parts)) == 19)
    require(len(set(d for d, k in parts)) == 18)
    check_1249()
