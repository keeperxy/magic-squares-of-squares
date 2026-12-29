"""One more slope interval. Proposed AI-generated proof, unrefereed."""
from itertools import product

from check import PATTERNS, STATS, attempt, check, prescription, use


def extend():
    patterns = [(3, 4), (4, 3), (4, 4)]
    for upper, source, h in [((4, 6), 'basis.txt', 24), ((6, None), 'longer.txt', 30)]:
        use(prescription(source))
        refined = 0
        for i, s, (a, b) in product(range(3), PATTERNS, patterns):
            limits = [(a, a+1), (b, b+1)]
            limits.insert(i, upper)
            if attempt(s, i, limits, h):
                continue
            refined += 1
            for x, y in product([a, (a+1, a+1)], [b, (b+1, b+1)]):
                limits = [x, y]
                limits.insert(i, upper)
                check(attempt(s, i, limits, 36))
        print("Through five, target", upper, "refined", refined, dict(STATS), flush=True)


if __name__ == "__main__":
    extend()
