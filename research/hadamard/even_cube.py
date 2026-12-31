"""Both axes nonsquare at a cube vertex with an even prime-power base."""

import argparse
from itertools import product
from math import gcd, isqrt, prod
from multiprocessing import Pool
from struct import unpack

from flint import fmpz


ROWS = ((1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1))
CHOICES = (0, 1, 2, 4, 8)
ALL = (1 << 16) - 1
LIMIT = 10**10


def chi(value, p):
    return int(fmpz(value).jacobi(p))


def load():
    """Read column zero of the tables from variable_build.cpp."""
    global tables
    tables = []
    with open("variable_tables.bin", "rb") as stream:
        for l in range(3, 602, 2):
            if fmpz(l).is_prime():
                assert unpack("i", stream.read(4))[0] == l
                table = [unpack("4H56x", stream.read(64)) for _ in range(l+1)]
                tables.append((l, table))
        assert not stream.read(1) and len(tables) == 109


def parameters(limit):
    """Enumerate split p and the real and imaginary parts of a power of its generator."""
    cap = isqrt(limit)
    for x in range(1, isqrt(cap)+1, 2):
        for y in range(2, isqrt(cap-x*x)+1, 2):
            p = x*x+y*y
            if not fmpz(p).is_prime():
                continue
            u, v = x, y
            while u*u+v*v <= cap:
                yield p, u, v
                u, v = u*x-v*y, u*y+v*x


def vertex(u, v):
    """Compute U = (A+iB)/n from the cube of (u+iv)^2."""
    c, d = u*u-v*v, 2*u*v
    power = c*c+d*d
    x, y = abs(c*(c*c-3*d*d)), abs(d*(3*c*c-d*d))
    a, b, n = x*x-y*y, 2*x*y, power**3
    assert x*x+y*y == n and gcd(x, y) == 1
    e, f = c*c-d*d, 2*c*d
    factors = []
    for value in (e+f, e-f, power**2+4*e*f, power**2-4*e*f):
        for q, h in fmpz(abs(value)).factor():
            assert q.is_prime() and q % 16 in (1, 15)
            factors.append((int(q), int(h)))
    assert prod(q**h for q, h in factors) == abs((a+b)*(a-b))
    assert len({q for q, h in factors}) == len(factors)
    factors.sort(key=lambda t: (t[0] % 12 in (1, 11), t[0]))
    return power, x, y, a, b, n, factors


def masks(p, x, y, a, b, signed):
    checks = {}

    def add(l, rows):
        bits = sum(1 << j for j, q in enumerate(signed) if chi(q, l) < 0)
        old = checks.get(bits, (ALL,)*4)
        checks[bits] = tuple(u & v for u, v in zip(old, rows))

    # Each outer product is a residue for p = 1 mod 8.
    # For p = 5 mod 8 only the product of all four signs is prescribed.
    center = sum(1 << j for j in range(16)
                 if (j in (0, 3, 12, 15) if p % 8 == 1 else j.bit_count() % 2))
    add(p, (center,)*4)
    for l, table in tables:
        if p == l or (a+b) % l == 0 or (a-b) % l == 0:
            continue
        rows = table[x*pow(y, -1, l) % l if y % l else l]
        if min(rows) < ALL:
            add(l, rows)
    return checks


