"""Prove divisibility by powers of two on the full local parameter space."""

from functools import lru_cache
from itertools import combinations

from families import phases
from faces import require
from pole_orders import minor


def multiply(x, y, modulus):
    a, b = x
    c, d = y
    return (a*c-b*d) % modulus, (a*d+b*c) % modulus


def powers(t, degree, modulus):
    """Integer powers of (1+4it)/(1-4it) in the Gaussian residue ring."""
    inverse = pow(1 + 16*t*t, -1, modulus)
    unit = (1-16*t*t)*inverse % modulus, 8*t*inverse % modulus
    table = {0: (1, 0)}
    for j in range(1, degree+1):
        a, b = table[j] = multiply(table[j-1], unit, modulus)
        table[-j] = a, -b
    return table


def evaluate(term, tables, modulus):
    value = (1, 0)
    for k, table in zip(term, tables, strict=True):
        if k:
            value = multiply(value, table[k], modulus)
    return value


def simplex(dimension, degree):
    """Nonnegative lattice points of total degree at most degree."""
    if dimension == 0:
        yield ()
    else:
        for i in range(degree+1):
            for point in simplex(dimension-1, degree-i):
                yield (i, *point)


@lru_cache(maxsize=3)
def points(rows, signs, bits):
    """Lift each choice of free parameters using an odd minor of the tangent."""
    forms = ((1, 1, -1, 0), (1, -1, 0, -1))
    a, b = (tuple(sum(x*y*z for x, y, z in zip(row, signs, f, strict=True))
                  for row in rows) for f in forms)
    pairs = [p for p in combinations(range(len(rows)), 2) if minor(a, b, *p) % 2]
    require(pairs, "No invertible minor for dyadic interpolation")
    i, j = pairs[0]
    free = sorted(set(range(len(rows))) - {i, j})
    modulus = 1 << bits
    inverse = pow(minor(a, b, i, j), -1, modulus)
    columns = tuple(zip(*rows))
    degree = max(abs(x) for row in rows for x in row)

    result = []
    for point in simplex(len(free), (bits-2)//2):
        t = [0]*len(rows)
        for k, value in zip(free, point, strict=True):
            t[k] = value
        for _ in range(bits+1):
            # Three extra bits allow exact division of the sines by eight.
            tables = [powers(x, degree, 8*modulus) for x in t]
            imag = [evaluate(col, tables, 8*modulus)[1] for col in columns]
            require(all(y % 8 == 0 for y in imag), "Invalid sine in the lift")
            x, y, z, w = [s*(q//8) for s, q in zip(signs, imag, strict=True)]
            u, v = (x+y-z) % modulus, (x-y-w) % modulus
            if u == v == 0:
                result.append(tuple(t))
                break
            t[i] = (t[i] - inverse*(b[j]*u-a[j]*v)) % modulus
            t[j] = (t[j] - inverse*(a[i]*v-b[i]*u)) % modulus
        else:
            raise ValueError("Dyadic lift failed")
    return result


def forced_zero(matrix, signs, parity, terms, bits):
    """Every allowed integer witness is a multiple of 2**bits below that size."""
    from dyadic import height

    require(type(bits) is int and bits >= 2, "Invalid interpolation precision")
    modulus = 1 << bits
    require(height(parity, terms) <= modulus, "Divisibility alone does not force zero")
    degrees = [max(map(abs, exponents)) for exponents in zip(*terms)]
    for point in points(phases(matrix), signs, bits):
        tables = [powers(x, d, modulus) for x, d in zip(point, degrees, strict=True)]
        value = 0
        for t, c in terms.items():
            a, b = evaluate(t, tables, modulus)
            value += c * (b if parity == -1 else a-1)
        require(value % modulus == 0, "Failed dyadic interpolation at a grid point")
    return [0]
