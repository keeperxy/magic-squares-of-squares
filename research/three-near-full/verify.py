"""Verify the proposed simultaneous interval exclusion. AI-generated, unrefereed."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product
import json
from math import gcd, prod
from pathlib import Path


def require(condition):
    if not condition:
        raise ArithmeticError("Invalid interval certificate")


def representative(slots):
    # Independently swap the corners and the edges. Either single
    # exchange also interchanges the two mixed partitions.
    choices = []
    for c, e in product(range(2), repeat=2):
        change = [c, 1 - c, e + 2, 3 - e]
        a, b, d = (change[j] for j in slots)
        choices.append((a, d, b) if c != e else (a, b, d))
    return min(choices)


def determinant(j, k):
    forms = [(1, 0), (0, 1), (1, 1), (1, -1)]
    a, b = forms[j]
    c, d = forms[k]
    return a * d - b * c


@cache
def power(b, d, n, r, s):
    """Coefficient of X^r Q^s in K^n, where K = L + d X Q/K."""
    if r < 0 or s < 0:
        return 0
    if n == 0:
        return int(r == s == 0)
    # Positive powers use K^n = L K^(n-1) + d X Q K^(n-2).
    # For negative n solve the same equation at n+1 for K^n.
    m = n - 1 if n > 0 else n
    adjustment = (b * (power(b, d, m, r, s - 1) - power(b, d, m, r - 1, s))
                  - 4 * power(b, d, m, r - 1, s - 1)
                  + d * power(b, d, m - 1, r - 1, s - 1))
    if n > 0:
        return power(b, d, m, r, s) + adjustment
    return power(b, d, n + 1, r, s) - adjustment


@cache
def coefficient(left, right, r, s):
    return sum(power(*left, i, j) * power(*right, r - i, s - j)
               for i in range(r + 1) for j in range(s + 1))


@cache
def expansion(group, o):
    """Rows for each exponent (a,b) of weight <= 1 somewhere in [1,3]."""
    r = o ^ (group + 1)
    other = [j for j in range(4) if j not in (r, o)]
    parameters = []
    for j in other:
        A = Fraction(determinant(j, o), determinant(r, o))
        B = Fraction(determinant(r, j), determinant(r, o))
        beta, delta = 2 * B / A, 4 / A**2
        require(beta.denominator == delta.denominator == 1)
        parameters.append((j, A, int(beta), int(delta)))

    rows = defaultdict(lambda: [0] * len(MONOMIALS))
    for col, v in enumerate(MONOMIALS):
        for sign in (-1, 1):
            u = [sign * x for x in v]
            a = sum(u) // 2 - u[r] - u[o]
            b = a + u[o]
            prefactor = sign * Fraction(2)**(a + b)
            factors = []
            for j, A, beta, delta in parameters:
                prefactor *= (-A)**(-u[j])
                factors.append((beta, delta, -u[j]))
            # At any alpha in [1,3] the minimum possible weight
            # of X^x Q^y is min(x,5*x)+y.
            x = a
            while min(x, 5*x) + b <= 1:
                for y in range(b, 2 - min(x, 5*x)):
                    vxy = coefficient(*factors, x - a, y - b)
                    if vxy:
                        rows[x, y][col] += prefactor * vxy
                x += 1
    # Row scaling by a power of two preserves zero and rank at each prime.
    result = {}
    for key, row in rows.items():
        scale = max(z.denominator for z in row)
        require(scale & (scale - 1) == 0)
        result[key] = [(j, int(z * scale)) for j, z in enumerate(row) if z]
    return result


def minors(rows):
    for (a, b, c), (d, e, f), (g, h, i) in combinations(rows, 3):
        yield a * (e*i - f*h) - b * (d*i - f*g) + c * (d*h - e*g)


def verify(slots, case, target, witnesses):
    require(target in range(3) and witnesses)
    if type(case) is tuple:
        # 0 gives (1,2), 1 gives [2,3].
        require(case[target] == 0)
        low = [i for i in range(3) if case[i] == 0]
        open_count = len(low)
        leading = [(1, -1), (0, 1), (-1, 3)]
    else:
        # Group 0 has slope in (2,3) or is fixed at 2 or 3.
        require(target == 0)
        low = []
        open_count = int(case == 0)
        leading = [(0, 1)]

    edges = sum(j >= 2 for j in slots)
    floors = [(5, 13, 17), (5, 13, 17), (5, 17, 41), (17, 41, 73)][edges]
    bound = 24 * (prod(floors) * prod(floors[:open_count]))**2
    for row in witnesses:
        require(len(row) == len(MONOMIALS) and all(type(c) is int for c in row))
        require(sum(map(abs, row)) < bound)

    for i, o in enumerate(slots):
        fixed = i == 0 and case in (2, 3)
        table = expansion(i, o)
        for (x, y), values in table.items():
            if fixed:
                cancel = (2 * case - 1) * x + y <= int(x != 0)
            elif i in low:
                cancel = min(x, 3*x) + y < 0 or (x, y) == (0, 0)
            else:
                cancel = min(3*x, 5*x) + y < 1
            if cancel:
                for row in witnesses:
                    require(sum(row[j] * c for j, c in values) == 0)
        if i == target:
            block = [[sum(row[j] * c for j, c in table[key]) for key in leading]
                     for row in witnesses]
            values = minors(block) if low else (r[0] for r in block)
            g = gcd(*values)
            require(g > 0)
            for p in (2, 3):
                while g % p == 0:
                    g //= p
            require(g == 1)


def main():
    global MONOMIALS
    patterns = {representative(o) for o in product(range(4), repeat=3)}
    cases = [m for m in product(range(2), repeat=3) if not all(m)] + [0, 2, 3]
    remaining = set(product(patterns, cases))
    require(len(remaining) == 200)
    count = 0
    with Path(__file__).with_name("witnesses.jsonl").open(encoding="ascii") as f:
        MONOMIALS = json.loads(next(f))
        for v in MONOMIALS:
            require(len(v) == 4 and all(type(x) is int for x in v) and sum(v) % 2 == 0)
        for line in f:
            slots, case, target, rows = json.loads(line)
            slots = tuple(slots)
            if isinstance(case, list):
                case = tuple(case)
            remaining.remove((slots, case))
            verify(slots, case, target, rows)
            count += len(rows)
    require(not remaining)
    print(f"Verified {len(patterns)} placements, {len(cases)} cases each, "
          f"{count} Laurent expressions.")


if __name__ == "__main__":
    main()
