"""Axial orders with additional divisibility in the first few weights."""

import json
from math import isqrt
from pathlib import Path

from intermediate_high import order, polynomials, ring
from oddgap import candidate
from steep_edge import POWER, SIGNS, at_three, local, real_bound

# Each entry lists the dyadic signs, power, size exponent, B, and extra p-orders.
CASES = {
    "base1": (SIGNS[:2], 28, 141, 1, {108649: 1}),
    "base2": (SIGNS[2:], 28, 141, 1, {108649: 1}),
    "P73a": (SIGNS[:2], 28, 167, 2, {73: 11}),
    "P73b": (SIGNS[2:], 28, 167, 2, {73: 11}),
    "P89": (SIGNS, 20, 181, 2, {89: 12}),
    "P113": (SIGNS, 20, 163, 2, {113: 8}),
    "P233": (SIGNS, 20, 176, 2, {233: 7, 257: 6}),
    "P281": (SIGNS, 20, 167, 2, {281: 5, 337: 4, 353: 4}),
}


def layers(parts, gap, gains):
    """Check divisibility before specializing the order-15 grading."""
    P, _, _, M, N = parts

    def groups(poly):
        out = {}
        for (i, j), c in poly.to_dict().items():
            out.setdefault(j - 15 * i, []).append(int(c))
        return out

    for poly in (P, M):
        graded = groups(poly)
        lead = graded[min(graded)]
        assert len(lead) == 1 and all(lead[0] % p for p in gains)

    graded = groups(N)
    origin = min(graded)
    for p, extra in gains.items():
        for j in range((extra + gap - 1) // gap):
            modulus = p ** (extra - gap * j)
            assert all(x % modulus == 0 for x in graded.get(origin + j, []))


def verify(name, data, signs, power, target, gap, gains):
    assert len(data) == 8 and all(len(poly) == 31 for poly in data)
    assert all(len(row) == 31 for poly in data for row in poly)
    assert all(type(x) is int for poly in data for row in poly for x in row)
    real_bound(data, 1 << (target + power))
    residues = at_three(data)
    h, t = ring.gens()
    X = 2 * h**3 * (t * t - 1) * (t * t + 6 * t + 1)
    Y = (2 * h - 1) * h**2
    parts = polynomials(data)
    orders = [order(parts, -1, 0, X), order(parts, 0, 1, Y)]
    reflected = [
        [[(-c if i in (2, 3, 4, 5) else c) for c in row] for row in poly]
        for i, poly in enumerate(data)
    ]
    parts = polynomials(reflected)
    orders += [order(parts, -1, 0, X), order(parts, -15, 1, -2 * h**3)]
    assert orders == [0, 0, 0, 8]
    layers(parts, gap, gains)
    assert all(p ** (8 * gap + r) > 1 << target for p, r in gains.items())
    assert 0 < power <= POWER == 40
    for sign in signs:
        for i in range(20):
            for j in range(20 - i):
                assert local(data, sign, 16 * i, 16 * j) % (1 << power) == 0
    print(name, orders, 210 * len(signs), residues, flush=True)


def main():
    assert 2**141 < min(73**24, 512**16, 210000**8)
    assert [p for p in range(73, 210000) if candidate(p)] == [108649]
    small = [
        p
        for p in range(73, 512, 8)
        if pow(2, (p - 1) // 4, p) == 1 and all(p % d for d in range(2, isqrt(p) + 1))
    ]
    assert small == [73, 89, 113, 233, 257, 281, 337, 353]
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert data.keys() == CASES.keys()
    for name, spec in CASES.items():
        verify(name, data[name], *spec)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
