import OpenLucas
import MSS.Spec
import MSS.Tracks.Finiteness.CarlsonChart
import Lib.Height.Combination

/-! Scale a rational square into the open chart and back to a
primitive integral vector. The bound is on the roots, before squaring. -/

set_option autoImplicit false

namespace MagicHeight

open MSSFiniteness Height NumberField

theorem normalized_lucas {z : Fin 9 → ℚ} (hz : IsDistinctMagicSquare z) :
    OpenLucas (normalizeMSS z) := by
  have hc := distinct_z0_ne_zero hz
  obtain ⟨h3, h4, h5, h6, h7, h8⟩ := hz.1
  refine ⟨div_self hc, ?_, ?_, ?_, ?_, ?_, ?_, ?_,
    fun i => div_ne_zero (Carlson.no_zero_root hz i) hc⟩
  · simp only [normalizeMSS, div_pow, h3]
    field_simp
  · simp only [normalizeMSS, div_pow, h4]
    field_simp
  · simp only [normalizeMSS, div_pow, h5]
    field_simp
  · simp only [normalizeMSS, div_pow, h6]
    field_simp
  · simp only [normalizeMSS, div_pow, h7]
    field_simp
  · simp only [normalizeMSS, div_pow, h8]
    field_simp
  · intro i j eq
    by_contra neq
    apply hz.2 i j neq
    simp only [normalizeMSS, div_pow] at eq
    exact (div_left_inj₀ (pow_ne_zero 2 hc)).mp eq

theorem logHeight_le_normalized {z : Fin 9 → ℚ} (hz : IsDistinctMagicSquare z) :
    logHeight z ≤ affineAbsLogHeight (normalizeMSS z) := by
  have height : logHeight (normalizeMSS z) = logHeight z := by
    have eq : normalizeMSS z = (z 0)⁻¹ • z := by
      funext i
      simp only [normalizeMSS, div_eq_inv_mul, Pi.smul_apply, smul_eq_mul]
    rw [eq, logHeight_smul_eq_logHeight _ (inv_ne_zero (distinct_z0_ne_zero hz))]
  rw [← height, ← finrank_mul_absLogHeight, Module.finrank_self, Nat.cast_one, one_mul]
  exact absLogHeight_le_affineAbsLogHeight _

/-- Rationalization of the frozen integer-grid specification. -/
def rationalGrid (sq : MSS.MagicSquare3x3 ℤ) : MSS.MagicSquare3x3 ℚ where
  x := ((↑) : ℤ → ℚ) ∘ sq.x
  row₁ := by simpa using congrArg (Int.cast : ℤ → ℚ) sq.row₁
  row₂ := by simpa using congrArg (Int.cast : ℤ → ℚ) sq.row₂
  row₃ := by simpa using congrArg (Int.cast : ℤ → ℚ) sq.row₃
  col₁ := by simpa using congrArg (Int.cast : ℤ → ℚ) sq.col₁
  col₂ := by simpa using congrArg (Int.cast : ℤ → ℚ) sq.col₂
  col₃ := by simpa using congrArg (Int.cast : ℤ → ℚ) sq.col₃
  diag₁ := by simpa using congrArg (Int.cast : ℤ → ℚ) sq.diag₁
  diag₂ := by simpa using congrArg (Int.cast : ℤ → ℚ) sq.diag₂

theorem rationalGrid_distinct {sq : MSS.MagicSquare3x3 ℤ} (hd : sq.IsNonDegenerate) :
    (rationalGrid sq).IsNonDegenerate := by
  intro i j neq eq
  apply hd neq
  exact_mod_cast (show (sq.x i : ℚ) ^ 2 = (sq.x j : ℚ) ^ 2 from eq)

theorem primitive_height {sq : MSS.MagicSquare3x3 ℤ} (hp : Finset.univ.gcd sq.x = 1) :
    logHeight (rationalGrid sq).x = Real.log ↑(⨆ i, |sq.x i|) :=
  Rat.logHeight_eq_max_abs_of_gcd_eq_one hp

end MagicHeight
