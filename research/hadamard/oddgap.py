"""Additional split-prime tests at one deficient edge with a square axis."""

from itertools import product
from math import isqrt


def check(q):
    fourth = {pow(x, 4, q) for x in range(1, q)}
    squares = {x * x % q for x in range(q)}
    assert not any(
        (1 + t) % q in fourth and (1 - t) % q in squares - {0} for t in fourth
    )

    # List the squares W in the norm-one group via Z^2, recording
    # their class modulo fourth powers by their first split component.
    i = next(x for x in range(q) if x * x % q == q - 1)
    groups = {False: set(), True: set()}
    for x, y in product(range(q), repeat=2):
        if (x * x + y * y) % q == 1:
            r, j = (x * x - y * y) % q, 2 * x * y % q
            groups[(r + i * j) % q in fourth].add((j, r))
    assert all(len(s) == (q - 1) // 4 for s in groups.values())
    hits = 0
    for bit in (True, False):
        joint = groups[bit]
        for (a, ra), (b, rb), (c, rc), (d, rd) in product(
            joint, joint, joint, groups[not bit]
        ):
            if (a + b - c) % q or (a - b - d) % q:
                continue
            hits += 1
            delta = (rc - rd) * pow(2, -1, q)
            assert not all((ra + s * delta) % q in squares for s in (1, -1))
    print(q, hits)


def candidate(p):
    return (
        p % 24 == 1
        and pow(2, (p - 1) // 4, p) == 1
        and all(pow(p, (q - 1) // 2, q) == 1 for q in (7, 17, 31, 47, 5, 41, 89))
        and all(p % x for x in range(2, isqrt(p) + 1))
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for q in (5, 41, 89):
        check(q)
    allowed = [p for p in range(73, 200000) if candidate(p)]
    assert allowed == [108649]
    print(allowed)
