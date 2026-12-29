# At least four geometric rays with at most six center primes

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [signed-root surface](README.md#1-what-the-prime-count-controls)
with $(D_a,D_b,D_c,D_d)=(a,b,a+b,a-b)$ and
$Z_j^2-Z_j^{-2}=2\mathrm i D_j$.
Let $X$ be a fixed geometrically irreducible proper curve over
$\mathbf Q(\mathrm i)$ preserved by $Z\mapsto1/\bar Z$, with
$$
             Z^h=\kappa\in\mu_4,\qquad h=(A,B,C,D)
$$
primitive and nonnegative after column switches. Suppose every
nonfull point of the cube edges in $h^\perp$ has positive weight
at its omission, and full vertices are possible only with all
weights positive. These hypotheses leave the [three-term equality](equality-six.md)
to be handled separately.

**Theorem.** If the geometric boundary has at least four distinct
rays, the primitive grids of Gaussian rank three with at most
six distinct center primes on $X$ form an effectively finite set.

Every actual row lies on a geometric ray by the
[local row argument](local.md#5-unit-constants-and-actual-rows).
The [one-wide-row corollary](../one-wide-row/more-rows.md)
forces at least two distinct strictly intermediate rays.
Seven marks suffice by the [one-pole argument](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively).

## 1. Corner omissions

A strictly intermediate corner gives [four marks](three-six.md#1-four-marks-at-a-strictly-intermediate-corner).
Together with one on each of three other rays this suffices.
Suppose henceforth all strictly intermediate rays omit edges.

If a balanced corner occurs, its [branch rotation](nonfull.md#2-rotations-at-an-individual-branch)
flips that corner up to simultaneous sign. It splits every
edge omission and every omission at the other corner. Thus
at least two rays split. With five or more rays this suffices.
With four rays and a full ray, the balanced corner itself
splits by [full-ray symmetry](full.md#2-at-most-one-nonfull-ray-can-escape-a-sign-change),
again giving at least seven marks.

It remains to consider four nonfull rays with two edge omissions
and two balanced omissions of the same corner, each of the latter
having a single mark. Indeed both strict rays omit edges, and
any other configuration with a balanced corner gives at least
three split rays. Name the omitted corner $a$ and orient $r_b=1$.
The two distinct balanced rows give distinct sign pairs satisfying
$$
                         B+C r_c+D r_d=0 .
$$
Thus among $B,C,D$ one is zero and the other two equal and
positive, since at least one edge weight is active. The two
ordinary triples with one mark each exclude inversion by
[the fixed-pair condition](three-five.md#2-a-corner-axis-allowing-strict-omissions).
At $b=0$ the axis formula (3) there therefore gives
$M_{ac}=M_{ad}=M_{cd}=0$ as soon as no sum
$\pm A\pm C\pm D$ vanishes. Here
$M_{ij}=\sum K_r r_i r_j$ with the positive pole multiplicities
of that formula. There is no boundary correction since $b$ is
ordinary throughout.

* If $B=0$, then $C=D>0$, and $0<A<2C$ by a strict row.
  No indicated sum vanishes. But $M_{ac}+M_{ad}$ is
  $-A/C$ times the sum of the two strict multiplicities by
  orthogonality, which is negative.
* Otherwise take $D=0$, $B=C>0$ after exchanging edges.
  The strict rows must omit $c$ with $r_a=-1$ and
  $r_c=A/C-1\ne0$. Thus $A\ne C$, again excluding a vanishing
  sum, whereas $M_{ac}$ is nonzero.

This finishes the cases with a corner omission.

## 2. Only edge omissions and full rays

Both corner slots are now ordinary at every actual prime, so use
the [corner half-angle cover](lift.md#4-lifting-a-grid).
The number of full rays is at most two by the
[full-ray count](full.md#3-counting-marks). With two distinct
full rays the four positive weights are of type $(M,M,N,N)$
up to order, with $M<N$. Indeed one weight equaling the sum
of the other three permits no further full direction, two
different pair equalities force paired weights, and all equal
weights preclude any strictly intermediate ray. The [paired
weight theorem](../paired-wide/) already gives effective
finiteness with at most seven primes in this case.

With at most one full ray, every nonfull ray gives two marks
on the cover by the [lifted sign lemma](lift.md) except possibly
a balanced edge whose other edge has zero weight. Without this
exception we have at least seven marks.

In the exceptional case let $D=0$. Every nonfull ray omits $c$,
and there is no full ray. The two strictly intermediate rays
have $r_c\ne0$. Thus none of the three exceptional equalities
in (1) of the lifted sign lemma is possible, since their right
sides are zero. Each such ray alone gives four marks. This
proves the theorem.
