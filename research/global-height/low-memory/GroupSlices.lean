import BlowSlices

/-!
Group the terms once before testing the 25 coefficients. The last
accumulator of Ev.stepY can be evaluated after collecting all the
partial sums. We prove equality over the integers for arbitrary tables.

The recurrence is adapted from CarlsonRegEv.lean by Antoine Lavault.
Copyright (c) 2026 Antoine Lavault, MIT license, see ../LICENSE-Lavault.
-/

set_option autoImplicit false

namespace MagicHeight.Slices

open MSSFiniteness.Carlson MSSFiniteness.Carlson.Reg MSSFiniteness.Carlson.Pencil.Pack

def groups (M : ℤ) (yp xp : List ℤ) (y x : ℤ) :
    List Term24 → ℕ → ℕ → ℤ → ℤ → List (ℕ × ℤ) → List (ℕ × ℤ)
  | [], k, i, inner, mid, out => (k, flush M x xp i inner mid) :: out
  | t :: L, k, i, inner, mid, out =>
    if t.k.val = k then
      if t.i = i then
        groups M yp xp y x L k i (inner + t.coeff * look M y t.j yp t.j) mid out
      else
        groups M yp xp y x L k t.i (t.coeff * look M y t.j yp t.j)
          (flush M x xp i inner mid) out
    else
      groups M yp xp y x L t.k.val t.i (t.coeff * look M y t.j yp t.j) 0
        ((k, flush M x xp i inner mid) :: out)

def combine (M : ℤ) (w : ℕ → ℤ) : List (ℕ × ℤ) → ℤ
  | [] => 0
  | (k, v) :: out => (combine M w out + w k * v) % M

theorem grouped (M : ℤ) (yp xp : List ℤ) (y x : ℤ) (w : ℕ → ℤ)
    (L : List Term24) (k i : ℕ) (inner mid : ℤ) (out : List (ℕ × ℤ)) :
    combine M w (groups M yp xp y x L k i inner mid out) =
      Ev.stepY M yp xp y x w L k i inner mid (combine M w out) := by
  induction L generalizing k i inner mid out with
  | nil => rw [groups, combine, Ev.stepY]
  | cons t L ih =>
    rw [groups, Ev.stepY]
    split_ifs <;> rw [ih]
    rw [combine]

/-- Every sample is computed at the largest required precision. -/
def batch (x₀ y₀ : ℤ) (f : Fin 9) (m : ℕ) : ℤ :=
  let M := ((base^(80 * 24) : ℕ) : ℤ)
  let a := ((base^80 : ℕ) : ℤ)
  let x := x₀ + a
  let y := y₀ + a * base
  let X := x^3 - x
  let Y := y^3 - y
  let L := groups M (powTab M y 65 1) (powTab M x 65 1) y x (tables f) 0 0 0 0 []
  combine M (weight M m (powTab M X 13 1) (powTab M Y 13 1) X Y) L

def batchOK (x₀ y₀ : ℤ) (f : Fin 9) : Bool :=
  (List.range 25).all fun m ↦ decide (batch x₀ y₀ f m % ((base^(80 * cutoff m) : ℕ) : ℤ) = 0)

theorem batch_eq (x₀ y₀ : ℤ) (f : Fin 9) (m : ℕ) :
    batch x₀ y₀ f m = evaluate x₀ y₀ ↑(base^(80 * 24)) f m := by
  unfold batch evaluate
  dsimp only
  rw [grouped, combine]

end MagicHeight.Slices
