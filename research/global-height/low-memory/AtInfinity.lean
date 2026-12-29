import InfinityCheck

/-! All nine size and coefficient checks for the divisor at infinity. -/

set_option autoImplicit false
set_option Elab.async false
set_option maxHeartbeats 0
set_option maxRecDepth 100000

namespace MagicHeight.Slices

open MSSFiniteness.Carlson.Reg

private theorem size_0 : sizeS 0 = true := by decide +kernel
private theorem inf_0 : infOK 0 = true := by decide +kernel

private theorem size_1 : sizeS 1 = true := by decide +kernel
private theorem inf_1 : infOK 1 = true := by decide +kernel

private theorem size_2 : sizeS 2 = true := by decide +kernel
private theorem inf_2 : infOK 2 = true := by decide +kernel

private theorem size_3 : sizeS 3 = true := by decide +kernel
private theorem inf_3 : infOK 3 = true := by decide +kernel

private theorem size_4 : sizeS 4 = true := by decide +kernel
private theorem inf_4 : infOK 4 = true := by decide +kernel

private theorem size_5 : sizeS 5 = true := by decide +kernel
private theorem inf_5 : infOK 5 = true := by decide +kernel

private theorem size_6 : sizeS 6 = true := by decide +kernel
private theorem inf_6 : infOK 6 = true := by decide +kernel

private theorem size_7 : sizeS 7 = true := by decide +kernel
private theorem inf_7 : infOK 7 = true := by decide +kernel

private theorem size_8 : sizeS 8 = true := by decide +kernel
private theorem inf_8 : infOK 8 = true := by decide +kernel

theorem all_infinity (f : Fin 9) :
    sizeS f = true ∧ ∀ m, m < 25 → infMCheck m f = true := by
  fin_cases f
  · exact ⟨size_0, inf_checks _ inf_0⟩
  · exact ⟨size_1, inf_checks _ inf_1⟩
  · exact ⟨size_2, inf_checks _ inf_2⟩
  · exact ⟨size_3, inf_checks _ inf_3⟩
  · exact ⟨size_4, inf_checks _ inf_4⟩
  · exact ⟨size_5, inf_checks _ inf_5⟩
  · exact ⟨size_6, inf_checks _ inf_6⟩
  · exact ⟨size_7, inf_checks _ inf_7⟩
  · exact ⟨size_8, inf_checks _ inf_8⟩

#print axioms all_infinity

end MagicHeight.Slices
