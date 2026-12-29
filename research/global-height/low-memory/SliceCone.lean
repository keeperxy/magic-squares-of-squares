import BlowSlices
import MSS.Tracks.Finiteness.CarlsonRegBlow

/-!
For each power of w we pack the exponents of b and a into one
integer. The cutoff on a and the corresponding power of w imply
the same cone as the three-variable substitution.

Adapted from Antoine Lavault's CarlsonRegBlow and CarlsonRegInfS.
Copyright (c) 2026 Antoine Lavault, MIT license, see ../LICENSE-Lavault.
-/

set_option autoImplicit false

namespace MagicHeight.Slices

open MvPolynomial MSSFiniteness.Carlson MSSFiniteness.Carlson.Reg
open MSSFiniteness.Carlson.Pencil MSSFiniteness.Carlson.Pencil.Pack

noncomputable section

private theorem list_sum_comm {ι : Type} (s : Finset ℕ) (L : List ι) (a : ℕ → ι → ZPoly) :
    (L.map fun t ↦ ∑ m ∈ s, a m t).sum = ∑ m ∈ s, (L.map (a m)).sum := by
  induction L with
  | nil => simp
  | cons t L ih => simp [Finset.sum_add_distrib, ih]

private theorem dg_list_sum {v : Fin 3} {n : ℕ} (g : Term24 → ZPoly) (L : List Term24)
    (h : ∀ t ∈ L, Dg v n (g t)) : Dg v n ((L.map g).sum) := by
  induction L with
  | nil =>
    rw [List.map_nil, List.sum_nil]
    have h0 := (Dg.C v 0).mono (Nat.zero_le n)
    simpa using h0
  | cons t L ih =>
    rw [List.map_cons, List.sum_cons]
    exact (h t (by simp)).add (ih fun u hu ↦ h u (by simp [hu]))

private theorem sum_support {ι : Type} {P : Ex → Prop} (t : Finset ι) (f : ι → ZPoly)
    (h : ∀ i ∈ t, Sup P (f i)) : Sup P (∑ i ∈ t, f i) := by
  classical
  induction t using Finset.induction_on with
  | empty => rw [Finset.sum_empty]; exact Sup.zero
  | insert i t hi ih =>
    rw [Finset.sum_insert hi]
    exact (h i (Finset.mem_insert_self i t)).add
      (ih fun j hj ↦ h j (Finset.mem_insert_of_mem hj))

private def ptM (al be : ℕ) : Fin 3 → ℤ :=
  ![(base : ℤ), (base : ℤ) ^ (80 * al), (base : ℤ) ^ (80 * be)]

private theorem eval_kappa_base (al be : ℕ) (q : ZPoly) :
    (kappa al be q).eval (base : ℤ) = MvPolynomial.eval (ptM al be) q := by
  have h : (Polynomial.evalRingHom (base : ℤ)).comp (kappa al be) =
      MvPolynomial.eval (ptM al be) := by
    apply MvPolynomial.ringHom_ext
    · intro a
      show (kappa al be (C a)).eval (base : ℤ) = MvPolynomial.eval (ptM al be) (C a)
      rw [kappa_C]
      simp
    · intro i
      fin_cases i
      · show (kappa al be (X 0)).eval (base : ℤ) = MvPolynomial.eval (ptM al be) (X 0)
        rw [kappa_X0]
        simp [ptM]
      · show (kappa al be (X 1)).eval (base : ℤ) = MvPolynomial.eval (ptM al be) (X 1)
        rw [kappa_X1]
        simp [ptM]
      · show (kappa al be (X 2)).eval (base : ℤ) = MvPolynomial.eval (ptM al be) (X 2)
        rw [kappa_X2]
        simp [ptM]
  exact congrArg (fun φ : ZPoly →+* ℤ ↦ φ q) h

variable (x0 y0 : ℤ)

def sliceTerm (m : ℕ) (t : Term24) : ZPoly :=
  C t.coeff * (C x0 + X 1) ^ t.i * (C y0 + X 1 * X 0) ^ t.j *
    (((C x0 + X 1) ^ 3 - (C x0 + X 1)) ^ (12 - t.k.val / 2) *
     ((C y0 + X 1 * X 0) ^ 3 - (C y0 + X 1 * X 0)) ^ (12 - (24 - t.k.val) / 2)) *
    (C (Nat.choose (24 - t.k.val) m : ℤ) * X 0 ^ (24 - t.k.val - m))

def slice (f : Fin 9) (m : ℕ) : ZPoly := ((tables f).map (sliceTerm x0 y0 m)).sum

