# Global descent and amplification for a square of squares

**2026-12-29. Proposed proofs, unrefereed.** The existence problem
remains open. The strongest all-height result here is a necessary
rank bound on the Jacobian of the fixed-slope curve. There are also
obstructions to constructing further squares by elliptic and
geometric transformations. Separate [Gaussian rank-four
restrictions](#restrictions-directly-on-gaussian-rank-four)
apply when every center prime is fully shared with a corner
pair, or every one with an edge pair. None of the rank bounds
uses a finiteness theorem for rational squares.

## Rank obstruction at every height

Rearrange the entries in coefficient order
$$
 x_{ij}^2=E+iA+jB,\qquad i,j\in\{-1,0,1\}.
$$
Assume nine distinct positive squares and divide the roots by their
common gcd. Write $E=e^2$, $h=\gcd(A,B)>0$, $A=hu$, $B=hv$.
For $S=\{\pm u,\pm v,\pm(u+v),\pm(u-v)\}$ let $J$ be the
Jacobian of the smooth curve with function field
$$
 \mathbb Q(T)\big(\sqrt{1-cT}:c\in S\big).
$$
It has genus 321. This is the [slope curve used by Long][LS].
The rank of $J(\mathbb Q)$ is unrelated by definition to either
the Gaussian phase rank or the ranks of the two Robertson triples.

**Theorem.** A proper square forces
$$
 \boxed{\quad\operatorname{rank}J(\mathbb Q)\ge384.\quad}
$$
In particular an upper bound of **383** excludes a slope at any height.
The [proof](all-heights.md) tests the two rational points over
$\pm E$ on [quartets containing the center](central-branches.md).
The unshared part $\Delta=E/\gcd(E,AB(A-B)(A+B))$ gives more
information. At $\Delta\ge E^{0.21}$ all 56 of these pairs
are independent and the bound is **392**. At $\Delta\ge E^{0.7}$
it rises to **400**.

With **exactly three distinct prime divisors** of $e$ the bound
is [**484**](intermediate-pairs.md). A large intermediate group
forces a third independent point on at least six edge families
and five centered pairs. The proof also gives rank at least two
on at least 19 of the 22 reflected pairs of widths $(2,2)$
avoiding the center. This argument uses the computer-assisted
[three-prime reduction](../three-prime-bound/), while 384 only
needs the much smaller set of inputs in [the general proof](all-heights.md).

The strict classical Chabauty rank inequality
on this full Jacobian is already incompatible with a square. This
does not exclude using smaller quotients, a deficient local span
or higher versions of Chabauty's method.

### Proof and independent weaker bounds

Here is the earlier argument giving **352**, or **358** when
$E\nmid AB(A-B)(A+B)$. It records the baseline contributions
used in the stronger proofs and is independent of the large
[center scan](../prime-support/center-relation-scan.md).

By the sign decomposition in [Long][LS] or [§1 here](slope-rank.md),
the Jacobian is isogenous over $\mathbb Q$ to the product of the
Jacobians of the 219 monic curves
$$
 y^2=\prod_{(i,j)\in I}(X-iu-jv)
$$
over all even subsets of 4, 6 or 8 labels. Each copy counts
separately even when curves are isomorphic. The following additions
are on disjoint factors unless specifically addressed.

| Factors | Initial rank contribution | Further ranks and proof |
| --- | ---: | --- |
| 126 quartets | 126 | [Five boxes](five-boxes.md) add 5, [edge quartets](edge-quartets.md) add at least 16 and [the center argument](center-quartets.md) with [the shared-axis refinement](shared-axes.md) adds at least 10 more |
| 84 sextets | 168 | No extra contribution needed |
| Central octic | 2 | [Two independent points on the elliptic quotient](central-elliptic.md) add 1 |
| Eight remaining octics | 16 | [Logarithms at 3](slope-rank.md) add at least 6, and [the calculation at 2](dyadic-rank.md) often adds all 8 in place of these 6 |

The initial column is Long's 312, also proved directly at 3 in
[§1 of the logarithm calculation](slope-rank.md). Thus even
**without either new octic logarithm calculation** the rank is
at least $312+5+16+10+1=344$. With only the additional calculation
at 3 it is at least 350.

For 352 it remains to handle the case where the 2-adic proof
does not supply all eight additional octic ranks. By
[the dyadic theorem](dyadic-rank.md) this requires, after signs
and ordering, $v$ odd and
$$
 v_2(u/v-3)=2v_2(h)+5 .
$$
Use [the near-progression theorem, §2](near-progression.md#2-three-incompatible-rank-one-conditions).
At least one of its last two rows has rank at least two. Each
has two copies, all of coordinate widths $(2,2)$ and none a
parallelogram. Thus these two extra ranks overlap neither the
five boxes nor the edge families, whose widths are $(1,2)$ or
$(2,1)$. They also miss the extra factors in
[the shared-axis refinement](shared-axes.md). Its only
nonparallelograms of widths $(2,2)$ omit either the entire
middle row or the entire middle column. Both rows used here from
the near-progression table meet both middle lines. The first
row of that table **can** overlap the edge families
and is not added. This gives $350+2=352$ also in this case.

Finally if $E\nmid AB(A-B)(A+B)$,
[§1 of the center argument](center-quartets.md#1-six-parallelogram-families)
gives sixteen ranks instead of ten using four shears and two
T shapes. This proves the earlier bound of 358.

The [local logarithm calculation at 3](slope-rank.md) and its
[analogue at 2](dyadic-rank.md) each give dimension at least
318, frequently 320, for the span of the respective logarithms.
The higher rational ranks on elliptic factors do not increase
these local dimensions.

### Square classes of reflected quartets

[The reflected quartets](quartet-classes.md) and their
[binary rank calculation](quartet_classes.py) give separate
restrictions using halves of the moving points. For example, if
the twelve classes in that note are independent the lower rank
bound becomes **406**, or **420** when $\Delta>1$. The low-rank
hypothesis there that would force a strong rational Diophantine
quadruple is now excluded by 384.

### Restrictions directly on Gaussian rank four

Write $C=A+B$, $D=A-B$. Identify Gaussian index rows up to
simultaneous negation and retain no auxiliary root signs.
The block of a direction is the product of the full prime
powers of $e$ in it. The following apply without any bound
on the number of primes in a block.

* If $E\mid AB$, every center prime power is fully shared with
  one of the opposite corner pairs. There must be [at least
  five directions](balanced-directions.md) and [at least eight
  distinct center primes](axis-primes.md). This excludes four
  directions, including at Gaussian rank four.
* If $E\mid CD$, all omissions are instead in the edge slots.
  There must be [at least seven distinct center primes](diagonal-primes.md).
  With at most four directions, [the diagonal argument](balanced-diagonals.md)
  requires at least **eight** primes, exactly four directions
  and a three-to-one split between $C,D$. Up to orientation the
  only possible rows in order $A,B,C,D$ are
  $(1,s,0,1),(1,s,0,-1),(1,-s,0,t),(1,-s,w,0)$ with
  $s,t,w=\pm1$. Fixing **any one** of the four blocks gives an
  explicit upper bound on $e$.
* If $E\mid ABCD$ and there are four directions with both kinds
  of omission, [the mixed calculation](mixed-directions.md) bounds
  $e$ explicitly in terms of **one** edge block. With three
  corner directions, fixing any one of the four blocks suffices,
  and there are at least six distinct center primes.

In particular, when every prime has a balanced omission and there
are exactly four directions, **the sign matrix alone selects an
edge block $T$ with $e<3T^8$**, before knowing the primes or
the sizes of any blocks. Use the minority omission in the
edge-only case. For one or two edge directions use either one.
For three use the singleton relative sign on $A,B$.

These are restrictions on support. Four-dimensional span does
not imply only four directions.
The [marked-orbit theorem](../global-gaussian/orbit-support.md)
addresses more general balanced exceptions with finer labels,
and [the five-prime calculation](../global-gaussian/five.md)
previously gives six primes for either of the two cases above.

### Explicit height bounds and stronger rank restrictions

Put $M=\max(|u|,|v|)$. Two effective results give restrictions on
the center even without a finiteness theorem.

* [The elliptic pair calculation](pair-heights.md) proves rank
  **at least 440** if $E\ge(4M)^{42}$ and **at least 448** if
  $E\ge(4M)^{90}$. In the first range every repeated quartet
  has at least two independent points, so even one such quotient
  of rank one gives an upper bound on the center.
  [The full-list calculation](full-quartets.md) raises this to
  **543** if $E\ge(4M)^{760}$ by bounding all the height pairings
  on the repeated quartets.
* [The common-step sign argument](step-signs.md) gives
  $E\le(16M)^{310000}$ if any of the 256 possible sign patterns
  of the eight root ratios to the center is missing at the primes
  of $h$ and the real place. If $h$ has at most eight distinct
  prime divisors, $E\le(8M)^{18}$. The proof also gives quantitative
  equidistribution of the logarithmic weights of the patterns as
  $\log M/\log E$ tends to zero.

### Generic ranks and large heights

* [The generic calculation](generic-ranks.md) gives rank 196 over
  $\mathbb Q(s)$ and 256 over $\overline{\mathbb Q}(s)$, using
  the Picard numbers in [Bąk, Table 11][B]. It also determines
  each rational sign-factor rank. Thus a square requires a jump
  of at least **188**, including an increase in all 84 genus-two
  sign factors. The numerical upper bounds on generic rank use
  recent geometric computations as inputs.
* [The height-specialization proof](height-specialization.md) studies
  moving marked points on families of isomorphic factors. It gives
  rank at least 543 for rational squares outside a proper algebraic
  set and above a cutoff. For any fixed $\eta>0$ the bound becomes
  727 when $h([A:B])\ge\eta h([E:A:B])$, with absolute logarithmic
  heights and an exceptional set and cutoff allowed to depend on
  $\eta$. The estimate for $h([E:A:B])>C(1+h([A:B]))$ holds
  **on every smooth slope**. It has a version of rank 536 for
  algebraic points of arbitrary degree with unspecified $C$.
  The proof uses real linear combinations of Betti differentials
  and surface intersection theory. The exceptional set and cutoff
  in the 727 bound are not effective.
  It is independent of the Picard-number upper bound.
* [The Frobenius calculation](ns-rank.md) with its
  [exact point counts](ns_rank.py) gives generic Néron–Severi
  ranks **382 over the base field and 419 geometrically**. This
  holds also at every rational slope outside a thin set and at
  every slope satisfying fourteen explicit congruences. There the
  usual full-Jacobian quadratic Chabauty rank criterion is $r<702$,
  incompatible with the 727 bound where it applies. Eleven pairs
  of factors related by twisting also give
  $\operatorname{rank}J(\mathbb Q(i))\ge433$ for **every** proper
  rational square, with no restriction on the slope or height.

## Does one square force infinitely many primitive squares?

No such implication is established here. [Lavault's preprint][La]
reports a Lean proof of qualitative finiteness up to rational square
scaling, using an unrefereed revision of the abc-lean library. It
also gives a conditional version separating the arithmetic inputs.
The statement gives neither a height bound nor emptiness. A genuine
amplification would have to produce infinitely many distinct
projective squares. Sign changes, grid symmetries and a common
square factor do not do this.

### Elliptic constructions

In the Robertson description recalled by [Bremner, §1][Br],
three points of $2E_a(\mathbb Q)$ on $E_a:y^2=x^3-a^2x$ have
abscissas $c-b,c,c+b$.
Each abscissa $x$ supplies the progression $x-a,x,x+a$. The
condition on the three middle terms is indispensable. Even if
the nine outputs can be reordered, symmetry about their common
mean forces the three abscissas into arithmetic progression.

* [Long's multiplication calculation][LM] rules out multiplying
  all three points of a proper grid by the same integer of
  absolute value greater than one. [Long on Gaussian removal][LG]
  and [the block-balance argument](../prime-support/block-balance.md)
  explain why removing a prime from the separate opposite pairs
  does not preserve the coupled addition conditions in general.
* [Common translations](common-translations.md) give at most one
  translate per choice of middle, already over $\mathbb Q_2$.
  Preserving the original middle forces the identity. Chains of
  common translations, permutations and simultaneous negations
  yield at most three unordered triples of abscissas. Choosing
  the initial ordinates to agree modulo 3 also rules out changing
  the middle, so only the identity translation works for these signs.
* [Elliptic progressions](elliptic-progressions.md) allow **different**
  increments $P_i+[n]Q_i$. If some $Q_i$ is nontorsion, at most
  eight integers per middle and at most 24 altogether work.
  This uniform bound uses Strassmann's theorem and includes affine
  integer powers. It does not bound unions of arbitrarily many
  such progressions. Through the origin there is only one output
  up to simultaneous sign. More generally, if two successful
  triples on the fixed curve are rationally proportional modulo
  torsion, the proportionality must be $\pm1$ and the torsion
  corrections vanish.
* Holding the slope fixed already leaves a single curve of genus
  321, so Faltings precludes infinitely many rational scales on it.
  The rank restrictions above concern whether even one nonzero
  scale can occur.

### Algebraic correspondences

Write $V$ for the projective surface of the nine signed roots.
[Auel and Singer][AS] determine its automorphisms. [Long's audit][LA]
also explains the canonical-map obstruction to new dominant
rational self-maps. [Carlson][C] classifies the curves of genus at
most one on the resolution. None contains a proper square.

The [progression-cover proof](progression-cover.md) extends the
self-map obstruction to certain multivalued transformations.
It uses the fundamental group calculated by [Mynka][M] and
[Long][LP]. For a finite connected normal cover $p:Z\to V$
étale over the whole smooth locus, let $q:Z\dashrightarrow V$ be
dominant. Every finite $q$ is a symmetry composed with $p$.
More generally this holds unless a divisor is contracted to a
node with odd minimum order on its three vanishing coordinates.
A new map would have to satisfy
$$
 3\le\deg q<\deg p,\qquad \deg p\mid128 .
$$
If $s$ counts the distinct triples hit with odd minimum order,
[§6 of the cover proof](progression-cover.md#6-many-different-node-types-must-be-hit)
gives the stronger constraint $2^{\min(s,7)}\deg q\ge3\deg p$.
[The involution calculation](reverse-double.md) excludes second
degree two even in the presence of contractions. More generally,
[the cyclic quotient calculation](reverse-cyclic.md) excludes every
new second projection cyclic Galois on function fields.
[The sign-group argument](reverse-signs.md) also excludes a
Galois second projection whose group descends through the first
projection to sign changes, with no cyclicity assumption. Its
[finite enumeration](sign_projection.py) uses only integer
arithmetic and finite sets. Maps into curves
from these covers have rational image when nonconstant, since the
smooth models have irregularity zero. Carlson's theorem then
excludes a proper output on that image.

[The local lifting obstruction](local-lifts.md) applies even to
branched covers. With [Mynka's compact Brauer results][M] one can
keep a full progression lift and all compact Brauer conditions
while failing local lifting at infinitely many primes for every
additional geometrically Galois cover with ramification in
codimension one after normalization, and every
geometrically integral odd-degree cover of degree greater than
one. This concerns an adelic tuple. It is a limitation on a
proposed proof based only on local liftability.

The remaining cases include non-Galois maps with odd contractions,
first projections branched in codimension one, and purely
arithmetic rules that need not define algebraic maps. No argument
here forces a starting square to have another primitive image,
or rules it out in the unrestricted or phase-rank-four case.

## Sources and proof status

The individual notes give the calculations and more specific
references. The [Long research index][L] records the related prior
work and its own qualifications. Recent preprint results used as
geometric inputs have not been independently certified here. The
all-height rank argument and the two elliptic transformation bounds
do not assume those recent geometric inputs.

[L]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/RESEARCH.md
[LS]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/slope-jacobian.md
[LM]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/multiplication-obstruction.tex
[LG]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/gaussian-descent.md
[LA]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/audits/auel-singer.md
[LP]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/progression-covers.md
[AS]: https://arxiv.org/pdf/2609.09351v1
[Br]: https://matwbn.icm.edu.pl/ksiazki/aa/aa88/aa8837.pdf#page=1
[C]: https://aixiv.online/pdf/2612.02329v2
[La]: https://hexagonmath.org/pdf/2612.08411v1
[B]: https://aixiv.online/pdf/2612.01669#page=29
[M]: https://aixiv.online/pdf/2612.04758#page=26
