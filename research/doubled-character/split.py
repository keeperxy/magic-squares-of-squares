"""Both factors at the full row are required in case 7."""

import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from checks import powers, v2
from cover import beta, tangent, triples
from full import multiply
from poles import RAYS, lift


def add(*polys):
    result = defaultdict(int)
    for poly in polys:
        for index, value in poly.items():
            result[index] += value
    return {k: v for k, v in result.items() if v}


def scale(poly, factor):
    return {k: v * factor for k, v in poly.items()}


def full_pole(terms):
    # Exponent pairs refer to T = 1/(D')^2 and the rotated M.
    a = multiply({(1, 2): 1, (0, 2): -1}, {(0, 4): 1, (1, 0): 1})
    b = multiply(
        {(0, 0): 2, (0, 2): 3, (1, 4): -2, (1, 2): -3},
        {(0, 4): 1, (1, 0): -1},
    )
    c = {(0, 8): 1, (2, 0): -1}
    plus, minus = add(a, b), add(a, scale(b, -1))
    equation = add(multiply(plus, minus), scale(multiply(c, c), -4))
    factor = {(0, 4): 1, (0, 3): -2, (0, 2): 2, (0, 1): -1, (0, 0): 1}
    unit = {(0, 12): -4, (0, 11): -8, (0, 10): -8, (0, 9): -4, (0, 8): -4}
    assert multiply(factor, unit) == {k: v for k, v in equation.items() if k[0] == 0}

    # Clear M^6 and (2C)^2 in the positive powers of D', then multiply by T^3.
    pieces = []
    for x, y, d, value in terms:
        if not d:
            continue
        poly = {(3 - d // 2, y + 6): value}
        assert y >= -6 and abs(x) <= 2
        for _ in range(abs(x)):
            poly = multiply(poly, plus if x > 0 else minus)
        for _ in range(2 - abs(x)):
            poly = multiply(poly, scale(c, 2))
        pieces.append(poly)

    remainder = add(*pieces)
    for _ in range(3):
        quotient = {}
        while head := [b for a, b in remainder if a == 0]:
            degree = max(head)
            assert degree >= 4
            term = {(0, degree - 4): remainder[0, degree]}
            quotient.update(term)
            remainder = add(remainder, scale(multiply(term, factor), -1))
        lower = {k: v for k, v in equation.items() if k[0]}
        tail = add(multiply(remainder, unit), scale(multiply(quotient, lower), -1))
        assert all(a > 0 for a, b in tail)
        remainder = {(a - 1, b): v for (a, b), v in tail.items()}


def other_poles(terms):
    # Use X with U = X^2 formally. Powers of X in the input are even.
    case = (7, 1, 1)
    direct = beta(case)
    dual = {(-x, -y): v for (x, y), v in direct.items()}
    terms_by_power = defaultdict(int)
    for a, b, d, value in terms:
        for sign in (-1, 1):
            poly = {(2 * sign * a, 0): value}
            for _ in range(3 - sign * d // 2):
                poly = multiply(poly, direct)
            for _ in range(3 + sign * d // 2):
                poly = multiply(poly, dual)
            for (x, y), v in poly.items():
                terms_by_power[x, 2 * y + sign * b] += v

    for w in RAYS:
        power = lift(case, w)
        totals = defaultdict(Fraction)
        for (x, y), value in terms_by_power.items():
            bound = 2 * w * x + y - 24 * abs(w)
            for j in range((bound + 1) // 2):
                for i, coeff in power(2 * x, j).items():
                    totals[bound - 2 * j, i] += value * coeff
        assert not any(totals.values())


def candidates(terms, sigma, rotation):
    x, y, z, k = tangent((7, sigma, (-1)**rotation))
    base = 3 if sigma == 1 else 2
    constant = linear = quadratic = 0
    for a, b, d, value in terms:
        phase = (rotation * b + 2 * a * int(sigma < 0)) % 4
        slope = 4 * a * x + b * y + 2 * d * z
        if phase % 2:
            linear += (1 if phase == 3 else -1) * value * slope
        else:
            signed = value if not phase else -value
            constant += signed
            quadratic += signed * slope**2
    if rotation % 2:
        assert v2(linear) < min(5 - k, 2 * base - 1, base - 1 + v2(quadratic))
        divisor = 2**(base + v2(linear))
    else:
        assert not linear and v2(quadratic) < min(6 - k, 2 * base - 2)
        divisor = 2**(2 * base - 1 + v2(quadratic))
    height = sum(abs(v) for a, b, d, v in terms)
    return {n for n in range(-height + (constant + height) % divisor, height + 1, divisor)
            if n != constant}


def residues(terms, sigma, p):
    table = powers(p)
    size = p + 1
    out = set()
    for x, y, z in triples((7, sigma, 1), p):
        u = 2 * x + int(sigma < 0) * (size // 2)
        for m in (y // 2, (y + size) // 2):
            out.add(sum(v * table[(a * u + b * m + d * z) % size][0]
                        for a, b, d, v in terms) % p)
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all proof checks are active.")
    terms = json.loads(Path(__file__).with_suffix(".json").read_text())
    for a, b, d, value in terms:
        assert all(type(v) is int for v in (a, b, d, value))
        assert d in (0, 2, 4, 6)
    full_pole(terms)
    other_poles(terms)
    for sigma in (1, -1):
        possible = set().union(*(candidates(terms, sigma, r) for r in range(4)))
        for p in (3, 7, 11, 19, 23, 31, 43, 47, 59, 67):
            if not possible:
                break
            allowed = residues(terms, sigma, p)
            possible = {n for n in possible if n % p in allowed}
        assert not possible
    print("Verified both factors on the full row in case 7.")