theorem expand (f : Fin 9) :
    blow x0 y0 (formsZ f) = ∑ m ∈ Finset.range 25, X 2 ^ m * slice x0 y0 f m := by
  have coeff (n : ℕ) (hn : n < 25) :
      (X 0 + X 2 : ZPoly)^n =
        ∑ m ∈ Finset.range 25, X 2 ^ m * (C (Nat.choose n m : ℤ) * X 0 ^ (n - m)) := by
    rw [add_comm, add_pow]
    rw [← Finset.sum_subset (Finset.range_subset_range.mpr (by omega : n + 1 ≤ 25))]
    · refine Finset.sum_congr rfl fun m _ ↦ ?_
      rw [map_natCast]
      ring
    · intro m _ hm
      simp only [Finset.mem_range] at hm
      simp [Nat.choose_eq_zero_of_lt (by omega : n < m)]
  have hf : formsZ f = ((tables f).map termZ).sum := rfl
  rw [hf, map_list_sum, List.map_map]
  have e : (⇑(blow x0 y0) ∘ termZ) =
      fun t ↦ ∑ m ∈ Finset.range 25, X 2 ^ m * sliceTerm x0 y0 m t := by
    funext t
    show blow x0 y0 (termZ t) = _
    rw [blow_term, coeff _ (by omega), Finset.mul_sum]
    refine Finset.sum_congr rfl fun m _ ↦ ?_
    unfold sliceTerm
    ring
  rw [e, list_sum_comm]
  refine Finset.sum_congr rfl fun m _ ↦ ?_
  unfold slice
  rw [List.sum_map_mul_left]

theorem dg_first (m : ℕ) (t : Term24) :
    Dg 0 (t.j + 3 * (12 - (24 - t.k.val) / 2) + (24 - t.k.val)) (sliceTerm x0 y0 m t) := by
  unfold sliceTerm
  have hA : Dg 0 0 (C x0 + X 1 : ZPoly) := ((Dg.C 0 x0).add (Dg.X_ne (by decide)))
  have hB : Dg 0 1 (C y0 + X 1 * X 0 : ZPoly) :=
    ((Dg.C 0 y0).mono (Nat.zero_le 1)).add
      (((Dg.X_ne (v := 0) (j := 1) (by decide)).mul (Dg.X_self 0)).mono (by norm_num))
  have hB3 : Dg 0 3 ((C y0 + X 1 * X 0) ^ 3 - (C y0 + X 1 * X 0) : ZPoly) :=
    ((hB.pow 3).mono (by norm_num)).sub (hB.mono (by norm_num))
  have hA3 : Dg 0 0 ((C x0 + X 1) ^ 3 - (C x0 + X 1) : ZPoly) :=
    ((hA.pow 3).mono (by norm_num)).sub hA
  have hU := ((Dg.C 0 (Nat.choose (24 - t.k.val) m)).mul
    ((Dg.X_self 0).pow (24 - t.k.val - m)))
  exact (((((Dg.C 0 t.coeff).mul (hA.pow t.i)).mul (hB.pow t.j)).mul
    ((hA3.pow _).mul (hB3.pow _))).mul hU).mono (by omega)

theorem dg_last (m : ℕ) (t : Term24) : Dg 2 0 (sliceTerm x0 y0 m t) := by
  unfold sliceTerm
  have hA : Dg 2 0 (C x0 + X 1 : ZPoly) := ((Dg.C 2 x0).add (Dg.X_ne (by decide)))
  have hB : Dg 2 0 (C y0 + X 1 * X 0 : ZPoly) :=
    (Dg.C 2 y0).add (((Dg.X_ne (v := 2) (j := 1) (by decide)).mul
      (Dg.X_ne (v := 2) (j := 0) (by decide))).mono (by norm_num))
  have hB3 : Dg 2 0 ((C y0 + X 1 * X 0) ^ 3 - (C y0 + X 1 * X 0) : ZPoly) :=
    ((hB.pow 3).mono (by norm_num)).sub hB
  have hA3 : Dg 2 0 ((C x0 + X 1) ^ 3 - (C x0 + X 1) : ZPoly) :=
    ((hA.pow 3).mono (by norm_num)).sub hA
  have hU := ((Dg.C 2 (Nat.choose (24 - t.k.val) m)).mul
    ((Dg.X_ne (v := 2) (j := 0) (by decide)).pow (24 - t.k.val - m)))
  exact (((((Dg.C 2 t.coeff).mul (hA.pow t.i)).mul (hB.pow t.j)).mul
    ((hA3.pow _).mul (hB3.pow _))).mul hU).mono (by omega)

variable {x0 y0}