def vanishes(a, b, n, row, q, line, signature):
    """Test a line of zero roots at an assigned prime, allowing all root signs."""
    da, db = ((-1, 0), (1, 0), (0, -1), (0, 1))[line]
    t = 2*a*pow(n, -1, q) % q
    assert (t*t-2) % q == 0 and chi(2+t, q) == 1

    def nz(x, y, z):
        return chi(2*y+x+z, q) or chi(2*y-x-z, q)

    for flip in product((-1, 1), repeat=5):
        u, v = 1, 0
        xs, ys = [], []
        for i, k in enumerate((da, db, da+db, da-db)):
            x = flip[i]*(0, 1, t)[k+1]
            y = flip[i]*(t, flip[4], 0)[k+1]
            xs.append(x)
            ys.append(y)
            c, d = x+y, (x-y)*ROWS[row][i]
            u, v = (u*c-v*d) % q, (v*c+u*d) % q
        if (n*u-16*a) % q or (n*v-16*b) % q:
            continue
        chars = (nz(xs[2], xs[0], xs[3]), nz(ys[2], ys[0], ys[3]),
                 nz(xs[2], xs[1], ys[3]), nz(ys[2], ys[1], xs[3]))
        assert [j for j, c in enumerate(chars) if c == 0] == [line]
        if all(not c or c == (-1)**(signature >> j & 1) for j, c in enumerate(chars)):
            return True
    return False


def assigned(a, b, n, row, choices, signed):
    for value, mask in zip(signed, choices):
        if not mask:
            continue
        q = abs(value)
        signature = 0
        for other, col in zip(signed, choices):
            if chi(other, q) < 0:
                signature ^= col
        if not vanishes(a, b, n, row, q, mask.bit_length()-1, signature):
            return False
    return True


def signatures(options, checks, row):
    """Apply each test when its last contributing prime is reached."""
    if not checks.get(0, (1,)*4)[row] & 1:
        return
    groups = [[] for _ in options]
    for pattern, masks in checks.items():
        accepted = masks[row]
        if pattern and accepted != ALL:
            j = pattern.bit_length()-1
            prev = tuple(i for i in range(j) if pattern >> i & 1)
            # allowed[s] has bit h set iff s XOR h is accepted.
            allowed = tuple(sum(1 << h for h in options[j] if accepted >> (s ^ h) & 1)
                            for s in range(16))
            groups[j].append((accepted.bit_count(), prev, allowed))
    for group in groups:
        group.sort()
    initial = [sum(1 << h for h in choices) for choices in options]
    path = [0]*len(groups)

    def visit(j, used):
        if j == len(groups):
            if used & 3 and used & 12:
                yield tuple(path)
            return
        possible = initial[j]
        for _, prev, allowed in groups[j]:
            s = 0
            for i in prev:
                s ^= path[i]
            possible &= allowed[s]
            if not possible:
                return
        while possible:
            bit = possible & -possible
            possible -= bit
            h = bit.bit_length()-1
            path[j] = h
            yield from visit(j+1, used | h)

    yield from visit(0, 0)


def test(case):
    p, u, v = case
    power, x, y, a, b, n, factors = vertex(u, v)
    signed = [q if q % 4 == 1 else -q for q, h in factors]
    options = [CHOICES if q % 12 in (1, 11) else (CHOICES[1:] if h % 2 else (0,))
               for q, h in factors]
    checks = masks(p, x, y, a, b, signed)
    late = []
    for row in range(4):
        for choices in signatures(options, checks, row):
            if assigned(a, b, n, row, choices, signed):
                raise AssertionError((power, p, row, choices, signed))
            late.append((power, p, row, choices))
    return power, len(factors), late


def run(limit, jobs, trace):
    inputs = list(parameters(limit))
    with Pool(jobs, initializer=load) as pool:
        results = sorted(pool.imap_unordered(test, inputs, chunksize=4))
    assert len({power for power, _, _ in results}) == len(results) == len(inputs)
    if trace:
        for _, _, late in results:
            for record in late:
                print(*record)
    print("powers", len(inputs), "max factors", max(m for _, m, _ in results),
          "late powers", sum(bool(z) for _, _, z in results),
          "late rows", sum(len(z) for _, _, z in results), "survivors", 0)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=LIMIT)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--trace", action="store_true")
    args = parser.parse_args()
    if args.jobs < 1 or args.limit < 25:
        parser.error("Use a positive number of workers and a limit of at least 25")
    run(args.limit, args.jobs, args.trace)
