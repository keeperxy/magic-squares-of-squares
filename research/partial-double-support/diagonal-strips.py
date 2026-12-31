"""Check the five unbounded strips for a common diagonal with Python 3.9+."""

from math import isqrt
from pathlib import Path
from runpy import run_path

# The finite boxes and the strips have identical radicals and reflection.
series = run_path(str(Path(__file__).with_name("diagonal-twentieths.py")))
expand = series["expand"]
root_series = series["root_series"]
INTERVALS = ((0, 4), (4, 9), (9, 13), (12, 17), (14, 19))
BOUND = 1_000_000


def p_limits(m, b, gain):
    return ((2*m + 4*(b-1) + 1,) * b
            + tuple(m + gain - 19*r for r in range((m + gain + 18)//19)))


def q_limits(m, b, gain, low, high):
    if low == 0:
        return tuple(max(m, m + gain + b-j, m + gain + high*(b-j))
                     for j in range(max(2*b + 2*m - 1, b + gain)))
    return tuple(max(m + gain + low*(b-j), m + gain + high*(b-j))
                 for j in range(b + (m + gain + low - 1)//low))


def check_series(terms, signs, limits, split_at):
    if not all(x >= y for x, y in zip(limits, limits[1:])):
        raise ValueError("the truncation must be closed under decreasing indices")
    total = {}
    for word, i, j, value in terms:
        flip = sum(signs[int(letter)-1] == "-" for letter in word) % 2
        scale = (-value if flip else value) * 4**i
        group = ("3" in word, "4" in word)
        for (u, v), c in root_series(word, limits).items():
            if j+v < len(limits) and i+u < limits[j+v]:
                key = (j+v, i+u, group if j+v < split_at else None)
                total[key] = total.get(key, 0) + scale*c
    if any(total.values()):
        raise ArithmeticError("a required coefficient is nonzero")


def check(low, high, signs, m, b, gain, lines):
    if min(m, b, gain) <= 0:
        raise ValueError("nonpositive parameter")
    terms = list(expand(lines, m, b))
    if sum(x for word, i, j, x in terms if not word) % 2 == 0:
        raise ArithmeticError("parity condition failed")
    check_series(terms, "++++", p_limits(m, b, gain), b)
    check_series(terms, signs, q_limits(m, b, gain, low, high), 0)

    bound = 0
    for word, i, j, value in terms:
        a = len(word)
        u, r = 2*(i-m)+a, 2*(j-b)+a
        bound += abs(value) * 4**a * (1 + isqrt(10**abs(u) * 6**abs(u-r) - 1))
    if bound >= BOUND**(2*gain):
        raise ArithmeticError("real bound too large")
    return len(terms), bound


def main():
    expected = {(lo, hi, "+-" + a + b) for lo, hi in INTERVALS
                for a in "+-" for b in "+-"}
    data = Path(__file__).with_suffix(".txt").read_text(encoding="ascii")
    for block in data.strip().split("\n\n"):
        header, *lines = block.splitlines()
        lo, hi, signs, m, b, gain = header.split()
        expected.remove((int(lo), int(hi), signs))
        count, bound = check(int(lo), int(hi), signs, int(m), int(b), int(gain), lines)
        print(header, count, bound)
    if expected:
        raise ArithmeticError("missing sign patterns")


if __name__ == "__main__":
    main()
