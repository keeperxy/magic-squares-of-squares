# Effective finiteness in Gaussian rank three with four center primes

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
The argument uses earlier proposed results including computer-assisted
case exclusions. No bound of practical size or exhaustive search is
claimed here. The general existence problem remains open.

**Theorem.** In a magic square of nine distinct positive squares
divide the roots by their common gcd. Let the center now be $e^2$.
There is an algorithm to bound $e$ for **Gaussian rank three
and at most four distinct prime divisors of $e$**. There is no
a priori restriction on their exponents, the widths, the number
of primes sharing a direction or the coefficients of the Gaussian
relation.

**Intermediate result.** With at most five center primes and
rank three one can compute a finite list of proper curves and
points containing the normalized solutions.

The rank is essential. For example, the
[endpoint result](../endpoints/) forces rank four for squarefree
centers in the sense of squarefree $e$. It puts them outside the
theorem. The [three-prime argument](../three-prime-bound/) gives a
separate explicit bound for that support size. Here we rely on
effective constructions without evaluating all the resulting
constants.

## 1. What the prime count controls

Use the four offsets in units of $e^2$ and their Gaussian circle
points
$$
      D=(a,b,a+b,a-b),\qquad Z_j^2-Z_j^{-2}=2\mathrm i D_j .
$$
For an opposite pair $u_j^2,v_j^2$ one may take
$Z_j=(u_j+v_j+\mathrm i(u_j-v_j))/(2e)$, with the corresponding
choice of signs. Replacing $Z_j$ by $\mathrm i/Z_j$ switches a
column and preserves the offset. The affine surface is integral
by independence of the eight distinct linear radicands $1\pm D_j$.
Its signed points determine the primitive scale by clearing
denominators and removing the gcd.

