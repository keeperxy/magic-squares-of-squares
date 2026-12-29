"""Finite Laurent certificates for balancing the six primitive row products."""
from fractions import Fraction
from functools import cache
from itertools import permutations
from math import gcd, prod
import json
from pathlib import Path


DIRECTIONS = tuple(permutations((-1, 2, -2)))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def integer(r):
    require(r.denominator == 1, "Nonintegral series after rescaling")
    return int(r)


def sine_targets(corner, missing, a, m):
    """Solve the two linear offset relations from A and the missing slot M."""
    if corner:
        return ((m, a+m, a-m), (m-a, m, 2*a-m), (a-m, 2*a-m, m))[missing]
    return ((m, Fraction(a+m, 2), Fraction(a-m, 2)),
            (2*m-a, m, a-m), (a-2*m, a-m, m))[missing]


def series(corner, direction, length):
    """Expand V_j = t^v_j * lead_j * unit_j(t/4) for j = B,C,D."""
    m = direction.index(-1)
    i = direction.index(-2)
    j = direction.index(2)
    a = tuple(map(Fraction, sine_targets(corner, m, -1, 0)))
    lead = [None] * 3
    lead[i] = a[i]
    lead[j] = -1 / a[j]
    lead[m] = 1 / (lead[i] * lead[j])
    unit = [[1] + [0]*(length-1) for _ in range(3)]
    inv = [[1] + [0]*(length-1) for _ in range(3)]

    def coefficient(p, q, k):
        return sum(p[r] * q[k-r] for r in range(k+1))

    for k in range(1, length):
        missing = 4*lead[m]*unit[m][k-1]
        if k >= 3:
            missing -= 64*inv[m][k-3] / lead[m]
        target = sine_targets(corner, m, 256 if k == 4 else 0, missing)
        for h, f, g in ((i, unit[i], inv[i]), (j, inv[j], unit[j])):
            value = target[h]
            if k >= 4:
                value += 256*g[k-4] / a[h]
            f[k] = integer(value / a[h])
            g[k] = -coefficient(f, g, k)
        unit[m][k] = coefficient(inv[i], inv[j], k)
        inv[m][k] = coefficient(unit[i], unit[j], k)
    return lead, unit


def expansion(corner, direction, d, h):
    """Return a function computing 16*4^d times a Laurent column at t=4z."""
    length = d+h
    lead, unit = series(corner, direction, length)

    @cache
    def products(delta):
        if not any(delta):
            return [1] + [0]*(length-1)
        j = next(i for i, t in enumerate(delta) if t)
        rest = list(delta)
        rest[j] -= 1
        x, y = unit[j], products(tuple(rest))
        return [sum(x[r]*y[k-r] for r in range(k+1)) for k in range(length)]

    def column(exponent):
        out = [0]*length
        for sign in (-1, 1):
            t = tuple(sign*i for i in exponent)
            delta = tuple(i-min(t) for i in t)
            require(max(delta) <= 4, "Spread too large")
            start = d + sum(x*y for x, y in zip(direction, t))
            require(start >= 0, "Pole order too high")
            if start >= length:
                continue
            scale = integer(16*sign*prod(r**k for r, k in zip(lead, delta))) * 4**start
            vals = products(delta)
            for k in range(length-start):
                out[start+k] += scale*vals[k]
        return out
    return column


def high(k, j, power):
    """Exponent of t^-k (t^2 V_j)^power in the three V variables."""
    return tuple(k-2*power+power*(i == j) for i in range(3))


def check_witness(d, h, branches, target, lead, bound, data, upper):
    """Expand a witness, recovering the high terms by triangular cancellation."""
    length = d+h
    tail = [[0]*length for _ in DIRECTIONS]
    height = 0

    def add(e, c):
        nonlocal height
        require(type(c) is int, "Expected integer coefficient")
        if not c:
            return
        height += abs(c)
        for f, residual in zip(branches, tail):
            for i, t in enumerate(f(e)):
                residual[i] += c*t

    require(set(data) == {"high", "low"} and len(data["high"]) == (d-8)*(5 if upper else 1),
            "Malformed compressed polynomial")
    for x, y, z, c in data["low"]:
        require(all(type(t) is int for t in (x, y, z)), "Expected integer exponents")
        add((x, y, z), c)

    require(all(type(c) is int for c in data["high"]), "Non-integral high term")
    stream = iter(data["high"])
    for k in range(d, 8, -1):
        first = next(stream)
        for j in range(3):
            equations = []
            for v, residual, row in zip(DIRECTIONS, tail, lead):
                if v[j] == -2 and ((v == target) == upper):
                    # c_1 + lead_j c_2 = -[t^-k]previous / lead_j.
                    b = -residual[d-k] / (16*4**(d-k)*row[j])
                    equations.append((row[j], b))
            if not equations:
                c1, c2 = next(stream), next(stream)
            elif len(equations) == 1:
                a, b = equations[0]
                c1 = first
                c2 = (b-c1)/a
            else:
                (a, b), (u, v) = equations
                c2 = (v-b)/(u-a)
                c1 = b-a*c2
            add(high(k, j, 1), integer(c1))
            add(high(k, j, 2), integer(c2))

    require(height < bound, "Height estimate failed")
    for v, residual in zip(DIRECTIONS, tail):
        if (v == target) == upper:
            require(not any(residual), "Order of vanishing too small")
    ref = (target[0], target[2], target[1]) if upper else target
    return tail[DIRECTIONS.index(ref)][0], height


def run_case(corner, d, h, bound, witnesses, upper=False):
    require(len(witnesses) == 3, "Expected three targets up to symmetry")
    leads = [series(corner, v, 1)[0] for v in DIRECTIONS]
    branches = [expansion(corner, v, d, h) for v in DIRECTIONS]
    for v, group in zip(DIRECTIONS[::2], witnesses):
        checked = [check_witness(d, h, branches, v, leads, bound, w, upper) for w in group]
        common = gcd(*(a for a, _ in checked))
        require(common.bit_count() == 1, "Odd common factor in leading coefficients")
        print("corner" if corner else "edge", "upper" if upper else "lower",
              v, len(group), "witnesses verified")


def main():
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    require(set(data) == {"edge", "corner"}, "Both profiles required")
    for profile, d, h, c, u in (
            ("edge", 126, 21, Fraction(31, 10), 2),
            ("corner", 144, 24, 7, 4)):
        corner = profile == "corner"
        require(set(data[profile]) == {"lower", "upper"}, "Missing bound")
        run_case(corner, d, h, c**(2*(d+h)), data[profile]["lower"])
        run_case(corner, 25, 100, u**250, data[profile]["upper"], upper=True)


if __name__ == "__main__":
    main()
