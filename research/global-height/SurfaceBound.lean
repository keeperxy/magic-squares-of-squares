import LucasSize
import UnconditionalFiniteness.BridgeBL

/-! Apply Lavault's general type theorem and Sernau's effective Bombieri–Lang. -/

set_option autoImplicit false
set_option maxSynthPendingDepth 3

namespace MagicHeight

open MSSFiniteness MSS.Finiteness.Bridge
open BombieriLangConjecture.Arithmetic.VojtaInequality.SchemeSetting

/-- Conversion between the two ℚ-algebras on the function field. -/
private theorem general_type :
    @FunctionField.IsGeneralType ℚ K_MSS _ _ K_MSS.algebra' := by
  have heq : K_MSS.algebra' = DivisionRing.toRatAlgebra := by
    apply Algebra.algebra_ext
    intro q
    rw [eq_ratCast, eq_ratCast]
  have h : @IsGeneralType ℚ K_MSS _ _ K_MSS.algebra' 2 := by
    rw [heq]
    exact mss_isGeneralType
  have h' : @IsGeneralType ℚ (toAbc V_MSS).functionField _ _
      (toAbc V_MSS).functionField.algebra' 2 := h
  let : Algebra ℚ (toAbc V_MSS).functionField := (toAbc V_MSS).functionField.algebra'
  exact (isGeneralType_of_copy (by decide : 0 < 2) h').1

/-- Either a small equation in the two normalized corners or bounded height. -/
theorem surface_alternative {z : Fin 9 → ℚ} (hm : IsMagicSquareOfSquares z) (hc : z 0 ≠ 0) :
    Size.HasRelationOfSize (ack 8 9) ![z 1 / z 0, z 2 / z 0] ∨
      Height.logHeight z ≤ (ack 8 10 : ℝ) :=
  surface_step (@Theorems.bombieri_lang_effective) general_type hm hc

#print axioms surface_alternative

end MagicHeight
