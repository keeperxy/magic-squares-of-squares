"""Finite local certificate for one balanced edge. See sieve.md.

All curve and Gaussian arithmetic is exact. python-flint is used for integer
factorization and proven primality only. Run with a single CPU.
"""
from functools import cache
from itertools import product
from math import gcd, isqrt
from sys import argv

from flint import fmpz


BOUND = 10**9
SIGNS = list(product((1, -1), repeat=3))  # s_b, s_c, s_d
ALL = (1 << len(SIGNS)) - 1
PRELIMINARY = (7, 17, 31, 47, 89)
LIMIT = 401


def prime(n):
    return bool(fmpz(n).is_prime())


def mult(z, w):
    a, b = z
    c, d = w
    return a*c - b*d, a*d + b*c


def power(z, m):
    w = (1, 0)
    for _ in range(m):
        w = mult(w, z)
    return w


def circle(l):
    """List a cyclic norm-one group in order, starting at its identity."""
    n = l - (1 if l % 4 == 1 else -1)
    for t in range(1, l):
        if (1 + t*t) % l == 0:
            continue
        r = pow(1 + t*t, -1, l)
        g = ((1 - t*t)*r % l, 2*t*r % l)
        orbit = [(1, 0)]
        while True:
            x, y = mult(orbit[-1], g)
            z = (x % l, y % l)
            if z == (1, 0):
                break
            orbit.append(z)
        if len(orbit) == n:
            return orbit
    raise ArithmeticError("no generator")


def legendre(l):
    a = [-1]*l
    a[0] = 0
    for x in range(1, l):
        a[x*x % l] = 1
    return a


def axial(a, c, d, chi, l):
    """Character of the signed outer gcd for the axis with middle a."""
    v = 0
    for f in (2*a-c-d, 2*(2*a+c-d), 2*(2*a-c+d), 2*a+c+d):
        if f % l:
            if v and v != chi[f % l]:
                return None
            v = chi[f % l]
    return v


def away(l, W, chi):
    """Masks indexed by log of U_*^2 in the group of squares and two signs."""
    N = len(W)
    ys = [[] for _ in range(l)]
    for i, (_, y) in enumerate(W):
        ys[y].append(i)
    tables = [dict() for _ in range(N)]
    for i, (ra, a) in enumerate(W):
        for j in range(i % 2, N, 2):
            rb, b = W[j]
            for k in ys[(a+b) % l]:
                if (k-i) % 2:
                    continue
                rc = W[k][0]
                for h in ys[(a-b) % l]:
                    rd = W[h][0]
                    pair = (axial(ra, rc, rd, chi, l), axial(rb, rc, rd, chi, l))
                    if None in pair:
                        continue
                    for bit, (s, t, u) in enumerate(SIGNS):
                        row = tables[(i+s*j+t*k+u*h) % N]
                        # All four forms can vanish even if the prime occurs
                        # to an even exponent in a gcd. Its class is then free.
                        for label in product(*( (0, 1, -1) if z == 0 else (z,)
                                                for z in pair )):
                            row[label] = row.get(label, 0) | (1 << bit)
    return tables


def full(l, W, chi):
    """If l divides a full block, use the leading terms on that line."""
    tables = [dict() for _ in W]
    if l % 4 != 1:
        return tables
    I = next(i for i in range(2, l) if (i*i+1) % l == 0)
    logs = {(x+I*y) % l: j for j, (x, y) in enumerate(W)}
    assert len(logs) == len(W)
    fourth = {pow(x, 4, l) for x in range(1, l)}
    for t in range(2, l-1):
        for bit, missing in enumerate(SIGNS):
            for j in range(3):
                # Full row r and the missing row agree at a and one more slot j.
                r = tuple(a if k == j else -a for k, a in enumerate(missing))
                v = tuple(x*y % l for x, y in zip(r, (t, 1+t, 1-t)))
                if v[0] not in fourth or v[1] not in fourth or chi[v[2]] != 1:
                    continue
                ratio = v[(j+1) % 3]*v[(j+2) % 3]*pow(v[j], -1, l) % l
                k = logs[ratio]
                if (k % 2 == 0) != (v[2] in fourth):
                    continue
                pair = (chi[2], 1) if r[1] == r[2] else (1, chi[2])
                for row in (tables[k], tables[-k]):
                    row[pair] = row.get(pair, 0) | (1 << bit)
    return tables


