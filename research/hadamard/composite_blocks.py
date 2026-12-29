"""Finite local and Gaussian certificates for the last three composite blocks."""

from itertools import product
from math import gcd, isqrt, prod

from common_parts import BLOCKS, ROWS, chi, power, require
from outer_classes import characters, signatures
from signed_blocks import certify, classes, local_images, marks


# Odd Gaussian factors of h + i*c, indexed by block norm and sign.
FACTORS = {
    (8473, 1): ((2, 1), (14, -1), (20, -3), (1185, 152), (3855286, -677059),
                (7333460, 4433547), (3900884175105, -3496740824408)),
    (5809, 1): ((2, 1), (29, -4), (43, 22), (62, 13), (344, 175),
                (25420, -6747), (41999, 11376), (739717, -124348),
                (68162497, 29779928)),
    (5809, -1): ((2, 1), (3, -2), (5, 2), (6, 5), (344, -175),
                 (41999, -11376), (1497782, 461975), (2165924, 940251),
                 (68162497, -29779928)),
}


def parameter(b):
    block = next(v for v in BLOCKS if v[0] == b)
    _, x, y, ks = block
    require(x*x+y*y == b and x % 2 and y % 8 == 0 and gcd(x, y) == 1)
    require([(u, v) for u in range(1, isqrt(b)+1, 2)
             for v in range(8, isqrt(b)+1, 8)
             if u*u+v*v == b and gcd(u, v) == 1] == [(x, y)])
    require(prod(ks) == abs(power((x, y), 16)[0]) and len(set(ks)) == len(ks))
    for k in ks:
        certify(k)
    return block


def center(block, p):
    """Enumerate the positive-offset root ratios, restoring the missing scale."""
    b, x, y, _ = block
    certify(p)
    i = -x*pow(y, -1, p) % p
    require(b % p == 0 and i*i % p == p-1)
    roots = {z*z % p: z for z in range(1, p)}
    result = {row: set() for row in ROWS}
    scale = chi(1-i, p)
    for t in roots:
        offsets = (1, t, (1+t) % p, (1-t) % p)
        if not all(j in roots for j in offsets):
            continue
        for row in ROWS:
            if any(scale*chi(roots[j], p) != chi(1-i*s, p)
                   for j, s in zip(offsets, row)):
                continue
            for signs in product((1, -1), repeat=3):
                xs = [1] + [e*roots[j] for j, e in zip(offsets[1:], signs)]
                ys = [-i*s*u for u, s in zip(xs, row)]
                result[row].add((t, characters(xs, ys, scale, p)))
    return i, result


def check_6649():
    block = parameter(6649)
    _, here = center(block, 61)
    away = signatures(13, block)
    require(all(chi(q, 61) == chi(q, 13) for q in block[-1]))
    for row in ROWS:
        left = {ch for _, ch in here[row]}
        require(left and away[row] and left.isdisjoint(away[row]))
    print("6649: disjoint gcd characters at 13 and 61 in all four rows")


def curve(block, sign, primes):
    b, x, y, ks = block
    n = b**4
    other, a = power((x, y), 8)
    a *= sign
    D = n*n+a*a
    h, c = 2*(2*D-3*a*n), 2*prod(ks)
    for p in primes:
        require(b % p == 0 and c*(h*h+c*c) % p)
        marks(p, 1, n, a, other, h, c, False)
    values, kernel = classes(b, h, c, ks, FACTORS[b, sign])
    require(len(values) == 32 and kernel == [(1, 0)])
    return D, h, c, values


def targets(p, i, t, D):
    w = t*(1-t)*pow(1+t, -1, p) % p
    z = next(z for z in range(1, p) if z*z % p == w)
    v = (z-pow(z, -1, p))*pow(2*i, -1, p) % p
    return {4*D*(1+e*v) % p for e in (-1, 1)}


def slopes(block, p):
    i, data = center(block, p)
    return i, {(row, t) for row in ROWS for t, _ in data[row]}


def check_8473():
    block = parameter(8473)
    i, pairs = slopes(block, 37)
    require(pairs == {(ROWS[1], 10), (ROWS[2], 11)})
    D, h, c, values = curve(block, 1, (37,))
    allowed = local_images(37, h, c, values, i, False)
    wanted = set().union(*(targets(37, i, t, D) for _, t in pairs))
    require(allowed == {3, 10, 36} and wanted == {9, 33})
    print("8473: possible doubled abscissas", sorted(allowed), "targets", sorted(wanted))


def half_characters(p, i, h, c, wanted):
    """First local character of Q when x(2Q) belongs to wanted."""
    r, s = (h+i*c) % p, (h-i*c) % p
    require(r*s*(r-s) % p)
    result = set()
    for x in range(p):
        f = x*(x-r)*(x-s) % p
        if chi(f, p) != 1:
            continue  # poles and 2-torsion cannot double to an affine point
        if (x*x-h*h-c*c)**2*pow(4*f, -1, p) % p in wanted:
            result.add(chi(x-r, p))
    return result


def check_5809():
    block = parameter(5809)
    i, small = slopes(block, 37)
    j, large = slopes(block, 157)
    require((i, j) == (31, 28) and small == {(ROWS[1], 10), (ROWS[2], 11)})
    pairs = {(row, u, t) for row, u in small for s, t in large if s == row}
    require({t for _, _, t in pairs} == {10, 12, 13, 36, 47, 109})
    left = pairs.copy()
    for sign in (1, -1):
        D, h, c, values = curve(block, sign, (37, 157))
        images = {(chi(x+i*y, 37), chi(x+j*y, 157)) for x, y in values}
        require(images == {(-1, -sign), (1, 1)})
        keep = set()
        for row, u, t in pairs:
            a = half_characters(37, i, h, c, targets(37, i, u, D))
            b = half_characters(157, j, h, c, targets(157, j, t, D))
            require(a == {-1} and b == ({-1} if t in (36, 109) else {1}))
            if not images.isdisjoint(product(a, b)):
                keep.add((row, u, t))
        print("5809: sign", sign, "slopes at 157", sorted(t for _, _, t in keep))
        # A grid gives both (u,v) and (-u,-v) with the same slope pair.
        # The alternative local square roots are already united in targets().
        left &= keep
    require(not left)


if __name__ == "__main__":
    check_6649()
    check_8473()
    check_5809()
