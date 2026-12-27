"""Verify the two Laurent identities in orientations.md using exact arithmetic."""

from fractions import Fraction


def require(condition):
    if not condition:
        raise ArithmeticError("invalid Laurent certificate")


def add(*polys):
    result = {}
    for poly in polys:
        for key, value in poly.items():
            result[key] = result.get(key, 0) + value
    return {key: value for key, value in result.items() if value}


def multiply(left, right, sign=1):
    result = {}
    for (a, b), x in left.items():
        for (c, d), y in right.items():
            key = a + c, b + d
            result[key] = result.get(key, 0) + sign * x * y
    return {key: value for key, value in result.items() if value}


def series(a, b):
    """Take the root of (a(1-uv)+b(u-v))^2+4uv with constant a."""
    linear = {(0, 0): a, (1, 0): b, (0, 1): -b, (1, 1): -a}
    radicand = add(multiply(linear, linear), {(1, 1): 4})
    root = {(0, 0): a}
    for total in range(1, 21):
        square = multiply(root, root)
        for i in range(total + 1):
            key = i, total - i
            difference = radicand.get(key, 0) - square.get(key, 0)
            if difference:
                root[key] = Fraction(difference, 2 * a)
    # Divide by X and convert u^i v^j to the doubled exponents.
    return {(2 * i - 1, 2 * j - 1): c for (i, j), c in root.items()}


def complete(poly, sign, cutoff):
    """Prescribe terms of weight at most cutoff somewhere on the open interval."""
    out = {}
    for (i, j), value in poly.items():
        left, right = i + j - 2 * cutoff, i + 3 * j - 4 * cutoff
        if min(left, right) < 0 or left == right == 0:
            require(out.get((i, j), value) == value)
            out[i, j] = value
            out[-i, -j] = sign * value
    return out


def verify(name, seed, sign, r, s, distinguished, leading, coefficient, bound):
    d = add(seed, {(-i, -j): sign * v for (i, j), v in seed.items()})
    rs = multiply(r, s)
    a = complete(multiply(d, rs), sign, 0)
    b = complete(multiply(d, s), sign, 1)
    c = complete(multiply(d, r), sign, 1)
    size = 0
    for poly, factor, order in [(a, 1, 8), (b, 2, 7), (c, 2, 7), (d, 4, 6)]:
        for (i, j), value in poly.items():
            require(value.denominator == 1 and (i + j) % 2 == 0)
            require(poly.get((-i, -j)) == sign * value)
            require(i + j >= -2 * order and i + 3 * j >= -4 * order)
            size += factor * abs(value)
    require(size == bound)

    for u, v in [(1, 1), (1, -1), (-1, 1)]:
        image = add(a, multiply(b, r, -u), multiply(c, s, -v), multiply(d, rs, u * v))
        for i, j in image:
            # At m/n = 0, 1/3, 1/2 bound the weight below by min(m/n, 1-2m/n).
            require(i + j >= 0 and i + 2 * j >= 1 and i + 3 * j >= 0)
        if (u, v) == distinguished:
            require(image.pop(leading) == coefficient)
            for i, j in image:
                x, y = i - leading[0], j - leading[1]
                require(x + y >= 0 and x + 3 * y >= 0)
    print(name, "bound", size, "leading term", leading, coefficient)


mixed = {(1, -3): 6, (1, -1): 12, (1, 1): 38, (1, 3): 18, (3, 1): -6, (3, 3): 12}
edges = {
    (1, -5): -4, (1, -1): 928, (1, 3): -96,
    (3, -3): -64, (3, 1): 560, (3, 5): -8,
    (5, 3): 96, (7, 1): -4, (7, 5): 4,
}
half = Fraction(1, 2)
verify("mixed", mixed, 1, series(1, 1), series(2, 1), (-1, 1), (3, -1), Fraction(53, 2), 3550)
verify("edges", edges, -1, series(half, half), series(half, -half), (1, 1), (-1, 1), 400, 52272)
