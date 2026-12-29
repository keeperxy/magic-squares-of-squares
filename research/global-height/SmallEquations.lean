import OpenLucas
import Lib.Elimination.Size

/-! Common equation sizes for the surface and for the dimension induction. -/

set_option autoImplicit false

namespace MagicHeight

open Size

variable {R : Type} [CommRing R]

/-- The normalized squares as polynomials in the two corner roots. -/
noncomputable def squareRhs (u v : R) : Fin 9 → R :=
  let a := u ^ 2
  let b := v ^ 2
  ![1, a, b, 2 - a, 2 - b, a + b - 1, 3 - a - b, 1 + a - b, 1 - a + b]

theorem squareRhs_small {S : Set R} {u v : R} (hu : u ∈ S) (hv : v ∈ S) (i : Fin 9) :
    squareRhs u v i ∈ smallPolyValues 5 S := by
  have huu : u ^ 2 ∈ smallPolyValues 2 S :=
    pow_mem_smallPolyValues_mul (mem_smallPolyValues_self (g := 1) le_rfl hu) 2
  have hvv : v ^ 2 ∈ smallPolyValues 2 S :=
    pow_mem_smallPolyValues_mul (mem_smallPolyValues_self (g := 1) le_rfl hv) 2
  have h1 : (1 : R) ∈ smallPolyValues 3 S := one_mem_smallPolyValues
  have h2 : (2 : R) ∈ smallPolyValues 3 S := ofNat_mem_smallPolyValues (by decide)
  have h3 : (3 : R) ∈ smallPolyValues 3 S := ofNat_mem_smallPolyValues le_rfl
  fin_cases i
  · exact one_mem_smallPolyValues
  · exact smallPolyValues_mono (by decide : 2 ≤ 5) .rfl huu
  · exact smallPolyValues_mono (by decide : 2 ≤ 5) .rfl hvv
  · exact sub_mem_smallPolyValues_of_lt h2 huu (by decide)
  · exact sub_mem_smallPolyValues_of_lt h2 hvv (by decide)
  · exact sub_mem_smallPolyValues_of_lt
      (add_mem_smallPolyValues_of_lt (k := 4) huu hvv (by decide)) h1 (by decide)
  · exact sub_mem_smallPolyValues_of_lt
      (sub_mem_smallPolyValues_of_lt (k := 4) h3 huu (by decide)) hvv (by decide)
  · exact sub_mem_smallPolyValues_of_lt
      (add_mem_smallPolyValues_of_lt (k := 4) h1 huu (by decide)) hvv (by decide)
  · exact add_mem_smallPolyValues_of_lt
      (sub_mem_smallPolyValues_of_lt (k := 4) h1 huu (by decide)) hvv (by decide)

variable {K : Type} [Field K] {x : Fin 9 → K}

theorem OpenLucas.squares (hx : OpenLucas x) (i : Fin 9) :
    x i ^ 2 = squareRhs (x 1) (x 2) i := by
  fin_cases i <;> simp [squareRhs, hx.center, hx.eq3, hx.eq4, hx.eq5, hx.eq6, hx.eq7, hx.eq8]

/-- Algebraicity over the two corners by monic equations. The tuple may
itself satisfy additional relations among the corners. -/
theorem OpenLucas.roots (hx : OpenLucas x) {S : Set K} (hu : x 1 ∈ S) (hv : x 2 ∈ S)
    {g : ℕ} (size : 7 ≤ g) (i : Fin 9) : x i ∈ smallPolyRoots g S := by
  refine mem_smallPolyRoots_of_mul_pow_mem (g := 5) 2 one_mem_smallPolyValues one_ne_zero ?_ size
  rw [one_mul, hx.squares]
  exact squareRhs_small hu hv i

end MagicHeight
