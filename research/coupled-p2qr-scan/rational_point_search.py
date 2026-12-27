#!/usr/bin/env python3
"""Find rational points on the t3 resultants for bounded signed t1.

Factor each specialization over Q, including all degrees. For every
isolated rational t2, factor the gcd of the two original specialized
equations to obtain every finite rational t3. No denominator caps or
numerical root recognition are used. A vertical line in the projection
is recorded separately, with its lifts left unexamined.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import sympy as sp

from ledger_io import save_ledger
from torus_curve import (
    PATTERNS,
    T1,
    T2,
    T3,
    pattern_equations,
    pattern_key,
    projection_polynomial,
    selected_classes,
    signed_slopes,
    slopes_to_pattern_residuals,
)


def rational_points_on(F, bound_t1: int):
    """Yield (t1, t2) once per point, using None for a whole t2-line."""
    p = sp.Poly(F, T1, T2)
    for t1 in signed_slopes(bound_t1):
        a = sp.Rational(t1)
        specialized = p.eval(T1, a)
        if specialized.is_zero:
            yield a, None
        else:
            for b in sorted(specialized.ground_roots()):
                yield a, b


def rational_lifts(equations, a, b):
    """Return all rational t3, or None if both polynomials vanish identically."""
    f, g = (eq.eval({T1: a, T2: b}) for eq in equations)
    if f.is_zero and g.is_zero:
        return None
    return sorted(f.gcd(g).ground_roots())


def search_class(indices, bound):
    projections = {}
    curves = {}
    for pat in PATTERNS:
        eqs = pattern_equations(indices, *pat)
        projection = projection_polynomial(*eqs)
        # Reuse only the projection's points for identical polynomials
        # up to scalar. Compute lifts from each pattern's own equations.
        key = projection.monic()
        if key not in projections:
            projections[key] = list(rational_points_on(projection, bound))
        equations = [sp.Poly(eq, T1, T2, T3) for eq in eqs]
        vertical = []
        fibers = []
        for a, b in projections[key]:
            if b is None:
                vertical.append(str(a))
                continue
            roots = rational_lifts(equations, a, b)
            if roots is None:
                values = "all"
            else:
                for t in roots:
                    if slopes_to_pattern_residuals(indices, (a, b, t), *pat) != (0, 0):
                        raise ArithmeticError(f"Invalid lift at {(a, b, t)}")
                values = list(map(str, roots))
            fibers.append([str(a), str(b), values])
        curves[pattern_key(*pat)] = {"vertical_t1": vertical, "fibers": fibers}
    return curves


def _transforms(t):
    """Slopes after conjugation, unit rotations and multiplication by 1+i."""
    for s in (t, -t):
        yield from (s, -1 / s, (1 + s) / (1 - s), (s - 1) / (s + 1))


def _family(fibers, names):
    """Compress only if the same formulas give exactly every scanned row."""
    rows = {a: [] for a in names}
    for a, b, roots in fibers:
        if a not in names:
            continue
        code = names[a]
        if b not in code or roots == "all" or any(t not in code for t in roots):
            return None
        rows[a].append([code[b], sorted(code[t] for t in roots)])
    if not rows:
        return None
    first = sorted(next(iter(rows.values())))
    if first and all(sorted(row) == first for row in rows.values()):
        return first
    return None


def compact_report(report):
    """Lossless presentation of equal results after solving every pattern."""
    formulas = list(map(str, _transforms(T1)))
    names = {
        str(a): dict(zip(map(str, _transforms(a)), formulas))
        for a in signed_slopes(report["bound"]) if 0 < abs(a) < 1
    }
    compact = {key: value for key, value in report.items() if key != "classes"}
    compact["family"] = "[t2, list of t3] for every scanned t1 with 0 < |t1| < 1"
    compact["classes"] = {}
    for form, curves in report["classes"].items():
        groups = []
        for pat, curve in curves.items():
            family = _family(curve["fibers"], names)
            if family:
                curve = {
                    **curve,
                    "fibers": [r for r in curve["fibers"] if r[0] not in names],
                    "family": family,
                }
            for group in groups:
                if group["result"] == curve:
                    group["patterns"].append(pat)
                    break
            else:
                groups.append({"patterns": [pat], "result": curve})
        compact["classes"][form] = groups
    return compact


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=30)
    parser.add_argument("--classes", default="", help="comma-separated class forms")
    parser.add_argument("--json", type=Path)
    parser.add_argument("--raw", action="store_true", help="list fibers individually")
    args = parser.parse_args()
    report = {
        "bound": args.bound,
        "domain": "t1=b/a, gcd(a,b)=1, |b| <= a <= bound, a > 0",
        "slopes": len(signed_slopes(args.bound)),
        "vertical_t1": "all rational t2 on resultant, lifts unexamined",
        "fibers": "[t1, t2, list of rational t3 or 'all']",
        "classes": {},
    }
    for cls in selected_classes(args.classes):
        curves = search_class(cls["idx"], args.bound)
        report["classes"][cls["form"]] = curves
        vertical = sum(len(c["vertical_t1"]) for c in curves.values())
        isolated = sum(len(c["fibers"]) for c in curves.values())
        print(f"{cls['form']}: {vertical} vertical and {isolated} isolated "
              "projection hits across all patterns", flush=True)
    if args.json:
        save_ledger(args.json, report if args.raw else compact_report(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
