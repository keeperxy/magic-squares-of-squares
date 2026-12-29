"""Verify the remaining signatures for arbitrary vertex denominators.

Build variable_ell.so and run the complete C++ enumeration first.
The only external dependency is that local shared library.
"""
from collections import Counter
from ctypes import CDLL, c_int
from functools import lru_cache, reduce
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled.")

LIMIT = 100_000_000
ROWS = ((1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1))


def primes(limit):
    sieve = bytearray([1]) * (limit + 1)
    for p in range(2, limit + 1):
        if not sieve[p]:
            continue
        yield p
        for t in range(p * p, limit + 1, p):
            sieve[t] = 0


PRIMES = tuple(primes(isqrt(7 * LIMIT) + 1))


def factors(n):
    assert 0 < n <= 7 * LIMIT
    out = {}
    for p in PRIMES:
        if p * p > n:
            break
        if n % p:
            continue
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        out[p] = exponent
    if n > 1:
        out[n] = 1
    return out


def sf(n):
    return prod(p for p, e in factors(abs(n)).items() if e % 2) * (1 if n > 0 else -1)


def cube_references(limit):
    # For U = U_0^(-3), choose the sign of B_0 to recover this positive y.
    out = set()
    for u in range(1, isqrt(isqrt(limit)) + 2, 2):
        if u ** 6 > limit:
            break
        for v in range(2, isqrt(isqrt(limit)) + 2, 2):
            h = u * u + v * v
            if h ** 3 > limit:
                break
            if gcd(u, v) != 1:
                continue
            X, Y = u * (u * u - 3 * v * v), v * (3 * u * u - v * v)
            x, y = abs(X), abs(Y)
            A, B = u * u - v * v, 2 * u * v * (-1 if X * Y > 0 else 1)
            assert x * x + y * y == h ** 3
            assert (x * x - y * y, 2 * x * y) == (A ** 3 - 3 * A * B * B,
                                                     B ** 3 - 3 * B * A * A)
            a, b = sf(A + B), sf(A - B)
            d = sf(h)
            out.add((h ** 3, x, y, 3, d, 1, 1, 1, 1, 1, a, b))
            out.add((h ** 3, x, y, 0, 1, d, 1, 1, b, a, 1, 1))
    return out