@cache
def local(l):
    orbit = circle(l)
    W = orbit[::2]
    N = len(W)
    logs = {z: i % N for i, z in enumerate(orbit)}
    chi = legendre(l)
    a, f = away(l, W, chi), full(l, W, chi)
    return N, logs, chi, a, f


def index(a, b, l, m):
    N, logs, _, _, _ = local(l)
    d = pow((a*a+b*b) % l, -1, l)
    return m*logs[((a*a-b*b)*d % l, 2*a*b*d % l)] % N


def preliminary():
    for l in PRELIMINARY:
        N, _, _, away_masks, full_masks = local(l)
        assert not any(full_masks)
        assert all(not away_masks[x] for x in range(1, N, 2))


def factors(n):
    remaining = abs(n)
    assert remaining
    for q, r in fmpz(remaining).factor():
        q, r = int(q), int(r)
        assert r > 0 and prime(q) and remaining % q**r == 0
        remaining //= q**r
        yield q
    assert remaining == 1


def levels(P, a, b, m):
    """Only square classes matter, with the sign making each 1 modulo 4."""
    t = power((a, b), 4)[0]
    primes = set(factors(t))
    if m == 3:
        primes.update(factors(4*t*t - 3*P**4))
    states = [(1, 1)]
    for q in sorted(primes):
        if q % 16 not in (1, 15):
            continue
        z = q if q % 4 == 1 else -q
        states = [p for a, b in states for p in ((a, b), (a*z, b), (a, b*z))]
    for u, v in states:
        if u % 32 == v % 32 == 1:
            yield u, v, primes


def cross(u, v, primes):
    """At a split prime in one outer gcd, the other class must be a square."""
    for q in primes:
        if q % 4 == 1:
            if u % q == 0 and pow(v, (q-1)//2, q) != 1:
                return False
            if v % q == 0 and pow(u, (q-1)//2, q) != 1:
                return False
    return True


def screen(P, a, b, m, primes):
    # Before factoring K, impose tests that need neither outer gcd.
    data = []
    for l in primes:
        if P % l == 0:
            continue
        _, _, chi, A, F = local(l)
        x = index(a, b, l, m)
        if not (A[x] or F[x]):
            return []
        data.append((l, chi, A[x], F[x]))
    out = []
    for u, v, divisors in levels(P, a, b, m):
        z = ALL
        for l, chi, A, F in data:
            pair = chi[u % l], chi[v % l]
            z &= A.get(pair, 0) | F.get(pair, 0)
            if not z:
                break
        if z and cross(u, v, divisors):
            out.append((u, v, z))
    return out


def candidates(B):
    # Positive coordinates after conjugation and negation. Include every odd
    # prime power, rejecting even powers and norms with two distinct primes.
    chars = [(l, legendre(l)) for l in PRELIMINARY]
    for b in range(8, isqrt(B)+1, 8):
        b2 = b*b
        for a in range(1, isqrt(B-b2)+1, 2):
            P = a*a + b2
            if any(c[P % l] == -1 for l, c in chars):
                continue
            if gcd(a, b) != 1 or isqrt(P)**2 == P:
                continue
            if not prime(P):
                if not fmpz(P).is_perfect_power():
                    continue
                if not any((p := int(fmpz(P).root(j)))**j == P and prime(p)
                           for j in range(3, P.bit_length()+1, 2)):
                    continue
            yield P, a, b


def main(B):
    preliminary()
    primes = [l for l in range(3, LIMIT+1, 2) if prime(l)]
    count = 0
    totals = [0, 0]
    for P, a, b in candidates(B):
        count += 1
        for j, m in enumerate((1, 3)):
            hits = screen(P, a, b, m, primes)
            if hits:
                print("survivor", P, a, b, m, hits, flush=True)
                totals[j] += 1
    print("norm limit", B, "after preliminary filters", count, "survivors", totals)
    assert totals == [0, 0]


if __name__ == "__main__":
    main(int(argv[1]) if len(argv) > 1 else BOUND)
