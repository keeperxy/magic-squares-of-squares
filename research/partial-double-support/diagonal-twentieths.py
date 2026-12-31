"""Verify all eight Laurent forms for one common diagonal, Python 3.9+."""

from functools import cache
from itertools import product
from math import isqrt
from pathlib import Path

# Squared radicals 1 + z(a + bv + av^2) + z^2 v^2.
COEFFICIENTS = {"1": (-1, -4), "2": (-1, -8), "3": (1, -4), "4": (-2, -2)}
BOUND = 1_000_000


def cutoffs(m, b, gain, low):
    """Discard the indicated initial powers of z in the coefficient of each v^j."""
    if low:
        return tuple(max(m, m + gain + b - j, m + gain + 5 * (b - j))
                     for j in range(max(2*b + 2*m - 1, b + gain)))
    return tuple(max(m + gain + 5 * (b - j), m + gain + 19 * (b - j))
                 for j in range(b + (m + gain + 4) // 5))


@cache
def root_series(word, limits):
    """Multiply the radicands after z = 4u. Recover the square root by squaring."""
    poly = {(0, 0): 1}
    for letter in word:
        a, b = COEFFICIENTS[letter]
        out = {}
        for (i, j), x in poly.items():
            for r, s, y in ((0, 0, 1), (1, 0, 4*a), (1, 1, 4*b),
                            (1, 2, 4*a), (2, 2, 16)):
                key = i+r, j+s
                out[key] = out.get(key, 0) + x*y
        poly = out
    root = {(0, 0): 1}
    for j, stop in enumerate(limits):
        for i in range(1, stop):
            value = poly.get((i, j), 0)
            for a in range(1, i):
                for t in range(j+1):
                    value -= root.get((a, t), 0) * root.get((i-a, j-t), 0)
            if value % 2:
                raise ArithmeticError("nonintegral square root")
            if value:
                root[i, j] = value // 2
    return root


def expand(lines, m, b):
    seen = set()
    for row in lines:
        word, index, *entries = row.split()
        word = "" if word == "-" else word
        if word != "".join(x for x in "1234" if x in word) or not entries:
            raise ValueError("malformed row")
        if sum(x in "124" for x in word) % 2:
            raise ValueError("odd power of the local square root of minus one")
        sign = -1 if "1" in word else 1
        i, h = int(index), len(word)
        for j, value in enumerate(map(int, entries)):
            if not value:
                continue
            r, s = 2*m-h-i, 2*b-h-j
            if min(i, j, r, s) < 0 or (r, s) < (i, j) or (word, i, j) in seen:
                raise ValueError("invalid or duplicate reflected pair")
            seen.add((word, i, j))
            yield word, i, j, value
            if (r, s) != (i, j):
                yield word, r, s, sign * value
            elif sign < 0:
                raise ValueError("negative reflection at a fixed point")


def check(region, signs, m, b, gain, lines):
    if min(m, b, gain) <= 0:
        raise ValueError("nonpositive parameter")
    terms = list(expand(lines, m, b))
    if sum(x for word, i, j, x in terms if not word) % 2 == 0:
        raise ArithmeticError("parity condition failed")

    # Check both branches directly, even when the same series could be reused.
    for at_q in (False, True):
        limits = cutoffs(m, b, gain, at_q and region == "mixed")
        total = {}
        for word, i, j, value in terms:
            flip = at_q and sum(signs[int(a)-1] == "-" for a in word) % 2
            factor = (-value if flip else value) * 4**i
            for (u, v), c in root_series(word, limits).items():
                key = i+u, j+v
                if j+v < len(limits) and i+u < limits[j+v]:
                    total[key] = total.get(key, 0) + factor*c
        if any(total.values()):
            raise ArithmeticError("nonzero coefficient in required range")

    bound = 0
    for word, i, j, value in terms:
        h = len(word)
        u, r = 2*(i-m)+h, 2*(j-b)+h
        bound += abs(value) * 4**h * (1 + isqrt(10**abs(u) * 6**abs(u-r) - 1))
    if bound >= BOUND**(2*gain):
        raise ArithmeticError("real bound too large")
    return len(terms), bound


def main():
    expected = {(region, "+-" + a + b) for region in ("both", "mixed")
                for a, b in product("+-", repeat=2)}
    data = Path(__file__).with_suffix(".txt").read_text(encoding="ascii")
    for block in data.strip().split("\n\n"):
        header, *lines = block.splitlines()
        region, signs, m, b, gain = header.split()
        expected.remove((region, signs))
        count, bound = check(region, signs, int(m), int(b), int(gain), lines)
        print(header, count, bound)
    if expected:
        raise ArithmeticError("missing sign patterns")


if __name__ == "__main__":
    main()
