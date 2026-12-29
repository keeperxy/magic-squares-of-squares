import GroupSlices
import MSS.Tracks.Finiteness.CarlsonRegInfS

/-!
For the remaining exceptional divisor, the same grouping avoids evaluating
the 79,779 terms separately at each of 25 precisions. The conclusion
uses the original sizeS and infMCheck from CarlsonRegInfSDefs.

The sample is adapted from CarlsonRegInfSDefs by Antoine Lavault.
Copyright (c) 2026 Antoine Lavault, MIT license, see ../LICENSE-Lavault.
-/

set_option autoImplicit false

namespace MagicHeight.Slices

open MSSFiniteness.Carlson MSSFiniteness.Carlson.Reg MSSFiniteness.Carlson.Pencil.Pack
open MSSFiniteness.Carlson.Pencil.Inf

def sample (M : ℤ) (f : Fin 9) (m : ℕ) : ℤ :=
  let s : ℤ := ((base^80 : ℕ) : ℤ) % M
  let v : ℤ := ((base : ℤ) * s - 1) % M
  let A : ℤ := (1 - s * s) % M
  let B : ℤ := (v * v % M * v - v * (s * s % M)) % M
  let L := groups M (powTab M v 65 1) (powTab M s 80 1) v s ((tables f).map inv) 0 0 0 0 []
  combine M (wkB M m (powTab M A 13 1) (powTab M B 13 1) A B) L

def infOK (f : Fin 9) : Bool :=
  (List.range 25).all fun m ↦
    decide (sample ↑(base^(80 * 42)) f m % ((base^(80 * Jm m) : ℕ) : ℤ) = 0)

private theorem reduce {R : Type} [CommRing R] (M N : ℤ)
    (hM : (M : R) = 0) (hN : (N : R) = 0) (f : Fin 9) (m : ℕ) :
    (sample M f m : R) = (sample N f m : R) := by
  unfold sample
  dsimp only
  rw [grouped, combine, grouped, combine, cast_stepM M hM, cast_stepM N hN]
  refine congrArg List.sum (List.map_congr_left fun t _ ↦ ?_)
  simp only [cast_mod M hM, cast_mod N hN, Int.cast_mul, Int.cast_sub, Int.cast_one]

private theorem reduced (M : ℤ) (w : ℕ → ℤ) (L : List (ℕ × ℤ)) :
    combine M w L % M = combine M w L := by
  cases L with
  | nil => simp [combine]
  | cons p L => rcases p with ⟨k,v⟩; rw [combine, Int.emod_emod]

theorem inf_checks (f : Fin 9) (hc : infOK f = true) :
    ∀ m, m < 25 → infMCheck m f = true := by
  intro m hm
  let M := base ^ (80 * 42)
  let N := base ^ (80 * Jm m)
  have dvd : N ∣ M := by
    apply pow_dvd_pow
    unfold Jm
    omega
  have hM : ((M : ℤ) : ZMod N) = 0 := by
    apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ N).2
    exact_mod_cast dvd
  have hN : ((N : ℤ) : ZMod N) = 0 := by simp
  have h := List.all_eq_true.mp hc m (List.mem_range.mpr hm)
  have hz : (sample M f m : ZMod N) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ N).2 (Int.dvd_of_emod_eq_zero (of_decide_eq_true h))
  rw [reduce M N hM hN] at hz
  have zero := Int.emod_eq_zero_of_dvd ((ZMod.intCast_zmod_eq_zero_iff_dvd _ N).1 hz)
  unfold sample at zero
  dsimp only at zero
  rw [reduced, grouped, combine] at zero
  exact decide_eq_true zero

end MagicHeight.Slices
