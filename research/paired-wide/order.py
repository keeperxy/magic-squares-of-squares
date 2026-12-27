"""Reproduce the ordering lemma. AI-generated and unrefereed, 2026-12-27."""

from collections import Counter
from itertools import combinations, permutations, product


def determinant(left, right):
    x, y = left
    u, v = right
    return x * v - y * u


def require(condition):
    if not condition:
        raise ArithmeticError("Ordering calculation failed")


def main():
    vectors = ((1, 1), (1, -1), (-1, 0), (0, -1))
    pairs = list(combinations(range(4), 2))
    # Each strict jump in a row contributes a positive pole order.
    # The unit adjacent ratio comes from the one omitted jump.
    for jumps, unit, top in (
        ((0, 1), (2, 3), [(0, 2), (0, 3)]),
        ((1, 2), (0, 1), [(0, 3), (1, 3)]),
    ):
        def support(pair):
            left, right = pair
            return [j for j in jumps if left <= j < right]

        require([ij for ij in pairs if not support(ij)] == [unit])
        require([ij for ij in pairs if len(support(ij)) == 2] == top)

    totals = Counter()
    for order in permutations(range(4)):
        for signs in product((-1, 1), repeat=4):
            d = {(i, j): signs[i] * signs[j] * determinant(
                vectors[order[i]], vectors[order[j]]) for i, j in pairs}
            h, l, r, f, g = (d[ij] for ij in ((0, 3), (0, 2), (1, 3), (0, 1), (2, 3)))
            bound = sum(map(abs, d.values()))
            require(bound == 7 and h != 0)
            for x, y in ((l, g), (r, f)):
                require(abs(x) * bound + abs(y * h) < 25)
            same = (order[0] < 2) == (order[3] < 2)
            require(abs(g * r - f * l) == 1 + int(same))
            if signs == (1, 1, 1, 1) and order in ((0, 2, 3, 1), (2, 0, 1, 3)):
                print(order, "gr, fl =", g * r, f * l)
            totals["same type" if same else "different types"] += 1
    print("Signed orders by endpoints", dict(totals))


if __name__ == "__main__":
    main()
