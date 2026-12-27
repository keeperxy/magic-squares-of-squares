"""Regression checks for the normalized Gaussian phases and bounded searches."""

from __future__ import annotations

import json
import sys
import unittest
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path

import sympy as sp

from curve_genus import smooth_grid_point
from rational_point_search import rational_lifts, rational_points_on
from slope_search import coupled_triples, unit
from torus_curve import (
    PATTERNS,
    SLOPES,
    T1,
    T2,
    T3,
    pattern_equations,
    pattern_key,
    projection_polynomial,
    search_pattern_solutions,
    selected_classes,
    signed_slopes,
    slope_imaginaries,
    slopes_to_pattern_residuals,
)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "prime-power-rigidity"))

from targeted_reconstruction import (  # noqa: E402
    center_root,
    column_monomial,
    verify_candidate,
)

CLASSES = {c["form"]: c["idx"] for c in selected_classes()}
CFF = "I0:0000/0011/0101"
EFC = "I2:0000/0101/*001"
EFE = "I2:0000/0011/01*0"
KEYS = {pattern_key(*pat) for pat in PATTERNS}


def ledger(name):
    return json.loads((HERE / name).read_text())


def generators(ts):
    return [(t.denominator, t.numerator) for t in ts]


class CurveCorrespondence(unittest.TestCase):
    def test_gaussian_phase(self):
        self.assertEqual(unit(1), (0, 1))
        self.assertEqual(unit(Fraction(-1, 2)), (Fraction(3, 5), Fraction(-4, 5)))
        ts = (Fraction(1, 2), Fraction(-2, 3), Fraction(1, 4))
        gens = generators(ts)
        for form, idx in CLASSES.items():
            ims = tuple(
                Fraction(column_monomial(idx, gens, c)[1], center_root(gens)**2)
                for c in range(4)
            )
            self.assertEqual(slope_imaginaries(idx, ts), ims, form)
            for pat in PATTERNS:
                self.assertEqual(slopes_to_pattern_residuals(idx, (0, 0, 0), *pat),
                                 (0, 0), (form, pat))

    def test_audit_denominator_example(self):
        # Adding the four unscaled numerators gave first residual 18.
        idx = CLASSES[EFC]
        ts = (1, 0, sp.Rational(1, 2))
        pat = (1, -1, 1, False)
        self.assertEqual(slope_imaginaries(idx, ts),
                         tuple(Fraction(v, 25) for v in (0, -24, 24, 24)))
        self.assertEqual(slopes_to_pattern_residuals(idx, ts, *pat), (0, 0))
        eqs = pattern_equations(idx, *pat)
        self.assertEqual([eq.subs(dict(zip(SLOPES, ts))) for eq in eqs], [0, 0])
        self.assertEqual(projection_polynomial(*eqs)(1, 0), 0)
        polys = [sp.Poly(eq, *SLOPES) for eq in eqs]
        self.assertIsNone(rational_lifts(polys, 1, 0))  # every t3 works here

    def test_signed_nonzero_residuals_scale_by_one_denominator(self):
        ts = (sp.Rational(-1, 2), sp.Rational(2, 3), sp.Rational(-1, 4))
        scale = prod((1 + t**2)**n for t, n in zip(ts, (4, 2, 2)))
        for form in (CFF, EFC, "I2:0000/*001/01*1", "I2:0000/010*/011*"):
            idx = CLASSES[form]
            pat = (-1, 1, -1, True)
            eqs = pattern_equations(idx, *pat)
            residuals = slopes_to_pattern_residuals(idx, ts, *pat)
            self.assertEqual([sp.Poly(eq, *SLOPES)(*ts) for eq in eqs],
                             [scale * v for v in residuals], form)

    def test_signed_box_matches_integer_monomials(self):
        slopes = signed_slopes(2)
        self.assertEqual(slopes, [-1, Fraction(-1, 2), 0, Fraction(1, 2), 1])
        idx = CLASSES[EFC]
        expected = {}
        for ts in product(slopes, repeat=3):
            gens = generators(ts)
            if verify_candidate(idx, gens).coupled:
                expected[ts] = tuple(column_monomial(idx, gens, c)[1] for c in range(4))
        self.assertEqual(dict(coupled_triples(idx, slopes)), expected)
        hits = search_pattern_solutions(idx, bound=2)
        self.assertEqual({tuple(map(Fraction, h["slopes"])) for h in hits}, set(expected))
        self.assertIn({"slopes": ["1", "0", "-1/2"], "pattern": [1, 1, -1, 1, 0]}, hits)

    def test_height_20_counts_and_sample(self):
        run = ledger("slope_search_20.json")
        self.assertEqual((run["bound"], run["slopes"], run["triples"]), (20, 257, 257**3))
        self.assertEqual((run["classes"], run["patterns"]), (16, 16))
        self.assertEqual(run["degenerate_class_triples"], 16 * 3**3)
        self.assertEqual(run["three_value_count"], 60832)
        self.assertEqual(run["candidates"], [])
        self.assertEqual(run["other_zero_offset_hits"], [])
        for row in run["three_value_samples"]:
            idx = CLASSES[row["form"]]
            ts = tuple(map(Fraction, row["slopes"]))
            self.assertEqual(list(map(str, slope_imaginaries(idx, ts))), row["ims"])
            self.assertEqual(slopes_to_pattern_residuals(idx, ts, *row["pattern"][1:]), (0, 0))
            self.assertEqual(len(set(verify_candidate(idx, generators(ts)).entries)), 3)


