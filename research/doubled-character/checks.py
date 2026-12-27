"""Check all missing-residue exclusions. Requires only the Python standard library."""

from functools import cache
from itertools import product
from math import gcd, inf, isqrt

from poles import OFFSETS, RAYS, check_poles, determinant, edge


def cases():
    for index in OFFSETS:
        for sigma, tau in product((1, -1), repeat=2):
            if index == 6 and sigma == -1:
                continue
            poly = determinant(index, sigma, tau)
            for w in RAYS:
                _, _, d, c = edge(poly, w)
                if c == 1:
                    assert d == 4
                    if tau == 1:
                        # One witness covers all four roots and both choices of tau.
                        yield index, sigma, 1, w, 1, 0
                if c == -1:
                    for e in (1, 3):
                        yield index, sigma, tau, w, d // 2, e


def v2(v):
    return (v & -v).bit_length() - 1 if v else inf


def dyadic(case, terms):
    """Prove nonvanishing and return a power of two dividing this value."""
    poly = determinant(*case)
    x = sum(a * v for (a, b), v in poly.items()) // 2
    y = sum(b * v for (a, b), v in poly.items()) // 2
    g = gcd(x, y)
    k = v2(g)
    assert k < 5
    scale = 2 if all(a % 2 == b % 2 == 0 for a, b, _, _ in terms) else 1
    base = 3 if scale == 2 else 2
    linear = quadratic = 0
    for a, b, kind, v in terms:
        dot = (a * y - b * x) // (g * scale)
        if kind == 1:
            linear += v * dot
        else:
            quadratic += v * dot**2
    ell, q = v2(linear), v2(quadratic)
    if ell < min(5 - k, 2 * base - 1, base - 1 + q):
        return 2 ** (base + ell)
    if all(kind == 0 for a, b, kind, v in terms) and q < min(6 - k, 2 * base - 2):
        return 2 ** (2 * base - 1 + q)
    return 0


def rotate(terms, u, v):
    """Expand P(i^u L, i^v M) and separately return the constant at L=M=1."""
    new = []
    value = 0
    for a, b, kind, coeff in terms:
        exponent = (u * a + v * b - kind) % 4
        c = coeff if exponent in (0, 3) else -coeff
        new.append((a, b, exponent % 2, c))
        value += (c if exponent % 2 == 0 else 0) - (coeff if kind == 0 else 0)
    return new, value


def divisor(key, terms):
    index, sigma, tau, w, j, e = key
    if j != 1:
        return dyadic(key[:3], terms)
    assert tau == 1 and e == 0
    result = []
    for v, root in product(range(2), range(4)):
        new, value = rotate(terms, w * v - root, v)
        assert value == 0
        result.append(dyadic((index, sigma, (-1) ** v), new))
    return min(result)


@cache
def powers(p):
    """Enumerate a full cycle in the norm-one group of F_p[i]."""
    assert p % 4 == 3 and p >= 3 and all(p % q for q in range(2, isqrt(p) + 1))
    for t in range(1, p):
        scale = pow(1 + t * t, -1, p)
        x, y = (1 - t * t) * scale % p, 2 * t * scale % p
        assert (x * x + y * y) % p == 1
        table = [(1, 0)]
        a, b = x, y
        while (a, b) != (1, 0):
            table.append((a, b))
            a, b = (x * a - y * b) % p, (y * a + x * b) % p
        if len(set(table)) == p + 1:
            return table
    raise ValueError(p)


@cache
def allowed(case, p):
    index, sigma, tau = case
    ell, m, n, k = OFFSETS[index]
    table = powers(p)
    size = p + 1
    half, quarter = size // 2, size // 4
    pairs = []
    for a in range(quarter):
        u = 4 * a + (sigma < 0) * half
        x, r = table[u % size]
        for b in range(half):
            v = 2 * b + (tau < 0) * half
            y, s = table[v % size]
            # Twice (3) keeps the half-integral coefficient in case 1 exact.
            twice_det = 2 * r * (2 * x - ell * (2 * y * y - 1) - m * y)
            twice_det += s * (2 * (2 * n * y + k) * x + ell * k - m * n)
            if twice_det % p:
                continue
            if index == 6 and x == p - 1 and y * (4 * y + 3) % p:
                continue
            for d in range(0, size, 2):
                offsets = (d + v + u, d + v - u, d - v, d)
                A, B, C, D = (table[t % size][1] for t in offsets)
                if (A + B - ell * C - m * D) % p or (A - B - n * C - k * D) % p:
                    continue
                pairs.extend(product(range(a, size, quarter), range(b, size, half)))
                break
    return pairs


def residues(case, terms, p):
    table = powers(p)
    return {
        sum(
            coeff * (table[(a * u + b * v) % (p + 1)][kind] + kind - 1)
            for a, b, kind, coeff in terms
        ) % p
        for u, v in allowed(case, p)
    }


def sieve(height, multiple, filters, values):
    bound = height // multiple
    if not bound:
        return
    # Merge residue classes until each meets [-bound,bound] at most once.
    candidates = [0]
    modulus = 1
    for p in filters:
        allowed_j = {v * pow(multiple, -1, p) % p for v in values(p)}
        if modulus * p <= 2 * bound:
            inv = pow(modulus, -1, p)
            candidates = [
                x + modulus * ((z - x) * inv % p)
                for x in candidates
                for z in allowed_j
            ]
        elif modulus <= 2 * bound:
            candidates = [
                j
                for x in candidates
                for j in range(-bound + (x + bound) % modulus, bound + 1, modulus)
                if j and j % p in allowed_j
            ]
        else:
            candidates = [j for j in candidates if j % p in allowed_j]
        modulus *= p
    assert not candidates, (bound, candidates[:8])


def verify(record):
    key, terms, divisors, filters = record
    key = tuple(key)
    case = key[:3]
    assert all(type(v) is int for v in [*key, *divisors, *filters])
    assert len(set(divisors + filters)) == len(divisors) + len(filters)
    assert terms
    for a, b, kind, coeff in terms:
        assert all(type(v) is int for v in (a, b, kind, coeff))
        assert coeff and kind in (0, 1)
    check_poles(case, key[3], key[4:], terms)
    multiple = divisor(key, terms)
    assert multiple > 0
    for p in divisors:
        assert residues(case, terms, p) == {0}, (key, p)
        multiple *= p
    height = sum(abs(v) for a, b, kind, v in terms)
    height += abs(sum(v for a, b, kind, v in terms if not kind))
    sieve(height, multiple, filters, lambda p: residues(case, terms, p))
