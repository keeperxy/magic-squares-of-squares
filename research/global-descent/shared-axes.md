# Ten additional quartet ranks in the fully shared case

**2026-12-27. Proposed proof, unrefereed.** This strengthens
[the center and axis argument](center-quartets.md) using the
[product inequality for Gaussian row directions](balanced-directions.md).
It does not use a rank-four hypothesis.

Write $x_{ij}^2=E+iA+jB$ for a primitive proper grid, with all
roots chosen $1\bmod4$. Use the families and sign comparisons
of [the center argument](center-quartets.md). As there, a family
is increased if the common elliptic rank is at least two.

**Theorem.** Beyond the five extra ranks on the
[boxes](five-boxes.md) and sixteen on the
[edge quartets](edge-quartets.md), there are at least **ten**
additional quartet ranks. All of these can be counted without
using the last two rows of
[the near-progression table](near-progression.md#2-three-incompatible-rank-one-conditions).
If $E\nmid AB(A-B)(A+B)$ the previous proof gives sixteen.

We may thus assume $E\mid AB(A-B)(A+B)$. At most one of the
four offsets is divisible by any prime of $E$. Hence for
$D_X=\gcd(E,X)$ we have
$$
 E=D_A D_B D_{A-B} D_{A+B}
$$
with pairwise coprime factors. All primes of entries are at least
five. Recall
$$
 P=x_{++}x_{--},\quad Q=x_{-+}x_{+-},\qquad
 R_A=x_{+,0}x_{-,0},\quad R_B=x_{0,+}x_{0,-}.
$$
At a prime of $D_A$ consider the three residues $P,Q,R_B$ and
at a prime of $D_B$ consider $P,Q,R_A$. A disagreement means
that these three residues are not all equal. They have the same
nonzero square. Each disagreeing pair increases a two-copy
family, by [§2 of the center argument](center-quartets.md#2-three-sign-comparisons-at-a-fully-shared-axis).
The pair $P,Q$ gives a rectangle, and the other two comparisons
give different nonparallelograms of widths $(2,2)$ omitting a
whole middle line. That proof is local at one prime and requires
no condition on the other prime factors of $E$.

## 1. Only the two axes

If $E\mid AB$, interchange axes so that $D_A>\sqrt E>D_B$.
This is possible since the two factors are coprime and $E>1$.
By [the product inequality](balanced-directions.md#3-pairing-the-bounds)
at least three sign labels occur on the $A$ axis. Thus **each**
of its three pairs disagrees somewhere. This increases three
two-copy families, giving six ranks.

Since $D_B<\sqrt E$, the product argument in
[§3 of the center calculation](center-quartets.md#3-if-one-axis-has-no-disagreement)
gives an edge prime $\ell$ with
$$
 v_\ell(E\pm B)>\max(v_\ell(A),v_\ell(B)).
$$
The arguments there give the following three possibilities.

* If the steps are units with $A\equiv\pm B\bmod\ell$, the
  two rectangles and two shears give eight ranks. The two
  nonparallelograms from the preceding paragraph give four more.
* If the steps are units with $A\equiv\pm2B\bmod\ell$, the two
  T shapes give eight ranks in addition to the six.
* Otherwise all four original $B$-edge families increase. Since
  $P,Q$ disagree somewhere on the $A$ axis,
  [the two-cluster argument](center-quartets.md#4-two-clusters-at-the-center-prime)
  increases at least one of the third and fourth **transposed**
  edge families. Thus there are at least five increased edge
  families instead of four. The four further ranks and the six
  above give ten.

This completes the case $E\mid AB$.

## 2. A prime of a diagonal

Suppose now that some prime of $E$ divides a diagonal offset.
Choose signs of the axes so $D_{A-B}>1$. Each prime $p$ of
$D_{A-B}$ has $A\equiv B\not\equiv0$ and $E\equiv0\bmod p$.
By [§1 of the center argument](center-quartets.md#1-six-parallelogram-families)
both rectangles and the first shear and its transpose increase.
This supplies eight ranks. Changing the sign of one axis
exchanges the two shear shapes in each orientation, so if also
$D_{A+B}>1$ both remaining shears increase, giving twelve.
The same reasoning applies if any prime of an edge entry has
unit steps and $A\equiv-B$ there.

If there is a disagreement on the $A$ or $B$ axis, at least
one of its two nonparallelograms increases. That would already
give the needed ten. We may assume neither axis has any
disagreement, $D_{A+B}=1$ and no such edge prime with
$A\equiv-B$ exists. Write $C=A-B$. By
[(1) for the all-agreeing label](balanced-directions.md#2-divisibility)
we have
$$
 D_A^4\le |P+Q-2R_B|/4<E,\qquad
 D_B^4\le |P+Q-2R_A|/4<E .
$$
Consequently
$$
 D_A D_B<\sqrt E<D_C . \tag{1}
$$

### Four edge families already forced by the diagonal prime

The first two rows of [the edge table](edge-quartets.md#1-four-shapes-and-their-transposes)
and their transposes increase at $p\mid D_C$. Divide the
labels and abscissas by the unit $B$ and scale ordinates
accordingly. All four point abscissas reduce to $1,1,2,2$.
The two points reducing to 2 come from $A+B\pm E$.

In the second row the labels are $0,1,2,3$ on reduction, so
the two points reducing to 2 agree modulo the formal subgroup.
Their coefficients in a hypothetical cyclic group are opposite
modulo four by [the formal logarithm calculation](edge-quartets.md#2-three-branch-positions).
The image of the generator would be killed by twice an odd
integer. Differences of odd multiples would then have odd order,
contrary to the hits at the two different branches 1 and 2,
which differ by a nonzero point of order two.

In the first row the reduced labels are $0,1,2,1$. Use the same
model with branch origin 2 as in
[the edge calculation at two coincident labels](edge-quartets.md#two-unit-steps).
The two points at 2 again reduce to that branch, namely the
identity, and the positive infinity reduces to $(1,2)$ of
order four on $y^2=x(x+1)^2$. Thus the same coefficient
comparison would make twice an odd integer kill the image of
the generator, yet an odd multiple has order four. Interchanging
the steps proves both assertions for the transposes.

### An edge prime with a larger valuation

Some edge entry $E\pm A$ or $E\pm B$ has a prime $\ell$ with
valuation
$$
 w>\max\{v_\ell(A),v_\ell(B),v_\ell(C)\}. \tag{2}
$$
Suppose otherwise. At each edge prime exactly one of $A,B,C$
is a nonunit. For primes dividing $A$ or $B$ the factorization
in [the edge product proof](edge-quartets.md#4-product-contradiction)
applies. At a prime dividing $C$, both steps and $E$ are units
and the two entries $E\pm A,E\pm B$ with the appropriate common
sign have equal valuation. Indeed their difference is $\pm C$,
and if one valuation equaled $v_\ell(C)$ and the other were
larger, (2) would hold. Only one sign vanishes at this prime.

It follows that there are positive integers with
$$
 |R_A|=g_A^2 H_A K,\quad |R_B|=g_B^2 H_B K,\quad
 g_A^2\mid D_A,\quad g_B^2\mid D_B,\quad
 H_A^2\mid B,\quad H_B^2\mid A,\quad K^2D_C\mid C .
$$
Here $K$ is the product of the common root powers at the primes
dividing $C$, disjoint from $D_C$. Since $E>|A|+|B|$,
$$
 E|B|<R_A^2\le D_A^2 |B|\,|C|/D_C
                 <D_A^2 |B| E/D_C .
$$
Thus $D_C<D_A^2$ and similarly $D_C<D_B^2$. Multiplication
contradicts (1), proving (2).

Exchange axes if necessary to take the entry in (2) to be a
$B$ edge. The first two rows of the edge table in **both**
orientations have already been counted. If either step is a
nonunit, [§3 of the edge proof](edge-quartets.md#one-nonunit-step)
increases all four original rows, giving two more families.
For unit steps the same conclusion holds when none of
$A\pm B,A\pm2B$ vanishes modulo $\ell$. It also holds if
$A\equiv B$ there. Indeed the only possible nonunit branch
difference up to units is $C$, occurring at most once at each
branch position, so (2) gives the strict branch inequality of
that proof. The case $A\equiv-B$ was settled above. Finally
$A\equiv\pm2B$ increases both T shapes by
[§3 of the center argument](center-quartets.md#3-if-one-axis-has-no-disagreement).
This completes the proof.

All increments use the families specified in the center and
edge arguments. Their disjointness from the last two rows of the
near-progression calculation is unchanged.
