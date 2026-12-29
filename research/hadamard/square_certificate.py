"""Final half tests for square denominators n=N^2.  Requires gp and variable_ell.so."""
from collections import Counter
from functools import lru_cache, reduce
from itertools import product
from math import gcd, isqrt, prod
import json
import subprocess
import sys
import variable_certificate as base

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

LIMIT = 100_000_000


def vertex(x, y):
    X, Y = abs(x*x-y*y), 2*x*y
    return X*X-Y*Y, 2*X*Y


def cubes(limit):
    out = set()
    for u in range(1, isqrt(isqrt(limit)) + 2, 2):
        for v in range(2, isqrt(isqrt(limit)) + 2, 2):
            h = u*u+v*v
            if h**3 > limit:
                break
            if gcd(u, v) != 1:
                continue
            x, y = abs(u*(u*u-3*v*v)), abs(v*(3*u*u-v*v))
            A, B = vertex(u, v)
            if B*(B*B-3*A*A) < 0:
                B = -B
            assert x*x+y*y == h**3
            assert vertex(x, y) == (A**3-3*A*B*B, B**3-3*B*A*A)
            a, b = base.sf(A+B), base.sf(A-B)
            out.add((h**3, x, y, 3, 1, 1, a, b))
            out.add((h**3, x, y, 0, b, a, 1, 1))
    return out


def parse(stream, limit):
    rows = {}
    for line in stream:
        assert line.endswith('\n'), 'truncated scan'
        N, x, y, r, mask, m, *qs = map(int, line.split())
        assert 1 < N <= limit and x*x+y*y == N and gcd(x, y) == 1
        assert x > 0 and y > 0 and x % 2 == 1 and y % 2 == 0
        assert 0 <= r < 4 and len(set(qs)) == len(qs) == m and 1 <= m <= 15
        assert mask >= 0 and mask >> (4*m) == 0
        A, B = vertex(x, y)
        t = abs(A*A-B*B)
        g = [1]*4
        ks = {}
        for j, q in enumerate(qs):
            assert q >= 17 and q % 16 in (1, 15) and t % q == 0
            h = 0
            while t % q == 0:
                t //= q
                h += 1
            ks[q] = h
            b = (mask >> (4*j)) & 15
            assert b in (0, 1, 2, 4, 8)
            if b:
                g[b.bit_length()-1] *= q if q % 4 == 1 else -q
        assert t == 1
        row = (N, x, y, r, *g)
        assert row not in rows
        rows[row] = tuple(ks.items())
    assert rows
    return rows


def m_parts(n, A, B):
    return [3*n+2*i*A+2*j*B for i, j in product((-1, 1), repeat=2)]


def gp_factors(numbers):
    numbers = sorted(set(numbers))
    assert all(1 <= n < 6*LIMIT**2 for n in numbers)
    program = """default(nbthreads,1);
default(factor_proven,1);
fac(n)={my(m=factor(n));for(j=1,matsize(m)[1],if(!isprime(m[j,1]),error("factor")));print([Vec(m[,1]),Vec(m[,2])]);};
"""
    program += ''.join(f'fac({n});\n' for n in numbers)
    proc = subprocess.run(['gp', '-fq'], input=program, capture_output=True, text=True, check=True)
    assert not proc.stderr, proc.stderr[:1000]
    result = {}
    for n, line in zip(numbers, proc.stdout.splitlines(), strict=True):
        primes, exponents = json.loads(line)
        ps = dict(zip(primes, exponents, strict=True))
        assert all(q > 1 and e >= 1 for q, e in ps.items())
        assert prod(q**e for q, e in ps.items()) == n
        result[n] = ps
    return result


@lru_cache(maxsize=2)
def candidates(n, A, B, orders):
    K = A*A-B*B
    H, C = 3*n*n, 4*K
    ks = dict(orders)
    assert prod(q**e for q, e in ks.items()) == abs(K)
    M = Counter()
    for a in m_parts(n, A, B):
        M.update(factor_table[a])
    assert prod(q**e for q, e in M.items()) == H*H+C*C
    assert not set(M) & set(ks)
    generators = [(0, 1)] + [(q, 0) for q in ks] + [base.gaussian(q, H, C) for q in M]
    equations = []
    for q, h in orders:
        if h == 1:
            equations.append(base.bits(base.char(H if a == q and b == 0 else a*a+b*b, q) < 0
                                       for a, b in generators))
    for j, (q, h) in enumerate(M.items(), 1+len(ks)):
        if h % 2 == 0 and base.char(-2*H, q) < 0:
            equations.append(1 << j)
            continue
        i = H * pow(C, -1, q) % q
        row = base.bits(base.char(a+i*b, q) < 0 for a, b in generators)
        equations.append(row ^ ((base.char(-2*H, q) < 0) << j))
    classes = base.kernel(len(generators), equations)
    return {u: reduce(base.gmul, (z for j, z in enumerate(generators) if u >> j & 1), (1, 0))
            for u in classes}


