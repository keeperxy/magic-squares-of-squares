"""Check the two-change exclusion beginning at slope 68."""

from fractions import Fraction
from json import loads
from pathlib import Path

import two_changes_range as squares
import two_changes_strips as strips
from two_changes_check import check


def verify(data):
    square, strip = data
    a, b, d, e, bits, tuples, rows = squares.verify(square)
    check((a, b, d, e, bits, tuples, rows) == (68, 173, 116, 23, 570, 20, 3))
    check(bits < 26 * e)
    lo, hi, d, n, e, cutoff, bits, tuples, rows = strips.verify(strip)
    check(
        (lo, hi, d, n, e, cutoff, bits, tuples, rows)
        == (68, 80, 129, 3, 38, 167, 1016, 28, 4)
    )
    check(bits < 27 * e and a <= lo < hi <= b and d + e == cutoff <= b)
    rows = [strips.unpack(d, n, sign, vec) for sign, vec in strip[-1]]
    bound = max(
        sum(
            abs(c) * Fraction(583, 100) ** abs(i) * 8 ** abs(j) * 9**m
            for i, j, m, c in row
        )
        for row in rows
    )
    check(bound < 2**953 and 953 < 26 * e)
    for end, height in ((81, 28), (82, 31)):
        check(end <= b and 953 < height * (e - n * (end - hi)))
    print("Verified through 81 at 28 bits and through 82 at 31 bits.")


if __name__ == "__main__":
    verify(loads(Path(__file__).with_suffix(".json").read_text()))
