"""Shared arithmetic for the mixed-line certificates."""

from fractions import Fraction
from functools import cache, lru_cache
from itertools import product
from math import gcd, isqrt


def mul(z, w):
    a, b = z
    c, d = w
    return a * c + 2 * b * d, a * d + b * c


unit = (3, 2)
inverse = (3, -2)


def reduce_positive(a):
    while a[1] < 0:
        a = mul(a, unit)
    while mul(a, inverse)[1] > 0:
        a = mul(a, inverse)
    return a


def split(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[:2] = bytes(2)
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = 0
    primes = {p for p in range(limit + 1) if sieve[p] and p % 8 in (1, 7)}
    result = {}
    for r in range(1, isqrt(2 * limit) + 1, 2):
        for s in range(1, isqrt(limit) + 1):
            p = abs(r * r - 2 * s * s)
            if p not in primes or p in result:
                continue
            u, v = reduce_positive((r * r + 2 * s * s, 2 * r * s))
            assert (
                u * u - 2 * v * v == p * p
                and p < u < 3 * p
                and v > 0
                and gcd(u, p) == 1
            )
            result[p] = u, v
    assert primes == result.keys()
    return result


def bar(t):
    return t[0], -t[1]


@cache
def points(theta, prime):
    assert prime in (3, 5)
    el = range(prime)
    units = [
        (a, b) for a, b in product(el, repeat=2) if (a * a - 2 * b * b + 1) % prime == 0
    ]
    out = set()
    for u, v, w in product(units, repeat=3):
        a, b, c = u[0] ** 2, v[0] ** 2, w[0] ** 2
        if (a + c - 1 - b) % prime:
            continue
        t = mul(v, (-u[0], u[1]))
        W = mul(u, v)
        Z = mul(t, bar(mul(w, w)))
        H = mul(Z, W if theta == 1 else bar(W))
        if not theta:
            H, W = bar(Z), (2 * W[0], 0)
        for x, y in product(el, repeat=2):
            if (x * x - 2 * (a + b)) % prime or (y * y - 2 * (b + c)) % prime:
                continue
            e = mul((0, x), bar(v))
            f = mul((0, y), bar(w))
            out.add(tuple((r % prime, l % prime) for r, l in (t, H, W, e, f)))
    return sorted(out)


@cache
def power(t, k, p):
    if not k:
        return (1, 0)
    if k < 0:
        return power(bar(t), -k, p)
    a, b = mul(t, power(t, k - 1, p))
    return (a % p, b % p)


@cache
def values(theta, col, p):
    r, l, i, j, k, c = col
    out = []
    paired = (r, l, i) != (
        (j + k - r, -k - l, j + theta * k - i)
        if theta
        else (j + k - r, k - l, 1 - i if j else i)
    )
    for t, H, W, E, F in points(theta, p):
        u = mul(mul(power(t, r, p), power(H, l, p)), power(W, i, p))
        for bit, s in [(j, E), (k, F), (c, (0, 1))]:
            if bit:
                u = mul(u, s)
        if paired:
            scalar = 2 * u[0]
        else:
            assert u[1] % p == 0
            scalar = u[0]
        for x, y in product([-1, 1], repeat=2):
            out.append(
                scalar * x ** ((r + i + (0 if theta else l)) % 2) * y ** (c + k) % p
            )
    return tuple(out)


def nonzero(theta, rows, prime):
    assert points(theta, prime)
    bad = set(range(4 * len(points(theta, prime))))
    for row in rows:
        terms = [(values(theta, tuple(col), prime), z) for *col, z in row]
        bad = {i for i in bad if not sum(v[i] * z for v, z in terms) % prime}
    assert not bad


@cache
def branch(mx, mz, v, L, rev):
    one = [1] + [0] * (L - 1)
    x, z = (4 * v, 4) if mx >= mz else (4, 4 * v)

    def shift(a, i, k):
        return [0] * min(i, L) + [q * k for q in a[: max(0, L - i)]]

    def series(*s):
        return list(map(sum, zip(*s)))

    def conv(u, v):
        return [sum(u[i] * v[d - i] for i in range(d + 1)) for d in range(L)]

    def divide(u, v):
        assert v[0] == 1
        out = []
        for i in range(L):
            out.append(u[i] - sum(v[j] * out[i - j] for j in range(1, i + 1)))
        return out

    def sqrt(u, scale):
        assert u[0] == scale
        t = [1]
        for i in range(1, L):
            a = u[i] - scale * sum(t[j] * t[i - j] for j in range(1, i))
            assert a % (2 * scale) == 0
            t.append(a // (2 * scale))
        return t

    m = mx + mz
    A = divide(
        series(one, shift(one, m, -6 * x * z), shift(one, 2 * m, (x * z) ** 2)),
        series(one, shift(one, 2 * mx, -x * x)),
    )
    U = A
    for _ in range((L + 2 * mz - 1) // (2 * mz)):
        U = series(A, shift(divide(one, U), 2 * mz, z * z))
    V = shift(divide(one, U), 2 * mz, z * z)
    C = series(one, shift(one, m, -4 * x * z), shift(one, 2 * m, (x * z) ** 2))
    u, w = ([-a for a in V], [-a for a in U]) if rev else (U, V)
    B = series(u, w)
    D = series(B, shift(B, 2 * mx, x * x), shift(one, m, -4 * x * z))
    E = sqrt(conv(D, w) if rev else divide(D, u), 1)
    F = sqrt(series(C, u, shift(w, 2 * mx, x * x)), 1 if rev else 2)

    @cache
    def upower(i):
        if not i:
            return one
        if i > 0:
            return conv(U, upower(i - 1))
        return divide(upower(i + 1), U)

    @cache
    def piece(i, j, k):
        t = upower(i)
        if j:
            t = conv(t, E)
        if k:
            t = conv(t, F)
        return t

    @cache
    def dpart(k):
        return conv(B, piece(0, 0, k))

    return x, z, piece, dpart


def twin(theta, r, l, i, j, k, c):
    return j + k - r, -k - l, j + theta * k - i, j, k, c


def pair(theta, col):
    yield col, 1
    other = twin(theta, *col)
    if other != col:
        yield other, (-1) ** col[-1]
    else:
        assert col[-1] == 0


@cache
def cost_agreement(theta, col):
    r, l, i, j, k, c = col
    R, S = Fraction(3147, 1000), Fraction(2415, 1000)
    base = Fraction(3465, 1000) ** (j + k) * Fraction(1415, 1000) ** c
    u = R ** (abs(i - r + (theta - 1) * l) + abs(2 * l + k))
    u *= S ** abs(r + i + (theta + 1) * l - j)
    if twin(theta, *col) != col:
        u += (-1) ** c / u
    v = base * u
    return (v.numerator + v.denominator - 1) // v.denominator


def expanded(theta, row, rev):
    for *col, coeff in row:
        for (r, l, i, j, k, c), sign in pair(theta, tuple(col)):
            h = i + theta * l
            t = c + (0 if rev else k)
            z = j - i - (1 + theta) * l if rev else i - (1 - theta) * l
            a = sign * coeff * (1 << (t // 2))
            if rev and h % 2:
                a = -a
            yield r, z, -h if rev else h, j, k, t % 2, a


def order_check(theta, rows, rev, mx, mz, n):
    terms = [list(expanded(theta, row, rev)) for row in rows]
    if all(-r * mx - z * mz >= n for row in terms for r, z, *_ in row):
        return
    a = max(r for row in terms for r, *_ in row)
    b = max(z for row in terms for _, z, *_ in row)
    L = n + a * mx + b * mz
    for v in range(1, (L - 1) // max(mx, mz) + 2):
        x, z, piece, _ = branch(mx, mz, v, L, rev)
        for row in terms:
            total = [[0] * L for _ in range(2)]
            for r, l, i, j, k, c, coeff in row:
                off = (a - r) * mx + (b - l) * mz
                if off >= L:
                    continue
                coeff *= x ** (a - r) * z ** (b - l)
                for t, u in enumerate(piece(i, j, k)[: L - off]):
                    total[c][off + t] += coeff * u
            assert not any(total[0]) and not any(total[1]), (theta, rev, mx, mz, v)


def root(n, k):
    lo, hi = 0, n + 1
    while lo + 1 < hi:
        m = (lo + hi) // 2
        if m**k <= n:
            lo = m
        else:
            hi = m
    return lo


def limits(N, hp, hq):
    a = min(N // 17, root(5 * N**hq // 2, hq + 4))
    b = min(N // 7, root(3 * N**hp, hp + 2))
    q = isqrt(b) if hq == 2 else b
    return a, b, max(a, q)


def finite_changes(cells):
    gen = split(max(limits(N, hp, hq)[2] for lp, hp, lq, hq, N in cells))
    shifts = ((17, -12), inverse, (1, 0), unit)

    @lru_cache(maxsize=32768)
    def rep(p, k):
        if k == 1:
            return gen[p]
        return reduce_positive(mul(gen[p], rep(p, k - 1)))

    def powers(limit, lo, hi, diagonal):
        for p in gen:
            if p > limit or (diagonal and p % 8 != 1):
                continue
            d = 1
            while p**d <= limit:
                first = max(d + 1, ((lo + 1) * d + 1) // 2)
                last = ((hi + 1) * d) // 2
                if first <= last:
                    yield p**d, p, d, first, last
                d += 1

    def trace(p, k, diagonal):
        c = p**k
        for d in shifts:
            u, v = mul(rep(p, k), d)
            if u < (4 if diagonal else 3) * c:
                yield v if diagonal else u

    totals = [0] * 3
    for lp, hp, lq, hq, N in cells:
        max_a, max_b, _ = limits(N, hp, hq)
        ps = sorted(powers(max_a, lp, hp, False))
        qs = sorted(powers(max_b, lq, hq, True))
        pairs = active = both = 0
        for A, p, g, k0, k1 in ps:
            if not qs or A * qs[0][0] > N:
                break
            candidate = []
            for B, q, h, j0, j1 in qs:
                M = A * B
                if M > N or B**2 >= 3 * p ** (2 * k1 - g):
                    break
                if p == q or 2 * A**4 >= 5 * q ** (2 * j1 - h):
                    continue
                pairs += 1
                if not candidate:
                    candidate = [
                        (k, u)
                        for k in range(k0, k1 + 1)
                        for u in trace(p, 2 * k - g, False)
                    ]
                good = {k for k, u in candidate if u % (B * B) == 0}
                if not good:
                    continue
                active += 1
                js = [
                    j
                    for j in range(j0, j1 + 1)
                    if any(v % (A * A) == 0 for v in trace(q, 2 * j - h, True))
                ]
                if not js:
                    continue
                both += 1
        counts = [pairs, active, both]
        totals = [a + b for a, b in zip(counts, totals)]
        print("cell", lp, hp, lq, hq, N, *counts)
    print("finite", len(gen), *totals)
    assert not totals[-1]
