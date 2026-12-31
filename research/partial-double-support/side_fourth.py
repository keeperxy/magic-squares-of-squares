"""Square prime divisors in the six quadratic rows for a fourth power."""

from math import isqrt


def primes(limit):
    composite = bytearray(limit+1)
    for r in range(2, limit+1):
        if composite[r]:
            continue
        yield r
        if r*r <= limit:
            composite[r*r::r] = bytes([1])*((limit-r*r)//r + 1)


def norm_pairs():
    # Denominator, numerator, absolute upper bound, irrational multiplier.
    data = ((256, 1, 20, False), (2048, -27, 59, True),
            (4096, 33, 39, True), (512, -1, 11, True),
            (2048, -1, 24, False), (2048, 27, 50, True))
    a, b = 1, 0
    for m in range(1, 8):
        a, b = 3*a + 4*b, 2*a + 3*b
        if m % 2 == 0:
            continue
        for row, (d, c, bound, irrational) in enumerate(data, 1):
            for n in range(1-bound, bound):
                if n == 0 or n % 2:
                    continue
                z, t = d*n, 2*c
                if irrational:
                    values = [abs(z*z - 2*t*t + sign*4*b*z*t) for sign in (-1, 1)]
                else:
                    values = [abs(z*z - 2*a*z*t + t*t)]
                yield (m, row, n), values


def check():
    rows = list(norm_pairs())
    limit = isqrt(max(max(pair) for _, pair in rows))
    eligible = [(r, r*r) for r in primes(limit) if r % 8 in (1, 7)]
    survivors = []
    for key, values in rows:
        if 0 in values:
            raise ArithmeticError(("zero norm", key))
        factors = []
        for r, square in eligible:
            if square > max(values):
                break
            if any(a % square == 0 for a in values):
                if any(a % (square*square) == 0 for a in values):
                    exponent = 2
                else:
                    exponent = 1
                factors.append((r, exponent))
        if len(factors) > 1:
            survivors.append((key, factors))
    expected = [((7, 2, n), [(7, 1), (17, 1)]) for n in (-52, 52)]
    if survivors != expected:
        raise ArithmeticError(survivors)
    print("Signed rows:", len(rows))
    print("Remaining cases:", survivors)


if __name__ == "__main__":
    check()
