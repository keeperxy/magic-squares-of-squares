import HeightInduction
import UnconditionalFiniteness.BridgeMordell

/-!
The uniform bound in row order, parameterized only by the two properties
of Carlson's family used in Lavault's high-genus theorem.

The permutation and its application are adapted from
MSS/Tracks/ConditionalFiniteness.lean, copyright (c) 2026 Antoine Lavault.
See LICENSE-Lavault for the MIT license.
-/

set_option autoImplicit false
set_option maxSynthPendingDepth 3

namespace MagicHeight

open MSS MSSFiniteness MSSFiniteness.Carlson

def perm : Fin 9 → Fin 9 := ![4, 8, 6, 0, 2, 1, 7, 3, 5]

/-- The inverse of `perm`. -/
def permInv : Fin 9 → Fin 9 := ![3, 5, 4, 7, 0, 8, 2, 6, 1]

theorem perm_permInv (i : Fin 9) : perm (permInv i) = i := by
  revert i; decide

theorem perm_injective : Function.Injective perm := by
  intro i j h; revert i j h; decide

/-- A magic square of pairwise distinct squares gives a point of the port's open set. -/
theorem isDistinctMagicSquare_of (sq : MagicSquare3x3 ℚ) (hd : sq.IsNonDegenerate) :
    IsDistinctMagicSquare (sq.x ∘ perm) := by
  have h := sq.row₁; have := sq.row₂; have := sq.row₃; have := sq.col₁; have := sq.col₂
  have := sq.col₃; have := sq.diag₁; have := sq.diag₂
  refine ⟨⟨?_, ?_, ?_, ?_, ?_, ?_⟩, fun i j hij ↦ hd (perm_injective.ne hij)⟩ <;>
    simp only [Function.comp, perm, Matrix.cons_val] <;> linarith

variable {N : Family} (hr : RegularFamily N) (he : Elimination N)
include hr he

/-- No additional hypothesis on the prime divisors, the chart or an exceptional locus. -/
theorem lucas_bound_of_regular {z : Fin 9 → ℚ} (hz : IsDistinctMagicSquare z) :
    Height.logHeight z < (ack 5 8886 : ℝ) :=
  chart_bound hr he (@MSS.Finiteness.Bridge.genus_eq_of_genus_copy) hz

/-- The projective logarithmic height of the nine roots in row order. -/
theorem rational_bound_of_regular (sq : MagicSquare3x3 ℚ) (hd : sq.IsNonDegenerate) :
    Height.logHeight sq.x < (ack 5 8886 : ℝ) := by
  let order : Fin 9 ≃ Fin 9 := ⟨perm, permInv, fun i => perm_injective
    (perm_permInv (perm i)), perm_permInv⟩
  rw [← Height.logHeight_comp_equiv order sq.x]
  exact lucas_bound_of_regular hr he (isDistinctMagicSquare_of sq hd)

/-- For a primitive grid the height is the natural logarithm of the
largest absolute value of a root. Signs do not matter. -/
theorem primitive_bound_of_regular (sq : MagicSquare3x3 ℤ) (hd : sq.IsNonDegenerate)
    (hp : Finset.univ.gcd sq.x = 1) :
    Real.log ↑(⨆ i, |sq.x i|) < (ack 5 8886 : ℝ) := by
  rw [← primitive_height hp]
  exact rational_bound_of_regular hr he (rationalGrid sq) (rationalGrid_distinct hd)

#print axioms primitive_bound_of_regular

end MagicHeight
