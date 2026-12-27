#!/usr/bin/env python3
"""Exhaustive signed slope box for the 16 coupled Gaussian matrices.

For each row enumerate reduced b/a with |b| <= a <= H. Unit rotation
covers the other slopes (including infinity), since rho changes by a
sign and every exponent is even. Each ordered triple is counted as
written, including the equivalent endpoints -1 and 1.

Use integer arithmetic after clearing the same row denominators in all
columns. Only a triple satisfying the absolute sum/difference identity
can solve a pattern. Check every such pattern, count the repeated-entry
families, and re-embed every all-nonzero hit in the Gaussian integers.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

from ledger_io import save_ledger
from torus_curve import (
    PATTERNS,
    cmul,
    pattern_residuals,
    selected_classes,
    signed_slopes,
    unit as unit,
    unit_pows,
)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "prime-power-rigidity"))

from targeted_reconstruction import (  # noqa: E402
    center_root, exact_offsets, verify_candidate,
)


def row_values(slopes, row):
    """For each t=b/a return the four rho^(2j) scaled by (a^2+b^2)^(2m)."""
    m = max(map(abs, row))
    values = []
    for t in slopes:
        scale = (t.numerator**2 + t.denominator**2) ** (2 * m)
        powers = unit_pows(t)
        cols = []
        for j in row:
            x, y = powers[2 * j]
            x *= scale
            y *= scale
            if x.denominator != 1 or y.denominator != 1:
                raise ArithmeticError("Nonintegral scaled Gaussian column")
            cols.append((x.numerator, y.numerator))
        values.append(cols)
    return values


def coupled_triples(indices, slopes):
    """Yield every class-triple passing the exact unsigned coupling filter."""
    p, q, r = (row_values(slopes, row) for row in indices)
    for i, j in product(range(len(slopes)), repeat=2):
        # Reuse the four partial products for the whole third-slope loop.
        # Only the imaginary parts of the final products are needed.
        (a, b), (c, d), (e, f), (g, h) = map(cmul, p[i], q[j])
        for k, ((u, v), (w, x), (y, z), (s, t)) in enumerate(r):
            im0 = a * v + b * u
            im1 = c * x + d * w
            im2 = e * z + f * y
            plus, minus = abs(im0 + im1), abs(im0 - im1)
            if abs(im2) != plus and abs(im2) != minus:
                continue
            im3 = g * t + h * s
            if (abs(im2), abs(im3)) in ((plus, minus), (minus, plus)):
                yield (slopes[i], slopes[j], slopes[k]), (im0, im1, im2, im3)


def verification(indices, gens):
    v = verify_candidate(indices, gens)
    return {
        "offsets": list(exact_offsets(indices, gens)),
        "coupled": v.coupled,
        "squares": v.square_embeddings,
        "positive": v.positive,
        "distinct": v.distinct,
    }


def search(bound: int):
    slopes = signed_slopes(bound)
    table = selected_classes()
    report = {
        "bound": bound,
        "domain": "gcd(a,b)=1, |b| <= a <= bound, a > 0",
        "slopes": len(slopes),
        "triples": len(slopes)**3,
        "classes": len(table),
        "patterns": len(PATTERNS),
        "degenerate_class_triples": 0,
        "three_value_count": 0,
        "three_value_samples": [],
        "other_zero_offset_hits": [],
        "candidates": [],
    }
    for cls in table:
        for ts, ims in coupled_triples(cls["idx"], slopes):
            if not any(ims):
                # Each of these solves every pattern. Count once per class-triple.
                report["degenerate_class_triples"] += 1
                continue
            gens = [(t.denominator, t.numerator) for t in ts]
            scale = center_root(gens)**2
            for pat in PATTERNS:
                if pattern_residuals(ims, *pat) != (0, 0):
                    continue
                record = {
                    "form": cls["form"],
                    "role": cls["role"],
                    "slopes": [str(t) for t in ts],
                    "pattern": [1, *pat[:3], int(pat[3])],
                    "ims": [str(Fraction(v, scale)) for v in ims],
                }
                if 0 not in ims:
                    record["verification"] = verification(cls["idx"], gens)
                    report["candidates"].append(record)
                elif len({abs(v) for v in ims}) == 2:
                    # Zero and one positive offset magnitude give three values.
                    report["three_value_count"] += 1
                    if len(report["three_value_samples"]) < 20:
                        report["three_value_samples"].append(record)
                else:
                    report["other_zero_offset_hits"].append(record)
        print(f"Completed {cls['form']}", flush=True)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=12)
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()
    report = search(args.bound)
    print(f"{report['triples']} triples, "
          f"{report['degenerate_class_triples']} all-zero class-triples, "
          f"{report['three_value_count']} three-value pattern hits, "
          f"{len(report['other_zero_offset_hits'])} other zero-offset hits, "
          f"{len(report['candidates'])} all-nonzero pattern hits")
    for record in report["candidates"]:
        print(record)
    if args.json:
        save_ledger(args.json, report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
