#!/usr/bin/env python3
"""Exact Gaussian slope equations and their plane resultants.

For each of the 16 index matrices and 16 fixed-e0 patterns, eliminate t3
and factor the resultant over Q. Its vanishing is necessary for a rational
lift. The factors alone say nothing about lifts or geometric genus.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from ledger_io import save_ledger  # noqa: E402
from test_coupled_p2qr_scan import load_table_classes  # noqa: E402

T1, T2, T3 = SLOPES = sp.symbols("t1 t2 t3", rational=True)
PATTERNS = tuple(product((1, -1), (1, -1), (1, -1), (False, True)))


def pattern_key(e1, e2, e3, swap):
    return f"e=({e1},{e2},{e3}),swap={int(swap)}"


def selected_classes(forms=""):
    table = [c for c in load_table_classes() if not c["excluded"]]
    if not forms:
        return table
    wanted = set(forms.split(","))
    missing = wanted.difference(c["form"] for c in table)
    if missing:
        raise ValueError(f"Unknown class forms: {sorted(missing)}")
    return [c for c in table if c["form"] in wanted]


def signed_slopes(bound: int) -> list[Fraction]:
    """Primitive b/a with |b| <= a <= bound, including both endpoints."""
    if bound < 1:
        raise ValueError("The slope height must be positive")
    return sorted(
        Fraction(b, a)
        for a in range(1, bound + 1)
        for b in range(-a, a + 1)
        if gcd(a, b) == 1
    )


def cmul(p, q):
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def unit(t):
    """rho(t) = (1 + it)^2/(1 + t^2), exactly in Q(i)."""
    t = Fraction(t)
    t2 = t * t
    return ((1 - t2) / (1 + t2), 2 * t / (1 + t2))


def unit_pows(t):
    """Powers of rho through +/-4, with inversion by conjugation."""
    u = unit(t)
    u2 = cmul(u, u)
    powers = {0: (Fraction(1), Fraction(0))}
    for k, z in enumerate((u, u2, cmul(u2, u), cmul(u2, u2)), start=1):
        powers[k] = z
        powers[-k] = (z[0], -z[1])
    return powers


def slope_imaginaries(indices, tvals):
    """Four signed Im(z_c^2 / e^2) in Q."""
    p, q, r = map(unit_pows, tvals)
    return tuple(
        cmul(cmul(p[2 * i], q[2 * j]), r[2 * k])[1]
        for i, j, k in zip(*indices)
    )


def pattern_residuals(ims, e1, e2, e3, swap):
    se, de = (3, 2) if swap else (2, 3)
    return (
        e2 * ims[se] - ims[0] - e1 * ims[1],
        e3 * ims[de] - ims[0] + e1 * ims[1],
    )


def slopes_to_pattern_residuals(indices, tvals, e1, e2, e3, swap):
    """Exact rational residuals, before clearing denominators."""
    return pattern_residuals(slope_imaginaries(indices, tvals), e1, e2, e3, swap)


def normalized_column_real_imag(indices, column, ts=SLOPES):
    """Return Gaussian numerator and denominator of prod_s rho_s^(2 j_sc)."""
    num = (1, 0)
    for row, t in zip(indices, ts):
        j = row[column]
        for _ in range(2 * abs(j)):
            num = cmul(num, (1, t if j > 0 else -t))
    return num, (num[0], -num[1])


@lru_cache(maxsize=1)
def _cleared_imaginaries(indices):
    """Multiply every column by the same positive polynomial D."""
    maxima = [max(map(abs, row)) for row in indices]
    ims = []
    for c in range(4):
        num, _ = normalized_column_real_imag(indices, c)
        # den = conj(num), so Im(num/den) = Im(num^2)/N(num).
        # N(num) has exponent 2*abs(j_sc) on each 1+t_s^2.
        im = 2 * num[0] * num[1]
        for row, m, t in zip(indices, maxima, SLOPES):
            im *= (1 + t**2) ** (2 * (m - abs(row[c])))
        ims.append(sp.expand(im))
    return tuple(ims)


def pattern_equations(indices, e1, e2, e3, swap):
    """D times both residuals, D = prod_s (1+t_s^2)^(2 max_c |j_sc|)."""
    ims = _cleared_imaginaries(tuple(map(tuple, indices)))
    return pattern_residuals(ims, e1, e2, e3, swap)


def projection_polynomial(eq1, eq2, eliminate=T3):
    """Return R with Res_eliminate(eq1, eq2) = R^2 for t2 or t3.

    Each quartic is a binary quadratic in (1-t^2, t). For a term
    a*(1-t^2)^2 + b*(1-t^2)*t + c*t^2 use a*x^2 + b*x + c.
    The resultant of the two substituted quadratics is the square of
    their quadratic resultant (see coupled-curves.md).
    """
    if eliminate not in (T2, T3):
        raise ValueError("Only t2 and t3 have the quadratic substitution")
    other = T2 if eliminate == T3 else T3

    def quadratic(eq):
        f = sp.Poly(eq, eliminate)
        a, b = f.nth(0), f.nth(1)
        if f.degree() != 4 or f.nth(4) != a or f.nth(3) != -b:
            raise ValueError("Expected a quartic in the eliminated slope")
        c = f.nth(2) + 2 * a
        return sp.Poly(a * eliminate**2 + b * eliminate + c, eliminate, T1, other)

    result = quadratic(eq1).resultant(quadratic(eq2))
    if result.is_zero:
        raise ValueError("Identically zero resultant")
    return result


def plane_curve(indices, e1, e2, e3, swap, eliminate=T3):
    """Factored plane resultant, including multiplicities."""
    equations = pattern_equations(indices, e1, e2, e3, swap)
    return sp.factor(projection_polynomial(*equations, eliminate).as_expr())**2


def component_degrees(F) -> list[int]:
    """Total degrees of distinct irreducible factors over Q."""
    return sorted(sp.Poly(f).total_degree() for f, _ in sp.factor_list(F)[1])


def search_pattern_solutions(indices, bound: int = 6):
    """Small exhaustive signed box for correspondence examples."""
    hits = []
    for tvals in product(signed_slopes(bound), repeat=3):
        ims = slope_imaginaries(indices, tvals)
        for pat in PATTERNS:
            if pattern_residuals(ims, *pat) == (0, 0):
                hits.append({
                    "slopes": [str(t) for t in tvals],
                    "pattern": [1, *pat[:3], int(pat[3])],
                })
    return hits


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classes", default="", help="comma-separated class forms")
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()
    report = {}
    for c in selected_classes(args.classes):
        degrees = {}
        for pat in PATTERNS:
            eqs = pattern_equations(c["idx"], *pat)
            factors = projection_polynomial(*eqs).factor_list()[1]
            degrees[pattern_key(*pat)] = sorted(
                f.total_degree() for f, _ in factors
            )
        report[c["form"]] = {"role": c["role"], "degrees": degrees}
        sizes = sorted({tuple(v) for v in degrees.values()})
        print(f"{c['form']} ({c['role']}): degree tables {sizes}", flush=True)
    if args.json:
        save_ledger(args.json, report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
