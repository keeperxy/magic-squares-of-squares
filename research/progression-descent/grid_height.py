"""Exact coefficient proof for the full-grid height estimate in grid-height.md.

Run with python-flint 0.9.0. No grid or prime enumeration is involved.
"""

from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

from flint import ctx, fmpq, fmpq_series


def require(condition, message):
    if not condition:
        raise ValueError(message)


def truncation(degree, lower, upper, bits):
    """Return a rectangle and the base-two exponent bounding each term."""
    def exponent(i, j):
        # 20 times delta, with kappa = 4/5.
        numerator = 10*i + 40*j - 20*degree - 35 - 4*(2*max(i, j)-1)
        endpoint = lower if numerator >= 0 else upper
        if endpoint is None:
            return None
        return endpoint * numerator // 20

    def small(i, j):
        e = exponent(i, j)
        if e is None:
            return False
        return e - 3*i - 4*j + max(6*(i-j), 2*(j-i)) >= bits + 16

    width = height = 1
    while not small(width, 0):
        width += 1
    while not small(0, height):
        height += 1
    return width, height, exponent


def expansion(rows, width, height):
    """Coefficients in v are rational Taylor series in W."""
    ctx.cap = width
    W = fmpq_series([0, 1])
    one = fmpq_series([1])
    zero = fmpq_series()
    indices = range(height)

    def polynomial(*values):
        return [one*a for a in values] + [zero]*(height-len(values))

    def linear(*terms):
        return [sum(c*f[j] for c, f in terms) for j in indices]

    def product(a, b):
        return [sum(a[k]*b[j-k] for k in range(j+1)) for j in indices]

    def quotient(a, b):
        c = []
        for j in indices:
            c.append((a[j] - sum(b[k]*c[j-k] for k in range(1, j+1))) / b[0])
        return c

    def root(a):
        require(a[0][0] == 1, "wrong square-root branch")
        b = [a[0].sqrt()]
        for j in range(1, height):
            b.append((a[j]-sum(b[k]*b[j-k] for k in range(1, j))) / (2*b[0]))
        return b

    u = 2*(one + W*W/4).sqrt() - 2
    T = root(polynomial(1, fmpq(-1, 9)))
    S = root(polynomial((1+W*W)**2, 2*W*W-2, 1))
    f = linear((fmpq(3, 4), polynomial(1+W*W, -1)),
               (fmpq(3, 4), product(S, T)))
    part = linear((12, f), (-1, polynomial(0, 1+W*W, -1)))
    g = linear(((2+u)/24, quotient(part, T)), (-W/2, polynomial(0, 1)))
    d = quotient([W*a/2 for a in f], g)
    h = quotient(polynomial(0, W), g)
    base = polynomial(1)
    radicals = [base] + [root(linear((1, base), (l, d), (m, h)))
                         for l, m in [(-1, 0), (1, 0), (-1, 1), (1, 1), (3, 1)]]

    # Collect the polynomial in u,v for each root and choice of K,Y,R.
    groups = defaultdict(lambda: polynomial(0))
    powers = [one]
    for r, k, l, m, i, j, a in rows:
        if j >= height:
            continue
        while len(powers) <= i:
            powers.append(powers[-1]*u)
        groups[r, k, l, m][j] += powers[i]*a

    total = polynomial(0)
    for (r, k, l, m), part in groups.items():
        power = (k+l+m-int(r >= 3))//2
        coefficient = fmpq(2**power * 3**l, 4**(k+l))
        values = product(part, radicals[r])
        if l:
            values = product(values, T)
        if m:
            values = product(values, S)
        total = linear((1, total), (coefficient*(W if k else one), values))

    require(all(row.prec >= width for row in total), "series precision lost")
    return total


def verify(rows, degree, lower, upper):
    parity = 0
    for row in rows:
        require(len(row) == 7 and all(type(a) is int for a in row), "invalid row")
        r, k, l, m, i, j, a = row
        require(0 <= r < 6 and {k, l, m} <= {0, 1}, "invalid factor")
        require(min(i, j) >= 0 and i+2*j+k+l+2*m <= degree, "invalid degree")
        require((k+l+m-int(r >= 3)) % 2 == 0, "irrational coefficient")
        if k == m == i == 0:
            parity += a
    require(parity % 2 == 1, "the integer need not be odd")
    bits = sum(abs(row[-1]) for row in rows).bit_length()
    width, height, exponent = truncation(degree, lower, upper, bits)
    total = expansion(rows, width, height)
    require(total[0][0] == 0, "nonzero constant")
    bound = Fraction(0)
    for j, row in enumerate(total):
        for i in range(width):
            a = row[i]
            if not a:
                continue
            e = exponent(i, j)
            require(e is not None, f"unbounded term {i},{j}")
            size = Fraction(abs(int(a.p)), int(a.q))
            bound += (size * Fraction(2)**(i-e)
                      / 97**max(0, i-j) / 5**max(0, j-i)
                      * Fraction(4, 5)**(max(i, j)-1))
    print(degree, len(rows), bits, width, height, -(-bound*2**20 // 1))
    require(bound < Fraction(1, 2), "insufficient cancellation")


if __name__ == "__main__":
    forms = json.loads(Path(__file__).with_name("grid_forms.json").read_text())
    parameters = [(5, 19, 48), (10, 48, 73), (14, 73, None)]
    for form, bounds in zip(forms, parameters, strict=True):
        verify(form, *bounds)
