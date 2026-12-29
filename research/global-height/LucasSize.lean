import MSS.Tracks.Finiteness.Jalon1Bridge
import SmallEquations
import Statements

/-!
The surface step of the explicit height bound. This file checks the equations
and the application to a rational tuple against the statement of effective
Bombieri–Lang. SurfaceBound.lean supplies the general type and theorem proofs.
-/

set_option autoImplicit false
set_option maxSynthPendingDepth 3

namespace MagicHeight

open MSSFiniteness MvPolynomial Size

noncomputable section

private abbrev Variables := Option (Fin 2)
private abbrev Polys := MvPolynomial Variables ℤ

/-- The extra variable is the coordinate whose equation we want. -/
private def equation (i : Fin 9) : Polys :=
  X none ^ 2 - squareRhs (X (some 0)) (X (some 1)) i

private theorem equation_ne_zero (i : Fin 9) : equation i ≠ 0 := by
  intro h
  have he := congrArg (eval (fun o : Variables => o.elim (3 : ℤ) (fun _ => 0))) h
  fin_cases i <;> norm_num [equation, squareRhs] at he

private theorem equation_size (i : Fin 9) : PolySizeLE 8 (equation i) := by
  let S : Set Polys := Set.range X
  have sq : (X none : Polys) ^ 2 ∈ smallPolyValues 2 S :=
    pow_mem_smallPolyValues_mul (mem_smallPolyValues_self (g := 1) le_rfl
      (show X none ∈ S from ⟨none, rfl⟩)) 2
  exact mem_smallPolyValues_range_X.mp
    (sub_mem_smallPolyValues_of_lt sq
      (squareRhs_small (show X (some 0) ∈ S from ⟨_, rfl⟩)
        (show X (some 1) ∈ S from ⟨_, rfl⟩) i) (by decide : max 2 5 < 8))

theorem lucas_size (i : Fin 9) :
    IsAlgebraicOfSize 8 ![uMSS 1, uMSS 2] (uMSS i) := by
  refine ⟨equation i, equation_ne_zero i, equation_size i, ?_⟩
  obtain ⟨h3, h4, h5, h6, h7, h8⟩ := uMSS_lucas_eq
  fin_cases i <;> simp [equation, squareRhs, uMSS_zero, h3, h4, h5, h6, h7, h8]

/-- The chart over the two independent corner parameters, as a ProjVariety. -/
abbrev surface : ProjVariety ℚ :=
  @ProjVariety.mk ℚ _ 8 V_MSS.ideal V_MSS.isPrime V_MSS.homogeneous V_MSS.relevant

theorem surface_step (effective : Statements.bombieri_lang_effective)
    (gt : @FunctionField.IsGeneralType ℚ K_MSS _ _ K_MSS.algebra')
    {z : Fin 9 → ℚ} (hm : IsMagicSquareOfSquares z) (hc : z 0 ≠ 0) :
    HasRelationOfSize (ack 8 9) ![z 1 / z 0, z 2 / z 0] ∨
      Height.logHeight z ≤ (ack 8 10 : ℝ) := by
  have hb : X (0 : Fin 9) ∉ surface.ideal := mssIdeal_not_mem_X 0
  have ht : surface.affineCoord hb ∘ (![1, 2] : Fin 2 → Fin 9) = ![uMSS 1, uMSS 2] := by
    funext j
    fin_cases j <;> rfl
  have hz : z ≠ 0 := fun h => hc (congrFun h 0)
  have hp : surface.IsPoint z := isPoint_of_magicSquare hz hm
  have h := effective surface gt (g := 8) hb ![1, 2] (by exact le_rfl)
    (by rw [ht]; exact uMSS_algIndep) (by rw [ht]; exact lucas_size) ℚ z hp hc
  have hz' : (fun j : Fin 2 => z (![1, 2] j) / z 0) = ![z 1 / z 0, z 2 / z 0] := by
    funext j
    fin_cases j <;> rfl
  rw [hz'] at h
  simpa only [Module.finrank_self, Rat.numberField_discr, Int.cast_one, abs_one,
    Real.log_one, add_zero, mul_one] using h

end
end MagicHeight
