# Galois projections acting by signs

**2026-12-27. Proposed proof with an exact finite enumeration,
unrefereed.** Work over $\mathbb C$ with the notation and geometric
inputs of [the cover theorem](progression-cover.md). Assume
$p:Z\to V$ is finite with $Z$ connected and normal, étale over
$V_{\rm sm}$. Suppose $q:Z\dashrightarrow V$ is dominant and the
second extension of function fields is Galois with group $\Gamma$.

Each element of $\Gamma$ acts regularly on the canonical model $Z$
and descends through $p$ to an automorphism of $V$ by the cover
theorem applied to its composition with $p$. **If every such
automorphism is a sign change, then $q=\sigma p$ for an automorphism
of $V$.** This allows an arbitrary group upstairs, not necessarily
cyclic or abelian. The assumption on its projected action is
equivalent to fixing the entry plane pointwise. The case of a cyclic
group with nontrivial grid permutations is covered separately by
[the cyclic argument](reverse-cyclic.md).

## 1. Elementary abelian groups and involution traces

Suppose a new $q$ exists. Its degree is strictly less than that of
$p$ by [§5 of the cover theorem](progression-cover.md#5-degree-loss-for-any-exception).
Divide out the common subgroup of $\Gamma$ and the deck group of
$p$. This gives another intermediate cover of the same kind,
divides both degrees by the order of the subgroup, and leaves a
faithful action of the residual group on $V$. Use $a=2^m,b$ for
the resulting degrees of $p,q$. Write $F$ for the residual
group, now identified with its image among the sign changes
$\mathbb F_2^9/\langle\mathbf1\rangle$. Thus $|F|=b$ and
$4\le b<a\le128$ by the [degree-two exclusion](reverse-double.md).

Write $Z=U/G$ with $U$ the full cover, $D$ its deck group over $V$,
and $D_0=D/G\simeq\mathbb F_2^m$. Write $v_T\in D_0$ for the image
of the block flip at a grid triple $T$. The eight $v_T$ generate
and sum to zero. Call $T$ active when $v_T\ne0$, and let $t$ count
the active triples. All sign changes lift and their lifts centralize
$D_0$, as explained in [the degree-two calculation](reverse-double.md#3-the-four-sheeted-case).
In particular $F\times D_0$ acts on $Z$. Since $F$ has no nontrivial
intersection with $D_0$, the induced action of $D_0$ on $Z/F$ is
faithful. Thus it gives a faithful action on the canonical model
$V$ of the second quotient.

Let $X$ be the minimal resolution of $Z$ and $P$ the pullback of
the root hyperplane $H$. We have
$$
 K_X=3P,\qquad P^2=64a,\qquad
 \chi(\mathcal O_X)=(112-4t)a
$$
by [the double-cover formulas](reverse-double.md#1-numerical-constraints).
The irregularity is zero by pullback to $U$, which is simply
connected. For the identity or an involution $g$ on a smooth
model write
$$
 L_X(g)=1+\operatorname{Tr}(g\mid H^0(X,K_X)).
$$
Thus $L_X(1)=\chi(\mathcal O_X)$. If $g\ne1$, with fixed divisor
$R_g$ and $\nu_g$ isolated fixed points, then
$$
 L_X(g)=(-K_XR_g+\nu_g)/4. \tag{1}
$$
Indeed the invariant two-forms give the two-forms of the resolved
quotient, and the formula follows by the same double-cover
calculation. This identification also holds for $F$. Stabilizers
are elementary abelian, acting faithfully and diagonally by signs
in local coordinates by finite-group linearization. The quotients
are smooth or ordinary nodes. A form invariant under a reflection
descends because its coefficient is odd across the fixed divisor.
For a node extend across its crepant resolution. In particular
the resolution of $X/F$ has its canonical forms identified with
the $F$-invariants, compatibly with $D_0$. Birationality to $V$
now gives, for $\delta\in D_0$,
$$
 \frac1b\sum_{s\in F}L_X(\delta s)
 \begin{cases}
 =112 &\delta=0,\\
 \in\{-48,-12,0,4,16\}&\delta\ne0 .
 \end{cases} \tag{2}
$$

Here is a verification of the list in (2). For a nontrivial pure
sign change on $V$ flipping one or two cells up to global sign,
(1) gives $-48$ or $16$ respectively, with other sign changes
giving zero. The counts also follow from §2 below with $a=1$.
For the remaining involutions use the signed permutation model
of [Auel–Singer][AS]. Normalize the center sign to $+1$, so an
exchanged pair has sign product one. The canonical cubics have
basis the 84 squarefree triple products and the 27 products of
one root by $E,A,B$. The substitution action is multiplied by
$\det(M)\prod_i\epsilon_i$ where $M$ is the action on the three
entry parameters and $\epsilon_i$ are the nine signs. Indeed the
adjunction multiplier is the determinant on the nine coordinates
divided by that on the six defining quadrics, and the latter is
the permutation determinant divided by $\det(M)$. For a half-turn
the traces before the multiplier are $4,-1$, giving $L=4$.
For a reflection let $S,D'$ be the sum and product of the three
fixed signs. The traces are $D'+3S,S$ and the multiplier is $-D'$,
giving $L=-4D'S=-12$ or $4$.

## 2. Computing the possible traces upstairs

An individual cell flip can be lifted by an involution acting
only on the blocks containing the cell. On each such binary block
it acts by a reflection. For two distinct cells lying on a common
triple, the commutator is the block flip of that triple by
[the binary-block calculation](progression-cover.md#6-many-different-node-types-must-be-hit).
Otherwise the lifts commute. Thus the square of any lift to $Z$ of
a sign vector $s$ is given additively by
$$
 Q(s)=\sum_T \binom{|s\cap T|}{2}v_T .
$$
Taking the complement changes this by $\sum_T v_T=0$. Each $s$
in $F$ has $Q(s)=0$. Write
$$
 W_s=\{Q(s+x)+Q(s)+Q(x):x\in\mathbb F_2^9/\langle\mathbf1\rangle\},
 \qquad d_s=a/|W_s|.
$$
This is the image of the commutator homomorphism with a lift of
$s$ and is spanned by the values for individual cells $x$.

The following list determines every term used in (2).

* For $\delta\ne0$ in $D_0$ we have
  $L_X(\delta)=4a\,\#\{T:v_T=\delta\}$, since over such a triple
  there are $32a/2$ isolated fixed points and no others.
* For an individual cell flip $s\in F$, $L_X(\delta s)$ equals
  $-48d_s$ on one coset of $W_s$ and zero elsewhere.
* For a two-cell flip $s\in F$, the values are $16d_s$ on one
  coset of $W_s$ and zero elsewhere.
* All remaining nonidentity $s\in F$ give zero for every $\delta$.

To check the coset assertion, first take a single flip and a
general point of its zero-cell line in the entry plane. The group
of lifted signs acts transitively on the fiber. Each point of
this fiber is fixed by exactly one of the $\delta s$, since
$D_0$ acts simply transitively over each root point. Transport
by the sign group shifts the fixing element by the commutator
homomorphism. The fixing values consequently form one coset and
each occurs on fraction $1/|W_s|$ of the fiber. The coset is
constant generically since it is locally constant over a connected
open of the line. Thus the corresponding fixed curves have
$P$-degree $64d_s$. There are no isolated fixed points. At a
smooth point this follows from the reflection action. At an
active node a fixing lift acts by a reflection in the smooth
two-dimensional cover. At an inactive node the induced action
on the exceptional conic fixes just its two points on strict
fixed branches.

For a pair of cells off a common triple, apply the same transitivity
to the 64 root points at their joint zero. All fixed points there
are isolated. For a pair on a triple $T$, $Q(s)=0$ forces $T$
inactive. The fiber over each node then still has $a$ points,
and the same transitivity applies. On resolving, the two sign
changes on the three vanishing coordinates give two isolated
fixed points on the exceptional conic per fixed node, for the
same total $64d_s$. For three cells to vanish they must form
a triple, necessarily inactive by $Q(s)=0$. At each fixed node
the exceptional conic is then fixed pointwise, with zero canonical
degree. There are at most $32d_s$ such fixed conics, by the
same argument. Larger supports, choosing the smaller of a set
and its complement, have no fixed points. This proves the list.

## 3. Two numerical bounds

Call a single flip $s\in F$ fixed if its chosen lift in $F$ fixes
a strict curve, that is, if its coset in §2 contains zero. Let $I$
be the set of these flips and let $S=\sum_{s\in I}d_s$.
Equation (2) at zero implies
$$
 48S\ge (112-4t)a-112b .
$$
Thus $I$ is nonempty. Let $R$ be the full ramification divisor of
$X\to X/F$. It is reduced, as every nontrivial inertia group on a
divisor has order two. Write $Y$ for the minimal resolution of
$X/F$. Its canonical square is at most 576 since it is birational
to $V$. By ramification and crepancy,
$$
 (K_X-R)^2=b K_Y^2\le576b.
$$
On the other hand $K_X-R$ is the pullback of a canonical divisor
of $X/F$, hence on a further resolution is numerically the sum of
a nef pullback of the minimal canonical divisor of square $576b$
and an effective divisor. Indeed factor through $Y$ there and
use the morphism from $Y$ to its smooth minimal model. Intersect
with $P$ and apply the Hodge index theorem to get
$$
 3a-S\ge0,\qquad (3a-S)^2\ge9ab . \tag{3}
$$

For a fixed flip $s$ let $h_s$ count the grid triples through
its cell and let $k_s$ count those active. Denote its strict fixed
divisor on $X$ by $R_s$, so $P R_s=64d_s$. We have
$$
 R_s^2\ \ge\ (1-h_s+k_s/2)P R_s.
$$
Indeed subtract $R_s$ from the full pullback of the cell divisor.
Its other strict branches can meet $R_s$ only over active nodes,
where the two branches cross transversely. At an inactive node
the exceptional conic occurs with multiplicity one, separating
the strict branches. For each triple through the cell, the
intersection count on any strict fixed component $C$ over the
corresponding entry-plane point is $PC$ before accounting for
the extra ramification of the smooth cover at active nodes.
To see this, $C$ maps to the entry line in degree $2PC$.
The remaining nonvanishing roots are locally étale over the
entry line and a vanishing root off the given cell has square
a local parameter. Thus on a normalized branch the ramification
index is two at an inactive node. It is four at an active one
by the binary parametrization, which squares the branch parameter.
The two counts are therefore $PC$ and $PC/2$, respectively.

A pointwise fixed exceptional curve has square $-2$ and arises
only for a triple flip in $F$. Distinct components of $R$ have
nonnegative mutual intersections. Consequently, writing $J$ for
the set of triple flips in $F$,
$$
 576b\ \ge\
 576a-32\sum_{s\in I}d_s(10+2h_s-k_s)-64\sum_{s\in J}d_s .
 \tag{4}
$$
This bound allows every such triple flip the maximum possible
number of fixed conics, regardless of the choice of lift.

## 4. Finite enumeration

The exact calculation is [sign_projection.py](sign_projection.py),
using integers and finite sets. No databases or numerical
tolerances are needed. Here is the full enumeration rule.

1. For $3\le m\le7$ take all reduced row echelon matrices of rank
   $m$ with seven columns. Append the sum of the columns to get
   $v$. These describe all quotients $D_0$ up to choice of basis.
   Keep one row space per orbit under the eight grid symmetries.
2. Enumerate subspaces $F$ of dimension $2,\ldots,m-1$ on which
   $Q$ vanishes. Use the first eight cells as basis, representing
   the last by their sum. Adjoin vectors in increasing order of
   their highest set bit and take the least integer representative
   modulo the previous span. This is echelon form with the pivot
   at the highest set bit, so each space occurs once.
3. For each nonempty subset $I$ of the individual flips in $F$,
   impose the bounds in §3. Choose cosets in §2 for *all* singles
   and pairs in $F$ independently, requiring that the zero vector
   belong to the single-flip coset exactly for members of $I$.
   Ignoring compatibility between cosets can only enlarge the list.
   Retain a configuration if some choice satisfies (2) at all
   $\delta$. To prune partial choices, the code checks whether at
   each slot any subset sum of the remaining contributions could
   still give an allowed trace.
4. For each survivor record $t,b$, whether $b=2^{|I|}$, $|J|$,
   the sorted $k_s$ for $s\in I$, and whether the list of active
   $v_T$ through those cells is linearly independent, counting
   repetitions.

| $m$ | Deck quotients | Pairs of quotient and $F$ | After §3, counting $I$ | After (2) |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 1729 | 210058 | 8196 | 0 |
| 4 | 1729 | 119349 | 11833 | 10 |
| 5 | 437 | 19846 | 164 | 6 |
| 6 | 33 | 1204 | 0 | 0 |
| 7 | 1 | 32 | 0 | 0 |

All ten survivors for $m=4$ have $t=5,b=4,(k_s)=(0,1)$.
All six for $m=5$ have $t=6,b=8,(k_s)=(1,1,1)$. In both cases
the two Boolean conditions in step 4 hold and $J$ is empty.
In particular $F$ is generated by the indicated single flips.

## 5. The surviving quotients are canonical

Work now on $Z$ itself. For any one of the generating flips, use
the blockwise reflection lift of §2 on $U$. Its action on each
block where it is nontrivial preserves the three root coordinates
except for changing the indicated cell sign. At a point above the
zero-cell divisor the nonzero blocks containing that cell lie on
one of two eigenlines, with eigenvalue $1$ or $-1$. Thus on a
generic fiber of this divisor the lift acts by a sum of the
corresponding $v_T$. Since the chosen flip in $F$ fixes some
strict component, it differs from this particular lift on $Z$
by a sum of the same $v_T$. Hence the following conclusions hold.

* For $k_s=0$ the entire zero-cell divisor is fixed. For $k_s=1$
  exactly one eigenline on the unique active block gives fixed
  points over the general part of that divisor. The choice of
  eigenline is constant, determined by the deck correction.
* At any point over the zero-cell divisor where the deck action
  is free, the flip either fixes the point or shifts it by the
  unique active $v_T$ for that cell. This includes points of $Z$
  over inactive nodes, where a missing block contributes nothing.

Consider the stabilizers for $Z\to Z/F$. To fix a point downstairs
in the first copy of $V$ a product of the selected flips must
have all its flipped cells zero. Indeed at most three cells are
flipped and at least six are nonzero. Where the deck action is
free, independence from step 4 shows that the product can fix a
point only if each factor fixes it, by the second conclusion above.
On the smooth part over $V_{\rm sm}$ these are independent
coordinate reflections. At an inactive node they are individual
sign changes on the three-coordinate cone. The quotient by any
nonempty subset of those coordinate reflections is smooth, by
eliminating one squared variable in the cone equation. With trivial
stabilizer the node remains. Over an active node at most one
selected cell is in the vanishing triple by the same independence.
A fixing lift is a reflection in the smooth cover there. We
conclude that $Z/F$ has only smooth points and ordinary nodes.

Now pull the ramification formula for $Z\to Z/F$ all the way
back to $U$. Since $U\to Z$ is étale in codimension one, each
fixed cell divisor with $k_s=0$ contributes $2L$ to the pullback
of the ramification divisor. Each with $k_s=1$ contributes $L$,
since its pullback is cut out by **one linear equation** defining
the chosen eigenline. There is no other divisorial ramification.
In both surviving cases the total is $3L$, so the canonical class
of $Z/F$ pulls back to $6L-3L=3L$, ample by the projective model
of $U$. Thus $Z/F$ is its own canonical model. Birationality to
$V$ makes it isomorphic to $V$. The resulting second projection
is finite, contradicting [the cover theorem](progression-cover.md)
since $b<a$. This completes the proof.

The remaining geometric cases include Galois groups projecting to
nontrivial grid permutations and not covered by the cyclic result,
and non-Galois second extensions.

[AS]: https://arxiv.org/pdf/2609.09351v1
