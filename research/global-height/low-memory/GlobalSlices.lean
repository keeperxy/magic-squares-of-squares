import GridBound
import MSS.Tracks.Finiteness.Jalon8J
import MSS.Tracks.Finiteness.CarlsonRegLink
import MSS.Tracks.Finiteness.CarlsonRegInfSCone
import AtInfinity
import AllSlices

/-!
The same height theorem using the grouped coefficient checks.
The family proofs are adapted from CarlsonRegFinal and ConditionalFiniteness.
Copyright (c) 2026 Antoine Lavault, MIT license, see ../LICENSE-Lavault.
-/

set_option autoImplicit false

namespace MagicHeight.Slices

open MSS MSSFiniteness MSSFiniteness.Carlson MSSFiniteness.Carlson.Reg
open MSSFiniteness.Carlson.Pencil

theorem regular : RegularFamily ppFamily :=
  regular_pp all_blow_checks fun c f ↦ sigma_inf_cone c f (all_infinity f).1 (all_infinity f).2

theorem eliminated : Elimination ppFamily :=
  elimination_of_pencil (exclusion_of_certificate (certificate_of_generic
    (generic_of_checks (factor_of_bounds (orders_all _) (orders_all _) (at_infinity _)
      (at_infinity _) residue_Z1 residue_Z2) bezout_verified)))

/-- A bound for the projective logarithmic height of all nine roots. -/
theorem rational_bound (sq : MagicSquare3x3 ℚ) (hd : sq.IsNonDegenerate) :
    Height.logHeight sq.x < (ack 5 8886 : ℝ) :=
  rational_bound_of_regular regular eliminated sq hd

/-- No restriction on the prime divisors or on the signs of the roots. -/
theorem primitive_bound (sq : MagicSquare3x3 ℤ) (hd : sq.IsNonDegenerate)
    (hp : Finset.univ.gcd sq.x = 1) :
    Real.log ↑(⨆ i, |sq.x i|) < (ack 5 8886 : ℝ) :=
  primitive_bound_of_regular regular eliminated sq hd hp

#print axioms primitive_bound

end MagicHeight.Slices
