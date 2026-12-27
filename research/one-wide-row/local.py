"""Inert-prime certificates for small wide bases, described in local.md."""

from functools import cache
from itertools import product
from math import gcd, isqrt, lcm

from projected import require


SIGNS = tuple((1, *s) for s in product((1, -1), repeat=3))
MIXED = ((-1, -1, 1, 1), (-1, 1, -1, 1))
ALIGNED = ((-1, 1, -1, 1), (-1, 1, 1, -1))
EDGE_PRIMES = (7, 31, 47, 79, 71, 127, 23, 191, 239, 59, 19, 11,
               179, 199, 359, 431, 479)


def is_prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p)+1))


def fourth_power_two(p):
    return p % 8 == 1 and pow(2, (p-1)//4, p) == 1


def edge_bases(bound):
    """Mark products of eligible primes strictly below bound."""
    prime = bytearray(b"\x01")*bound
    for p in range(3, isqrt(bound-1)+1, 2):
        if prime[p]:
            prime[p*p::2*p] = bytes(1+(bound-1-p*p)//(2*p))
    allowed = bytearray(bound)
    for p in range(9, bound, 8):
        if prime[p] and fourth_power_two(p):
            allowed[p] = 1
    # Every composite has a factor no larger than sqrt(bound).
    # Process small factors in increasing order, with powers by forward scan.
    for p in range(9, isqrt(bound-1)+1, 8):
        if allowed[p] and prime[p]:
            for x in range(1, (bound-1)//p+1, 8):
                if allowed[x]:
                    allowed[p*x] = 1
    return allowed


def orientations(allowed):
    """Fix the odd real coordinate and allow conjugation."""
    top = len(allowed)-1
    for a in range(1, isqrt(top)+1, 2):
        for b in range(2, isqrt(top-a*a)+1, 2):
            if allowed[a*a+b*b] and gcd(a, b) == 1:
                yield a, b


@cache
def circle(p):
    """An explicit generator and logarithm table for the squares of norm one."""
    require(is_prime(p) and p % 4 == 3, ("inert prime", p))
    h = (p+1)//2
    for t in range(1, p):
        w = pow(1+t*t, -1, p)
        a, b = (1-t*t)*w % p, (2*t*w) % p
        a, b = (a*a-b*b) % p, (2*a*b) % p
        x, y = 1, 0
        table = {}
        while (x, y) not in table:
            table[x, y] = len(table)
            x, y = (a*x-b*y) % p, (a*y+b*x) % p
        if len(table) == h:
            require((x, y) == (1, 0), "generator failed to return")
            return table
    raise ArithmeticError("no generator")


def phase_log(alpha, p):
    a, b = alpha
    w = pow(a*a+b*b, -2, p)
    x, y = a*a-b*b, 2*a*b
    return circle(p)[(x*x-y*y)*w % p, (2*x*y*w) % p]


@cache
def offsets(p):
    """Unsigned phase indices grouped by their imaginary coordinate."""
    values = {}
    for (_, y), j in circle(p).items():
        values.setdefault(y, []).append(j)
    return values


def pairs(p, rows, o, signs):
    """Allowed (n*x, k*x) in the cyclic group written additively."""
    h, values = (p+1)//2, offsets(p)
    f, g = rows
    diag = tuple(a*b for a, b in zip(f, g))
    opposite = next(i for i in range(1, 4)
                    if f[i] == -f[0] and g[i] == -g[0])
    out = [set() for _ in range(h)]
    for a, b in product(values, repeat=2):
        c, d = (a+b) % p, (a-b) % p
        if c not in values or d not in values:
            continue
        choices = [values[s*u % p] for s, u in zip(signs, (a, b, c, d))]
        for v in product(*choices):
            nx = -diag[o]*sum(t*u for t, u in zip(diag, v)) % h
            w = list(v)
            w[o] += nx
            if any((u-w[0]) % 2 for u in w[1:]):
                continue
            t = (w[0]+w[opposite])//2
            out[nx].update((t % h, (t+h//2) % h))
    return out


def allowed_widths(p, n, rows, o, signs):
    """For each x, collect residues of k modulo the order of X."""
    h, conditions = (p+1)//2, pairs(p, rows, o, signs)
    result = []
    for x in range(h):
        d = gcd(h, x)
        m = h//d
        inv = pow(x//d, -1, m)
        classes = {(v//d)*inv % m for v in conditions[n*x % h] if v % d == 0}
        result.append((m, {k for k in classes if gcd(k, gcd(m, n)) == 1}))
    return result


def sieve(alphas, n, rows, o, signs, primes):
    possibilities = {alpha: (1, [0]) for alpha in alphas}
    for p in primes:
        table = allowed_widths(p, n, rows, o, signs)
        new = {}
        for alpha, (modulus, residues) in possibilities.items():
            m, classes = table[phase_log(alpha, p)]
            if not classes:
                continue
            if len(classes) == m:
                new[alpha] = (modulus, residues)
                continue
            joint = lcm(m, modulus)
            narrowed = [k for base in residues for k in range(base, joint, modulus)
                        if k % m in classes]
            if narrowed:
                new[alpha] = (joint, narrowed)
        possibilities = new
        if not new:
            return
    raise ArithmeticError(("residual classes", n, rows, o, signs, len(possibilities)))


def check(name, alphas, n, rows, o, primes, signs=SIGNS):
    require(bool(alphas), "nonempty list expected")
    for s in signs:
        sieve(alphas, n, rows, o, s, primes)
    print(name, "gap", n, "orientations", len(alphas), "signs", len(signs))


def main():
    allowed = edge_bases(2**23)
    require(allowed.index(1) == 73, "smallest admissible edge prime")
    require(73**4 > 2**23 and 73**2 > 625, "edge threshold")
    require(5**4 == 625 and 13**3 > 625, "corner threshold")
    small = tuple(s for s in SIGNS if s[1] == s[2] == -s[3])
    check("Mixed corner", [(1, 2)], 3, MIXED, 0, (11, 107), small)
    check("Aligned corner", [(1, 2)], 3, ALIGNED, 0, (11,), small)
    check("Aligned corner", [(1, 2), (3, 2)], 2, ALIGNED, 0, (31,))
    check("Mixed edge", list(orientations(allowed[:625])), 1,
          MIXED, 2, (7, 23, 31, 47))
    check("Aligned edge", list(orientations(allowed[:256])), 3,
          ALIGNED, 2, (7, 11, 23, 31))
    check("Aligned edge", list(orientations(allowed)), 1,
          ALIGNED, 2, EDGE_PRIMES)


if __name__ == "__main__":
    main()
