import GridBound
import MSS.Tracks.ConditionalFiniteness

/-! Discharge the two family hypotheses using Lavault's certified differentials. -/

set_option autoImplicit false

namespace MagicHeight

open MSS MSSFiniteness.Carlson

/-- A bound for the projective logarithmic height of all nine roots. -/
theorem rational_bound (sq : MagicSquare3x3 ℚ) (hd : sq.IsNonDegenerate) :
    Height.logHeight sq.x < (ack 5 8886 : ℝ) :=
  rational_bound_of_regular Reg.regularFamily_pp MSS.Finiteness.elimination_pp sq hd

/-- No restriction on the prime divisors or on the signs of the roots. -/
theorem primitive_bound (sq : MagicSquare3x3 ℤ) (hd : sq.IsNonDegenerate)
    (hp : Finset.univ.gcd sq.x = 1) :
    Real.log ↑(⨆ i, |sq.x i|) < (ack 5 8886 : ℝ) :=
  primitive_bound_of_regular Reg.regularFamily_pp MSS.Finiteness.elimination_pp sq hd hp

#print axioms primitive_bound

end MagicHeight
