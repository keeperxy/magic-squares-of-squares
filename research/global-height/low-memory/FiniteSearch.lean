import GlobalSlices

/-!
A finite criterion for both open problems in the original specification.
The search takes a natural bound as a parameter. Nothing evaluates the
Ackermann bound in order to prove correctness.
-/

set_option autoImplicit false

namespace MagicHeight.Slices

open MSS

private theorem exists_primitive {q : Fin 9 → ℚ} (hq : q 4 ≠ 0) :
    ∃ (g : Fin 9 → ℤ) (c : ℚ), c ≠ 0 ∧ (∀ i, (g i : ℚ) = c * q i) ∧
        Finset.univ.gcd g = 1 := by
  let D := ∏ i, (q i).den
  have hd : D ≠ 0 := Finset.prod_ne_zero_iff.mpr fun i _ ↦ (q i).den_ne_zero
  have integral (i : Fin 9) : ∃ z : ℤ, (z : ℚ) = D * q i := by
    obtain ⟨k, hk⟩ := Finset.dvd_prod_of_mem (fun j ↦ (q j).den) (Finset.mem_univ i)
    refine ⟨k * (q i).num, ?_⟩
    change _ = (↑(∏ j, (q j).den) : ℚ) * _
    rw [hk]
    push_cast
    rw [mul_comm _ (k : ℚ), mul_assoc, Rat.den_mul_eq_num]
  choose f hf using integral
  have hn : (↑(Finset.univ.gcd f : ℤ) : ℚ) ≠ 0 := by
    have h : f 4 ≠ 0 := by
      intro hz
      have hh := hf 4
      rw [hz, Int.cast_zero] at hh
      exact (mul_ne_zero (Nat.cast_ne_zero.mpr hd) hq) hh.symm
    exact Int.cast_ne_zero.mpr (Finset.gcd_ne_zero_iff.mpr ⟨4, Finset.mem_univ _, h⟩)
  obtain ⟨g, hg, hp⟩ := Finset.extract_gcd f Finset.univ_nonempty
  refine ⟨g, D / (↑(Finset.univ.gcd f : ℤ) : ℚ), div_ne_zero (Nat.cast_ne_zero.mpr hd) hn, ?_, hp⟩
  intro i
  have mul := hf i
  rw [hg i (Finset.mem_univ i), Int.cast_mul] at mul
  rw [div_mul_eq_mul_div, eq_div_iff hn, mul_comm]
  exact mul

private theorem normalize_grid (q : MagicSquare3x3 ℚ) (hd : q.IsNonDegenerate)
    (hn : q.IsNonZero) :
    ∃ p : MagicSquare3x3 ℤ, p.IsNonDegenerate ∧ p.IsNonZero ∧ Finset.univ.gcd p.x = 1 := by
  obtain ⟨g, c, hc, hg, hp⟩ := exists_primitive (hn 4)
  have line {i j k : Fin 9}
      (h : q.x i ^ 2 + q.x j ^ 2 + q.x k ^ 2 = 3 * q.x 4 ^ 2) :
      g i ^ 2 + g j ^ 2 + g k ^ 2 = 3 * g 4 ^ 2 := by
    suffices (g i : ℚ) ^ 2 + (g j : ℚ) ^ 2 + (g k : ℚ) ^ 2 = 3 * (g 4 : ℚ) ^ 2 by
      exact_mod_cast this
    simp only [hg, mul_pow, ← mul_add, h]
    ring
  refine ⟨⟨g, line q.row₁, line q.row₂, line q.row₃, line q.col₁, line q.col₂, line q.col₃,
    line q.diag₁, line q.diag₂⟩, ?_, ?_, hp⟩
  · intro i j hij he
    change (g i) ^ 2 = (g j) ^ 2 at he
    have h : (g i : ℚ) ^ 2 = (g j : ℚ) ^ 2 := by exact_mod_cast he
    rw [hg, hg, mul_pow, mul_pow] at h
    exact hd hij (mul_left_cancel₀ (pow_ne_zero _ hc) h)
  · intro i he
    change g i = 0 at he
    have h := hg i
    rw [he, Int.cast_zero] at h
    exact (mul_ne_zero hc (hn i)) h.symm

private theorem from_log {m : ℤ} {n : ℕ} (hm : 0 < m)
    (h : Real.log m < (n : ℝ)) : m < (3 : ℤ) ^ n := by
  have h3 : 1 ≤ Real.log 3 := by linarith [Real.log_three_gt_d9]
  have lt : (m : ℝ) < (3 : ℝ) ^ n := by
    rw [← Real.log_lt_log_iff (by exact_mod_cast hm) (by positivity), Real.log_pow]
    exact lt_of_lt_of_le h (le_mul_of_one_le_right (by positivity) h3)
  exact_mod_cast lt

-- Use notation so importing the search never initializes an enormous numeral.
local notation "N₀" => (3 ^ ack 5 8886 : ℕ)

