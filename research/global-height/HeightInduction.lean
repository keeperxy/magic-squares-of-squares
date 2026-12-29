import TwoCuts
import CanonicalCurve
import CanonicalSurface
import GenericLucas
import RationalHeight
import New.GeneralType.BigPairs.DimensionInduction
import New.GeneralType.BigPairs.SmallTensors

/-!
For a generic model through a distinct rational square, dimension one
uses the Carlson differentials. In higher dimension the two corner
parameters are already ratios of canonical forms. Run Sernau's induction
on those two parameters, with no constants or boundary.
-/

set_option autoImplicit false

namespace MagicHeight

open FunctionField Size NumberField MSSFiniteness MSSFiniteness.Carlson

variable {N : Family} (hr : RegularFamily N) (he : Elimination N)
  (agree : GenusAgreement)

include hr he agree in
theorem lucas_form_ratios {y : Fin 9 → ℚ} (hy : OpenLucas y) :
    SubvarietiesHaveFormRatio 9 ∅ y ∅ := by
  apply SubvarietiesHaveFormRatio.of_forall_isGenericAtLevel
  intro t size C _ K _ _ M z tame hom point pos
  have hx : OpenLucas M.x := generic_lucas size tame hom (point.symm ▸ hy)
  have dim : Algebra.trdeg ℚ K = M.n := by simpa using M.basis.trdeg_eq_fintypeCard
  have big : HasBigPluricanonicalSystem ℚ K 1 := by
    rcases (Nat.succ_le_of_lt pos).eq_or_lt with h | h
    · exact curve_big hr he agree hx M.adjoin_x (by rw [dim, ← h]; simp)
    · exact surface_big hx M.adjoin_x (by rw [dim]; exact_mod_cast h)
  have no_poles : M.MeetsBoundaryOnlyAt 𝒮 (t + 300) ∅ z ∅ :=
    ⟨Set.finite_empty, fun _ _ _ _ => id⟩
  refine ⟨∅, no_poles, ?_⟩
  have moves := M.basis.1.transcendental ⟨0, pos⟩
  exact (tame.mono (t.le_add_right 300)).not_tensorRatios_subset_algebraicClosure
    absorbs_ack no_poles.hasPolesAlong (one_le_two.trans (𝒮.two_le _))
    ((big.isAlgebraic M.basis).1 _) moves

/-- Only the coordinates 1 and 2 are needed as parameters. -/
theorem lucas_height {y : Fin 9 → ℚ} (hy : OpenLucas y)
    (step : SubvarietiesHaveFormRatio 9 ∅ y ∅) :
    affineAbsLogHeight y < (𝒮 8886 : ℝ) := by
  have small : 7 ≤ 𝒮 9 := (by decide : 7 ≤ 9).trans 𝒮.strictMono.le_apply
  refine two_cuts step (![1, 2] : Fin 2 → Fin 9) (hy.roots ?_ ?_ small)
  · exact ⟨0, rfl⟩
  · exact ⟨1, rfl⟩

include hr he agree in
theorem chart_bound {z : Fin 9 → ℚ} (hz : IsDistinctMagicSquare z) :
    Height.logHeight z < (ack 5 8886 : ℝ) :=
  let hy := normalized_lucas hz
  (logHeight_le_normalized hz).trans_lt (lucas_height hy (lucas_form_ratios hr he agree hy))

#print axioms chart_bound

end MagicHeight
