import MSS.Tracks.Finiteness.CarlsonRegBlowDefs

/-!
A lower-memory check for Lavault's five exceptional divisors. We pack
only the first two variables and take the coefficient of the third
variable before evaluating. See ../LICENSE-Lavault for the upstream MIT license.
-/

set_option autoImplicit false

namespace MagicHeight.Slices

open MSSFiniteness.Carlson MSSFiniteness.Carlson.Reg MSSFiniteness.Carlson.Pencil.Pack

/-- Required vanishing order in a for the coefficient of w^m.
In this chart x=x₀+a, y=y₀+ab, u=b+w. -/
def cutoff (m : ℕ) : ℕ := (49 - m) / 2

def weight (M : ℤ) (m : ℕ) (xp yp : List ℤ) (X Y : ℤ) (k : ℕ) : ℤ :=
  look M X (12 - k/2) xp (12 - k/2) * look M Y (12 - (24-k)/2) yp (12 - (24-k)/2) % M *
    ((Nat.choose (24-k) m : ℤ) * (base : ℤ) ^ (24-k-m)) % M

def evaluate (x₀ y₀ M : ℤ) (f : Fin 9) (m : ℕ) : ℤ :=
  let a := ((base^80 : ℕ) : ℤ)
  let x := x₀ + a
  let y := y₀ + a * base
  let X := x^3 - x
  let Y := y^3 - y
  Ev.stepY M (powTab M y 65 1) (powTab M x 65 1) y x
    (weight M m (powTab M X 13 1) (powTab M Y 13 1) X Y)
    (tables f) 0 0 0 0 0

def check (x₀ y₀ : ℤ) (f : Fin 9) (m : ℕ) : Bool :=
  decide (evaluate x₀ y₀ ↑(base^(80 * cutoff m)) f m = 0)

end MagicHeight.Slices
