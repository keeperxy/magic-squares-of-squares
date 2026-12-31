"""Verify the finite coefficient inequalities and the finite interpolation steps using rational arithmetic."""

from fractions import Fraction as Q
from math import comb, factorial, lcm, prod


def rising(b, n):
    if n < 0:
        return 1 / rising(b + n, -n)
    return prod(b + j for j in range(n))


def verify(d, a, lower, denominator=None):
    """Compute P and q independently and check the claimed zero coefficients."""
    half = Q(1, 2)
    start = 2*d + a
    coefficients = [
        comb(d, i) * rising(start, i) * rising(d+a-i+half, i) / rising(half, 2*i)
        if i else Q(1)
        for i in range(d+1)
    ]
    p = [Q(0)] * (2*d+1)
    for i, r in enumerate(coefficients):
        for j in range(2*i+1):
            p[d-i+j] += r * comb(2*i, j)

    def series(k):
        return Q((-1)**k * comb(2*k, k), 4**k)

    denominators = [c.denominator for c in coefficients]
    for k in range(start+d):
        actual = sum(c * series(k-i) for i, c in enumerate(p) if i <= k)
        expected = ((-1)**k * rising(half, k-2*d)
                    * rising(start-k, d) * rising(a+k+half, d) / factorial(k))
        assert actual == expected
        assert k < start or actual == 0
        denominators.append(actual.denominator)

    minimal = lcm(*denominators)
    if denominator is None:
        denominator = minimal
    assert denominator % minimal == 0
    bound = 15 * denominator * sum(c * 36**i for i, c in enumerate(coefficients))
    assert bound**lower.denominator <= 200_000**lower.numerator, (d, a, lower)


def exponents(d):
    if d <= 8:
        return {
            5: (Q(3), Q(7, 2)),
            6: (Q(15, 4), Q(15, 4)),
            7: (Q(17, 4), Q(17, 4)),
            8: (Q(5), Q(11, 2)),
        }[d]
    k = min(Q(d-3), Q(16*d-1, 22))
    return k, k


def interval(d):
    x, y = exponents(d)
    return 2*d + Q(1, 2) + max(x, y), 4*d + Q(1, 2) - max(x, y-2)


def combine(d, i):
    """Interval on which (6-i)f_d + i f_(d+1) is nonnegative."""
    a, b = interval(d)
    c, e = interval(d+1)
    p = 6-i
    lo, hi = (p*a+i*c)/6, (p*b+i*e)/6
    # The other two linear inequalities come from the crossed branches.
    for slope, intercept in [(p-i, i*e-p*a), (i-p, p*b-i*c)]:
        if slope > 0:
            lo = max(lo, -intercept/slope)
        elif slope < 0:
            hi = min(hi, -intercept/slope)
        else:
            assert intercept >= 0
    return lo, hi


def separation():
    for d in range(5, 60):
        for a, lower in enumerate(exponents(d)):
            verify(d, a, lower)
    assert (3600*61*5632**60)**22 < 200_000**(16*60-1)
    assert 6200**22 < 200_000**16
    print("Padé bounds through d=59 and the induction at d=60 verified.")
    reach = Q(14)
    for d in range(5, 9):
        for i in range(7):
            lo, hi = combine(d, i)
            assert lo <= reach and lo < hi
            reach = max(reach, 5*hi/6)
    assert reach >= Q(49, 2) == interval(9)[0]
    print(f"Mixed inequalities cover the smaller ratio from 14 through {reach}.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    verify(2, 1, Q(2), 336)
    verify(2, 2, Q(3, 2), 32)
    verify(3, 1, Q(2), 704)
    for degree, denominators in enumerate([
        (6_864, 3_328),
        (82_688, 6_945_792),
        (26_625_536, 1_789_952),
        (80_547_840, 1_130_496),
        (635_197_440, 670_768_496_640),
    ], 4):
        for index, value in enumerate(denominators):
            verify(degree, index, Q(2*degree-3, 2), value)
    assert (3600*10*5632**9)**2 < 200_000**15
    print("All single-interval bounds verified.")
    separation()
