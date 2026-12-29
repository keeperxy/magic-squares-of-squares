import OpenLucas
import MSS.Tracks.Finiteness.Jalon3
import Lib.Field.PointSpecialization

/-! A one-dimensional open Lucas point is generic on a Carlson component. -/

set_option autoImplicit false

namespace MagicHeight

open MSSFiniteness MSSFiniteness.Carlson MvPolynomial IntermediateField

variable {K : Type} [Field K] [Algebra AlgQ K] {x : Fin 9 → K}

private theorem second_transcendental (hx : OpenLucas x)
    (htop : adjoin AlgQ (Set.range x) = ⊤) (hdim : Algebra.trdeg AlgQ K = 1)
    (h₁ : IsAlgebraic AlgQ (x 1)) : Transcendental AlgQ (x 2) := by
  intro h₂
  have two : IsAlgebraic AlgQ (2 : K) := by simpa using isAlgebraic_natCast 2
  have three : IsAlgebraic AlgQ (3 : K) := by simpa using isAlgebraic_natCast 3
  have root {u v : K} (eq : u ^ 2 = v) (hv : IsAlgebraic AlgQ v) : IsAlgebraic AlgQ u :=
    IsAlgebraic.of_pow (n := 2) (by decide) (eq.symm ▸ hv)
  have hall (i : Fin 9) : IsAlgebraic AlgQ (x i) := by
    fin_cases i
    · change IsAlgebraic AlgQ (x 0)
      rw [hx.center]
      exact isAlgebraic_one
    · exact h₁
    · exact h₂
    · exact root hx.eq3 (two.sub (h₁.pow 2))
    · exact root hx.eq4 (two.sub (h₂.pow 2))
    · exact root hx.eq5 (((h₁.pow 2).add (h₂.pow 2)).sub isAlgebraic_one)
    · exact root hx.eq6 ((three.sub (h₁.pow 2)).sub (h₂.pow 2))
    · exact root hx.eq7 ((isAlgebraic_one.add (h₁.pow 2)).sub (h₂.pow 2))
    · exact root hx.eq8 ((isAlgebraic_one.sub (h₁.pow 2)).add (h₂.pow 2))
  have : FiniteDimensional AlgQ (adjoin AlgQ (Set.range x)) := by
    apply finiteDimensional_adjoin
    rintro _ ⟨i, rfl⟩
    exact (hall i).isIntegral
  have zero : Algebra.trdeg AlgQ (adjoin AlgQ (Set.range x)) = 0 := trdeg_eq_zero
  rw [htop, IntermediateField.topEquiv.trdeg_eq, hdim] at zero
  exact one_ne_zero zero

/-- For a constant first corner take its vertical line explicitly, so Carlson's
axis is always a transcendental coordinate. -/
private theorem plane_relation (hx : OpenLucas x)
    (htop : adjoin AlgQ (Set.range x) = ⊤) (hdim : Algebra.trdeg AlgQ K = 1) :
    ∃ G : Plane, Irreducible G ∧ aeval ![x 1, x 2] G = 0 ∧
      Transcendental AlgQ (x (axis G)) := by
  classical
  by_cases h₁ : IsAlgebraic AlgQ (x 1)
  · obtain ⟨a, ha⟩ := IsIntegrallyClosedIn.algebraMap_eq_of_integral h₁.isIntegral
    let G : Plane := X 0 - C a
    have vertical : ∃ b : AlgQ, G ∣ X 0 - C b := ⟨a, dvd_refl _⟩
    refine ⟨G, ?_, by simp [G, ha], ?_⟩
    · apply irreducible_of_totalDegree_eq_one
      · unfold G
        rw [sub_eq_add_neg, totalDegree_add_eq_left_of_totalDegree_lt, totalDegree_X]
        simp [totalDegree_neg]
      · intro b hb
        specialize hb (Finsupp.single 0 1)
        rw [show G = X 0 - C a from rfl, coeff_sub, coeff_X_same,
          coeff_C_of_ne_zero (Finsupp.single_ne_zero.mpr one_ne_zero), sub_zero] at hb
        exact isUnit_of_dvd_one hb
    · rw [axis, ite_eq_left vertical]
      exact second_transcendental hx htop hdim h₁
  · have dep : ¬ AlgebraicIndependent AlgQ ![x 1, x 2] := by
      intro hi
      have h := hi.cardinalMk_le_trdeg
      rw [hdim, Cardinal.mk_fin] at h
      norm_num at h
    obtain ⟨G, hG, hp⟩ :=
      (RingHom.ker_isPrime (aeval (R := AlgQ) ![x 1, x 2])).exists_mem_prime_of_ne_bot
        (mt algebraicIndependent_iff_ker_eq_bot.mpr dep)
    have root : aeval ![x 1, x 2] G = 0 := RingHom.mem_ker.mp hG
    have nonvertical : ¬ ∃ a : AlgQ, G ∣ X 0 - C a := by
      rintro ⟨a, Q, hQ⟩
      have he := congrArg (aeval ![x 1, x 2]) hQ
      simp only [map_sub, aeval_X, Matrix.cons_val_zero, aeval_C, map_mul, root,
        zero_mul, sub_eq_zero] at he
      exact h₁ (he.symm ▸ isAlgebraic_algebraMap a)
    exact ⟨G, hp.irreducible, root, by rw [axis, ite_eq_right nonvertical]; exact h₁⟩