class ProjectionData(unittest.TestCase):
    def test_quadratic_reduction_matches_direct_quartic_elimination(self):
        eqs = pattern_equations(CLASSES[CFF], 1, 1, 1, False)
        for t, other in ((T3, T2), (T2, T3)):
            # An ordinary specialization keeps the direct Sylvester calculation small.
            pair = (sp.Rational(1, 2), sp.Rational(-1, 3))
            f, g = (sp.Poly(eq.subs({T1: pair[0], other: pair[1]}), t) for eq in eqs)
            self.assertEqual((f.degree(), g.degree()), (4, 4))
            r = projection_polynomial(*eqs, t)(*pair)
            self.assertNotEqual(r, 0)
            self.assertEqual(r**2, f.resultant(g))

    def test_factor_pin(self):
        form = "I2:0000/*001/01*1"
        pat = (1, 1, 1, False)
        eqs = pattern_equations(CLASSES[form], *pat)
        factors = projection_polynomial(*eqs).factor_list()[1]
        self.assertEqual({f.as_expr() for f, m in factors if f.total_degree() == 1},
                         {T1, T1 - 1, T1 + 1})
        expected = ledger("torus_curve_degrees.json")[form]["degrees"][pattern_key(*pat)]
        self.assertEqual(sorted(f.total_degree() for f, m in factors), expected)
        self.assertEqual(expected, [1, 1, 1, 43])

    def test_all_degree_tables(self):
        table = ledger("torus_curve_degrees.json")
        self.assertEqual(set(table), set(CLASSES))
        # Count all patterns, keeping equal-degree factors within a pattern.
        expected = {
            CFF: {(23,): 16},
            "I0:0000/0101/0110": {(23,): 16},
            "I2:0000/*001/01*1": {(1, 1, 1, 43): 8, (46,): 8},
            "I2:0000/*001/010*": {(1, 1, 44): 8, (1, 45): 8},
            "I2:0000/*011/01*1": {(1, 1, 1, 43): 8, (46,): 8},
            "I2:0000/*011/011*": {(1, 1, 44): 8, (1, 45): 8},
            EFE: {(1, 2, 2, 2, 39): 8, (46,): 8},
            "I2:0000/0011/010*": {(46,): 16},
            "I2:0000/0011/0101": {(23,): 16},
            "I2:0000/01*0/01*1": {(1, 1, 1, 40): 8, (46,): 8},
            "I2:0000/010*/011*": {(1, 1, 1, 2, 2, 32): 8, (46,): 8},
            EFC: {(44,): 4, (46,): 12},
            "I2:0000/0101/*011": {(44,): 4, (46,): 12},
            "I2:0000/0101/00*1": {(1, 2, 2, 2, 39): 8, (46,): 8},
            "I2:0000/0101/01*0": {(46,): 16},
            "I2:0000/0101/0110": {(23,): 16},
        }
        for form, entry in table.items():
            self.assertEqual(set(entry["degrees"]), KEYS, form)
            self.assertEqual(Counter(map(tuple, entry["degrees"].values())),
                             expected[form], form)

    def test_projection_specific_genus_samples(self):
        # No Singular runs in the regression suite. Check the actual factors
        # and witnesses attached to the four offline computations.
        for filename, var in (("curve_genus.json", T3), ("curve_genus2.json", T2)):
            data = ledger(filename)
            self.assertEqual(data["eliminate"], str(var))
            samples = data["classes"][CFF]
            for pat, genus in (((1, 1, 1, False), 101), ((1, -1, -1, False), 85)):
                eqs = pattern_equations(CLASSES[CFF], *pat)
                (factor, m), = projection_polynomial(*eqs, var).factor_list()[1]
                row, = samples[pattern_key(*pat)]
                self.assertEqual((row["degree"], row["resultant_multiplicity"]),
                                 (factor.total_degree(), 2*m))
                self.assertEqual(smooth_grid_point(factor), [0, 0])
                self.assertEqual(row["smooth_grid_point"], [0, 0])
                self.assertEqual(row["singular_genus"], genus)


