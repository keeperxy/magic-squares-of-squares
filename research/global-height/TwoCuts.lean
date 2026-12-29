import New.GeneralType.BigPairs.DimensionInduction

/-!
Two dimension drops with explicit margins. This is a specialization of
Sernau's dimension induction to nine rational coordinates with empty
boundary and no supplied constants. Tracking the two subintervals
separately saves levels on the Ackermann scale.

Adapted from src/New/GeneralType/BigPairs/DimensionInduction.lean,
copyright 2026 Anthropic, PBC. See LICENSE-abc and NOTICE-abc.
-/

set_option autoImplicit false

namespace MagicHeight

open FunctionField Size NumberField Set

variable {y : Fin 9 → ℚ}

/-- If `d` free coordinates suffice at level `t`, the total height cannot
reach the scale at level `u` once the stated gap is available. -/
private def Drop (y : Fin 9 → ℚ) (d gap : ℕ) : Prop :=
  ∀ {t u : ℕ} (T : Fin d → Fin 9), 9 ≤ t → t + gap ≤ u → u ≤ 𝒮 (9 + 20) →
    1 ≤ affineAbsLogHeight y / 𝒮 u →
    ¬ ∀ i, y i ∈ smallPolyRoots (𝒮 t)
      (numbersOfHeightLE ℚ (affineAbsLogHeight y / 𝒮 u) ∪ range (y ∘ T))

private theorem no_parameters : Drop y 0 12 := by
  intro t u T start gap _ high eqns
  have pos : 0 < affineAbsLogHeight y :=
    (div_pos_iff_of_pos_right (𝒮.cast_pos u)).mp (zero_lt_one.trans_le high)
  have size : Fintype.card (Fin 9) ≤ 𝒮 (t + 10) := by
    rw [Fintype.card_fin]
    exact (by omega : 9 ≤ t + 10).trans 𝒮.strictMono.le_apply
  have total := sum_absLogHeight₁_le_mul_of_mem_smallPolyRoots absorbs_id size eqns
    high (by simp [numbersOfHeightLE])
  have lower := (affineAbsLogHeight_le_sum y).trans
    (total.trans (𝒮.mul_div_le pos.le le_rfl (by omega)))
  exact (div_lt_self pos (mod_cast 𝒮.two_le _)).not_ge lower

/-- To drop from d+1 to d, leave room for a relation at level t+3430
to build a model. A form ratio on that model then gives a relation on
one of two intervals separated by the cut at t+pivot. -/
private theorem add_parameter {d gap next pivot : ℕ}
    (step : SubvarietiesHaveFormRatio 9 ∅ y ∅) (prev : Drop y d gap)
    (room : 3430 + 10 + gap ≤ next)
    (tangent : 3310 ≤ pivot)
    (left : 1860 + 10 + gap ≤ pivot)
    (right : pivot + 33 + 10 + gap + 60 ≤ next) :
    Drop y (d + 1) next := by
  intro t endLevel T start length stop high eqns
  obtain ⟨u, rfl⟩ : ∃ u, endLevel = u + 60 := ⟨endLevel - 60, by omega⟩
  let h := affineAbsLogHeight y
  let A (b : ℕ) := numbersOfHeightLE ℚ (h / 𝒮 b)
  have pos : 0 < h := (div_pos_iff_of_pos_right (𝒮.cast_pos _)).mp (zero_lt_one.trans_le high)
  have free {a b : ℕ} (ha : t ≤ a) (len : a + 10 + gap ≤ b) (hb : b ≤ u + 60) :
      ¬ HasSmallRelation (𝒮 a) (A b) (y ∘ T) := by
    intro dep
    have le : h / 𝒮 (u + 60) ≤ h / 𝒮 b :=
      div_le_div_of_nonneg_left pos.le (𝒮.cast_pos b) (mod_cast 𝒮.mono hb)
    have inc : A (u + 60) ⊆ A b := fun _ hc ↦ le_trans hc le
    obtain ⟨T', roots⟩ := dep.exists_forall_mem_smallPolyRoots_pred fun i ↦
      smallPolyRoots_mono (𝒮.mono ha) (union_subset_union_left _ inc) (eqns i)
    exact prev T' (by omega) len (hb.trans stop) (high.trans le) roots
  have model : HasFormRatio (t + 310) ∅ (A (u + 60)) (y ∘ T) :=
    step.hasFormRatio_numbersOfHeightLE (by simp) (by simp) start (by omega)
      d.succ_pos eqns (free (by omega) (by omega) le_rfl)
  have err : degreeDiscrError ℚ (𝒮 u) ≤ h / 𝒮 (u + 60) := by
    rw [degreeDiscrError_rat]
    exact high
  rcases model.hasSmallRelation_left_or_right (v := t + pivot)
      (by omega) (by omega) (fun _ ↦ absLogHeight₁_le_affineAbsLogHeight y _)
      (le_trans (by simp) high) err
      with first | second
  · exact free (by omega) (by omega) (by omega) first
  · exact free (by omega) (by omega) (by omega) second

/-- The two cuts require 3452 and 8877 levels, respectively. -/
theorem two_cuts (step : SubvarietiesHaveFormRatio 9 ∅ y ∅) (T : Fin 2 → Fin 9)
    (roots : ∀ i, y i ∈ smallPolyRoots (𝒮 9) (range (y ∘ T))) :
    affineAbsLogHeight y < (𝒮 8886 : ℝ) := by
  have one : Drop y 1 3452 := add_parameter (pivot := 3310) step no_parameters
    (by decide) (by decide) (by decide) (by decide)
  have two : Drop y 2 8877 := add_parameter (pivot := 5322) step one
    (by decide) (by decide) (by decide) (by decide)
  have stop : 8886 ≤ 𝒮 (9 + 20) :=
    (show 8886 ≤ 2 ^ (9 + 20 + 1) by decide).trans
      ((𝒮.two_pow_le_dim _).trans (𝒮.dim_le_size _))
  by_contra! high
  refine two T le_rfl (by decide : 9 + 8877 ≤ 8886) stop ?_ ?_
  · rwa [le_div_iff₀ (𝒮.cast_pos _), one_mul]
  · exact fun i ↦ smallPolyRoots_mono le_rfl subset_union_right (roots i)

#print axioms two_cuts

end MagicHeight
