"""Small-value exclusion for the two linear forms at a full block."""

from functools import cache
from itertools import product
from math import isqrt, prod

C = 50000
B = 960**2
WHEEL = (5, 13, 17, 97, 73, 41)


def eligible(p):
    """Auxiliary primes which cannot divide the center root."""
    if any(p % d == 0 for d in range(2, isqrt(p)+1)):
        return False
    if p % 4 == 3:
        return True
    powers = {pow(t, 4 if p % 8 == 1 else 2, p) for t in range(1, p)}
    return not any((1+t) % p in powers and (1-t) % p in powers for t in powers)


@cache
def images(p):
    def mul(a, b):
        x, y = a
        u, v = b
        return (x*u-y*v) % p, (x*v+y*u) % p

    units = [(x, y) for x, y in product(range(p), repeat=2) if (x*x+y*y) % p == 1]
    squares = {mul(a, a) for a in units}
    fourths = {mul(a, a) for a in squares}
    eighths = {mul(a, a) for a in fourths}
    result = set()
    for group in (fourths, squares-fourths):
        by_arg = {a: [] for a in range(p)}
        for x, a in group:
            by_arg[a].append(x)
        for (x, a), (y, b) in product(group, repeat=2):
            c, d = (a+b) % p, (a-b) % p
            for z, t in product(by_arg[c], by_arg[d]):
                if mul(mul((x, a), (y, b)), mul((z, c), (t, d))) in eighths:
                    result.add((x, y, z, t, (x, a) in fourths))
    return result


def allowed(p, r):
    """All allowed pairs modulo p including the square scaling."""
    return {((2*x-r*(z+t))*c*c % p, (2*y-r*(z-t))*c*c % p)
            for x, y, z, t, fourth in images(p) for c in range(1, (p+1)//2)
            if p % 4 == 3 or (pow(c, (p-1)//2, p) == 1) == fourth}


def sieve(r):
    primes = [p for p in range(3, 212, 2) if eligible(p)]
    allowed_pairs = {p: allowed(p, r) for p in primes}
    outside = sorted(set(primes)-set(WHEEL), key=lambda p: len(allowed_pairs[p])*10000//p**2)
    # Group admissible m modulo p by l-(1-r)m modulo p.
    groups = []
    step = 64
    for p in WHEEL:
        choices = [[] for _ in range(p)]
        for l, m in allowed_pairs[p]:
            choices[(l-(1-r)*m) % p].append(m)
        groups.append((p, step, pow(step, -1, p), choices))
        step *= p
    limit = 4*C*C
    assert step == 64*prod(WHEEL) > 2*limit
    bound = (4 if r == 1 else 10)*C*C//B
    count = 0
    survivors = 0
    for k in range(-bound, bound+1):
        if k == 0:
            continue
        value = B*k
        residues = [2]
        for p, modulus, inverse, choices in groups:
            residues = [a + modulus*((b-a)*inverse % p)
                        for a in residues for b in choices[value % p]]
        for a in residues:
            m = a if a < limit else a-step
            l = value+(1-r)*m
            if abs(m) >= limit or abs(l) >= limit:
                continue
            count += 1
            if all((l % p, m % p) in allowed_pairs[p] for p in outside):
                survivors += 1
    print(r, len(primes), bound*2, count, survivors, flush=True)
    assert survivors == 0


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    sieve(1)
    sieve(-1)
