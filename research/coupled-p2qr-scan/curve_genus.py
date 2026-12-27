#!/usr/bin/env python3
"""Run Singular on individual Q-factors of specified slope resultants.

Report only the projection, class and pattern actually computed. A smooth
rational point on a Q-irreducible factor certifies geometric irreducibility.
Without such a witness the raw genus output needs further interpretation.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from itertools import product
from pathlib import Path

from ledger_io import save_ledger
from torus_curve import (
    PATTERNS,
    T2,
    T3,
    pattern_equations,
    pattern_key,
    projection_polynomial,
    selected_classes,
)


def smooth_grid_point(f):
    """Look for a smooth affine Q-point among the unit slopes and zero."""
    fx, fy = (f.diff(v) for v in f.gens)
    for xy in product((0, -1, 1), repeat=2):
        if f(*xy) == 0 and (fx(*xy) != 0 or fy(*xy) != 0):
            return list(xy)
    return None


def singular_genus(f, timeout: int) -> int:
    """Return normal.lib::genus on the homogenization of a bivariate ZZ Poly."""
    d = f.total_degree()
    terms = [
        f"({c})*x^{i}*y^{j}*z^{d-i-j}"
        for (i, j), c in f.terms()
    ]
    script = (
        'LIB "normal.lib";\n'
        'ring r = 0,(x,y,z),dp;\n'
        'ideal I = ' + ' + '.join(terms) + ';\n'
        'print("GENUS=" + string(genus(I)));\n'
        'quit;\n'
    )
    proc = subprocess.run(
        ["Singular", "-q", "--no-rc", "--cpus=1", "--threads=1", "--flint-threads=1"],
        input=script, capture_output=True, text=True, timeout=timeout, check=True,
    )
    # hnoether.lib may reuse a temporary ring name. Preserve the
    # diagnostic and still require exactly one tagged integer result.
    output = []
    for line in proc.stdout.splitlines():
        if line.startswith("// ** redefining EXTHNEring("):
            print(line, file=sys.stderr)
        else:
            output.append(line)
    match = re.fullmatch(r"GENUS=(-?\d+)", "\n".join(output).strip())
    if not match or proc.stderr:
        raise RuntimeError(f"Unexpected Singular output: {proc.stdout[-500:]} "
                           f"{proc.stderr[-300:]}")
    return int(match[1])


def main(eliminate=T3) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classes", required=True, help="comma-separated class forms")
    parser.add_argument("--pattern", type=int, nargs=4, action="append",
                        metavar=("E1", "E2", "E3", "SWAP"), required=True,
                        help="three signs and 0 or 1 for swap (repeatable)")
    parser.add_argument("--timeout", type=int, default=600, help="seconds per factor")
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()
    patterns = [tuple(pat) for pat in args.pattern]
    if any(pat not in PATTERNS for pat in patterns):
        parser.error("Expected signs +/-1 followed by swap 0 or 1")

    report = {
        "eliminate": str(eliminate),
        "coordinates": ["t1", str(T2 if eliminate == T3 else T3)],
        "method": "Singular normal.lib genus on homogenized Q-factors",
        "classes": {},
    }
    for cls in selected_classes(args.classes):
        curves = {}
        for pat in patterns:
            eqs = pattern_equations(cls["idx"], *pat)
            factors = projection_polynomial(*eqs, eliminate).factor_list()[1]
            info = []
            for f, mult in factors:
                point = smooth_grid_point(f)
                genus = singular_genus(f, args.timeout)
                info.append({
                    "degree": f.total_degree(),
                    "resultant_multiplicity": 2 * mult,
                    "smooth_grid_point": point,
                    "singular_genus": genus,
                })
                print(cls["form"], pattern_key(*pat), info[-1], flush=True)
            curves[pattern_key(*pat)] = info
        report["classes"][cls["form"]] = curves
    if args.json:
        save_ledger(args.json, report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
