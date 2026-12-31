"""Verify the finite congruence exclusion for agreement of the two sides."""

from math import gcd, isqrt

LIMIT = 2**22
CAP = 10**28


def split_primes():
    flags = bytearray([1]) * LIMIT
    flags[0] = flags[1] = 0
    for r in range(2, isqrt(LIMIT - 1) + 1):
        if flags[r]:
            flags[r * r :: r] = bytes((LIMIT - 1 - r * r) // r + 1)
    return [p for p in range(LIMIT) if flags[p] and p % 8 in (1, 7)]


def representations(bound):
    """Yield A, c, v with c^2 - 2v^2 = A^2 and A < c < 3A."""
    for r in range(1, isqrt(2 * bound) + 1, 2):
        for s in range(1, isqrt(bound) + 1):
            c = r * r + 2 * s * s
            A = abs(r * r - 2 * s * s)
            if A < bound and c < 3 * A and gcd(r, s) == 1:
                yield A, c, 2 * r * s


def traces():
    primes = split_primes()
    powers = {}
    for p in primes:
        A, g = p, 1
        while A < LIMIT:
            powers[A] = p, g
            A *= p
            g += 1

    divisors = {}
    for q in primes:
        if q * q >= LIMIT:
            break
        if q % 8 == 1:
            for c in range(q * q, 3 * LIMIT, 2 * q * q):
                divisors.setdefault(c, []).append(q)

    for A, c, v in representations(LIMIT):
        if c not in divisors or A not in powers:
            continue
        p, g = powers[A]
        for q in divisors[c]:
            if p == q:
                continue
            e = 2
            while c % q ** (e + 1) == 0:
                e += 1
            if e % 2 or q**e >= A:
                continue
            assert c * c - 2 * v * v == A * A and gcd(c, A) == 1
            yield A, p, g, q, e // 2, c, v


def separate(a, b, y, modulus):
    """Exclude a*j+b*t = y modulo modulus with |j|, |t| <= CAP."""
    d = gcd(a, b, modulus)
    if y % d:
        return
    a, b, y, modulus = a // d, b // d, y // d, modulus // d
    if gcd(b, modulus) != 1:
        a, b = b, a
    inv = pow(b, -1, modulus)
    alpha = a * inv % modulus
    target = y * inv % modulus

    # A short integer combination of the two coefficients suffices.
    R, r = modulus, alpha
    T, t = 0, 1
    while r * r > modulus:
        quotient = R // r
        R, r = r, R - quotient * r
        T, t = t, T - quotient * t
    assert (alpha * t - r) % modulus == 0
    z = t * target % modulus
    assert min(z, modulus - z) > CAP * (r + abs(t))


def exclude(row, generators):
    A, p, g, q, _h, c, v = row
    m = 1
    while p**m < 2**224:
        m += 1
    assert m + 1 <= 40 * g
    P = p**m
    modulus = P * P

    # The chosen place sends c+v*sqrt(2) to zero modulo p.
    root = -c * pow(v, -1, p) % p
    assert (root * root - 2) % p == 0
    digits = 1
    while digits < 2 * m:
        root = (root * root + 2) * pow(2 * root, -1, modulus) % modulus
        digits *= 2
    assert (root * root - 2) % modulus == 0
    u = A * pow(c - v * root, -1, modulus) % modulus
    U, V = generators[q]
    assert q < U < 3 * q and U * U - 2 * V * V == q * q and gcd(U, q) == 1
    pi = (U + V * root) * pow(q, -1, modulus) % modulus
    eta = (3 + 2 * root) % modulus

    def lift(z):
        y = pow(z, (p - 1) * (P // p), modulus)
        assert y % P == 1
        return (y - 1) // P

    separate(lift(pi * pi), lift(eta * eta), lift(1 + u * u), P)


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    generators = {q: (u, v) for q, u, v in representations(isqrt(LIMIT) + 1)}
    rows = list(traces())
    assert len(rows) == len(set(rows)) == 2859
    for row in rows:
        exclude(row, generators)
    print("traces", len(rows), "side primes", len({row[1] for row in rows}))
    print("all congruences excluded")


if __name__ == "__main__":
    main()