class RationalPoints(unittest.TestCase):
    def test_large_close_roots_and_vertical_specialization(self):
        m = 10**40
        f = (T1 - 1) * (T2 - 1) * (m * (T2 - 1) - 1)**2
        close = sp.Rational(m + 1, m)
        self.assertEqual(list(rational_points_on(f, 1)),
                         [(-1, 1), (-1, close), (0, 1), (0, close), (1, None)])

    def test_off_grid_fibers(self):
        pat = (1, 1, -1, False)
        eqs = pattern_equations(CLASSES[EFE], *pat)
        projected = projection_polynomial(*eqs)
        half = sp.Rational(1, 2)
        points = [b for a, b in rational_points_on(projected, 2) if a == half]
        self.assertEqual(points, [-3, -half, sp.Rational(1, 3), 2])
        polys = [sp.Poly(eq, *SLOPES) for eq in eqs]
        for b in points:
            self.assertEqual(rational_lifts(polys, half, b), [-half, 2])
            for t in (-half, 2):
                self.assertEqual(slopes_to_pattern_residuals(CLASSES[EFE], (half, b, t), *pat),
                                 (0, 0))

    def test_complete_height_30_ledger(self):
        data = ledger("rational_points.json")
        self.assertEqual((data["bound"], data["slopes"]), (30, 557))
        self.assertEqual(set(data["classes"]), set(CLASSES))
        grid = ["-1", "0", "1"]
        families = Counter()
        vertical = free = ordinary = 0
        for form, groups in data["classes"].items():
            patterns = [key for group in groups for key in group["patterns"]]
            self.assertCountEqual(patterns, KEYS)
            for group in groups:
                n = len(group["patterns"])
                result = group["result"]
                lines = result["vertical_t1"]
                self.assertTrue(set(lines) <= set(grid))
                if lines:
                    # Only ECE or EEE matrices occur here.
                    self.assertIn(selected_classes(form)[0]["role"], ("ECE", "EEE"))
                vertical += n * len(lines)
                self.assertCountEqual(
                    [(a, b) for a, b, _ in result["fibers"]],
                    [(a, b) for a in grid if a not in lines for b in grid],
                )
                for _, _, roots in result["fibers"]:
                    if roots == "all":
                        self.assertEqual(CLASSES[form][2][0], 0)
                        free += n
                    else:
                        self.assertEqual(roots, grid)
                        ordinary += n
                if "family" in result:
                    family = result["family"]
                    self.assertEqual(len(family), 4)
                    self.assertTrue(all(len(roots) == 2 for _, roots in family))
                    families[form] += n
        self.assertEqual((vertical, free, ordinary), (144, 72, 1800))
        self.assertEqual(families, {EFE: 8, "I2:0000/0101/00*1": 8})


if __name__ == "__main__":
    unittest.main()
