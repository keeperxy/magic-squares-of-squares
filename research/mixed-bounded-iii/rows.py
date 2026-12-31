"""Verify the 3030 rounding cases of the four series, using only integers."""

from math import gcd

# Lowest exponent and consecutive coefficients, in order (-,3), (+,3), (-,1), (+,1).
NUMERATORS = (
    (-1, (2, 6, 6, 2)),
    (0, (10, 22, 14, 2)),
    (-2, (-3, -22, -72, -50, 3)),
    (-1, (-15, -82, -188, -22, 3)),
)


def scaled_series(limit):
    """Return 4**(j+2) times coefficient j of each numerator / sqrt(1+z)."""
    central = [1]
    for j in range(1, limit + 3):
        central.append(-(4*j - 2) * central[-1] // j)
    return [
        {j: sum(c * 4**(k+2) * central[j-k]
                for k, c in enumerate(coefficients, start=first) if k <= j)
         for j in range(-2, limit + 1)}
        for first, coefficients in NUMERATORS
    ]


def primitive(row):
    common = gcd(*row) or 1
    return [v // common for v in row]


def dot(left, right):
    return sum(x*y for x, y in zip(left, right, strict=True))


def kernel(rows):
    """Intersect successive kernels by eliminating the first nonzero entry."""
    basis = [[int(i == j) for j in range(5)] for i in range(5)]
    for row in rows:
        values = [dot(col, row) for col in basis]
        if any(values):
            pivot = next(i for i, v in enumerate(values) if v)
            base = basis[pivot]
            basis = [
                primitive([values[pivot]*x - values[i]*y
                           for x, y in zip(col, base, strict=True)])
                for i, col in enumerate(basis) if i != pivot
            ]
    return basis


def row(series, j):
    """Coefficients after multiplication by the five Laurent basis elements."""
    return [series.get(j, 0)] + [
        16**i * series.get(j-i, 0) + series[j+i] for i in range(1, 5)]


def valuation(v):
    return (v & -v).bit_length() - 1 if v else float('inf')


def certifies(series, n, s, b):
    cuts = (s+b, s-b, n+b, n-b)
    rows = [row(col, k) for col, k in zip(series, cuts, strict=True)]
    count = min(2*b, 24)
    tail = [row(series[0], s+b-1-i) for i in range(count)]
    for coeff in kernel([primitive(r) for r in rows]):
        if any(dot(r, coeff) for r in rows):
            raise ArithmeticError("Failed kernel check")
        norm = abs(coeff[0]) + 2*sum(4**i * abs(coeff[i]) for i in range(1, 5))
        values = [4**i * dot(r, coeff) for i, r in enumerate(tail)]
        lead = valuation(sum(values))
        if (0 < norm < 2**1024 and lead < 2*count
                and lead <= min(map(valuation, values)) + 2):
            return True
    return False


def main():
    series = scaled_series(3600)
    count = 0
    for n in range(15, 1025):
        for s in range(3*n-1, 3*n+2):
            top = (n-2)//2
            if not any(certifies(series, n, s, b)
                       for b in range(top, max(top-3, 5), -1)):
                raise ArithmeticError(f"No certificate for n={n}, s={s}")
            count += 1
    print(f"Verified {count} rounding cases.")


if __name__ == "__main__":
    main()
