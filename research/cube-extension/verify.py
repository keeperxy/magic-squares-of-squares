"""Verify signed Laurent witnesses for a vertex cube using exact arithmetic."""
from fractions import Fraction
from functools import cache, lru_cache
from math import gcd, isqrt, prod
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'hadamard'))
from cube_balance import DIRECTIONS, high, series


def require(truth, message):
    if not truth:
        raise ValueError(message)


def integer(q):
    require(q.denominator == 1, "Expected integral coefficient")
    return int(q)


def dot(v, a):
    return sum(x*y for x, y in zip(v, a, strict=True))


def multiply(p, q):
    return [sum(p[j]*q[k-j] for j in range(k+1)) for k in range(len(p))]


def sqrt_unit(p):
    """Return the unique formal square root starting with one."""
    require(p[0] == 1, "Expected a principal unit")
    u = [1]
    for k in range(1, len(p)):
        t = p[k] - sum(u[j]*u[k-j] for j in range(1, k))
        require(t % 2 == 0, "Nonintegral square root")
        u.append(t//2)
    return u


def reciprocal(p):
    require(p[0] == 1, "Expected a principal unit")
    q = [1]
    for k in range(1, len(p)):
        q.append(-sum(p[k-j]*q[j] for j in range(k)))
    return q


def shift(p, n):
    """Multiply a Laurent coefficient list in z by t^n = (16z)^n."""
    if n >= 0:
        return [0]*n + [x << (4*n) for x in p[:len(p)-n]]
    require(not any(p[:-n]), "Shift loses principal terms")
    return [integer(Fraction(x, 16**(-n))) for x in p[-n:]] + [0]*(-n)


ZERO = (0, 0, 0, 0)
B = (1, 0, 0, 0)
C = (0, 1, 0, 0)
D = (0, 0, 1, 0)
BD = (1, 0, 1, 0)
CD = (0, 1, 1, 0)
AXIAL = (0, 0, 0, 1)
B_AXIAL = (1, 0, 0, 1)
C_AXIAL = (0, 1, 0, 1)
CCD_AXIAL = (0, 2, 1, 1)


def normalized(a):
    """Remove a common exponent using the product of the three units."""
    return tuple(x-min(a) for x in a)


def axial(terms, sign, target, branches, length):
    """Find the order of each axial form and strip its target leading term."""
    orders = [0]*6
    leading = Fraction(sign)
    root = [1]+[0]*(length-1)
    for i, (v, (lead, expand)) in enumerate(zip(DIRECTIONS, branches, strict=True)):
        size = length+8 if i == target else 10
        for common, *weights in terms:
            # Coefficients of 4 t^2 times a signed form in t = 16z.
            f = [0]*size
            f[0] = common
            f[4] = common*16**4
            for j, weight in enumerate(weights):
                if not weight:
                    continue
                unit = expand(tuple(int(k == j) for k in range(3)))[:size]
                for k in (-1, 1):
                    start = 2+k*v[j]
                    vals = unit if k == 1 else reciprocal(unit)
                    scale = weight * lead[j]**k * 16**start
                    for m in range(size-start):
                        f[start+m] += scale * vals[m]
            j = next((k for k, x in enumerate(f) if x), size)
            orders[i] += j-2
            if i == target:
                require(j+length <= size, "Axial leading term missing")
                leading *= Fraction(f[j], 4*16**j)
                root = multiply(root, sqrt_unit([integer(Fraction(x, f[j]))
                                                 for x in f[j:j+length]]))
    return orders, leading, root


@lru_cache(maxsize=12)
def branch(corner, v, length):
    """Series for V^e at t = 16z, stripping the initial power of t."""
    lead, units = series(corner, v, length)
    units = [[x << (2*j) for j, x in enumerate(p)] for p in units]
    require(prod(lead) == 1, "Incorrect leading product")
    require(multiply(multiply(units[0], units[1]), units[2]) == [1]+[0]*(length-1),
            "Incorrect unit product")

    @cache
    def expand(delta):
        if not any(delta):
            return [1]+[0]*(length-1)
        j = next(i for i, x in enumerate(delta) if x)
        prev = list(delta)
        prev[j] -= 1
        return multiply(units[j], expand(tuple(prev)))

    return tuple(lead), expand


def solve(columns, rhs):
    """Recover low terms by fraction-free elimination and back substitution."""
    n = len(columns)
    rows = [list(row) for row in zip(*columns, rhs, strict=True)]
    for row in rows:
        divisor = gcd(*row)
        if divisor > 1:
            row[:] = [x//divisor for x in row]
    previous = 1
    for j in range(n):
        i = next((k for k in range(j, len(rows)) if rows[k][j]), None)
        require(i is not None, "Dependent low terms")
        rows[i], rows[j] = rows[j], rows[i]
        a = rows[j]
        for b in rows[j+1:]:
            factor = b[j]
            for k in range(j+1, n+1):
                b[k] = (b[k]*a[j]-factor*a[k])//previous
        previous = a[j]
    result = [0]*n
    for i in reversed(range(n)):
        row = rows[i]
        residual = row[n] - sum(row[j]*result[j] for j in range(i+1, n))
        result[i] = integer(Fraction(residual, row[i]))
    return result


@cache
def scaled_lead(lead, delta):
    return integer(4096*prod(x**r for x, r in zip(lead, delta, strict=True)))


def add_series(terms, radius, branches, a, eps, e, c):
    """Add c (V^e - epsilon V^(-e-a)) to all six bracket expansions."""
    length = len(terms[0])
    inverse = tuple(-x-y for x, y in zip(e, a, strict=True))
    for exp, coeff in ((e, c), (inverse, -eps*c)):
        delta = normalized(exp)
        for v, (lead, expand), row in zip(DIRECTIONS, branches, terms, strict=True):
            start = radius + dot(v, exp)
            require(start >= 0, "Pole order too high")
            if start >= length:
                continue
            scale = (coeff * scaled_lead(lead, delta)) << (4*start)
            vals = expand(delta)
            for j in range(length-start):
                row[start+j] += scale * vals[j]


def recover(basis, branches, a, eps, tail, radius, stops, target, goal):
    """Use the remaining equations at orders -10 and above to decode a sum."""
    cells = [(i, k) for i, stop in enumerate(stops) if i != target or goal is not None
             for k in range(-10, stop)]
    scale = 1 << (4*(radius-10))
    rhs = [integer(Fraction((goal[radius+k] if i == target else 0) - tail[i][radius+k],
                            scale)) for i, k in cells]
    columns = []
    for e in basis:
        low = [[0]*(10+max(stops)) for _ in DIRECTIONS]
        add_series(low, 10, branches, a, eps, e, 1)
        columns.append([low[i][10+k] for i, k in cells])
    return solve(columns, rhs)


def witness(target, d, h, branches, vectors, free, bases, orders, leading, axis):
    """Recover the sums and check every order and leading coefficient."""
    require(len(free) == d-10 and all(type(c) is int for c in free), "Invalid high terms")
    radius = d+2
    length = radius+h+6
    leads = [b[0] for b in branches]
    base = None
    height = 0
    final = []
    for char, basis in zip(vectors, bases, strict=True):
        a, r = char[:3], char[3]
        eps = prod(x**k for x, k in zip(leads[target], a, strict=True)) * leading**r
        valuations = [dot(v, a)+r*o for v, o in zip(DIRECTIONS, orders, strict=True)]
        require(abs(eps) == 1 and valuations[target] % 2 == 0, "Invalid signed lift")
        eps = integer(eps)
        n = valuations[target]//2
        require(-2 <= n <= 2, "Target shift too large")
        stops = [h-x//2 for x in valuations]
        require(all(-10 <= stop <= h+6 for stop in stops), "Invalid truncation")
        root = sqrt_unit(branches[target][1](normalized(a))[:length])
        if r:
            root = multiply(root, axis)
        tail = [[0]*length for _ in DIRECTIONS]

        def add(e, c):
            nonlocal height
            require(type(c) is int, "Expected an integer multiplier")
            if c:
                height += abs(c)
                add_series(tail, radius, branches, a, eps, e, c)

        # Prescribe each signed principal part from the constant character.
        goal = None if base is None else shift(multiply(base, reciprocal(root)), -n)
        for k in range(radius, 10, -1):
            for j in range(3):
                pairs = []
                for i, v in enumerate(DIRECTIONS):
                    if v[j] != -2:
                        continue
                    if i == target and goal is None:
                        continue
                    pos = radius-k
                    value = goal[pos] if i == target else 0
                    rhs = Fraction(value-tail[i][pos], 1 << (12+4*pos))
                    x = leads[i][j]
                    pairs.append((x, rhs/x))
                x, b = pairs[0]
                if len(pairs) == 1:
                    c1 = free[k-11] if k <= d else 0
                    c2 = (b-c1)/x
                else:
                    y, g = pairs[1]
                    c2 = (g-b)/(y-x)
                    c1 = b-x*c2
                add(high(k, j, 1), integer(c1))
                add(high(k, j, 2), integer(c2))

        low = recover(basis, branches, a, eps, tail, radius, stops, target, goal)
        for e, c in zip(basis, low, strict=True):
            add(e, c)

        # These are direct checks on the sums, independent of the decoder.
        for i, stop in enumerate(stops):
            if i != target:
                require(not any(tail[i][:radius+stop]), "Insufficient order on another row")
        actual = shift(multiply(tail[target], root), n)
        if base is None:
            base = actual
            require(not any(base[:radius-d]), "Principal part too long")
        require(actual[:radius+h] == base[:radius+h], "Signed principal parts differ")
        final.append(actual[radius+h])

    return height, [sum((-1)**((i & j).bit_count()) * x for j, x in enumerate(final))
                    for i in range(1, len(final))]


def verify(corner, target, d, h, witnesses, vectors, forms, sign, minimum, bases):
    require(type(d) is int and type(h) is int and d > 10 and h > 0, "Invalid orders")
    require(len(witnesses) == 2, "Expected two witnesses")
    length = d+h+8
    branches = [branch(corner, v, length+8) for v in DIRECTIONS]
    axes = axial(forms, sign, target, branches, length)
    result = [witness(target, d, h, branches, (ZERO, *vectors), w, bases, *axes)
              for w in witnesses]
    for g in (gcd(x, y) for x, y in zip(result[0][1], result[1][1], strict=True)):
        require(g.bit_count() == 1, "Uncontrolled odd factor in leading coefficients")
    bound = max(x for x, _ in result) * (2 if forms else 1)
    require(bound < minimum**(2*h), "Witness exceeds the height bound")
    if len(vectors) == 3:
        c = 10 if len(forms) == 2 else 7
        require(d <= 67*h and bound < c**(2*(d+h)), "Signed product bound")
    return bound.bit_length()


def bounds():
    """Verify the numerical implications of the prime counts."""
    split = [n for n in range(5, 1500, 4) if all(n % k for k in range(2, isqrt(n)+1))]
    eight = [p for p in split if p % 8 == 1]
    tau = [p for p in eight if pow(2, (p-1)//4, p) == 1]
    theta = [p for p in eight if (-1)**((p-1)//8) * pow(2, (p-1)//4, p) % p == 1]
    other = [p for p in split if p % 8 == 5 or p in theta]
    require(len(tau) >= 17 and len(theta) >= 24 and len(other) >= 12, "Short prime list")
    for count, minimum in ((8, 10**30), (10, 45*10**34), (14, 10**47), (16, 10**53)):
        require(prod(other[:8])*prod(tau[:count]) > minimum, "Corner product bound")
    extra = [p for p in eight if p not in theta[:16]]
    require(len(extra) >= 8 and prod(theta[:16])*prod(extra[:8]) > 10**57,
            "Edge radical bound")
    extra = [p for p in theta if p not in tau[:16]]
    require(len(extra) >= 8 and extra[7] < tau[16] and
            prod(tau[:16])*prod(extra[:8]) > 10**61, "Opposite corner signs")
    require(prod(tau[:16])*prod(other[:12]) > 10**61, "Equal corner signs")
    extra = [p for p in eight if p not in theta[:24]]
    require(len(extra) >= 12 and prod(theta[:24])*prod(extra[:12]) > 10**92,
            "Six edge classes")
    for values, c, count, digits in (
            (theta, Fraction(31, 10), 24, 89),
            (theta, Fraction(31, 10), 10, 31), (theta, Fraction(31, 10), 12, 39),
            (theta, Fraction(31, 10), 16, 55), (tau, Fraction(7), 16, 55)):
        require((prod(values[:count])/c**2)**7 > 10**(5*digits), "Balance bound")


def pair(a, b):
    return a, b, tuple(x+y for x, y in zip(a, b, strict=True))


def cases():
    # Each key specifies the profile, target row, nonconstant characters,
    # coefficients of the axial forms and sign multiplying their product.
    yield (True, 0, (C, D, CD), (), 1), 10**28
    for target in (2, 4):
        yield (True, target, (B,), (), 1), 10**28
    for sigma in (-1, 1):
        for a in (AXIAL, B_AXIAL):
            yield (True, 2, (a,), ((2, 0, sigma, -1),), 1), 10**30
        yield (True, 4, (B, AXIAL, B_AXIAL), ((2, 0, sigma, 1),), 1), 45*10**34
        yield (True, 2, (B, AXIAL, B_AXIAL), ((2, 0, sigma, -1),), 1), 10**47
    for a in (B, D, BD):
        yield (False, 2, (a,), (), 1), 10**30
    yield (False, 4, (B,), (), 1), 10**30
    yield (False, 2, (B, D, BD), (), 1), 10**31
    yield (False, 4, (B, D, BD), (), 1), 10**39
    for sigma in (-1, 1):
        for sign_c in (-1, 1):
            yield (False, 0, (CD, C_AXIAL, CCD_AXIAL), ((1, sigma, 2, 0),), sign_c), 10**55

    # The two further projections use the first sign paired with the
    # third, or with the product of the second and third signs.
    for bit in (0, 1):
        yield (True, 0, pair(C, (0, 0, bit, 1)), ((2, 0, 1, -1),), 1), 10**55
    for sb in (-1, 1):
        for sign in (-1, 1):
            for target, alpha in ((2, -1), (4, 1)):
                use_c = int(sb == alpha)
                weights = (-1, sb, 2, 0) if use_c else (alpha, 1, 0, 2)
                for bit in (0, 1):
                    second = (0, use_c, bit, 1)
                    yield (False, target, pair(B, second), (weights,), sign), 10**57
            edge_d = (-1, sb, 0, 2)
            edge_c = (1, -sb, 2, 0)
            yield (False, 0, pair(CD, (0, 0, -1, 1)), (edge_d,), sign), 10**89
            yield (False, 0, pair(CD, (0, 1, -1, 1)), (edge_d, edge_c), sign), 10**89


def powers(values, size):
    require(len(values) == size and all(type(x) is int for x in values), "Invalid powers")
    return tuple(values)


def main():
    bounds()
    expected = dict(cases())
    heights = []
    data = json.loads((HERE / 'witnesses.json').read_text(encoding='utf-8'))
    bases = [[powers(e, 3) for e in basis] for basis in data['bases']]
    for entry in data['cases']:
        vectors = tuple(powers(a, 4) for a in entry.pop('characters'))
        columns = [bases[i] for i in powers(entry.pop('bases'), len(vectors)+1)]
        forms = tuple(powers(x, 4) for x in entry.pop('forms'))
        key = entry['corner'], entry['target'], vectors, forms, entry['sign']
        require(type(key[0]) is bool and type(key[1]) is int and
                type(key[4]) is int and key in expected, "Unexpected case")
        heights.append(verify(vectors=vectors, forms=forms, minimum=expected.pop(key),
                              bases=columns, **entry))
    require(not expected, "Missing cases")
    print(len(heights), "signed cases verified. Largest height has", max(heights), "bits.")


if __name__ == '__main__':
    main()
