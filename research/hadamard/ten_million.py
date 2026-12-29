"""Outer characters and a single rational half for every block below ten million."""

from argparse import ArgumentParser
from itertools import product
from math import gcd, isqrt, prod

from block_1217 import norm
from common_parts import chi, power, require
from halving_7529 import half_images
from million import factor_numbers, scan
from outer_classes import signatures
from signed_blocks import classes


# Auxiliary primes for all surviving rows and assignments at the given norm.
WITNESSES = {
    142561: (157, 193, 317, 349),
    277841: (61, 97, 101, 149, 269, 353),
    456913: (17, 61, 73, 89, 229),
    1628161: (89, 157),
    1827593: (17, 61, 89, 97, 101),
    1893601: (13, 269, 293),
    2007913: (13, 89, 173, 241),
    2127689: (89, 173, 181, 193, 229, 257),
    2301473: (13, 89),
    2583769: (37, 41, 61, 353),
    2855161: (173, 181, 241),
    3302081: (13, 89, 349, 373),
    3360769: (29, 173, 197, 229, 241, 353),
    3771913: (13, 89, 157, 317),
    4122977: (17, 29, 53, 293, 881),
    4610857: (13, 73, 89, 137),
    4884673: (617,),
    4909937: (13, 53, 97, 137, 277, 281, 349),
    5975833: (109, 193, 229, 241, 269, 397),
    6264673: (13, 61, 89, 97, 137),
    6402233: (89, 149),
    6486497: (37, 53, 61, 229, 557),
    6889873: (41, 61, 101, 269),
    6981841: (13, 37, 193),
    6989921: (13, 29, 149, 353),
    7024081: (109, 181, 193, 569, 677),
    7503721: (89, 101, 181, 269),
    7577873: (13, 29, 89, 173),
    7617697: (97, 149, 173, 557, 569),
    7739009: (37, 73, 109, 241, 349),
    7862089: (89, 101, 257),
    7948033: (29, 61, 89, 137),
    8116049: (13, 61, 173),
    8233129: (41, 53, 149, 509),
    8996257: (61, 89, 97),
    9971761: (37, 89, 97, 137),
}


def gaussian(q, h, c):
    """Produce a Gaussian prime of norm q dividing h+i*c."""
    a, b = q, h*pow(c, -1, q) % q
    require(b*b % q == q-1)
    while b*b > q:
        a, b = b, a % b
    d = isqrt(q-b*b)
    require(b*b+d*d == q)
    if (b*c-d*h) % q:
        d = -d
    require((b*c-d*h) % q == 0)
    return b, d


def candidates(n, a, b):
    """All allowed Gaussian square classes for the half, with odd norms."""
    k = a*a-b*b
    h, c = 3*n*n, 4*k
    require(a*a+b*b == n*n and gcd(h, c) == 1)
    numbers = [abs(a+b), abs(a-b)]
    numbers.extend(3*n+2*s*a+2*t*b for s, t in product((1, -1), repeat=2))
    require(prod(numbers[:2]) == abs(k) and prod(numbers[2:]) == h*h+c*c)
    parts = factor_numbers(numbers)
    primes = {q for part in parts for q, _ in part}
    ks = tuple(q for part in parts[:2] for q, _ in part)
    split = tuple(gaussian(q, h, c) for part in parts[2:] for q, e in part for _ in range(e))
    values, _ = classes(n, h, c, ks, split, prove=lambda q: require(q in primes))
    return {z for z in values if norm(z) % 2}


def exclude(block, cases, witnesses, direct=0):
    size, x, y = block
    n = size**4
    a, b = power((x, y), 8)
    k = a*a-b*b
    values = candidates(n, a, b)
    require(values)
    removed = 0
    for row, gcds in cases:
        # The mixed class is trivial, so the sum with the mark is a double.
        quotient, rem = divmod(abs(k), abs(prod(gcds)))
        require(rem == 0 and isqrt(quotient)**2 == quotient)
        if direct:
            # Some assignments already fail the outer characters.
            require(k % direct and size % direct)
            target = tuple(chi(z, direct) for z in gcds)
            if target not in signatures(direct, (*block, ()))[row]:
                removed += 1
                continue
        left = values.copy()
        for q in witnesses:
            data = half_images(q, row, (n, a, b), gcds, 1)
            if data is None:  # The auxiliary prime might divide the center.
                continue
            i, allowed = data
            left = {(u, v) for u, v in left if (chi(u+i*v, q), chi(u-i*v, q)) in allowed[1]}
            if not left:
                break
        require(not left)
    return len(values), removed


def verify(jobs):
    remaining = scan(jobs, 10**7, (179286, (979, 3888), (36, 132)))
    require(tuple(b for b, _, _ in remaining) == tuple(WITNESSES))
    for block, cases in remaining.items():
        size = block[0]
        direct = 617 if size == 4884673 else 0
        count, removed = exclude(block, cases, WITNESSES[size], direct)
        require(removed == (len(cases) if direct else 0))
        print(size, len(cases), "assignments excluded,", count, "initial classes")
    print("All blocks below ten million excluded on two nonsquare axes.")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--jobs", type=int, default=1, help="parallel worker count")
    verify(parser.parse_args().jobs)
