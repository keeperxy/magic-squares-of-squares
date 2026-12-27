"""Finite part of the proof in two-prime-hourglass.md. Standard Python 3."""

from math import gcd, isqrt

MAX_RATIO = 16
SIEVE_PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
    67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137,
)
SMALL_MODULUS = 64 * 9 * 5 * 7 * 11
SQUARES = {x * x % SMALL_MODULUS for x in range(SMALL_MODULUS)}


def gauss_power(x, y, exponent):
    """Return real and imaginary parts of (x + i y)^exponent."""
    u, v = 1, 0
    while exponent:
        if exponent & 1:
            u, v = u * x - v * y, u * y + v * x
        exponent >>= 1
        if exponent:
            x, y = x * x - y * y, 2 * x * y
    return u, v


def discriminants(x, y, k, s):
    """Clear the square denominator. Return cosine +/-, then sine +/-."""
    norm = x * x + y * y
    base = norm ** (4 * k)
    scale = norm ** (2 * (k - s))
    big = gauss_power(x, y, 4 * k)
    small = gauss_power(x, y, 4 * s)
    for u, v in zip(big, small):
        yield base + 4 * u * (u + scale * v)
        yield base + 4 * u * (u - scale * v)


def check_point(x, y, k, s):
    for index, n in enumerate(discriminants(x, y, k, s)):
        if n >= 0 and n % SMALL_MODULUS in SQUARES and isqrt(n) ** 2 == n:
            raise ArithmeticError(
                f"Square found for {x=}, {y=}, {k=}, {s=}, {index=}, {n=}"
            )


def masks(limit, t, index):
    """For each odd sieve prime, the mask for row y has bit x if allowed."""
    width = isqrt(limit) + 1
    for p in SIEVE_PRIMES:
        residues = {j * j % p for j in range(p)}
        slopes = [j for j in range(p)
                  if tuple(discriminants(j, 1, t, t - 1))[index] % p in residues]
        if len(slopes) == p:
            continue
        # The multiplier copies one p-bit block to cover all x < width.
        copies = (width + p - 1) // p
        repeat = ((1 << (copies * p)) - 1) // ((1 << p) - 1)
        # When p divides y use no restriction. Otherwise x/y must be allowed.
        rows = [(1 << width) - 1]
        for y in range(1, p):
            block = sum(1 << (j * y % p) for j in slopes)
            rows.append(block * repeat)
        yield p, rows


def check_disk(limit, k, s):
    """Check all primitive opposite-parity x > y > 0 of norm <= limit."""
    if limit < 1_000_000:
        for y in range(1, isqrt(limit // 2) + 1):
            for x in range(y + 1, isqrt(limit - y * y) + 1, 2):
                if gcd(x, y) == 1:
                    check_point(x, y, k, s)
        return

    # Only k = s + 1 has a large disk. Sieve each of the four cases.
    if s != k - 1:
        raise ValueError("Unexpected disk for the unequal remainder case")
    even_bits = ((1 << (2 * (isqrt(limit) // 2 + 1))) - 1) // 3
    for index in range(4):
        filters = list(masks(limit, k, index))
        for y in range(1, isqrt(limit // 2) + 1):
            upper = isqrt(limit - y * y)
            if upper <= y:
                continue
            bits = ((1 << (upper + 1)) - (1 << (y + 1)))
            bits &= even_bits if y % 2 else even_bits << 1
            for p, rows in filters:
                bits &= rows[y % p]
                if not bits:
                    break
            while bits:
                x = bits.bit_length() - 1
                bits ^= 1 << x
                if gcd(x, y) == 1:
                    check_point(x, y, k, s)
        del filters


def floor_root(n, j):
    lo, hi = 1, n + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** j <= n:
            lo = mid
        else:
            hi = mid
    return lo


def main():
    for t in range(2, MAX_RATIO + 1):
        # t + v_2(t!) = 2t - popcount(t).
        b = 1 << (2 * t - t.bit_count())
        # k = t d. Absorb d into the base Gaussian integer.
        check_disk(8 * b, t, t - 1)
        count = 0
        if t >= 3:
            f = 1
            while 5 ** (2 * f) <= 7 * b:
                h = 0
                while 5 ** h <= 8 * b:
                    limit = floor_root(7 * b, 2 * f)
                    if h:
                        limit = min(limit, floor_root(8 * b, h))
                    d = 2 * f + h
                    for r in sorted({f, f + h}):
                        k = (t - 1) * d + r
                        check_disk(limit, k, k - d)
                        count += 1
                    h += 1
                f += 1
        print(f"t={t}, exact-ratio norm <= {8*b}, other disks={count}, no square",
              flush=True)


if __name__ == "__main__":
    main()
