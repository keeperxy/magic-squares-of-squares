import SliceCone
import GroupSlices
import MSS.Tracks.Finiteness.CarlsonRegBlowSize

/-!
Recover the exact Boolean statement used in CarlsonRegTree, without
changing any definitions or hypotheses of the upstream geometry.

Part of the specialization argument is adapted from CarlsonRegBlow.
Copyright (c) 2026 Antoine Lavault, MIT license, see ../LICENSE-Lavault.
-/

set_option autoImplicit false

namespace MagicHeight.Slices

open MvPolynomial MSSFiniteness.Carlson MSSFiniteness.Carlson.Reg
open MSSFiniteness.Carlson.Pencil MSSFiniteness.Carlson.Pencil.Pack

private theorem residue (M : ℤ) (yp xp : List ℤ) (y x : ℤ) (wkf : ℕ → ℤ)
    (L : List Term24) (k i : ℕ) (inner mid tot : ℤ) :
    Ev.stepY M yp xp y x wkf L k i inner mid tot % M =
      Ev.stepY M yp xp y x wkf L k i inner mid tot := by
  induction L generalizing k i inner mid tot with
  | nil => rw [Ev.stepY, Int.emod_emod]
  | cons t L ih =>
    rw [Ev.stepY]
    split_ifs <;> apply ih

/-- The converse to the packed evaluation lemma. -/
theorem of_dvd (x0 y0 : ℤ) (al be rho : ℕ) (f : Fin 9)
    (hd : (base : ℤ)^(80*rho) ∣ MvPolynomial.eval (pointB x0 y0 al be) (formsZ f)) :
    blowCheckG x0 y0 al be rho f = true := by
  let M : ℤ := ((base^(80*rho) : ℕ) : ℤ)
  let I : Ideal ℤ := Ideal.span {M}
  let π := Ideal.Quotient.mk I
  have hM : ((M : ℤ) : ℤ ⧸ I) = 0 := by
    rw [← eq_intCast π M]
    exact Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.mem_span_singleton_self _)
  have he : (π.comp (MvPolynomial.eval (pointB x0 y0 al be))) (formsZ f) = 0 := by
    apply Ideal.Quotient.eq_zero_iff_mem.mpr
    apply Ideal.mem_span_singleton.mpr
    simpa [M] using hd
  have hΦ := map_forms (π.comp (MvPolynomial.eval (pointB x0 y0 al be))) f
  have e0 : (π.comp (MvPolynomial.eval (pointB x0 y0 al be))) (X 0) =
      ((((x0 + ((base^(80*al) : ℕ) : ℤ)) % M : ℤ)) : ℤ ⧸ I) := by
    rw [cast_mod M hM, ← eq_intCast π]
    simp [pointB]
  have e1 : (π.comp (MvPolynomial.eval (pointB x0 y0 al be))) (X 1) =
      ((((y0 + ((base^(80*al) : ℕ) : ℤ) * (base : ℤ)) % M : ℤ)) : ℤ ⧸ I) := by
    rw [cast_mod M hM, ← eq_intCast π]
    simp [pointB]
  have e2 : (π.comp (MvPolynomial.eval (pointB x0 y0 al be))) (X 2) =
      (((((base : ℤ) + ((base^(80*be) : ℕ) : ℤ)) % M : ℤ)) : ℤ ⧸ I) := by
    rw [cast_mod M hM, ← eq_intCast π]
    simp [pointB]
  rw [e0, e1, e2] at hΦ
  rw [hΦ, ← Ev.cast_valueY M hM] at he
  unfold blowCheckG
  apply decide_eq_true
  change Ev.valueY M _ _ _ _ = 0
  have hdvd := Ideal.mem_span_singleton.mp (Ideal.Quotient.eq_zero_iff_mem.mp
    (by rw [eq_intCast π]; exact he : π (Ev.valueY M
      ((y0 + ((base^(80*al) : ℕ) : ℤ) * (base : ℤ)) % M)
      ((x0 + ((base^(80*al) : ℕ) : ℤ)) % M)
      (((base : ℤ) + ((base^(80*be) : ℕ) : ℤ)) % M) (tables f)) = 0))
  have hz := Int.emod_eq_zero_of_dvd hdvd
  unfold Ev.valueY at hz ⊢
  rw [residue] at hz
  exact hz

theorem packed (x0 y0 : ℤ) (hx : |x0| ≤ 1) (hy : |y0| ≤ 1)
    (f : Fin 9) (hc : ∀ m, m < 25 → check x0 y0 f m = true) :
    blowCheck x0 y0 f = true := by
  have hs := cone x0 y0 hx hy f (sizeE_ok f) hc
  apply of_dvd
  rw [← eval_kappa_blow]
  let q := blow x0 y0 (formsZ f)
  conv_rhs => rw [show blow x0 y0 (formsZ f) = q from rfl, q.as_sum]
  rw [map_sum, Polynomial.eval_finsetSum]
  refine Finset.dvd_sum fun d hd ↦ ?_
  rw [kappa_monomial, Polynomial.eval_mul, Polynomial.eval_pow, Polynomial.eval_X]
  apply dvd_mul_of_dvd_right
  apply pow_dvd_pow
  have := (hs d hd).2
  unfold idx
  omega


/-- All 25 cutoffs follow from a common calculation. The coincidence of
the results modulo the smaller modulus comes from slice_eval applied twice. -/
theorem packed_batch (x0 y0 : ℤ) (hx : |x0| ≤ 1) (hy : |y0| ≤ 1)
    (f : Fin 9) (hc : batchOK x0 y0 f = true) :
    blowCheck x0 y0 f = true := by
  apply packed x0 y0 hx hy f
  intro m hm
  let M := base ^ (80 * 24)
  let N := base ^ (80 * cutoff m)
  have dvd : N ∣ M := by
    apply pow_dvd_pow
    unfold cutoff
    omega
  have hM : ((M : ℤ) : ZMod N) = 0 := by
    apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ N).2
    exact_mod_cast dvd
  have hN : ((N : ℤ) : ZMod N) = 0 := by simp
  have h := List.all_eq_true.mp hc m (List.mem_range.mpr hm)
  simp only [decide_eq_true_eq, batch_eq] at h
  have hz : (evaluate x0 y0 M f m : ZMod N) = 0 :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ N).2 (Int.dvd_of_emod_eq_zero h)
  rw [slice_eval x0 y0 _ hM, ← slice_eval x0 y0 _ hN] at hz
  have dvd' := (ZMod.intCast_zmod_eq_zero_iff_dvd _ N).1 hz
  have zero := Int.emod_eq_zero_of_dvd dvd'
  unfold evaluate at zero
  rw [residue] at zero
  exact decide_eq_true zero

end MagicHeight.Slices
