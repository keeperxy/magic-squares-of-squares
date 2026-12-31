"""Verify the finite congruence exclusion for one sign change on two partial sides."""

from math import gcd, isqrt

LIMIT = 2**23


def split_primes():
    flags = bytearray([1]) * LIMIT
    flags[0] = flags[1] = 0
    for r in range(2, isqrt(LIMIT - 1) + 1):
        if flags[r]:
            flags[r * r :: r] = bytes((LIMIT - 1 - r * r) // r + 1)
    return [p for p in range(LIMIT) if flags[p] and p % 8 in (1, 7)]


def representations(bound, factor):
    """Primitive solutions of c^2 - 2w^2 = A^2 with A < bound and c < factor*A."""
    top = (factor + 1) * bound
    for r in range(1, isqrt(top // 2) + 1, 2):
        for s in range(1, isqrt(top // 4) + 1):
            c = r * r + 2 * s * s
            A = abs(r * r - 2 * s * s)
            if A < bound and c < factor * A and gcd(r, s) == 1:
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

    other = [q for q in primes if 2 * q**4 < 5 * LIMIT]
    for A, c, w in representations(LIMIT, 4):
        if A not in powers:
            continue
        p, g = powers[A]
        for q in other:
            if 2 * q**4 >= 5 * A:
                break
            if w % (q * q) or q == p:
                continue
            e = 2
            while w % q ** (e + 1) == 0:
                e += 1
            if e % 2 or 2 * q ** (2 * e) >= 5 * A:
                continue
            assert c * c - 2 * w * w == A * A and gcd(c, A) == 1
            yield A, p, g, q, e // 2, c, w


def separate(a, b, y, modulus, cap):
    """Exclude a*j+b*t = y modulo modulus with |j|, |t| <= cap."""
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
    assert min(z, modulus - z) > cap * (r + abs(t))


def exclude(row, generator, m, cap):
    A, p, _, q, _, c, w = row
    P = p**m
    modulus = P * P

    # The chosen place sends c+w*sqrt(2) to zero modulo p.
    root = -c * pow(w, -1, p) % p
    assert (root * root - 2) % p == 0
    digits = 1
    while digits < 2 * m:
        root = (root * root + 2) * pow(2 * root, -1, modulus) % modulus
        digits *= 2
    assert (root * root - 2) % modulus == 0
    u = A * pow(c - w * root, -1, modulus) % modulus
    U, V = generator
    assert q < U < 3 * q and U * U - 2 * V * V == q * q and gcd(U, q) == 1
    pi = (U + V * root) * pow(q, -1, modulus) % modulus
    eta = (3 + 2 * root) % modulus

    def lift(z):
        y = pow(z, (p - 1) * (P // p), modulus)
        assert y % P == 1
        return (y - 1) // P

    separate(lift(pi * pi), lift(eta * eta), lift(1 - u * u), P, cap)


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    generators = {q: (c, w) for q, c, w in representations(68, 3)}
    rows = list(traces())
    assert len(rows) == len(set(rows)) == 37706
    assert len({row[1] for row in rows}) == 36717
    for row in rows:
        _, p, g, q, h, _, _ = row
        assert q <= 67
        # The long congruence applies when 2k >= m+1.
        m = 1
        while p**m < 2**240:
            m += 1
        exclude(row, generators[q], m, 10**29)

        # Otherwise a much smaller exponent bound suffices.
        k0 = (3 * g + 1) // 2
        while 8 * p ** (2 * k0) <= q ** (7 * h):
            k0 += 1
        exclude(row, generators[q], 2 * k0 - 1, 480)
    print("traces", len(rows), "first primes", len({row[1] for row in rows}))
    print("both congruences excluded for every trace")


if __name__ == "__main__":
    main()
