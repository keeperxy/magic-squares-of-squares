"""Exact bounds in mixed.md. AI-generated and unrefereed, 2026-12-27."""

from fractions import Fraction
from math import isqrt, prod

# All endpoints are in thousandths. Each interval is open on the left.
INTERVALS = ((1000, 1190), (1300, 2370), (3130, 3380),
             (4120, 4190), (6560, 6870))
CENTERS = (9000, 6500, 4000, 1500)


def require(condition):
    if not condition:
        raise ArithmeticError("Mixed bound failed")


def residue_cover():
    count = 0
    for start, stop in INTERVALS:
        for a in range(start, stop):
            # For a/1000 <= p/l <= (a+1)/1000 and l >= 100,
            # 4l - (h*p+1)/2 is nonnegative and lifts 4l - 1/2.
            h = max(j for j in (1, 3, 5, 7) if j * (a + 1) <= 7990)
            target = 8000 - h * a
            # Open subintervals valid on this entire cell, in units of 1/1000.
            spans = sorted((c + 50 - j * a, c + 950 - j * (a + 1))
                           for c in CENTERS for j in range(11))
            right = 0
            for lower, upper in spans:
                if lower < right:
                    right = max(right, upper)
            require(2 * right > target)
            count += 1
    print("Covered prime intervals in thousandths", count)


def growth_bounds():
    # Compare 200th powers to clear all rational exponents.
    for fuzz, exponent in ((50, 16650), (10, 16550)):
        for crossed, params in enumerate(((112, 117, 131, 240), (116, 126, 178, 550))):
            ratios = [Fraction(x, 100) for x in params]
            slope = Fraction(1)
            factor = Fraction(1)
            for i, (alpha, center) in enumerate(zip(ratios, CENTERS)):
                if i < 4 - crossed:
                    power = center + 1000 + fuzz
                    slope /= alpha
                else:
                    power = -center + fuzz
                    slope *= alpha
                factor *= alpha ** (power // 5) / (alpha - 1) ** 200
            require(factor * (1 + slope) ** 800 < 2 ** (exponent // 5))
    # theta(2.37l) - theta(1.30l) > 1.2 log(2) l using log(2) < 0.7.
    require(92000 * 237 - 101624 * 130 > 84000 * 100)
    print("Four growth factors and prime estimate verified")


def polynomial(ell):
    return 1200 * ell * (10 * ell) ** 5 * 2 ** 8


def short_range():
    primes = [p for p in range(101, 6871)
              if all(p % a for a in range(2, isqrt(p) + 1))]
    for ell in range(100, 1000):
        m = (10 * ell + 9) // 1001
        k = 4 * ell - 6 * m - 3
        divisor = prod(p for p in primes
                       if any(a * ell < 1000 * p <= b * ell for a, b in INTERVALS))
        arch = polynomial(ell) * 2 ** ((3465 * ell + 99) // 100)
        require(arch < divisor * 365 ** k)
    print("Finite comparisons", 900)


def long_range():
    ell = 1000
    # Compare polynomial(l) * 2^(33.35l) and 365^(3.93l).
    require(polynomial(ell) * 2 ** 33350 < 365 ** 3930)
    require((ell + 1) ** 600 * 2 ** 3335 < ell ** 600 * 365 ** 393)
    print("Induction verified")


if __name__ == "__main__":
    residue_cover()
    growth_bounds()
    short_range()
    long_range()