def char(a, p):
    z = pow(a, (p - 1) // 2, p)
    assert z in (1, p - 1)
    return 1 if z == 1 else -1


def gmul(z, w):
    a, b = z
    x, y = w
    return a * x - b * y, a * y + b * x


def gaussian(q, H, C):
    # Cornacchia, starting at an explicit square root of -1.
    b = H * pow(C, -1, q) % q
    assert (b * b + 1) % q == 0
    a = q
    while b * b > q:
        a, b = b, a % b
    c = isqrt(q - b * b)
    assert c * c + b * b == q
    for x, y in product((b, -b), (c, -c)):
        if (x * C - y * H) % q == 0:
            assert (x * H + y * C) % q == 0
            return x, y
    raise AssertionError("missing Gaussian factor")


def bits(values):
    return sum(int(flag) << j for j, flag in enumerate(values))


def kernel(size, equations):
    # Echelon form with the lowest coefficient as pivot.
    pivots = {}
    for row in equations:
        while row:
            j = (row & -row).bit_length() - 1
            if j in pivots:
                row ^= pivots[j]
            else:
                pivots[j] = row
                break
    basis = [0]
    for j in reversed(range(size)):
        if j in pivots:
            basis = [z | (((z & pivots[j]).bit_count() & 1) << j) for z in basis]
        else:
            basis += [z | (1 << j) for z in basis]
    assert len(basis) == 1 << (size - len(pivots))
    assert all((row & z).bit_count() % 2 == 0 for row in equations for z in basis)
    return basis


@lru_cache(maxsize=2)
def candidates(n, A, B):
    K = A * A - B * B
    H, C = 3 * n * n, 4 * K
    ks = factors(abs(A + B)) | factors(abs(A - B))
    assert prod(q ** e for q, e in ks.items()) == abs(K)
    M = Counter()
    for i, j in product((-1, 1), repeat=2):
        M.update(factors(3 * n + 2 * i * A + 2 * j * B))
    assert prod(q ** e for q, e in M.items()) == H * H + C * C
    assert not set(M) & set(ks)
    generators = [(0, 1)] + [(q, 0) for q in ks] + [gaussian(q, H, C) for q in M]
    equations = []
    for q, exponent in ks.items():
        if exponent > 1:
            continue
        equations.append(bits(char(H if a == q and b == 0 else a * a + b * b, q) < 0
                              for a, b in generators))
    for j, (q, exponent) in enumerate(M.items(), 1 + len(ks)):
        if exponent % 2 == 0 and char(-2 * H, q) < 0:
            equations.append(1 << j)
            continue
        i = H * pow(C, -1, q) % q
        row = bits(char(a + i * b, q) < 0 for a, b in generators)
        equations.append(row ^ ((char(-2 * H, q) < 0) << j))
    classes = kernel(len(generators), equations)
    return {u: reduce(gmul, (z for j, z in enumerate(generators) if u >> j & 1), (1, 0))
            for u in classes}


@lru_cache(None)
def root(p):
    return next(i for i in range(1, p) if (i * i + 1) % p == 0)


def signature(values, p):
    return bits(char(t, p) < 0 for t in values)


mask_at = CDLL(str(Path(__file__).with_name('variable_ell.so').resolve())).get_mask
mask_at.argtypes = [c_int] * 7
mask_at.restype = c_int


def eliminate(row, limit=2729):
    n, x, y, j, *args = row
    d, g = args[:4], args[4:]
    A, B = x * x - y * y, 2 * x * y
    K = A * A - B * B
    assert 0 < n <= LIMIT and 0 < x and 0 < y and gcd(x, y) == 1
    assert x % 2 == 1 and y % 2 == 0 and A * A + B * B == n * n
    assert sf(n) == prod(d) and 0 <= j < 4
    assert all(t > 0 for t in d) and all(t % 4 == 1 for t in g)
    L = abs(prod(g))
    assert K % L == 0
    quotient = abs(K) // L
    if isqrt(quotient) ** 2 != quotient:
        return None, [], ('quadratic', quotient)
    left = candidates(n, A, B)
    count = len(left)
    trace = []
    if n == 98_902_481:
        # Only the two stated signatures use half-support.  Seven is
        # inert and occurs exactly once in K, so the Gaussian valuation
        # is the exponent of the rational generator 7.
        assert (x, y) == (4265, 8984) and j in (0, 3)
        assert count == 8 and K % 7 == 0 and K % 49 != 0
        axis = g[2] * g[3] if ROWS[j][1] == 1 else g[0] * g[1]
        assert axis == 1
        left = {key: (a, b) for key, (a, b) in left.items() if a % 7 or b % 7}
        assert len(left) == 4 and root(101) == 10
        assert all(char(a + 10 * b, 101) == 1 for a, b in left.values())
        p = 101
        mask = mask_at(p, j, signature(g, p), n % p, A % p, B % p, signature(d, p))
        assert mask == 10  # Both allowed bits demand the opposite character.
        return count, [(p, mask, 0)], {}
    for p in PRIMES:
        if p > limit:
            break
        if p % 4 != 1 or n * A * K % p == 0:
            continue
        mask = mask_at(p, j, signature(g, p), n % p, A % p, B % p, signature(d, p))
        assert mask in range(16) or mask in (16, 32)
        if mask >= 15:
            continue
        i = root(p)
        test = {r: (a, b) for r, (a, b) in left.items()
                if mask >> signature((a + i * b, a - i * b), p) & 1}
        if len(test) < len(left):
            trace.append((p, mask, len(test)))
            left = test
        if not left:
            break
    return count, trace, left


def verify(limit, files):
    assert 1 <= limit <= LIMIT
    references = cube_references(limit)
    rows = set()
    for path in files:
        with open(path) as stream:
            for line in stream:
                assert line.endswith('\n'), "truncated input row"
                stage, *values = line.split()
                assert stage == 'end' and len(values) == 12
                row = tuple(map(int, values))
                assert row not in rows and row[0] <= limit
                rows.add(row)
    assert rows, "missing residual signatures"
    if limit == LIMIT:
        assert len(rows) == 4270, "incomplete denominator scan"
        assert sum(isqrt(z[0]) ** 2 == z[0] for z in rows) == 10
        assert len(references) == 148 and references <= rows
        assert sum(z[0] == 98_902_481 for z in rows) == 2
    hist = Counter()
    maximum = 0
    survivors = []
    for row in sorted(rows - references):
        count, trace, left = eliminate(row)
        if left:
            survivors.append((row, left))
        hist[count] += 1
        maximum = max(maximum, *(p for p, _, _ in trace), 0)
        print(row, count, trace, flush=True)
    print('Rows', len(rows), 'cube references', len(rows & references),
          'Gaussian counts', hist, 'largest prime', maximum, 'survivors', len(survivors),
          file=sys.stderr)
    for item in survivors:
        print('survives', item, file=sys.stderr)
    assert not survivors
    if limit == LIMIT:
        assert hist == {8: 866, 16: 1712, 32: 1140, 64: 368, 128: 36}
        assert maximum == 2729


if __name__ == '__main__':
    assert len(sys.argv) >= 3
    verify(int(sys.argv[1]), sys.argv[2:])
