import Mathlib

/-! The open Lucas chart used for the height computation. -/

set_option autoImplicit false

namespace MagicHeight

/-- Nine roots on the chart with center root one. -/
structure OpenLucas {K : Type} [Field K] (x : Fin 9 → K) : Prop where
  center : x 0 = 1
  eq3 : x 3 ^ 2 = 2 - x 1 ^ 2
  eq4 : x 4 ^ 2 = 2 - x 2 ^ 2
  eq5 : x 5 ^ 2 = x 1 ^ 2 + x 2 ^ 2 - 1
  eq6 : x 6 ^ 2 = 3 - x 1 ^ 2 - x 2 ^ 2
  eq7 : x 7 ^ 2 = 1 + x 1 ^ 2 - x 2 ^ 2
  eq8 : x 8 ^ 2 = 1 - x 1 ^ 2 + x 2 ^ 2
  distinct : Function.Injective (fun i => x i ^ 2)
  nonzero : ∀ i, x i ≠ 0

theorem OpenLucas.map {k K L : Type} [Field k] [Field K] [Field L]
    [Algebra k K] [Algebra k L] {x : Fin 9 → K} (h : OpenLucas x)
    (j : K →ₐ[k] L) : OpenLucas (j ∘ x) := by
  refine ⟨by simp [h.center], ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simpa [map_ofNat] using congrArg j h.eq3
  · simpa [map_ofNat] using congrArg j h.eq4
  · simpa using congrArg j h.eq5
  · simpa [map_ofNat] using congrArg j h.eq6
  · simpa using congrArg j h.eq7
  · simpa using congrArg j h.eq8
  · exact fun _ _ he => h.distinct (j.injective (by simpa using he))
  · exact fun i => (map_ne_zero_iff j j.injective).mpr (h.nonzero i)

end MagicHeight