theorem bd_slice (al be m : ℕ) (hx : |x0| ≤ 1) (hy : |y0| ≤ 1) (t : Term24) :
    Bd (kappa al be (sliceTerm x0 y0 m t))
      (|t.coeff| * 2^t.i * 2^t.j * (10^(12 - t.k.val/2) * 10^(12 - (24 - t.k.val)/2)) *
        2^(24 - t.k.val)) := by
  unfold sliceTerm
  simp only [map_mul, map_pow, map_sub, map_add, kappa_C, kappa_X0, kappa_X1]
  have hA : Bd (Polynomial.C x0 + Polynomial.X^(80*al)) 2 :=
    ((Bd.C x0).add (Bd.X_pow _)).mono (by linarith)
  have hB : Bd (Polynomial.C y0 + Polynomial.X^(80*al) * Polynomial.X) 2 :=
    ((Bd.C y0).add ((Bd.X_pow _).mul Bd.X)).mono (by linarith)
  have hA3 : Bd ((Polynomial.C x0 + Polynomial.X^(80*al))^3 -
      (Polynomial.C x0 + Polynomial.X^(80*al))) 10 := ((hA.pow 3).sub hA).congr (by norm_num)
  have hB3 : Bd ((Polynomial.C y0 + Polynomial.X^(80*al) * Polynomial.X)^3 -
      (Polynomial.C y0 + Polynomial.X^(80*al) * Polynomial.X)) 10 :=
    ((hB.pow 3).sub hB).congr (by norm_num)
  have hU : Bd (Polynomial.C (Nat.choose (24 - t.k.val) m : ℤ) *
      Polynomial.X ^ (24 - t.k.val - m)) (2 ^ (24 - t.k.val)) := by
    refine ((Bd.C _).mul (Bd.X_pow _)).mono ?_
    rw [mul_one, Nat.abs_cast]
    exact_mod_cast Nat.choose_le_two_pow _ _
  exact ((((Bd.C t.coeff).mul (hA.pow t.i)).mul (hB.pow t.j)).mul
    ((hA3.pow _).mul (hB3.pow _))).mul hU

theorem bd_slice_list (al be m : ℕ) (hx : |x0| ≤ 1) (hy : |y0| ≤ 1) (L : List Term24) : ∀ acc : ℕ,
    Bd ((L.map fun t ↦ kappa al be (sliceTerm x0 y0 m t)).sum)
      ((boundE L acc : ℤ) - acc) := by
  induction L with
  | nil =>
    intro acc
    exact Bd.zero.congr (by simp [boundE])
  | cons t L ih =>
    intro acc
    rw [List.map_cons, List.sum_cons]
    refine ((bd_slice al be m hx hy t).add (ih (acc + t.coeff.natAbs * 2^t.i * 2^t.j *
      10^(12 - t.k.val/2) * 10^(12 - (24 - t.k.val)/2) * 2^(24 - t.k.val)))).congr ?_
    rw [show boundE (t :: L) acc = boundE L (acc + t.coeff.natAbs * 2^t.i * 2^t.j *
      10^(12 - t.k.val/2) * 10^(12 - (24 - t.k.val)/2) * 2^(24 - t.k.val)) from rfl]
    simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat, Int.natCast_natAbs]
    ring

theorem bd_slices (al be m : ℕ) (hx : |x0| ≤ 1) (hy : |y0| ≤ 1) (f : Fin 9) :
    Bd (kappa al be (slice x0 y0 f m)) (boundE (tables f) 0) := by
  unfold slice
  have h := bd_slice_list al be m hx hy (tables f) 0
  rw [map_list_sum, List.map_map]
  exact h.congr (by simp)

variable (x0 y0)

theorem slice_eval {R : Type} [CommRing R] (M : ℤ) (hM : (M : R) = 0)
    (f : Fin 9) (m : ℕ) :
    (evaluate x0 y0 M f m : R) = (MvPolynomial.eval (ptM 1 0) (slice x0 y0 f m) : ℤ) := by
  let a := ((base^80 : ℕ) : ℤ)
  let x := x0 + a
  let y := y0 + a * base
  let W := fun k : ℕ ↦
    (((x^3 - x : ℤ) : R) ^ (12 - k/2) * ((y^3 - y : ℤ) : R) ^ (12 - (24-k)/2)) *
      (((Nat.choose (24-k) m : ℤ) * (base : ℤ) ^ (24-k-m) : ℤ) : R)
  unfold evaluate
  rw [Ev.cast_stepY M hM y x 65 65 _ W (fun k ↦ by
      unfold weight W
      rw [cast_mod M hM, Int.cast_mul, cast_mod M hM, Int.cast_mul,
        look_tab M hM, look_tab M hM])]
  simp only [Int.cast_zero, mul_zero, add_zero, zero_add]
  unfold slice
  rw [map_list_sum, Int.cast_list_sum, List.map_map, List.map_map]
  refine congrArg List.sum (List.map_congr_left fun t _ ↦ ?_)
  simp only [Function.comp_apply, sliceTerm, map_mul, map_pow, map_sub, map_add,
    eval_C, eval_X, ptM, Matrix.cons_val, W, x, y, a, Int.cast_add, Int.cast_mul, Int.cast_pow,
    Int.cast_sub, Int.cast_natCast, Nat.cast_pow, mul_one]
  ring

