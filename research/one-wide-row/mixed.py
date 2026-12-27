"""Finite integer bounds for the mixed-pair argument in mixed.md."""

from fractions import Fraction
from math import gcd, lcm, prod

from projected import require


def indices(r):
    k = (r - 3) // 2
    a = k - 1
    b = a + r + 2
    return k, a, b


def moment_rows(a, b, r, delta, factorials):
    """Return the two rational moment sequences, with integer scaling removed."""
    nodes = range(a + delta, a + 2*r, 2)
    row = []
    for j in range(a, b + 1):
        m = prod(j - t for t in nodes)
        row.append(Fraction((-1)**j * factorials[2*j] * m,
                            factorials[j-a] * factorials[j+b]))
    scale = lcm(*(x.denominator for x in row))
    first = [int(x*scale) for x in row]
    for values in (first, [j*x for j, x in enumerate(first, a)]):
        common = gcd(*values)
        require(common > 0, "missing moment vector")
        yield [x // common for x in values]


def coefficients(moments, a):
    """Expand u^j = y^j (1-y)^(-2j) through y^b."""
    p = [0]*len(moments)
    for start, x in enumerate(moments):
        if not x:
            continue
        j = a + start
        for i in range(j, a + len(p)):
            p[i-a] += x
            x = x * (i+j) // (i-j+1)
    require(sum(p) == 0, "the polynomial must vanish at one")
    return p


def small(r, factorials):
    k, a, b = indices(r)
    for delta in (0, 1):
        for row in moment_rows(a, b, r, delta, factorials):
            p = coefficients(row, a)
            norm = sum(abs(x)*6**i for i, x in enumerate(p, a))
            require(256*b*norm < 625**(2*k-2), ("polynomial bound", r, delta))


def medium(r, lcms):
    k, a, b = indices(r)
    reduced = lcms[3*r]
    for lower, upper in ((3*r//4, r-7), (r, 5*r//4 - 4)):
        factor = lcms[upper] // lcms[lower]
        while factor % 2 == 0:
            factor //= 2
        require(reduced % factor == 0, "invalid prime-power cancellation")
        reduced //= factor
    scale = (1 << r)*(r+1)*(r+2)*reduced
    require(256*b*(1 << 13)*18**r*scale < 625**(2*k-2), ("integer bound", r))


def main():
    factorials = [1]
    for i in range(1, 3*234+1):
        factorials.append(i * factorials[-1])
    for r in range(51, 235):
        small(r, factorials)
    print("Explicit polynomials for 51 <= r <= 234:", 4*(235-51))
    lcms = [1]
    for i in range(1, 3*2047+1):
        lcms.append(lcm(i, lcms[-1]))
    for r in range(235, 2048):
        medium(r, lcms)
    print("LCM bounds for 235 <= r <= 2047:", 2048-235)
    r = 2048
    require(2**31 * r**10 * 576**r < 625**(r-6), "start of induction")
    require(576 * (r+1)**10 < 625 * r**10, "inductive growth")
    print("Induction from r = 2048 verified")


if __name__ == "__main__":
    main()
