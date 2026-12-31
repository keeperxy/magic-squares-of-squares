"""Simultaneous exponent classes for odd diagonal valuations."""
from functools import lru_cache
from collections import Counter
from math import gcd, prod
from verify import generators
from rotations import prime, require

STEPS = (2, 3, 5, 2, 7, 3, 3, 2, 11, 13)
PLACES = [q for q in range(3, 2850, 2) if prime(q) and
          80*prod(STEPS) % (q-(1 if q % 8 in (1, 7) else -1)) == 0]


@lru_cache(None)
def local(q):
    """The norm-one labels and allowed pairs of labels for t and W."""
    roots = {i*i % q: i for i in range(q)}
    group = {(s*roots[c] % q, b) for b in range(q) for s in (1, -1)
             if (c := (1+2*b*b) % q) in roots}
    for a, b in sorted(group):
        x, y = 1, 0
        index, cycle = {}, []
        while (x, y) not in index:
            index[x, y] = index[-x % q, -y % q] = len(cycle)
            cycle.append((x, y))
            x, y = (a*x+2*b*y) % q, (a*y+b*x) % q
        if index.keys() == group:
            break
    require(index.keys() == group)
    d, c = len(cycle), index[3 % q, 2]
    V = [bytearray(d) for _ in range(d)]
    by = [[] for _ in range(q)]
    values = [(x+2*y)**2 % q for x, y in cycle]
    for j, z in enumerate(values):
        by[z].append(j)
    h = (q+1)//2
    for i, I in enumerate(values):
        for b, B in enumerate(values):
            J = (I+1-B) % q
            if by[J] and (I+B)*h % q in roots and (I+J)*h % q in roots:
                for j in by[J]:
                    V[(i-b) % d][(i-j) % d] = 1
    # Also allow the common pole above q when q is the other grid prime.
    if 2 in roots:
        for r in (roots[2], -roots[2]):
            values = [(x-r*y)**2 % q for x, y in cycle]
            for i, B in enumerate(values):
                J = (1-B) % q
                if (1+B)*h % q in roots and (1+J)*h % q in roots:
                    for j, z in enumerate(values):
                        if z == J:
                            V[i][j] = 1
    return index, d, c, V


@lru_cache(None)
def buckets(r, u, v):
    """Partition the r^4 lift bits by their two linear increments."""
    shifts = [(u*i+v*j) % r for i in range(r) for j in range(r)]
    masks = [[0]*r for _ in range(r)]
    for a, x in enumerate(shifts):
        for b, y in enumerate(shifts):
            masks[x][y] |= 1 << (a*r*r+b)
    return masks


@lru_cache(100000)
def mask(q, r, u, v, x, y):
    _, d, _, V = local(q)
    B = buckets(r, u, v)
    return sum(B[i][j] for i in range(r) for j in range(r)
               if V[(x+i*(d//r)) % d][(y+j*(d//r)) % d])


def proof(p, a, b):
    m, rows = 1, [(0, 0, 0, 0)]
    for r in STEPS:
        new = [(*w, (1 << (r**4))-1) for w in rows]
        for q in PLACES:
            if q == p:
                continue
            index, d, c, _ = local(q)
            z = pow(p, -1, q)
            h = index[a*z % q, b*z % q]
            period = d//gcd(d, 2*h, c)
            if m % period == 0 or m*r % period:
                continue
            require(d % r == 0)
            u, v = (m*2*h % d)//(d//r), (m*c % d)//(d//r)
            new = [(i, j, k, l, y) for i, j, k, l, w in new
                   if (y := w & mask(q, r, u, v, ((2*i+1)*h+j*c) % d,
                                     ((2*k+1)*h+l*c) % d))]
            if not new:
                return m*r
        rows = []
        for i, j, k, l, w in new:
            while w:
                t, z = divmod((w & -w).bit_length()-1, r*r)
                rows.append((i+m*(t//r), j+m*(t % r), k+m*(z//r), l+m*(z % r)))
                w &= w-1
        m *= r
        if m == 6:
            def rev(i, j):
                return m-1-i, -j % m
            rows = [(i, j, k, l) for i, j, k, l in rows
                    if (i, j) <= min((k, l), rev(i, j), rev(k, l))]
    raise ArithmeticError(p)


if __name__ == "__main__":
    counts = Counter()
    for p, (a, b) in sorted(generators(100_001).items()):
        if p % 8 == 1:
            modulus = 0 if pow(p, 8, 17) == 16 else proof(p, a, b)
            counts[modulus] += 1
    require(sum(counts.values()) == 2384)
    print("Final modulus and number excluded", sorted(counts.items()))
