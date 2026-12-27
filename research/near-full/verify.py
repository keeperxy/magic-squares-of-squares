"""Finite slope bounds for three Gaussian groups. Proposed, AI-generated and unrefereed."""

from fractions import Fraction as Q
import json
from math import comb, factorial, gcd, isqrt, lcm
from pathlib import Path

MIXED, CORNER, EDGE = range(3)
TYPES = ("Mixed", "Aligned corner", "Aligned edge")
SQUARES = (Q(1), Q(4), Q(1, 4))


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def check_numerators(values):
    """No p^2 for p = 1 mod 4 can divide every numerator."""
    common = gcd(*(x.numerator for x in values))
    require(common != 0, "All leading coefficients vanish")
    for p in range(5, isqrt(common)+1, 4):
        if common % (p*p) == 0:
            require(any(p % d == 0 for d in range(2, isqrt(p)+1)),
                    ("Leading coefficient", common, p))


def radicals(kind, length):
    """F^2 = a + b t + c t^2, F G = 6(1-t) in the mixed case."""
    a, b, c = ((1, -6, 1), (1, 4, 0), (4, 1, 0))[kind]
    f, g = [Q(isqrt(a))], [Q(6 if kind == MIXED else 0)]
    for j in range(1, length + 1):
        target = b if j == 1 else c if j == 2 else 0
        f.append((target - sum(f[i]*f[j-i] for i in range(1, j))) / (2*f[0]))
        target = -6 if kind == MIXED and j == 1 else 0
        g.append((target - sum(f[i]*g[j-i] for i in range(1, j+1))) / f[0])
    return f, g


def log_bound(n):
    """A strict upper bound on log to base 5, rounded to the next 1/64."""
    x = n**64
    lo, hi = 0, x.bit_length()
    while hi - lo > 1:
        m = (lo + hi) // 2
        if 5**m > x:
            hi = m
        else:
            lo = m
    return Q(hi, 64)


def asymmetric(kind, j):
    step = 1 if kind == MIXED else 2
    f, g = radicals(kind, j)
    scale = lcm(*(x.denominator for x in f))
    require(f[j], ("Missing unmatched term", kind, j))
    size = scale * ((10 if kind == MIXED else 4) + g[0]
                    + 2*sum(map(abs, f[:j])) + abs(f[j]))
    require(size.denominator == 1, size)
    power = step*j + max(1, step*(j-1))
    k = (power + log_bound(int(size))) / (32*step)
    require(k < Q(1, 2), k)
    return j - Q(1, 2) + k, j + Q(1, 2) - k


def symmetric(kind, b, gap, middle, rows):
    """Recover the three remaining polynomials from each symmetric multiplier."""
    step = 1 if kind == MIXED else 2
    a = len(rows[0])-1
    require(step*(b-a) >= 2 and gap >= 0 and middle >= 0, (kind, a, b))
    f, g = radicals(kind, a + max(b + gap, middle))
    sizes, heads = [], []
    for row in rows:
        require(len(row) == a+1 and all(type(x) is int for x in row), row)

        def product(series, j):
            return sum(row[abs(i)]*series[j-i] for i in range(-a, min(a, j)+1))

        require(all(not product(f, j) for j in range(b+1, b+gap+1)), "F gap")
        require(all(product(g, j) == product(g, -j) for j in range(1, middle+1)),
                "G overlap")
        B = [product(f, j) for j in range(-a, b+1)]
        R = [product(g, j) for j in range(-a, 1)]
        require(all(u.denominator == 1 for u in B + R), "Nonintegral polynomial")
        norm_a = 2*sum(map(abs, row)) - abs(row[0])
        norm_r = 2*sum(map(abs, R)) - abs(R[-1])
        size = (10 if kind == MIXED else 4)*norm_a + 2*sum(map(abs, B)) + norm_r
        sizes.append(int(size))
        heads.append((B[-1], B[0], row[-1]*f[0]))

    check_numerators(u for u, _, _ in heads)
    if step*(b-a) == 2:
        for value in SQUARES:
            for sign in (-1, 1):
                check_numerators(u*value + v + sign*w for u, v, w in heads)

    k = (b + log_bound(max(sizes))/(2*step)) / 16
    require(2*k <= gap+1 and (kind != MIXED or k <= middle+1), (kind, b, k))
    return b+k, b+gap+1-k


def intervals():
    ranges = [[asymmetric(kind, j) for j in range(2 if kind == MIXED else 1, 4)]
              for kind in range(3)]
    for line in Path(__file__).with_name("intervals.jsonl").read_text().splitlines():
        kind, b, d, m, rows = json.loads(line)
        require(kind in range(3), kind)
        ranges[kind].append(symmetric(kind, b, d, m, rows))
    for kind, data in enumerate(ranges):
        start, stop = (2, 20) if kind == MIXED else (1, 51)
        right = start
        for lower, upper in sorted(data):
            require(lower <= right and lower <= upper, ("Uncovered interval", kind, right, lower))
            right = max(right, upper)
        require(right >= stop, ("Short range", kind, right, stop))
        print(TYPES[kind], len(data), "intervals covering", start, "through", stop)


def mixed_moments():
    """Extend Section 3 of the one-wide mixed argument down to r = 11."""
    for r in range(11, 51):
        k = (r-3)//2
        a, b = k-1, k+r+1
        require(a >= 1 and b+k <= 2*(r-1), r)
        for start in (a, a+1):
            nodes = range(start, start+2*r, 2)
            for power in (1, 2):
                moments = []
                for j in range(a, b+1):
                    t = j**(power-1)
                    for root in nodes:
                        t *= j-root
                    moments.append(Q((-1)**j*factorial(2*j)*t,
                                     factorial(j-a)*factorial(j+b)))
                scale = lcm(*(x.denominator for x in moments))
                coeff = [sum(int(scale*moments[j-a])*comb(i+j-1, i-j)
                             for j in range(a, i+1)) for i in range(a, b+1)]
                common = gcd(*coeff)
                require(common and sum(coeff) == 0, (r, start, power))
                norm = sum(abs(v//common)*6**i for i, v in enumerate(coeff, a))
                require(256*b*norm < 5**(16*(2*k-2) - 2*(b+1)), (r, start, power))
    print("Mixed interpolation bounds for 11 through 50 verified")


if __name__ == "__main__":
    intervals()
    mixed_moments()
