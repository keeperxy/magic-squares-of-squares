"""Supplementary checks for agreement of lines 2 and 3."""

import json
from itertools import product
from pathlib import Path


def pole_bound():
    path = Path(__file__).resolve().parents[1] / "diagonal-series" / "forms.json"
    lo, hi, order, bound, forms = json.loads(path.read_text())[0]
    assert (lo, hi, order, bound, len(forms)) == (1, 3, 4, 1887, 2)
    shifts = (0, 2, 3, 3, 3, 3, 6, 8)
    for form in forms:
        assert min(min(j, -j - shifts[k]) for _, j, k, _ in form) == -6


def norm_identity(X, W):
    """Multiply the two values of Y^2 without taking any square root."""
    s, t, V = X * X, W * W, X * W
    J, K = 1 - s + V**2, 1 - t + V**2
    square = 9 * V**2 - J * K
    even = K**2 * (1 + s) + (V**2 + t) * (9 * V**2 + square) - 12 * V**2 * K
    odd = -6 * V * (V**2 + t) + 4 * V * K
    D = (
        (1 + s) ** 2
        + 4 * (s**3 - 9 * s**2 - 3 * s - 1) * t
        + (4 * s**4 + 18 * s**3 + 108 * s**2 + 18 * s + 4) * t**2
        + 4 * (s - 9 * s**2 - 3 * s**3 - s**4) * t**3
        + s**2 * (1 + s) ** 2 * t**4
    )
    assert even**2 - square * odd**2 == K**2 * D


def main():
    pole_bound()
    # Both sides have degree at most 12 in each of X and W.
    for X, W in product(range(13), repeat=2):
        norm_identity(X, W)
    # First three coefficients of the term linear in t in the square root.
    coeff = []
    for value in (-4, -12, -36):
        coeff.append(value // 2 - (coeff[-1] if coeff else 0))
    assert coeff == [-2, -4, -14]
    assert abs(coeff[0]) != abs(coeff[2])
    assert 2 * 141**2 < 16 * 64**2
    assert 4 * (2 * 64 * 2047 + 1) * 129 < 2 * 10**8
    assert 64 * 2047 + 24 + 2047 * 68 < 300000
    print("Both pole bounds, the norm identity and size checks verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