theorem slice_dvd (f : Fin 9) (m : ℕ) (hc : check x0 y0 f m = true) :
    (base : ℤ) ^ (80 * cutoff m) ∣ MvPolynomial.eval (ptM 1 0) (slice x0 y0 f m) := by
  let N := base ^ (80 * cutoff m)
  have hN : ((N : ℤ) : ZMod N) = 0 := by simp
  have eq := slice_eval x0 y0 N hN f m
  unfold check at hc
  replace hc := of_decide_eq_true hc
  have hz : (evaluate x0 y0 N f m : ZMod N) = 0 := by rw [show evaluate x0 y0 N f m = 0 from hc]; simp
  rw [eq] at hz
  have h := (ZMod.intCast_zmod_eq_zero_iff_dvd _ N).mp hz
  simpa only [N, Nat.cast_pow] using h

theorem slice_support (hx : |x0| ≤ 1) (hy : |y0| ≤ 1) (f : Fin 9) (m : ℕ)
    (hs : sizeE f = true) (hc : check x0 y0 f m = true) :
    Sup (fun d ↦ d 2 = 0 ∧ cutoff m ≤ d 1) (slice x0 y0 f m) := by
  unfold sizeE at hs
  simp only [Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at hs
  obtain ⟨hb, hdg⟩ := hs
  have d0 : Dg 0 79 (slice x0 y0 f m) :=
    dg_list_sum _ _ fun t ht ↦ (dg_first x0 y0 m t).mono (by have := hdg t ht; omega)
  have d2 : Dg 2 0 (slice x0 y0 f m) := dg_list_sum _ _ fun t _ ↦ dg_last x0 y0 m t
  have hm0 : ∀ d ∈ (slice x0 y0 f m).support, d 0 < 80 := fun d hd ↦
    Nat.lt_succ_of_le ((monomial_le_degreeOf 0 hd).trans d0)
  have hm2 : ∀ d ∈ (slice x0 y0 f m).support, d 2 = 0 := fun d hd ↦
    Nat.le_zero.mp ((monomial_le_degreeOf 2 hd).trans d2)
  have hbd := bd_slices 1 0 m hx hy f
  have hsmall : ∀ n, 2 * |(kappa 1 0 (slice x0 y0 f m)).coeff n| < (base : ℤ) := by
    intro n
    have h1 := hbd.coeff_le n
    have h2 : (2 * (boundE (tables f) 0 : ℤ)) < base := by exact_mod_cast hb
    linarith
  have hd := slice_dvd x0 y0 f m hc
  rw [← eval_kappa_base] at hd
  have hsup := support_index 1 0 (80 * cutoff m) _ (base : ℤ) base_pos hsmall hd
    fun d hd d' hd' he hl ↦ by
      have a0 := hm0 d hd
      have a2 := hm2 d hd
      have b0 := hm0 d' hd'
      have b2 := hm2 d' hd'
      unfold idx at he hl
      have e0 : d' 0 = d 0 := by omega
      have e1 : d' 1 = d 1 := by omega
      ext i
      fin_cases i
      · exact e0
      · exact e1
      · show d' 2 = d 2
        rw [a2, b2]
  intro d hd
  have h0 := hm0 d hd
  have h2 := hm2 d hd
  have h3 := hsup d hd
  unfold idx at h3
  exact ⟨h2, by omega⟩

/-- The cone at a triple point in the chart (b, a, w). -/
theorem cone (hx : |x0| ≤ 1) (hy : |y0| ≤ 1) (f : Fin 9) (hs : sizeE f = true)
    (hc : ∀ m, m < 25 → check x0 y0 f m = true) :
    ∀ d ∈ (blow x0 y0 (formsZ f)).support, d 2 ≤ 24 ∧ 48 ≤ 2 * d 1 + d 2 := by
  rw [expand]
  refine sum_support _ _ fun m hm ↦ ?_
  have hm' := Finset.mem_range.mp hm
  refine (Sup.X_pow 2 m).mul (slice_support x0 y0 hx hy f m hs (hc m hm')) fun a b ha hb ↦ ?_
  have e2 : (a + b) 2 = m := by
    rw [Finsupp.add_apply, ha, hb.1, Finsupp.single_eq_same, add_zero]
  have e1 : (a + b) 1 = b 1 := by
    rw [Finsupp.add_apply, ha, Finsupp.single_eq_of_ne (by decide), zero_add]
  rw [e2, e1]
  have := hb.2
  unfold cutoff at this
  exact ⟨by omega, by omega⟩

end
end MagicHeight.Slices
