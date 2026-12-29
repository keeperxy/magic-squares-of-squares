"""Finite local certificate for the four signed outer gcd classes."""

from functools import cache
from itertools import product
from math import gcd, prod

from common_parts import BLOCKS, ROWS, certify_prime, chi, mul, power, require, signed


AUX = {
    1217: (3, 5, 11, 13, 17, 37, 149, 181),
    1249: (11, 13, 29, 37, 41, 61),
    2113: (3, 5, 11, 13, 17, 37),
    2593: (3, 5, 11, 13, 17, 37, 61, 101, 157, 181),
    3089: (3, 5, 11, 13, 17, 37, 41, 53, 101, 109, 149),
    3737: (3, 5, 11, 13, 17, 29, 43, 53, 61, 73, 89, 109, 113, 137, 157),
    4001: (3, 11, 13, 17, 19, 29, 37, 41, 53, 61, 97),
    4657: (3, 5, 11, 13, 17, 29),
    4993: (3, 5, 11, 13, 29, 37, 41, 61, 157),
    5569: (13, 37),
    5689: (3, 5, 11, 13, 17, 29, 41, 53, 61),
    5809: (3, 5, 11, 13, 17, 19, 29, 41, 53, 61, 73, 89, 97),
    6089: (3, 5, 11, 13, 17, 29, 37, 53, 61, 113),
    6649: (3, 5, 11, 13, 17, 29, 37, 53, 73, 101, 197),
    6697: (3, 11, 13, 17, 19, 29, 53),
    7529: (3, 5, 11, 13, 17, 19, 29, 37, 41, 53, 61, 73, 89, 101, 109),
    8473: (3, 5, 11, 13, 17, 29, 41, 53),
    9377: (3, 5, 11, 13, 17, 19, 29, 37, 41, 53, 59, 61, 89, 97, 101, 113, 137, 157, 173, 181, 197),
    9697: (3, 5, 13, 17, 29, 37),
}


def characters(x, y, scale, p):
    """The four lines in midpoint order +a, -a, +b, -b."""
    a, b, c, d = x
    A, B, C, D = y
    lines = ((a, c, d), (A, C, D), (b, c, D), (B, C, d))
    return tuple(scale * (chi(2*v + u + w, p) or chi(2*v - u - w, p))
                 for v, u, w in lines)


@cache
def off_center(p):
    """Index all normalized root tuples by the row and its vertex."""
    n = p - chi(-1, p)
    slots = {1: {}, -1: {}}
    for r, t in product(range(p), repeat=2):
        if (r*r + t*t) % p != 1:
            continue
        h = power((r, t), n//2)[0] % p
        require(h in (1, p-1))
        slots[1 if h == 1 else -1].setdefault(2*r*t % p, []).append((r, t))

    result = {}
    for h, roots in slots.items():
        for a, b in product(roots, repeat=2):
            c, d = (a+b) % p, (a-b) % p
            if c not in roots or d not in roots:
                continue
            for z in product(roots[a], roots[b], roots[c], roots[d]):
                values = characters([r+t for r, t in z], [r-t for r, t in z], h, p)
                for row in ROWS:
                    u = (1, 0)
                    for (r, t), s in zip(z, row):
                        u = mul(u, (r, s*t))
                    key = (row, u[0] % p, u[1] % p)
                    result.setdefault(key, set()).add(values)
    return result


@cache
def at_center(p, i):
    """Index all full rows other than the tested direction at a split prime."""
    result = {}
    roots = {}
    for x in range(1, p):
        roots.setdefault(x*x % p, []).append(x)
    for b in roots:
        for B, C, D in product(roots[b], roots.get((1+b) % p, ()),
                               roots.get((1-b) % p, ())):
            x = (1, B, C, D)
            for direction, sign in product(ROWS, (1, -1)):
                m = tuple(sign*s for s in direction)
                y = tuple(-i*s*v % p for s, v in zip(m, x))
                z = tuple((1-i*s)*v % p for s, v in zip(m, x))
                for row in ROWS:
                    if row == direction:
                        continue
                    u = prod(pow(w, -s*r, p) for w, s, r in zip(z, m, row)) % p
                    for scale in (1, -1):
                        result.setdefault((row, u), set()).add(characters(x, y, scale, p))
    return result


def signatures(p, block):
    b, x, y, factors = block
    certify_prime(p)
    require(p > 2 and b % p and p not in factors)
    r, t = (v * pow(b, -4, p) % p for v in power((x, y), 8))
    allowed = {row: off_center(p).get((row, r, t), set()).copy() for row in ROWS}
    if p % 4 == 1:
        i = next(i for i in range(1, p) if (i*i+1) % p == 0)
        for row in ROWS:
            allowed[row].update(at_center(p, i).get((row, (r+i*t) % p), ()))
    return allowed


def candidates(factors):
    """Assign each prime to one line or to no line."""
    values = [(1, 1, 1, 1)]
    for q in factors:
        h = signed(q)
        placed = [v[:j] + (v[j]*h,) + v[j+1:] for v in values for j in range(4)]
        values.extend(placed)
    require(len(values) == 5**len(factors))
    return [v for v in values if abs(v[0]*v[1]) > 1 and abs(v[2]*v[3]) > 1]


def verify(block):
    b, x, y, factors = block
    require(x*x + y*y == b and x % 2 and gcd(x, y) == 1)
    require(prod(factors) == abs(power((x, y), 16)[0]))
    require(len(factors) == len(set(factors)))
    for q in factors:
        certify_prime(q)
    initial = candidates(factors)
    left = {row: initial for row in ROWS}
    # Each component is a product of a subset of the signed prime factors.
    products = [1]
    for q in factors:
        products += [v*signed(q) for v in products]
    for p in AUX[b]:
        allowed = signatures(p, block)
        symbol = {v: chi(v, p) for v in products}
        if (b, p) == (7529, 53):
            # A center prime supplies a pattern missed off the center.
            pattern = characters((1, 19, 16, 8), (23, 13, 3, 28), 1, p)
            require(pattern == (-1, 1, 1, 1))
            require(pattern in at_center(p, 23)[ROWS[0], 16])
            ordinary = off_center(p)[ROWS[0], 13, 37]
            require(pattern not in ordinary and pattern in allowed[ROWS[0]])
            require(sum(tuple(symbol[g] for g in v) in ordinary
                        for v in left[ROWS[0]]) == 128)
        for row in ROWS:
            left[row] = [(a, b0, c, d) for a, b0, c, d in left[row]
                         if (symbol[a], symbol[b0], symbol[c], symbol[d]) in allowed[row]]
        if (b, p) == (7529, 53):
            require(len(left[ROWS[0]]) == 192)
        if b == 1217:
            print(p, [len(left[row]) for row in ROWS])
    require(not any(left.values()))
    print(f"B = {b}: excluded {len(initial)} assignments in each of four directions")


if __name__ == "__main__":
    require(len(BLOCKS) == len(AUX) == 19 and {b[0] for b in BLOCKS} == AUX.keys())
    for block in BLOCKS:
        verify(block)
