"""Two axial obstructions near the remaining full edge direction."""

import json
from math import gcd, isqrt
from pathlib import Path

from steep_edge import at_three, real_bound, ring, substitute


def polynomials(data):
    n = len(data[0]) - 1
    h, t = ring.gens()
    C, E = (t + 1) ** 2, t * t - 1
    a = 4 * t - h * C
    F = (
        h
        * (h * (C + 4 * t) - 4 * t)
        * a
        * (64 * h * (1 - h) ** 2 * t * t + (1 - 2 * h) ** 2 * C * a)
    )
    B = 16 * t * t * (1 - h)
    v = substitute(data, h, C * a, B)
    P = B * (
        16 * t * t * v[0] + 4 * t * h * C * v[1] + 4 * t * h * E * v[2] + E * a * v[3]
    )
    Q = 16 * t * t * v[4] + 4 * t * C * v[5] + 4 * t * E * v[6] + h * C * E * v[7]
    M = 256 * t**4 * (1 - h) * B**n
    return P, Q, F, M, P**2 - F * Q**2


def order(parts, u, w, leading, extra=False):
    P, Q, F, M, norm = parts

    def degree(poly):
        return min(u * i + w * j for i, j in poly.to_dict())

    def layer(poly, index=0):
        d = degree(poly) + index
        return ring.from_dict(
            {(i, j): c for (i, j), c in poly.to_dict().items() if u * i + w * j == d}
        )

    assert layer(F) == leading**2
    assert layer(P) == -layer(Q) * leading
    if extra:
        for poly in (P, M):
            values = list(layer(poly).to_dict().values())
            assert len(values) == 1
            assert gcd(int(values[0]), 73 * 89 * 113) == 1
        for j, divisor in enumerate((73**4 * 89**3 * 113**2, 73**2 * 89)):
            assert all(int(x) % divisor == 0 for x in layer(norm, j).to_dict().values())
    return int(degree(norm) - degree(P) - degree(M))


def verify(data, n, u, reflect, bound):
    assert len(data) == 8 and all(len(poly) == n + 1 for poly in data)
    assert all(len(row) == n + 1 for poly in data for row in poly)
    assert all(type(x) is int for poly in data for row in poly for x in row)
    real_bound(data, bound)
    residues = at_three(data)
    h, t = ring.gens()
    X = 2 * h**3 * (t * t - 1) * (t * t + 6 * t + 1)
    Y = (2 * h - 1) * h**2
    parts = polynomials(data)
    orders = [order(parts, -1, 0, X), order(parts, 0, 1, Y)]
    if reflect:
        reflected = [
            [[(-c if i in (2, 3, 4, 5) else c) for c in row] for row in poly]
            for i, poly in enumerate(data)
        ]
        parts = polynomials(reflected)
        orders.append(order(parts, -1, 0, X))
    orders.append(order(parts, -u, 1, -2 * h**3, extra=reflect))
    assert all(d == 0 for d in orders[:-1]) and orders[-1] == 8
    print(n, u, orders, residues)


def main():
    smaller = [
        p
        for p in range(73, 200, 8)
        if pow(2, (p - 1) // 4, p) == 1 and all(p % d for d in range(2, isqrt(p) + 1))
    ]
    assert smaller == [73, 89, 113]
    assert 73**16 < 2**122 < min(108649**8, 73**24, 200**16, 73**20, 89**19, 113**18)
    negative, positive = json.loads(Path(__file__).with_suffix(".json").read_text())
    verify(negative, 23, 4, False, 73**16)
    verify(positive, 26, 23, True, 2**122)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