At $p^k\parallel e$ take the four pole orders at either Gaussian
place above $p$ and divide by $k$. The other place negates this
row. The [local index argument](../prime-support/block-balance.md#3-exact-local-valuation-spectrum)
shows that all entries have magnitude at most one, and at least
three are extreme. The center primes are odd and split, and away
from them all four coordinates are units. In rank three there
is a unique projective normal $c$ to the rows. Switch columns
and scale so that all $c_j$ are nonnegative, with maximum one.
The condition $c\cdot r=0$ at each prime restricts rows $r$ to
the edges of the four-cube in one hyperplane.

At an interior position on an edge, call the nonextreme slot
the omission. It can be balanced (entry zero) or strictly
intermediate. If the omitted pair consists of corners of the
grid, the three ordinary offsets have equal absolute leading
multipliers. Their roots give two independent relative sign
choices. If the omitted pair consists of edges, the two corners
still have equal absolute leading multipliers and give one sign
choice. See the [ordinary multiplier table](nonfull.md#1-statement).
Each rational prime can carry only one of these sign patterns
with a fixed orientation.

## 2. A finite list of curves

There are three ranges of $c$.

1. Outside any prescribed neighborhoods of $(1,1,1,1)$ and the
   permutations of $(1,1,0,0)$, use the
   [signed boundary theorem](boundary.md). The absolute value
   of the relation on the cube edges gives a divisor of square
   zero. Perturbing it in both directions and applying surface
   Riemann–Roch determines the prime distribution to any fixed
   tolerance off computable curves. At least six signed orbits
   must then carry mass, requiring six primes.
2. Near $(1,1,0,0)$ use the [two large weights proof](pair-limit.md).
   Treat the finitely many exceptional products of the heavy roots
   by the [fixed-product argument](zeros.md#1-a-fixed-product-of-two-roots).
   For the remaining products the degree-sixteen cover has 32
   distinguished points. The signed
   lifts and interpolation force two different signs at each
   of at least two of the four limiting directions off computable
   curves. Each of the other directions needs a prime as well.
3. Near $(1,1,1,1)$ use the [two-slot estimate](../hadamard-intermediate/split-mass.md)
   and the [ordinary root signs](../hadamard-intermediate/root-signs.md).
   For clarity, if $c$ is exactly constant every row is full,
   contradicting the rank-three endpoint theorem. Otherwise
   the three possible sign partitions have two pluses and two
   minuses. Orient each by $d_i=H_i\cdot c\ge0$. At an exception
   in slot $o$ the gap fraction is $d_i/c_o$ and $H_{io}=1$.
   The minimum $s$ of $c_o/d_i$ over eligible slots with $d_i>0$
   tends uniformly to infinity. Write $G$ for the sum of
   actual gaps times log primes. Some gap is nonzero, since
   all full rows are impossible. Bounded $G$ gives an effective
   finite list by [the fixed quartics](../hadamard-intermediate/split-mass.md#1-aggregate-heights-and-the-bounded-gap-case).
   Otherwise all three partitions occur and some partition
   carries at least $G/3$. For sufficiently large $s,G$ the
   two-slot and sign estimates force at least four distinct
   primes in that partition alone. The other two need at least
   one each. The estimates are effective, so one can fix the
   neighborhood and the cutoff before using the first range.

This proves the intermediate result. The use of a fixed tolerance
in the first step is important. The signed points above a vertex
can approach one another as the normal varies. Steps 2 and 3
deal separately with this loss of separation.

## 3. Passing to an exact character on a fixed curve

Decompose each computed equation into geometric components.
Zero-dimensional components need no further reduction. Discard
curves where an offset vanishes identically or two are identically
equal up to sign. If a curve differs from a conjugate over
$\mathbf Q(\mathrm i)$ or its image under the real structure
$Z\mapsto1/\bar Z$, take the finite intersection instead.
On a remaining curve use its smooth projective normalization,
handling the finite singular locus separately.

At any point where at least one $Z_j$ has a pole or zero,
normalize its vector of pole orders just as for primes and
identify opposite vectors. Call this a geometric ray. At least
three coordinates have extreme magnitude since any two offsets
span the space of linear forms. For each ray one can also record
the ordinary relative root signs described in §1. A ray together
with one combination of these signs is a **mark**. We use only
one mark on a full ray. The real structure pairs opposite ends,
keeping the Gaussian ratio values in the same fixed exponents.

Two observations make the reduction effective.

* Each mark requires a distinct rational center prime outside
  a computable finite set of points. This is the
  [one-pole function argument](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively).
  Use one geometric boundary point of a chosen orientation
  per mark. Distinct signs at that orientation differ on some
  ratio in $\mu_4$, even if the remaining branch coordinates
  are defined over a larger field.
* If the rays span dimension four, choose four independent
  ones. In the same argument require the actual valuation
  vectors to lie in neighborhoods so small that the determinant
  stays nonzero. These can be found with rational arithmetic.
  Seeing all four points would force rank four, so again some
  one-pole function has bounded denominator and gives a finite
  list.

Otherwise choose **any** nonzero primitive integral vector $h$
annihilating the rays. The function $Z^h$ has zero divisor,
so equals a constant $\kappa\in\mathbf Q(\mathrm i)$ on the
curve. Assume $|\kappa|=1$ as required by a grid, and switch
columns anew to make $h$ nonnegative. At this stage $\kappa$
can have a nontrivial denominator. In particular we have not
identified this normal with the normal of any given grid.

## 4. The fixed-curve cases

* For a nonunit $\kappa$, the [local theorem](local.md)
  forces all signed cuts of the cube. This gives at least
  six marks except for the two exceptional normals. The case
  $(1,1,0,0)$ has a [fixed product](zeros.md#1-a-fixed-product-of-two-roots).
  For $(1,1,1,1)$ only three rays are possible, and all three
  occur by the local theorem. Use the
  [three-ray proof, §1](three.md#1-the-constant-and-the-actual-rows).
  In both exceptional cases rank three supplies a product
  supported on a fixed finite set of primes. An effective
  hyperelliptic bound then applies.
* If $\kappa$ is a unit, all actual rows annihilate $h$. For
  weights with zeros use the [zero coefficient proof](zeros.md)
  and the [three-term equality proof](equality.md). The latter
  keeps both square roots of the fourth offset.
* With $\kappa$ a unit and all weights positive, every actual
  row occurs among the geometric rays by the
  [local row argument](local.md#5-unit-constants-and-actual-rows).
  Rank three therefore requires at least three independent rays.
  Five or more marks are already sufficient by §3. With three
  rays apply the [three-ray proof](three.md), including the
  case of several primes on a balanced or intermediate row.
  With four rays including a full ray apply the
  [full-ray symmetry](full.md). With four nonfull rays and
  only one mark per ray use the
  [axis and degree calculation](nonfull.md).

This proves the theorem. Constructing the exceptional equations,
normalizing their components, computing the relevant divisors
and taking finite fibers are finite algebraic procedures. The
proof does not make those computations small. In particular the
five-prime reduction in §2 alone does not bound the points left
on the curves.
