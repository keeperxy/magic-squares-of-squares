import CurveModel
import MSS.Tracks.Finiteness.Jalon4
import Lib.Pluricanonical.Curve

/-!
Pass from the genus bound for the components of the sixfold tower of
quadratic equations to the canonical system over ℚ. A base change to the
algebraic closure may select just one geometric component.
-/

set_option autoImplicit false

namespace MagicHeight

open MSSFiniteness MSSFiniteness.Carlson IntermediateField
open FunctionField

/-- Identify the two genus conventions. Supplied by Lavault's Riemann–Roch bridge. -/
def GenusAgreement : Prop :=
  ∀ {Ω : Type} [Field Ω] [Algebra AlgQ Ω] [Curve.IsFunctionField AlgQ Ω] {g : ℕ},
    MordellPlaneCurves.Arithmetic.PlaneModel.Genus Ω g → Curve.genus AlgQ Ω = g

variable {N : Family} (hr : RegularFamily N) (he : Elimination N)
  (agree : GenusAgreement)

include hr he agree

private theorem geometric_curve_big {K : Type} [Field K] [Algebra AlgQ K]
    {x : Fin 9 → K} (hx : OpenLucas x)
    (htop : adjoin AlgQ (Set.range x) = ⊤) (hdim : Algebra.trdeg AlgQ K = 1) :
    HasBigPluricanonicalSystem AlgQ K 1 := by
  obtain ⟨G, hi, hn, P, ht, hd, hz, j, hj⟩ := curve_model hx htop hdim
  obtain ⟨g, hg, lower⟩ := high_genus hr he hi hn P ht hd hz
  have := finite_over_axis P hi.ne_zero ht
  have := Curve.IsFunctionField.of_finiteDimensional ht
  have high : 2 ≤ Curve.genus AlgQ (MSSFiniteness.Carlson.FunctionField P) := by
    rw [agree hg]
    exact lower
  have gen : adjoin AlgQ (Set.range j) = ⊤ := by
    refine eq_top_mono (adjoin.mono _ _ _ ?_) htop
    rintro _ ⟨i, rfl⟩
    exact ⟨_, hj i⟩
  have change := IsFieldBaseChange.of_isAlgebraic gen
  exact (change.hasBigPluricanonicalSystem_iff inferInstance).mpr
    (Curve.hasBigPluricanonicalSystem_one high)

/-- The curve case of the induction, with no geometric irreducibility
assumption over the ground field. -/
theorem curve_big {K : Type} [Field K] [Algebra ℚ K] {x : Fin 9 → K}
    (hx : OpenLucas x) (htop : adjoin ℚ (Set.range x) = ⊤)
    (hdim : Algebra.trdeg ℚ K = 1) : HasBigPluricanonicalSystem ℚ K 1 := by
  have fg := Algebra.EssFiniteType.of_adjoin_eq_top (Set.finite_range _) htop
  obtain ⟨L, _, _, _, _, j, base⟩ := exists_isFieldBaseChange ℚ K AlgQ
  apply (base.hasBigPluricanonicalSystem_iff fg).mp
  exact geometric_curve_big hr he agree (hx.map j)
    ((adjoin_range_comp_of_adjoin_eq_top j htop).trans base.adjoin_range)
    (base.trdeg_eq.trans hdim)

end MagicHeight
