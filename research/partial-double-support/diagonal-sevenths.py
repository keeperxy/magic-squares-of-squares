"""Verify the eight diagonal forms in diagonal-sevenths.txt with Python 3.9+."""

from functools import cache
from itertools import product
from math import comb
from pathlib import Path


# U = 4u, T = 4v. Each letter gives W for sqrt(1+4W), keyed by (deg u, deg v).
ARGUMENT = {
    "a": {(1, 1): 4},
    "b": {(0, 1): 1},
    "c": {(0, 1): -1, (1, 1): -4},
    "d": {(0, 1): -1, (1, 1): -8},
    "e": {(1, 0): 1},
    "f": {(0, 1): -2, (1, 1): -4},
}


def cutoffs(region, m, at_q):
    """At each i from 0 through 2m-2 keep all j strictly below the cutoff."""
    if region == "mixed":
        k = 3 if at_q else 7
        return tuple(max(m, 2*m+2-i, k*m+2-(k-1)*i) for i in range(2*m-1))
    return tuple(max(0, 3*m+2-2*i, 7*m+2-6*i) for i in range(2*m-1))


def multiply(a, b, limits):
    result = {}
    for (i, j), x in a.items():
        for (s, t), y in b.items():
            if i+s < len(limits) and j+t < limits[i+s]:
                key = i+s, j+t
                result[key] = result.get(key, 0) + x*y
    return result


@cache
def series(word, limits):
    if len(word) > 1:
        return multiply(series(word[0], limits), series(word[1:], limits), limits)
    result = {(0, 0): 1}
    if word:
        power = result.copy()
        for k in range(1, len(limits) + limits[0]):
            power = multiply(power, ARGUMENT[word], limits)
            if not power:
                break
            c = (-1)**(k-1) * comb(2*k, k) // (2*k-1)
            for key, value in power.items():
                result[key] = result.get(key, 0) + c*value
    return result


def check(region, signs, m, rows):
    if m < 4:
        raise ValueError("Expected m >= 4")
    limits = [cutoffs(region, m, at_q) for at_q in (False, True)]
    flipped = {"d"} | {a for a, s in zip("bf", signs) if s == "-"}
    sums = [{}, {}]
    size = total = terms = 0
    for line in rows:
        name, index, *entries = line.split()
        word = "" if name == "1" else name
        letters = set(word)
        if word != "".join(sorted(letters)) or letters - set(ARGUMENT):
            raise ValueError(line)
        j, e = int(index), int("e" in letters)
        if j < e or 2*j + len(word)-e > 2*m or len(entries) != j-e+1:
            raise ValueError(("Invalid monomials", line))
        rho = len(letters & set("abdef"))
        iota = len(letters & set("cdf"))
        if rho % 2 or iota % 2 != (signs == "-+"):
            raise ValueError(("Inconsistent radical factors", signs, word))

        # Coefficients in 4N/(eta*z^(2m)), before multiplying by the radicals.
        factor = (-1)**(iota//2) * 2**(2-rho//2)
        poly = {}
        for i, c in enumerate(map(int, entries)):
            if c:
                total += c
                size += abs(c) * 2**(m-j)
                terms += 1
                poly[i, j] = c * factor * 4**(i+j)
        for at_q, bound in enumerate(limits):
            sign = (-1)**len(letters & flipped) if at_q else 1
            part = multiply(poly, series(word, bound), bound)
            for key, value in part.items():
                sums[at_q][key] = sums[at_q].get(key, 0) + sign*value

    if total % 2 != 1 or size >= (17*41)**4:
        raise ValueError(("Parity or size", region, signs, total, size))
    for place, coefficients in zip("pq", sums):
        for key, value in coefficients.items():
            if value:
                raise ValueError(("Nonzero coefficient", region, signs, place, key, value))
    print(region, signs, "degree", 2*m, "terms", terms, "sum", total, "bound", size)


def main():
    todo = set(product(("mixed", "high"), ("++", "+-", "-+", "--")))
    data = Path(__file__).with_suffix(".txt").read_text(encoding="ascii")
    for block in data.strip().split("\n\n"):
        header, *rows = block.splitlines()
        region, signs, m = header.split()
        todo.remove((region, signs))
        check(region, signs, int(m), rows)
    if todo:
        raise ValueError(("Missing cases", todo))


if __name__ == "__main__":
    main()
