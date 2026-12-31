"""Check the four degree-16 forms in diagonal-fifths.txt with Python 3.9+."""

from fractions import Fraction
from functools import cache
from math import comb
from pathlib import Path


# Each letter represents sqrt(1 + T*(a + b*U)) after removing its constant.
ROOTS = {"a": (0, 1), "b": (1, 0), "c": (-1, -1),
         "d": (-1, -2), "f": (-2, -1)}
HALF = [Fraction(1)]
for k in range(1, 43):
    HALF.append(HALF[-1] * Fraction(3 - 2*k, 2*k))


@cache
def product(word, i, j):
    """Coefficient of U^i T^j in the indicated product of unit series."""
    if i > j:
        return 0
    if not word:
        return int(i == j == 0)
    a, b = ROOTS[word[0]]
    return sum(
        HALF[k] * comb(k, h) * a**(k-h) * b**h * product(word[1:], i-h, j-k)
        for k in range(j+1)
        for h in range(max(0, i-j+k), min(i, k)+1)
    )


def check(label, lines):
    # Separate P and Q in P + sqrt(1+U)*Q until the low T powers vanish.
    P, Q = ([[0]*10 for _ in range(43)] for _ in range(2))
    height = total = count = 0
    flipped = {"d"}
    if label[0] == "-":
        flipped.add("b")
    if label[1] == "-":
        flipped.add("f")
    for line in lines:
        name, index, *entries = line.split()
        word = "" if name == "1" else name
        if word != "".join(sorted(set(word))) or set(word) - set("abcdef"):
            raise ValueError(line)
        j0, e = int(index), int("e" in word)
        units = word.replace("e", "")
        if j0 < e or 2*j0 + len(units) > 16 or len(entries) != j0-e+1:
            raise ValueError(("Invalid monomials", line))

        # The only common factor left outside P + sqrt(1+U)*Q is iota at -+.
        rho = len(set(word) & set("abdef"))
        iota = len(set(word) & set("cdf"))
        if rho % 2 or iota % 2 != (label == "-+") or len(set(word) & flipped) % 2:
            raise ValueError(("Inconsistent local factors", label, word))
        factor = Fraction((-1)**(iota//2), 2**(rho//2))
        dest = Q if e else P
        for i0, value in enumerate(map(int, entries)):
            if not value:
                continue
            count += 1
            total += value
            height += abs(value) * 2**(8-j0)
            # All three cutoffs are closed under decreasing i and j.
            scale = value * factor
            for i in range(i0, 10):
                for j in range(j0, 1 + max(9, 17-i, 42-4*i)):
                    dest[j][i] += scale * product(units, i-i0, j-j0)

    special = label == "+-"
    if height >= (17*41)**4 or (not special and total % 2 != 1):
        raise ValueError(("Size or parity", label, height, total))
    for j in range(43):
        if j < (10 if special else 8):
            if any(P[j]) or any(Q[j]):
                raise ValueError(("Low T power", label, j))
            continue
        for i in range(10):
            if i+j < 18 or 4*i+j < 42 or (special and 4*i+j == 42):
                actual = P[j][i] + sum(HALF[k]*Q[j][i-k] for k in range(i+1))
                leading = special and (i, j) == (8, 10)
                expected = Fraction(3003**2, 32) if leading else 0
                if actual != expected:
                    raise ValueError(("Coefficient", label, i, j, actual, expected))
    print(label, "terms", count, "coefficient sum", total, "bound", height)


def main():
    data = Path(__file__).with_suffix(".txt").read_text(encoding="ascii")
    blocks = [block.splitlines() for block in data.strip().split("\n\n")]
    if sorted(block[0] for block in blocks) != ["++", "+-", "-+", "--"]:
        raise ValueError("Expected each sign pair once")
    for label, *lines in blocks:
        check(label, lines)


if __name__ == "__main__":
    main()