private theorem nonspecial (hx : OpenLucas x) {G : Plane}
    (root : aeval ![x 1, x 2] G = 0) : ¬ IsSpecialCurve G := by
  have vanishes {F : Plane} (h : G ∣ F) : aeval ![x 1, x 2] F = 0 := by
    obtain ⟨Q, rfl⟩ := h
    rw [map_mul, root, zero_mul]
  have ne (i j : Fin 9) (h : i ≠ j) : x i ^ 2 ≠ x j ^ 2 := hx.distinct.ne h
  rintro (h | h | h | h)
  · apply ne 1 0 (by decide)
    simpa [hx.center, sub_eq_zero] using vanishes h
  · apply ne 2 0 (by decide)
    simpa [hx.center, sub_eq_zero] using vanishes h
  · apply ne 1 2 (by decide)
    simpa [sub_eq_zero] using vanishes h
  · have he : x 1 ^ 2 + x 2 ^ 2 = 2 := by
      simpa [map_ofNat, sub_eq_zero] using vanishes h
    apply ne 5 0 (by decide)
    rw [hx.eq5, he, hx.center]
    ring

private theorem lift_kernel (hx : OpenLucas x) {G : Plane}
    (root : aeval ![x 1, x 2] G = 0) : liftIdeal G ≤ RingHom.ker (aeval x) := by
  have pair : x ∘ (![1, 2] : Fin 2 → Fin 9) = ![x 1, x 2] := by
    funext i
    fin_cases i <;> rfl
  apply Ideal.span_le.mpr
  intro F hF
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hF
  rw [SetLike.mem_coe, RingHom.mem_ker]
  rcases hF with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · rw [aeval_rename, pair, root]
  all_goals simp [map_ofNat, hx.center, hx.eq3, hx.eq4, hx.eq5, hx.eq6, hx.eq7, hx.eq8]

private theorem generic_top {G : Plane} (P : Component G) :
    adjoin AlgQ (Set.range fun i => generic P (X i)) = ⊤ := by
  let L := adjoin AlgQ (Set.range fun i => generic P (X i))
  have mem (f : Ambient) : generic P f ∈ L := by
    induction f using MvPolynomial.induction_on with
    | C a => exact L.algebraMap_mem a
    | add f g hf hg => rw [map_add]; exact L.add_mem hf hg
    | mul_X f i hf =>
      rw [map_mul]
      exact L.mul_mem hf (subset_adjoin _ _ (Set.mem_range_self i))
  apply top_unique
  intro t _
  obtain ⟨a, b, _, hab⟩ := IsFractionRing.div_surjective (Ambient ⧸ P.val) t
  obtain ⟨A, rfl⟩ := Ideal.Quotient.mk_surjective a
  obtain ⟨B, rfl⟩ := Ideal.Quotient.mk_surjective b
  rw [← hab]
  exact L.div_mem (mem A) (mem B)

