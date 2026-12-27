"""Margins in interior.md and balance.md. AI-generated and unrefereed, 2026-12-27."""

from fractions import Fraction
from math import factorial


def require(condition):
    if not condition:
        raise ArithmeticError("Varying-weight bound failed")


def eight_branches():
    # Coefficient norms, dyadic denominators and the tree bound.
    require(4 * 4 * 4**2 == 256 and 2 * 256 + 16 <= 2**10)
    require(1 + 4 * 2**10 * (3**8 + 3**4 + 1) <= 2**25)
    require(9 + 8 <= 20)
    require(2 * (2 + 25) == 54)
    require(7 * 54 <= 512 and 7 * (10 + 2) <= 512 and 7 * 40 <= 512)
    # Dimension estimate from the ratio of two truncated triangular sums.
    T, U, Q = 4096, 4097, 2**16
    low = T - 7 * 16
    ratio = Fraction(8 * low * (low + 1), 7 * (U + 1) * (U + 2))
    require(ratio > Fraction(17, 16))
    require(8 * (T + 1) * (1 + 2 * T) <= 2**29)
    require(3 * U <= 2**14)
    require(512 * (2**14 + 1) <= 2**24)
    # In the following log bounds h >= 1 and log2(h) <= h.
    require(2 * 2**24 + 30 <= 2**26 and U <= 2 * 2**12)
    require(31 + 1 + 16 * (3 + 2**26) <= 2**31)
    require(16 * 2**12 == 2**16)
    require(1 + 2**40 + 2**80 < 2**81)
    require(factorial(15) < 2**41)
    require(41 + 8 * 2**31 + 7 * 81 <= 2**35)
    require(8 * 2**16 == 2**19)
    require(8 * T + 7 * 64 < Q)
    # Orders at the two sets of primes and absorption of the height of v.
    eta = Fraction(1, 2**40)
    require((1 - (T + U) * eta) / 2 >= Fraction(1, 4))
    require((1 - 2 * Q * eta) / 2 >= Fraction(1, 4))
    require(Fraction(1, 4 * Q) - 2**19 * eta >= eta / 2)
    require(2**35 * 2 / eta == 2**76)
    print("Dimension ratio at least", ratio)
    print("All margins for the bound with 2^76 verified")


def sixteen_branches():
    # Series calculus. Division by a constant and its inverse each cost 4.
    def normalized_power(cost):
        return 2 * (cost + 4 + 1) + 6 + 4

    require(normalized_power(512) <= 1100)
    require(max(1100 + 16 + 1 + 16, normalized_power(512 + 16 + 1) + 16) <= 2400)
    require(normalized_power(2400) + 64 + 512 <= 2**14)
    # In the general discrepancy estimate T*omega^2 >= 2^17.
    require(2**17 // 64 - 2 > 144 + 1)
    require(2**17 // 32 >= 1)
    T = 8192
    ratio = Fraction(16 * (T - 144) * (T - 143), 15 * (T + 2) * (T + 3))
    require(ratio > 1 + Fraction(1, T))
    # Bounds below are monotone in T after division by the displayed powers.
    require(16 * (T + 1) * (1 + 2 * T) <= 64 * T**2)
    require(2**14 * 7 <= 2**17)
    require(2 * 2**17 + 10 <= 2**19)
    require(2**19 + 16 <= 2**20)
    require(factorial(26) < 2**89)
    require(89 + 18 * 81 + 8 * (82 + 2 * 2**20) <= 2**25)
    require(8 * (2 * T + 64) + 18 * 64 < 64 * T)
    # Multiply the grouped estimate by T before comparing constants.
    require(Fraction(1, 256) - Fraction(16, 2**15) >= Fraction(1, 2**16))
    require(Fraction(2 * 64, 2**15) <= Fraction(1, 2))
    require(Fraction(3, 2**15) <= Fraction(1, 2))
    require(25 + 16 == 41 and 41 + 5 * 18 == 131 and 41 + 5 * 13 == 106)
    print("All margins for the bounds with 2^131 and 2^106 verified")


if __name__ == "__main__":
    eight_branches()
    sixteen_branches()
