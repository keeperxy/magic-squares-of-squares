import SmallEquations
import Lib.Growth.Ackermann
import Lib.Elimination.Coordinates.GenericAtLevel

/-! Any sufficiently generic model through a distinct rational square
has generic coordinates on the same open Lucas chart. -/

set_option autoImplicit false

namespace MagicHeight

open Size FunctionField MvPolynomial

private theorem eval_rhs {K : Type} [Field K] [Algebra ℚ K] (x : Fin 9 → K) (i : Fin 9) :
    aeval (R := ℚ) x (squareRhs (X 1) (X 2) i) = squareRhs (x 1) (x 2) i := by
  fin_cases i <;> simp [squareRhs, map_ofNat]

theorem generic_lucas {K : Type} [Field K] [Algebra ℚ K] {C : Finset ℚ}
    {M : AffineModel ℚ K (Fin 9) C} {z : Specialization K ℚ} {t : ℕ}
    (size : 9 ≤ 𝒮 t) (tame : M.IsGenericAtLevel 𝒮 t (t + 3300) z)
    (hom : IsAlgHomOn ℚ z z.domain) (hx : OpenLucas (z ∘ M.x)) :
    OpenLucas M.x := by
  have squares (i : Fin 9) : M.x i ^ 2 = squareRhs (M.x 1) (M.x 2) i := by
    let P : MvPolynomial (Fin 9) ℚ := X i ^ 2 - squareRhs (X 1) (X 2) i
    have small : P ∈ smallPolysOver (𝒮 t) (smallPolyRoots (𝒮 t) C) (Fin 9) := by
      let S : Set (MvPolynomial (Fin 9) ℚ) :=
        MvPolynomial.C '' smallPolyRoots (𝒮 t) C ∪ Set.range X
      have vars (j : Fin 9) : X j ∈ S := Or.inr ⟨j, rfl⟩
      have sq : X i ^ 2 ∈ smallPolyValues 2 S := X_pow_mem_smallPolysOver i 2
      exact sub_mem_smallPolyValues_of_lt sq
        (squareRhs_small (vars 1) (vars 2) i) (by omega)
    have zero : aeval (z ∘ M.x) P = 0 := by
      unfold P
      rw [map_sub, map_pow, aeval_X, eval_rhs, hx.squares, sub_self]
    have lifted := tame.aeval_eq_zero hom small zero
    simpa only [P, map_sub, map_pow, aeval_X, eval_rhs, sub_eq_zero] using lifted
  refine ⟨tame.x_eq_one hx.center, squares 3, squares 4, squares 5,
    squares 6, squares 7, squares 8, ?_, ?_⟩
  · intro i j eq
    apply hx.distinct
    exact (tame.map_pow (tame.x_mem i) 2).symm.trans
      ((congrArg z eq).trans (tame.map_pow (tame.x_mem j) 2))
  · intro i eq
    exact hx.nonzero i ((congrArg z eq).trans hom.toIsRingHomOn.map_zero)

end MagicHeight
