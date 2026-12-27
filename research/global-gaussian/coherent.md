# Repeated exceptional directions

**AI-generated working deduction, 2026-12-27.** The following extension
of the signed calculations has no hypothesis on the number of primes
in a direction. It does require the indicated local marks to agree.
All primes are assumed full or balanced. We use Gaussian rank four.

Keep one label for each projective full direction. At each balanced
prime use the marked orbit in [the grouped comparison](orbit-support.md#1-grouping-primes).
Refine this orbit as follows.

1. For a pair of ordinary slots with equal absolute multipliers and
   $\lambda=+1$, suppose all the exponents $\delta_u$ of
   [the comparison](midpoint.md#a-linear-factor-with-an-integer-quotient)
   are even **on the direction rows**, prior to scaling by the prime
   exponents. Include the reduction at the chosen prime of
   $\prod_u\beta_u^{\delta_u/2}$ as a label. Here the index $u$
   can initially range over individual primes. This is a fourth root
   of unity in the residue field and is recorded as a power of the
   chosen $\mathrm i$. Use the physical signs, with the orientations
   of each projective row fixed once. Reversing a comparison or
   switching columns only permutes these labels.
2. In configurations using the [two-edge cover](two-edges.md), retain
   its sign $\xi$ from equation (1) at each marked edge, using fixed
   choices of the global lift and the normalization of the two corner
   roots. The leading sign of the ordinary edge is absorbed into
   $\sqrt2$ as in that proof. Equivalently, two primes in one label
   must give the same branch of that expansion. This can be imposed
   after the matrix is put into its indicated canonical form.

**Corollary.** For configurations with four labels in total, the
exclusions of the [one-direction proof](one-full.md), the
[two-direction proof](two-full.md) and its subsequent signed branch
calculations hold with each of their exceptional primes replaced by
a product of primes with the indicated common label. In particular
one full direction and three such exceptional labels are impossible,
as are two full directions and two such exceptional labels.
With no full direction the [stronger unrefined statement](orbit-support.md)
already suffices and is independent of rank.

To see this, four labels imply four independent rows by the rank.
Multiply all consistently oriented Gaussian factors in each label
and call the resulting norms $B_i$. The corner and pair comparisons
hold for these products by [the grouping proof](orbit-support.md).
In the unequal-magnitude case the same sign and the same ordering
of $2$ and $1$ are used for every prime in a label. Thus $B_i^2$
divides the norm used in [the inequality proof](one-full.md#2-products-of-strict-inequalities).

For the remaining stronger bound write $\gamma=w^2$. The first
extra label prescribes the reduction of $w/\bar w$. Its fourth power
is one modulo each $\pi_p^{2k_p}$ since $\lambda=+1$. As the four
roots are distinct at odd primes, the residue label fixes that fourth
root through the full exponent $2k_p$. Hence $B_i^2$ divides just
one coordinate or one sum or difference of the coordinates of $w$.
In particular $B_i^8<4N$ for $N=N(\gamma)$. The triple inequalities
and the combined products follow prime by prime, without refinement.

For the section calculation the very same analytic branches at the
exceptional primes are selected by the markings. Thus the absence of
poles and the integer bounds hold simultaneously at every prime in a
label. The second refinement ensures this on the half-angle cover.
The stronger dyadic congruence for a common omitted slot follows
separately at each exceptional prime. No subsequent lifting argument
depends on the fact that a norm $B_i$ is a prime power.
