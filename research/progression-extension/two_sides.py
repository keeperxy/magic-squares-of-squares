"""Direct interpolation audit of bivariate functions in two_sides.json."""

import json
from functools import cache
from itertools import combinations_with_replacement, product
from math import gcd, isqrt
from pathlib import Path


def basis(a, b, w):
    """Use one representative per conjugate pair."""
    out = []
    for i, j, k in product([0, 1], repeat=3):
        h = j + k
        for r in range(h - a, a + 1):
            for l in range(h - b, b + 1):
                if (r + l + i) % 2 != w or (2 * r, 2 * l) < (h, h):
                    continue
                for c in range(2):
                    if (2 * r, 2 * l) != (h, h) or (i + c) % 2 == 0:
                        out.append((r, l, i, j, k, c))
    return out


def branch(m, q, L, rev):
    """Monomials in ZD, e and f at X=4T, Z=4qT^m, up to T^(L-1).

    Suppress the leading sign and possible sqrt(2) of each midpoint root.
    The caller restores those two factors.
    """
    one = [1] + [0] * (L - 1)

    def shift(a, i, k):
        return [0] * min(i, L) + [v * k for v in a[: max(0, L - i)]]

    def series(*s):
        return list(map(sum, zip(*s)))

    def conv(u, v):
        return [sum(u[i] * v[d - i] for i in range(d + 1)) for d in range(L)]

    def divide(u, v):
        out = []
        for i in range(L):
            assert v[0] == 1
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

    A = divide(
        series(one, shift(one, 1 + m, 96 * q), shift(one, 2 + 2 * m, 256 * q * q)),
        series(one, shift(one, 2, 16)),
    )
    # U = A - Z^2/U. Each iteration gains at least 2m powers of T.
    U = A
    for _ in range((L + 2 * m - 1) // (2 * m)):
        U = series(A, shift(divide(one, U), 2 * m, -16 * q * q))
    V = shift(divide(one, U), 2 * m, 16 * q * q)
    if rev:
        U, V = V, U
    C = series(one, shift(one, m + 1, -64 * q), shift(one, 2 * m + 2, 256 * q * q))
    D = [u - v for u, v in zip(U, V)]
    E = sqrt(series(C, shift(U, 2, 16), V), 2 if rev else 1)
    F = sqrt(series(C, U, shift(V, 2, 16)), 1 if rev else 2)
    return {
        (i, j, k): conv(D if i else one, conv(E if j else one, F if k else one))
        for i, j, k in product([0, 1], repeat=3)
    }


def check(data):
    p1, p2, q1, q2, x, y, a, b, w, g, vec = data
    cols = basis(a, b, w)
    assert all(len(v) == len(cols) for v in vec)
    # Each endpoint needs L coefficients and enough distinct interpolation points.
    for rev, weight in [(False, p1), (False, p2), (True, q1), (True, q2)]:
        L = g + a + (b + 1) * weight
        for q in range(1, (L - 1) // weight + 2):
            s = branch(weight, q, L, rev)
            for v in vec:
                terms = {}
                for (r, l, i, j, k, c), coeff in zip(cols, v):
                    if not coeff:
                        continue
                    h = j + k
                    if rev:
                        coeff *= x**j * y**k
                    # Restore the power of sqrt(2) before separating the coordinates.
                    e = c + (j if rev else k)
                    if e >= 2:
                        coeff *= 2
                    for sign in [1, -1]:
                        if sign == 1:
                            u, t, sg = r, l, 1
                        elif (2 * r, 2 * l) == (h, h):
                            continue
                        else:
                            u, t, sg = h - r, h - l, (-1) ** (i + c)
                        # Multiplication by X^a Z^(b+1) clears negative powers.
                        A = a - u
                        B = b + 1 - t - i
                        assert min(A, B) >= 0
                        order = A + B * weight
                        if order >= L:
                            continue
                        key = (i, j, k, e % 2, order)
                        terms[key] = (
                            terms.get(key, 0) + sg * coeff * 4**A * (4 * q) ** B
                        )
                T = [[0] * L for _ in range(2)]
                for (i, j, k, c, off), coeff in terms.items():
                    if not coeff:
                        continue
                    for idx, t in enumerate(s[i, j, k][: L - off]):
                        T[c][off + idx] += coeff * t
                assert not any(T[0]) and not any(T[1]), (data[:10], weight, q)
    costs = []
    for row in vec:
        assert all(type(z) is int for z in row)
        cost = sum(
            abs(z)
            * 6 ** (abs(r - l) + i)
            * 3 ** abs(2 * l - j - k)
            * 4 ** (j + k)
            * 2**c
            * (1 + int((2 * r, 2 * l) != (j + k, j + k)))
            for (r, l, i, j, k, c), z in zip(cols, row)
        )
        assert 0 < cost < BOUND**g
        costs.append(cost)
    for args in residues():
        vals = [evaluate(*col, *args) for col in cols]
        assert any(sum(u * v for u, v in zip(row, vals)) % 3 for row in vec)
    return len(vec), max(costs).bit_length(), g


def mul(z, w):
    a, b = z
    c, d = w
    return a * c + 2 * b * d, a * d + b * c


unit = (3, 2)
inverse = (3, -2)


def reduce_positive(a):
    """Choose the representative between 1 and (1 + sqrt(2))^2."""
    while a[1] < 0:
        a = mul(a, unit)
    while mul(a, inverse)[1] > 0:
        a = mul(a, inverse)
    return a


def split(limit):
    """Construct and check a norm-one numerator for every split prime."""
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


def finite(B, H):
    """All AB <= B and both slopes <= H, using both relative orientations."""
    gen = split(B // 7)

    @cache
    def rep(p, k):
        if k < 0:
            s, t = rep(p, -k)
            return reduce_positive((s, -t))
        if k == 1:
            return gen[p]
        return reduce_positive(mul(gen[p], rep(p, k - 1)))

    def possibilities():
        for p in gen:
            i = 1
            while p**i * 7 <= B:
                yield p**i, p, i
                i += 1

    powers = sorted(possibilities())
    pairs = choices = traces = squares = 0
    for A, p, a in powers:
        if A * A >= B:
            break
        for C, q, b in powers:
            if C <= A or p == q:
                continue
            M = A * C
            if M > B:
                break
            pairs += 1
            for sign in (-1, 1):
                t = reduce_positive(mul(rep(p, a), rep(q, sign * b)))
                us = [t[0], mul(t, inverse)[0]]
                for k in range((3 * a + 1) // 2, ((H + 1) * a) // 2 + 1):
                    if 5 * p ** (2 * k - a) <= 2 * C**4:
                        continue
                    for j in range((3 * b + 1) // 2, ((H + 1) * b) // 2 + 1):
                        if 5 * q ** (2 * j - b) <= 2 * A**4:
                            continue
                        x = p**k * q**j
                        z, y = mul(
                            reduce_positive(mul(rep(p, k), rep(q, sign * j))), (-1, 1)
                        )
                        assert z * z - 2 * y * y == -x * x and 0 < abs(z) < x
                        for u in us:
                            choices += 1
                            U, rem = divmod(2 * x * x + z * z, u)
                            if rem:
                                continue
                            traces += 1
                            # U=(2x^2+z^2)/u is the numerator over x^2/M.
                            t2 = U**2 - (x * x // M) ** 2
                            if t2 >= 0 and 2 * isqrt(t2 // 2) ** 2 == t2:
                                squares += 1
                                print("candidate", p, a, k, q, b, j, sign, u, U)
    print("finite", B, H, len(gen), pairs, choices, traces, squares)
    assert not squares


def mod(u):
    return u[0] % 3, u[1] % 3


def bar(u):
    return u[0], -u[1]


@cache
def residues():
    # The four elements of norm -1 in F_3[sqrt(2)] have both coordinates ±1.
    units = list(product([-1, 1], repeat=2))
    pts = set()
    for u, v, w in product(units, repeat=3):
        t = mul(v, (-u[0], u[1]))
        D = (0, 2 * mul(u, v)[1])
        Y = mul(mul(w, w), bar(t))
        for a, b in product([-1, 1], repeat=2):
            E = mul((0, a), bar(w))
            F = mul((0, b), bar(w))
            pts.add(tuple(map(mod, [t, Y, D, E, F])))
    return sorted(pts)


@cache
def power(u, h):
    if h == 0:
        return (1, 0)
    if h < 0:
        return mod(bar(power(u, -h)))
    return mod(mul(u, power(u, h - 1)))


@cache
def evaluate(r, l, i, j, k, c, t, Y, D, E, F):
    u = mul(power(t, r), power(Y, l))
    for bit, s in [(i, D), (j, E), (k, F), (c, (0, 1))]:
        if bit:
            u = mul(u, s)
    if (2 * r, 2 * l) == (j + k, j + k):
        assert u[1] % 3 == 0
        return u[0] % 3
    return (2 * u[0]) % 3


BOUND = 1 << 18
CUTS = [2, 4, 8, 15, 23]


def agreement():
    """Exclude k=8a when the pair primitive at p keeps its relative sign."""
    count = left = 0
    for A in range(7, 98):
        primes = [
            p
            for p in range(2, A + 1)
            if A % p == 0 and all(p % d != 0 for d in range(2, isqrt(p) + 1))
        ]
        if len(primes) != 1 or primes[0] % 8 not in (1, 7):
            continue
        seeds = [
            (a, b)
            for a in range(A + 1, 3 * A // 2 + 1)
            for b in range(1, A + 1)
            if a * a < 2 * A * A and a * a - 2 * b * b == A * A and gcd(b, A) == 1
        ]
        assert len(seeds) == 1
        a, b = seeds[0]
        D = A**15
        x, y = 1, 0
        for _ in range(15):
            x, y = x * a + 2 * y * b, x * b + y * a
        count += 1
        for k in range(-8, 9):
            U, V = x, y
            z = -2 if k < 0 else 2
            for _ in range(abs(k)):
                U, V = 3 * U + 2 * z * V, z * U + 3 * V
            assert U * U - 2 * V * V == D * D
            if not D < U < 4 * D:
                continue
            left += 1
            for N in ((U + D) // 2, (U - D) // 2):
                for L in range(1, 14):
                    B = isqrt(isqrt(N // L))
                    assert N != L * B**4 or 5 * B <= 2 * A**4, (A, B, k, L)

    print("agreement", count, left, 0)


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    intervals = [(CUTS[i], CUTS[i + 1]) for i in range(len(CUTS) - 1)]
    cases = [
        [*p, *q, x, y]
        for p, q in combinations_with_replacement(intervals, 2)
        for x, y in product([-1, 1], repeat=2)
    ]
    rows = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert [r[:6] for r in rows] == cases
    assert all(r[6] >= 1 and r[7] >= 1 and r[8] in (0, 1) and r[9] >= 1 for r in rows)
    checks = [check(row) for row in rows]
    print("series", len(rows), sum(n for n, _, _ in checks), len(residues()))
    for i in range(0, len(checks), 4):
        print(*cases[i][:4], " ".join(f"{h}/{g}" for _, h, g in checks[i : i + 4]))
    finite(BOUND, CUTS[-1])
    agreement()


if __name__ == "__main__":
    main()
