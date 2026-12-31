"""Equal endpoint signs at a deficient midpoint."""

import json
from collections import defaultdict
from itertools import product
from pathlib import Path

from edge_intermediate import SHIFTS, check_pole, terms
from split_y_13 import HALF, ring


def divides(part, n):
    """Test Laurent polynomial divisibility by (1+t^2)^n."""
    coeff = {e: c for e, c in part.items() if c}
    if not coeff:
        return
    low = min(coeff)
    vals = [coeff.get(e, 0) for e in range(low, max(coeff) + 1)]
    for _ in range(n):
        for j in range(len(vals) - 1, 1, -1):
            vals[j - 2] -= vals[j]
        assert not any(vals[:2])
        vals = vals[2:]


def check_exception(coeff):
    shifted = [
        (i - SHIFTS[k][m][0], j - SHIFTS[k][m][1], m, c, k)
        for i, j, m, c, k in terms(coeff)
    ]
    cap = 11 - min(i for i, *_ in shifted)
    mon, _ = ring(cap)
    d, h = mon(2), mon(0, 2)
    y = -2 * (1 + HALF**2 * d**2 * (1 + 6 * h**2 + h**4 + 4 * d**2 * h**4)) ** HALF
    q = (y - d * (1 - h) ** 2) * (1 + d**2 * h) ** (-1)
    basis = [mon(), y, mon(), q, mon(), q, q * q]
    parts = defaultdict(lambda: defaultdict(int))
    for i, j, m, c, k in shifted:
        block = 0 if m < 2 else 1 + k if m < 4 else 3
        for (u, v, _), z in basis[m].items():
            if i + u < 12:
                parts[i + u, block][j + v] += c * z
    for (i, block), row in parts.items():
        if i < 0:
            assert not any(row.values())
        else:
            divides(row, (13 - i - int(block >= 2)) // 2)


def at_three(coeff):
    count = 0
    for a, t, y, s in product(range(4), (-1, 1), (-1, 1), (-1, 1)):
        v = -s * y
        vals = [1, y, s, v, 1, (-1) ** a * t * v * s, 1]
        value = sum(
            c * (1, 0, -1, 0)[a * i % 4] * t ** (j % 2) * vals[m]
            for (i, j, m), c in coeff.items()
        )
        assert value % 3
        count += 1
    return count


def main():
    rows = json.loads(Path(__file__).with_suffix(".json").read_text())
    coeff = {}
    for i, j, m, vs in rows:
        assert all(type(c) is int for c in (i, j, m, *vs)) and 0 <= m <= 6
        for n, c in enumerate(vs):
            if c:
                assert (i, j + n, m) not in coeff
                coeff[i, j + n, m] = c
    check_pole(coeff)
    check_exception(coeff)
    count = at_three(coeff)
    bound = sum(abs(c) * (1, 4, 4, 7, 16, 28, 49)[m] for (_, _, m), c in coeff.items())
    assert bound < 17**12
    print(len(coeff), count, bound, 17**12)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
