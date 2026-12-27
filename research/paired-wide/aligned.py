"""Bounds in the aligned proof. AI-generated and unrefereed, 2026-12-27."""

from fractions import Fraction
from functools import lru_cache
from math import comb, gcd, isqrt, lcm

EDGE = (73 * 89) ** 2
CORNER = 205


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def base_bounds():
    split = [p for p in range(5, 90, 4)
             if all(p % i for i in range(2, isqrt(p) + 1))]
    fourth = [p for p in split if pow(2, (p - 1) // 4, p) == 1]
    require(fourth == [73, 89], fourth)
    pairs = [(p, q) for p in split for q in split
             if p < q and p * q < CORNER and (p % 8 == 1 or q % 8 == 1)]
    require(pairs == [(5, 17)] and pow(5, 8, 17) == 16, pairs)


def direct():
    """Unmultiplied approximations for the small indices."""
    for n in [6, 8, 10, *range(5, 100, 2)]:
        j = (n - 1) // 4
        coeff = [Fraction((-1) ** k * comb(2 * k, k), 4 ** k)
                 for k in range(j + 1)]
        scale = lcm(*(x.denominator for x in coeff))
        size = 2 * sum(map(abs, coeff))
        if n % 2:
            if n % 4 == 1:
                size -= abs(coeff[-1])
            root = 1 + isqrt(11 * n // 9)
            require(scale * (root + size) < EDGE ** 2, n)
        else:
            root = 1 + isqrt(n // 2 + 1)
            require(2 * scale * (root + size) < CORNER, n)


@lru_cache(maxsize=1024)
def half_binomial(a, k):
    """Return 4^k binom(a/2,k)."""
    b = 1
    for j in range(k):
        b, rem = divmod(b * (2 * a - 4 * j), j + 1)
        require(not rem, (a, k, j))
    return b


@lru_cache(maxsize=1024)
def sizes(ell, J):
    """Scaled coefficients of A, B and D, with their common gcd removed."""
    r = 2 * ell
    h = ell - 1
    # Common scale 4^(J+h). The two negative binomial signs cancel.
    raw = [4 ** (J - j) * half_binomial(2 * r - 1, j) *
           comb(J - j + h, h) * half_binomial(2 * (J + j - ell) - 1, h)
           for j in range(J + 1)]
    sizes = []
    for nu in range(3):
        A, BD = [], []
        for reverse in (False, True):
            series = []
            for j, a in enumerate(raw):
                x = r - 1 - 2 * j if reverse else 2 * j - r
                series.append(a * (1, x, x * (x + 1) // 2)[nu])
            BD.extend(series)
            # Recover A from the two ends, including the center only once.
            for j in range(ell + 1 - reverse):
                z = sum((series[j - k] // 4 ** k) * half_binomial(1, k)
                        for k in range(j + 1))
                A.append(z)
        common = gcd(*A, *BD)
        require(common > 0, (ell, J, nu))
        sizes.append((sum(map(abs, A)) // common, sum(map(abs, BD)) // common))
    return sizes


def covers(n, gap, ell, J, base):
    gain = min(n - 1 - 4 * (J - ell), 4 * J - n + 1,
               2 * gap - n + 1 - 4 * ell)
    if ell < 1 or J < ell or gain <= 0:
        return False
    root = 1 + isqrt(3 * n // 2)
    return all(a * root + bd < base ** gain for a, bd in sizes(ell, J))


def finite(odd):
    count = 0
    for n in range(101 if odd else 12, 1080, 2):
        m = 4 * n // 9 if odd else n // 6
        if m % 2 == n % 2:
            m -= 1
        gap = n - m
        start = (2 * gap - n + 1) // 6
        candidates = ((ell, (n - 1 + 2 * ell + shift) // 4)
                      for ell in (start, start + 1, start - 1) for shift in (0, 3))
        require(any(covers(n, gap, ell, J, EDGE if odd else CORNER)
                    for ell, J in candidates), (n, m))
        count += 1
    return count


def large(s, c, a, base):
    """Compare fourth powers to clear the quarter in s."""
    start = 1080 // a
    z = s / (s - 1)
    constant = 4 * (s + c) ** 2 * (8 * a + 2) * (s + c + 1) * 4 ** c * z ** (2 * c)
    growth4 = 4 ** int(4 * s + 8) * z ** int(8 * s) * (s - 1) ** 8
    require((constant * start ** 4) ** 4 * growth4 ** start <
            base ** (8 * start - 8), ("initial bound", base))
    require((start + 1) ** 16 * growth4 < start ** 16 * base ** 8,
            ("growth", base))


if __name__ == "__main__":
    base_bounds()
    direct()
    print("Direct bounds", 51)
    for odd in (False, True):
        print("Larger weight", "odd" if odd else "even", finite(odd))
    large(Fraction(11, 4), 3, 9, CORNER)
    large(Fraction(14), 14, 54, EDGE)
    print("Both induction bounds verified")
