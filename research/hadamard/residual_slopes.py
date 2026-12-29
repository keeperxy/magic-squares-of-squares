"""Outer gcd assignments and center slope tests for the six prime blocks."""

from functools import cache
from itertools import product
from math import prod

from common_parts import BLOCKS, ROWS, certify_prime, chi, power, require, signed
from outer_classes import characters, signatures, verify as verify_nonsquare_axes


EXTRA = {
    1217: (13, 193, 37, 17, 3),
    2113: (109, 89, 17, 293, 373, 457),
    2593: (61, 89, 17, 37, 193),
    3089: (13, 89, 17, 53, 109, 149),
    4993: (13, 193, 37, 53, 3),
    7529: (17, 113, 53, 173, 181, 421, 229, 257, 433, 449, 3, 101),
}


def residual(block):
    """Retain one square axis. Both axes may initially be square."""
    p, x, y, factors = block
    values = set()
    for labels in product(range(3), repeat=len(factors)):
        pair = tuple(prod(signed(q) for q, j in zip(factors, labels) if j == i)
                     for i in (0, 1))
        values.update((pair + (1, 1), (1, 1) + pair))
    require(len(values) == 2*3**len(factors) - 1)
    left = {row: values for row in ROWS}
    for q in EXTRA[p]:
        allowed = signatures(q, block)
        symbol = {v: chi(v, q) for v in {t for g in values for t in g}}
        for row in ROWS:
            left[row] = {g for g in left[row] if tuple(symbol[t] for t in g) in allowed[row]}
    a, b = power((x, y), 8)
    for row in ROWS:
        sa, sb, sc, sd = row
        expected = set()
        k, l = sa + sc + sd, sb + sc - sd
        if abs(k) == 1:
            expected.add((a + k*b, a - k*b, 1, 1))
        if abs(l) == 1:
            expected.add((1, 1, a + l*b, a - l*b))
        require(left[row] == expected)
    return left


def slopes(block, left):
    """Include the character of the common root used to set the first ratio to 1."""
    p, x, y, _ = block
    certify_prime(p)
    i = -x * pow(y, -1, p) % p
    require(p % 8 == 1 and (i*i + 1) % p == 0)
    roots = {}
    for z in range(1, p):
        roots.setdefault(z*z % p, []).append(z)
    fourth = {z*z % p for z in roots}
    eighth = {z*z % p for z in fourth}
    ts = {t for t in fourth if (1+t) % p in fourth and (1-t) % p in fourth
          and t*(1-t*t) % p in eighth}
    result = {}
    for row in ROWS:
        for g in left[row]:
            required = tuple(chi(v, p) for v in g)
            found = set()
            for t in ts:
                for b, c, d in product(roots[t], roots[(1+t) % p], roots[(1-t) % p]):
                    u = (1, b, c, d)
                    v = tuple(-i*s*w % p for s, w in zip(row, u))
                    if characters(u, v, chi(1-i, p), p) == required:
                        found.add(t)
            if required in result:
                require(found == result[required])
            result[required] = found
    return ts, result


def verify(block):
    verify_nonsquare_axes(block)
    left = residual(block)
    ts, result = slopes(block, left)
    p = block[0]
    print(f"p = {p}, tuples per row: {tuple(map(len, left.values()))}, initial slopes: {len(ts)}")
    for signature, values in sorted(result.items()):
        print(f"  {signature}: {sorted(values)}")
    return set.union(*result.values())


@cache
def slopes_for_prime(p):
    """Verify the complete certificate for p and return the union over all rows."""
    require(p in EXTRA)
    block, = (b for b in BLOCKS if b[0] == p)
    return frozenset(verify(block))


if __name__ == "__main__":
    for p in EXTRA:
        slopes_for_prime(p)