@lru_cache(None)
def normalized_mask(p, row, sig, a, b):
    return base.mask_at(p, row, sig, 1, a, b, 0)


def eliminate(row, orders, bound):
    N, x, y, r, *g = row
    n = N*N
    A, B = vertex(x, y)
    K = A*A-B*B
    L = abs(prod(g))
    assert K % L == 0 and isqrt(abs(K)//L)**2 == abs(K)//L
    initial = candidates(n, A, B, orders)
    # Half-support prescribes the exponent when the gcd order equals
    # the K order.  For q||K this follows from L and |K| having the
    # same square class.  It also holds at every forced prime.
    axis = g[2]*g[3] if r < 2 else g[0]*g[1]
    check = wanted = 0
    for j, (q, h) in enumerate(orders, 1):
        if h == 1 or q % 12 in (5, 7):
            check |= 1 << j
            if axis % q == 0:
                wanted |= 1 << j
    left = {u: z for u, z in initial.items() if u & check == wanted}
    trace = []
    start = len(left)
    for p in base.PRIMES:
        if p > bound or not left:
            break
        if p % 4 != 1 or n*A*K % p == 0:
            continue
        sig = base.signature(g, p)
        inv = pow(n, -1, p)
        mask = normalized_mask(p, r, sig, A*inv % p, B*inv % p)
        assert mask in range(16) or mask in (16, 32)
        if mask >= 15:
            continue
        i = base.root(p)
        test = {u: (a, b) for u, (a, b) in left.items()
                if mask >> base.signature((a+i*b, a-i*b), p) & 1}
        if len(test) < len(left):
            trace.append((p, mask, len(test)))
            left = test
    return len(initial), start, trace, left


def primary(row, orders):
    _, x, y, _, a, b, c, d = row
    if (a, b) != (1, 1) and (c, d) != (1, 1):
        return False
    A, B = vertex(x, y)
    expected = [1, 1]
    for q, h in orders:
        if h % 2:
            expected[(A+B) % q != 0] *= q if q % 4 == 1 else -q
    for z, divisor in zip((A+B, A-B), expected):
        assert z % divisor == 0 and isqrt(z // divisor)**2 == z // divisor
    return sorted([a, b, c, d]) == sorted([1, 1, *expected])


def verify(limit, path, bound=5000):
    global factor_table
    assert 1 <= limit <= LIMIT and 5 <= bound <= 10000
    with open(path) as f:
        rows = parse(f, limit)
    references = cubes(limit)
    print('rows', len(rows), 'cube references', len(rows.keys() & references), file=sys.stderr)
    extra = {row for row in rows if primary(row, rows[row])}
    print('additional primary rows', len(extra), file=sys.stderr)
    assert not extra & references
    test = sorted(rows.keys() - references - extra)
    if limit == LIMIT:
        assert len(rows) == 31_338, 'incomplete scan'
        assert len(references) == 148 and references <= rows.keys()
        assert len(extra) == 12_518 and len(test) == 18_672
        assert sum(row[-4:-2] != (1, 1) and row[-2:] != (1, 1) for row in test) == 5_456
    factor_table = gp_factors(v for N, x, y, *_ in test for v in m_parts(N*N, *vertex(x, y)))
    if limit == LIMIT:
        assert len(factor_table) == 27_432
    print('M factors', len(factor_table), file=sys.stderr)
    hist, reduced = Counter(), Counter()
    maxprime = 0
    survivors = []
    for index, row in enumerate(test, 1):
        count, start, trace, left = eliminate(row, rows[row], bound)
        if left:
            survivors.append((row, left))
            print('survives', row, left, file=sys.stderr)
        hist[count] += 1
        reduced[start] += 1
        maxprime = max(maxprime, *(p for p, _, _ in trace), 0)
        print(row, count, start, trace)
        if index % 1000 == 0:
            print('tested', index, 'largest prime', maxprime, 'survivors', len(survivors),
                  file=sys.stderr)
    print('initial', hist, 'reduced', reduced, 'largest prime', maxprime,
          'survivors', len(survivors), file=sys.stderr)
    assert not survivors


if __name__ == '__main__':
    verify(int(sys.argv[1]), sys.argv[2])
