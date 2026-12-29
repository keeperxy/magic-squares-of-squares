import OpenLucas
import MSS.Tracks.Finiteness.Regularity9Proj
import Lib.Field.Adjoin
import Lib.Derivation.Jacobian
import Lib.Birational.Canonical

/-!
The surface step of the induction. Two corner ratios suffice to generate
the field up to algebraic extension. The coefficient of the regular form
constructed by Lavault then gives sections of the canonical system itself.
-/

set_option autoImplicit false

namespace MagicHeight

open FunctionField MSSFiniteness

variable {K : Type} [Field K] [Algebra ℚ K] {x : Fin 9 → K}

private theorem corner_basis (hx : OpenLucas x)
    (htop : IntermediateField.adjoin ℚ (Set.range x) = ⊤)
    (hdim : 1 < Algebra.trdeg ℚ K) :
    IsTranscendenceBasis ℚ ![x 1, x 2] := by
  let B := Algebra.adjoin ℚ (Set.range ![x 1, x 2])
  have ha : x 1 ^ 2 ∈ B := B.pow_mem (Algebra.subset_adjoin ⟨0, rfl⟩) 2
  have hb : x 2 ^ 2 ∈ B := B.pow_mem (Algebra.subset_adjoin ⟨1, rfl⟩) 2
  have alg : Algebra.IsAlgebraic B K := by
    apply B.isAlgebraic_of_adjoin_eq_top htop
    rintro _ ⟨i, rfl⟩
    refine IsAlgebraic.of_pow (n := 2) (by decide) (.of_mem ?_)
    fin_cases i
    · simp [hx.center]
    · exact ha
    · exact hb
    · change x 3 ^ 2 ∈ B
      rw [hx.eq3]
      exact B.sub_mem (ofNat_mem B 2) ha
    · change x 4 ^ 2 ∈ B
      rw [hx.eq4]
      exact B.sub_mem (ofNat_mem B 2) hb
    · change x 5 ^ 2 ∈ B
      rw [hx.eq5]
      exact B.sub_mem (B.add_mem ha hb) B.one_mem
    · change x 6 ^ 2 ∈ B
      rw [hx.eq6]
      exact B.sub_mem (B.sub_mem (ofNat_mem B 3) ha) hb
    · change x 7 ^ 2 ∈ B
      rw [hx.eq7]
      exact B.sub_mem (B.add_mem B.one_mem ha) hb
    · change x 8 ^ 2 ∈ B
      rw [hx.eq8]
      exact B.add_mem (B.sub_mem B.one_mem ha) hb
  exact alg.isTranscendenceBasis_of_le_trdeg_of_finite ℚ _ (by
    simpa using Cardinal.two_le_iff_one_lt.mpr hdim)

private theorem wedge_pair (a b : K) :
    wedge2 a b = topWedge ℚ ![a, b] := by
  unfold wedge2 topWedge
  congr 1
  funext i
  fin_cases i <;> rfl

/-- On a Lucas chart of transcendence degree greater than one the two
corner parameters are ratios of regular canonical forms. -/
theorem surface_big (hx : OpenLucas x)
    (htop : IntermediateField.adjoin ℚ (Set.range x) = ⊤)
    (hdim : 1 < Algebra.trdeg ℚ K) :
    HasBigPluricanonicalSystem ℚ K 1 := by
  have fg := Algebra.EssFiniteType.of_adjoin_eq_top (Set.finite_range _) htop
  have basis := corner_basis hx htop hdim
  let g := (x 3 * x 4 * x 5 * x 6 * x 7 * x 8)⁻¹
  have ng : g ≠ 0 := by simp [g, hx.nonzero]
  refine .of_mul_mem fg basis ng basis ?_
  intro a ha O hO
  obtain ⟨i, rfl⟩ : a ∈ Set.range (![1, x 1, x 2] : Fin 3 → K) := by
    rcases ha with rfl | ⟨i, rfl⟩
    · exact ⟨0, rfl⟩
    · exact ⟨i.succ, rfl⟩
  obtain ⟨c, u, v, hc, hu, hv, h⟩ :=
    poincare_three_forms_regular O hO.isOver x hx.center hx.nonzero
      hx.eq3 hx.eq4 hx.eq5 hx.eq6 hx.eq7 hx.eq8 i
  rw [wedge_pair, wedge_pair] at h
  have eq := congrArg (formPairing (partials ℚ ![x 1, x 2])) h
  simp only [map_smul, formPairing_topWedge, basis.jacobian_self, smul_eq_mul, mul_one] at eq
  have huv : ∀ j : Fin 2, (![u, v] : Fin 2 → K) j ∈ O := Fin.forall_fin_two.mpr ⟨hu, hv⟩
  rw [mul_comm, show _ * g = _ from eq]
  simpa only [pow_one] using mul_jacobian_pow_mem_formsAt (m := 1) (Δ := ∅) basis hc huv

end MagicHeight