/-- The cutoff is exclusive, and applies to each absolute root. -/
theorem root_bound (sq : MagicSquare3x3 ℤ) (hd : sq.IsNonDegenerate)
    (hn : sq.IsNonZero) (hp : Finset.univ.gcd sq.x = 1) (i : Fin 9) :
    (sq.x i).natAbs < N₀ := by
  have hi : |sq.x i| ≤ ⨆ j, |sq.x j| :=
    le_ciSup (Finite.bddAbove_range (fun j ↦ |sq.x j|)) i
  have hm := lt_of_lt_of_le (abs_pos.mpr (hn i)) hi
  have lt := lt_of_le_of_lt hi (from_log hm (primitive_bound sq hd hp))
  rw [← Int.natCast_natAbs] at lt
  exact_mod_cast lt

/-- Reconstruct the nine entries from the upper corners and the center.
Use signed arithmetic to reject negative entries even in a failed trial. -/
def entries (a b e : ℤ) : Fin 9 → ℤ :=
  ![a, 3 * e - a - b, b, e - a + b, e, e + a - b, 2 * e - b, a + b - e, 2 * e - a]

/-- Every reconstructed entry must be a nonzero square, and all must differ. -/
def valid (v : Fin 9 → ℤ) : Prop :=
  (∀ i, v i ≠ 0 ∧ (v i).sqrt ^ 2 = v i) ∧ (∀ i j, i ≠ j → v i ≠ v j)

instance (v : Fin 9 → ℤ) : Decidable (valid v) := by
  unfold valid
  infer_instance

/-- Finite search with three nonnegative root indices, each strictly below N. -/
def search (N : ℕ) : Bool :=
  decide (∃ i j k : Fin N, valid (entries (i.val ^ 2) (j.val ^ 2) (k.val ^ 2)))

private theorem reconstructed (p : MagicSquare3x3 ℤ) :
    entries (p.x 0 ^ 2) (p.x 2 ^ 2) (p.x 4 ^ 2) = fun i ↦ p.x i ^ 2 := by
  funext i
  have := p.row₁
  have := p.row₂
  have := p.col₁
  have := p.col₂
  have := p.col₃
  have := p.diag₁
  have := p.diag₂
  fin_cases i <;> simp only [entries, Fin.isValue, Matrix.cons_val, Fin.mk_one,
    Fin.zero_eta, Fin.reduceFinMk] <;> linarith

private theorem to_grid {a b e : ℤ} (h : valid (entries a b e)) : OpenProblem_MSS_Int := by
  let g := fun i ↦ (entries a b e i).sqrt
  have hg (i) : g i ^ 2 = entries a b e i := (h.1 i).2
  have p : ∃ q : MagicSquare3x3 ℤ, q.x = g := by
    refine ⟨⟨g, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩, rfl⟩ <;>
      simp only [hg, entries, Matrix.cons_val] <;> ring
  obtain ⟨q, hq⟩ := p
  refine ⟨q, ?_, ?_⟩
  · intro i j hij
    rw [hq, hg, hg]
    exact h.2 i j hij
  · intro i hi
    rw [hq] at hi
    apply (h.1 i).1
    rw [← hg, hi, zero_pow (by decide : 2 ≠ 0)]

theorem search_sound {N : ℕ} (h : search N = true) : OpenProblem_MSS_Int := by
  unfold search at h
  obtain ⟨_, _, _, hv⟩ := of_decide_eq_true h
  exact to_grid hv

theorem search_complete (h : OpenProblem_MSS_Rat) : search N₀ = true := by
  obtain ⟨q, hd, hn⟩ := h
  obtain ⟨p, hd, hn, hp⟩ := normalize_grid q hd hn
  let f (i : Fin 9) : Fin N₀ := ⟨(p.x i).natAbs, root_bound p hd hn hp i⟩
  unfold search
  apply decide_eq_true
  refine ⟨f 0, f 2, f 4, ?_⟩
  simp only [f, Int.natAbs_sq, reconstructed]
  refine ⟨fun i ↦ ⟨pow_ne_zero _ (hn i), ?_⟩, fun _ _ hij ↦ hd hij⟩
  change Int.sqrt ((p.x i) ^ 2) ^ 2 = (p.x i) ^ 2
  rw [sq (p.x i), Int.sqrt_eq, Int.natAbs_sq, sq]

theorem rational_of_integer : OpenProblem_MSS_Int → OpenProblem_MSS_Rat := by
  rintro ⟨q, hd, hn⟩
  exact ⟨rationalGrid q, rationalGrid_distinct hd, fun i ↦ Int.cast_ne_zero.mpr (hn i)⟩

theorem integer_criterion : OpenProblem_MSS_Int ↔ search N₀ = true :=
  ⟨fun h ↦ search_complete (rational_of_integer h), search_sound⟩

theorem rational_criterion : OpenProblem_MSS_Rat ↔ search N₀ = true :=
  ⟨search_complete, fun h ↦ rational_of_integer (search_sound h)⟩

#check integer_criterion
#check rational_criterion
#print axioms integer_criterion
#print axioms rational_criterion

end MagicHeight.Slices