private theorem component_embedding {G : Plane} (P : Component G)
    (hp : P.val ≤ RingHom.ker (aeval (R := AlgQ) x)) (hG : G ≠ 0)
    (ht : Transcendental AlgQ (x (axis G))) (htop : adjoin AlgQ (Set.range x) = ⊤)
    (hdim : Algebra.trdeg AlgQ K = 1) :
    Transcendental AlgQ (firstCoord P) ∧
      ∃ j : MSSFiniteness.Carlson.FunctionField P →ₐ[AlgQ] K,
        ∀ i : Fin 9, j (generic P (X i)) = x i := by
  let v := fun i => generic P (X i)
  have spec : SpecializesOver AlgQ v x := by
    have eq : (aeval (R := AlgQ) v).toRingHom = generic P := by
      apply ringHom_ext
      · intro a; simp; rfl
      · intro i; simp [v]
    intro f hf
    exact RingHom.mem_ker.mp (hp ((generic_zero_iff P f).mp
      ((RingHom.congr_fun eq f).symm.trans hf)))
  have ht' : Transcendental AlgQ (firstCoord P) :=
    ((spec.comp (fun _ : Unit => axis G)).algebraicIndependent
      (algebraicIndependent_unique_type_iff.mpr ht)).transcendental ()
  have : FiniteDimensional (AlgQ⟮firstCoord P⟯) (MSSFiniteness.Carlson.FunctionField P) :=
    finite_over_axis P hG ht'
  have bound : pointDim AlgQ v ≤ pointDim AlgQ x := by
    have dim : pointDim AlgQ x = 1 := by
      rw [pointDim, htop, IntermediateField.topEquiv.trdeg_eq, hdim]
      simp
    rw [dim]
    refine (pointDim_le_of_isAlgebraic (x := fun _ : Unit => firstCoord P) ?_).trans ?_
    · intro i
      rw [Set.range_const]
      exact IsAlgebraic.of_finite _ _
    · simpa using pointDim_le_fintypeCard (K := AlgQ) (fun _ : Unit => firstCoord P)
  obtain ⟨j, hj⟩ := spec.exists_algHom_comp_eq (spec.symm_of_pointDim_le bound) (generic_top P)
  exact ⟨ht', j, congrFun hj⟩

theorem curve_model {K : Type} [Field K] [Algebra AlgQ K] {x : Fin 9 → K}
    (hx : OpenLucas x) (htop : adjoin AlgQ (Set.range x) = ⊤)
    (hdim : Algebra.trdeg AlgQ K = 1) :
    ∃ (G : Plane) (_ : Irreducible G) (_ : ¬ IsSpecialCurve G) (P : Component G),
      Transcendental AlgQ (firstCoord P) ∧ Function.Injective (entry P) ∧
      (∀ i, entry P i ≠ 0) ∧ ∃ j : MSSFiniteness.Carlson.FunctionField P →ₐ[AlgQ] K,
        ∀ i : Fin 9, j (generic P (X i)) = x i := by
  obtain ⟨G, hi, root, ht⟩ := plane_relation hx htop hdim
  have := RingHom.ker_isPrime (aeval (R := AlgQ) x)
  obtain ⟨p, hp, hle⟩ := Ideal.exists_minimalPrimes_le (lift_kernel hx root)
  let P : Component G := ⟨p, hp⟩
  obtain ⟨ht', j, hj⟩ := component_embedding P hle hi.ne_zero ht htop hdim
  refine ⟨G, hi, nonspecial hx root, P, ht', ?_, ?_, j, hj⟩
  · intro i k he
    exact hx.distinct (by simpa only [entry, map_pow, hj] using congrArg j he)
  · intro i he
    exact pow_ne_zero 2 (hx.nonzero i)
      (by simpa only [entry, map_pow, hj, map_zero] using congrArg j he)

end MagicHeight
