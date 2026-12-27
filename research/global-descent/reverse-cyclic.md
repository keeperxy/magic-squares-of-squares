# Cyclic second projections give only symmetries

**2026-12-27. Proposed proof, unrefereed.** Work over $\mathbb C$
with the surface, notation and geometric inputs of the
[progression-cover theorem](progression-cover.md). Let $p:Z\to V$
be finite, connected, normal and étale over $V_{\rm sm}$. Suppose
$q:Z\dashrightarrow V$ is dominant and **cyclic Galois** on function
fields. Then $q=\sigma p$ for an automorphism of $V$. This allows
curves contracted to nodes. The proof extends the
[degree-two calculation](reverse-double.md).

Here cyclicity is geometric, over the target function field after
extension of the constants to $\mathbb C$. The argument does not
classify noncyclic Galois correspondences or nonnormal field
extensions.

## 1. Reduction to orders four and eight

Suppose there is a new map. Its degree $b$ is strictly less than
$a=\deg p$ by [the degree argument](progression-cover.md#5-degree-loss-for-any-exception).
The cyclic group $\Gamma$ of the extension acts on the canonical
model $Z$ and on its minimal resolution $X$. Each element descends
via $p$ to an automorphism of $V$, by applying the same theorem to
its composition with $p$. Factoring out the intersection of
$\Gamma$ with the deck group of $p$ divides both degrees by its
order. We still have a cover of the required kind on the first
side and strictly smaller degree on the second. Thus we may assume
$\Gamma$ injects into the signed grid symmetries of $V$.

Let $\theta$ generate $\Gamma$. A signed grid symmetry has order
dividing eight, since its permutation has order dividing four.
Orders one and two have already been excluded. Use $a,b$ for the
degrees after factoring. Now $b=4$ or $8$, $a\ge2b$ is a power of
two and $X/\Gamma$ is birational to $V$.

We use $P$ for the pullback of the root hyperplane and
$D_0$ for the elementary abelian deck group of order $a$.
By the [double-cover formulas](reverse-double.md#1-numerical-constraints)
we have
$$
 K_X=3P,\qquad P^2=64a,\qquad \chi(\mathcal O_X)\ge80a .
$$
For an involution on a smooth surface $M$ with fixed divisor $R$
and $\nu$ isolated fixed points, the resolution $M'$ of the
quotient satisfies
$$
 \chi(\mathcal O_{M'})=\tfrac12\chi(\mathcal O_M)
                    -\tfrac18 K_M R+\tfrac18\nu . \tag{1}
$$
Its canonical square is $(K_M-R)^2/2$, since the only singularities
of the quotient are nodes. Residual automorphisms lift to the
minimal resolution.

## 2. When the involution does not flip the center

Write $\tau=\theta^{b/2}$. Normalize the representing sign on
the center root to be $+1$. The permutation of $\tau$ is either
a half-turn, possible for $b=4$, or trivial. In the first case its
fixed points on $V$ lie over $A=B=0$, a finite set of smooth
points. In the second case the negative signs are unions of
even cycles of the generator, of total size $2,4,6$ or $8$.
Size eight is the central flip and is treated in §3. For $b=8$
the generator must be a signed quarter-turn, so the only other
possibility is size four, which has no fixed points. In this last
case the whole cyclic action is free since each nontrivial
subgroup contains $\tau$. The quotient has Euler characteristic
$\chi(\mathcal O_X)/b\ge160>112$, impossible.

For $b=4$ and no central flip, the fixed divisor of $\tau$ is
supported on exceptional curves. Let $X_1$ be the resolution
of $X/\tau$. By (1), $\chi(\mathcal O_{X_1})\ge40a$. Any fixed
curve of the residual involution on $X_1$ either has canonical
degree zero over a quotient node or comes from a curve fixed
pointwise by $\theta$ on $X$. Indeed $\theta x=\tau x$ implies
$\theta x=x$.

The latter curves can only be exceptional curves over nodes of
$V$ where the involution changes the signs of the three vanishing
roots up to overall sign. A sign change on just one or two of the
three acts nontrivially on the exceptional conic. Thus we need
six negative signs, with the three remaining cells forming a
triple. This requires the permutation of $\theta$ to be a
reflection with three transposed pairs, each having negative
sign product. For a fixed node of $\theta$ the nonzero coordinates
in each pair must satisfy the eigenvector condition with common
eigenvalue $i$ or $-i$. There are at most $2\cdot2^3/2=8$ such
projective sign choices. Hence at most $8a$ exceptional curves
are fixed pointwise by $\theta$. Each is also fixed by $\tau$,
so its image in $X_1$ has square $-4$ and canonical degree two.
The total positive canonical degree in (1) is at most $16a$.
The next quotient resolution therefore has
$\chi\ge20a-2a=18a>112$, impossible by birational invariance.

## 3. Geometry over the zero-center line

It remains that $\tau$ descends to the single center flip.
Put $\psi=\theta^{b/4}$, of order four. Its grid permutation must
be a half-turn, with negative sign products on all four exchanged
pairs. Indeed its square flips all eight noncentral coordinates.
A reflection has too few pairs.

The center hyperplane on $V$ consists of sixteen components.
Over $E=0$ the two roots in each opposite pair have ratio
$\pm i$, giving the four independent signs. Each component is
a smooth genus-one curve of root degree four. It maps to the
entry line by a degree-eight sign cover branched at the four
values where one opposite pair vanishes. At each value there
are four points, all nodes of $V$. This follows also by using
one root per pair, giving a smooth intersection of two quadrics
in $\mathbf P^3$. Two components meet at a node precisely when
their sign vectors differ in the disappearing pair.

Let $t$ count the **active central triples** among these four.
As in the [cover description](progression-cover.md#1-the-full-cover-and-its-half-hyperplane-bundle),
a triple is active when its inertia is nonzero in $D_0$.
On $X$ the center divisor consists of its strict components and,
with multiplicity one, the exceptional curves over inactive
central nodes. At an active node the two strict branches cross
transversely in the smooth cover. At an inactive node the two
branches meet the exceptional $(-2)$ curve transversely at
different points. Let $C$ be a strict component of degree $r$
over one of the sixteen elliptic curves. Its only ramification
is simple over the active nodes, giving
$$
 PC=4r,\qquad 2g(C)-2=2tr,\qquad C^2=(2t-12)r . \tag{2}
$$
For each active triple there are $2r$ branch points on $C$ and
for each inactive triple there are $4r$ intersections with
exceptional curves.

Let $R$ be the fixed divisor of $\tau$ and $B$ that of $\psi$ on
$X$. Then $B\subset R$, both are unions of strict components, and
$\tau$ has no isolated fixed points. To check this at a point
fixed upstairs over an active node, the center flip on the
three-root cone lifts to a reflection of the smooth two-dimensional
cover. In fact its symmetric square has eigenvalues $1,1,-1$.
Exactly one of the two center branches is fixed there. At a fixed
inactive node the cone reflection fixes both branches and acts
on the exceptional conic with precisely the two corresponding
fixed points. These statements also hold for the other lift of
a reflection in the active case.

The element $\psi$ downstairs fixes exactly two of the sixteen
elliptic components, determined by eigenvalues $i,-i$ on the
opposite pairs. Their sign vectors differ in all four positions.
A component other than these two is adjacent to at most one of
them, and then at just one of the four triple values. A lift of
one of the two special components is adjacent to neither special
component. In particular any strict component outside $B$ has
contacts with $B$ over at most one triple value.

Write
$$
 PR=64af,\qquad PB=64ag .
$$
The fractions satisfy the following restrictions.

* $f$ is zero or a reciprocal power of two by the commutator
  argument in [§3 of the double-cover calculation](reverse-double.md#3-the-four-sheeted-case).
  If $t=0$ a positive fraction is one. If $t>0$ it is at most
  $1/2$. Indeed the commutator of two single cell flips on
  distinct cells is the inertia of their common triple, or
  zero if none. On a shared binary block the two lifts are
  reflections and their product squares to $-I$, as is seen
  by taking symmetric squares. All other blocks commute.
* $g$ is zero or a reciprocal power of two at most $1/8$.
  Above each of the two special components the action on a
  general deck fiber is affine, with linear part conjugation by
  $\psi$ on $D_0$. Thus the fraction fixed there is zero or the
  reciprocal of the size of the image of $1-\psi$ on $D_0$.
  Both positive fractions would be equal. If $g=1/8$,
  conjugation by $\psi$ on $D_0$ must be trivial.

## 4. A minimal model of the order-four quotient

The quotient of $X$ by $\tau$ is smooth. The exceptional curves
at fixed inactive central nodes map to disjoint $(-1)$ curves,
since each maps two-to-one onto its image and has square $-2$.
Contract them, obtaining a smooth surface $Y_1$, with map
$h:X\to Y_1$. The residual involution from $\psi$ acts on $Y_1$
and its fixed curves are exactly the images of $B$. Write
$B_1=h(B)$, let $E_R$ be the sum of the exceptional curves just
contracted upstairs, and $E_B$ the sub-sum meeting $B$.
Each curve in $E_R$ meets exactly two branches of $R$, and one
in $E_B$ meets just one branch of $B$. The blowup and quotient
formulas give
$$
 h^*K_{Y_1}=3P-R-E_R,\qquad h^*B_1=2B+E_B . \tag{3}
$$
For the second formula the quotient image of a fixed strict
branch meets the $(-1)$ curve transversely once, as seen also
by intersection after pullback. The two special components cannot
meet one another there.

We verify that $K_{Y_1}-B_1$ is nef. Its pullback is
$$
 N=3P-R-2B-E_R-E_B .
$$
Representing $P$ by the whole center divisor makes $N$ effective
there, so only components of that divisor need checking. On
exceptional curves of $E_R$ the intersection is zero by (3),
and on the other exceptional curves it is zero by disjointness
from the fixed locus over them. For a strict component $C$ use
(2).

* If $C\subset B$, then $NC=(16+2t)r$, since
  $E_RC=E_BC=4(4-t)r$.
* If $C\subset R$ outside $B$, then
  $NC=(8+2t)r-E_BC\ge(4+2t)r$ by the one-triple adjacency bound.
* Outside $R$, the curve $C$ cannot meet $E_R$.
  Its contacts with $R$ are at most $2tr$, and with $B$ at
  most $2r$. Thus $NC\ge(12-2t-4)r\ge0$.

The resolution $Y_2$ of the involution quotient of $Y_1$
therefore has nef canonical divisor by ramification and
crepancy. From (2)–(3) one obtains
$$
 \begin{aligned}
 K_{Y_1}^2&=288a-(5/2+t/4)PR,\\
 K_{Y_1}B_1&=(2+t/2)PB,\qquad B_1^2=-2PB,\\
 2K_{Y_2}^2&=a\{288-(160+16t)f-(384+64t)g\}.
 \end{aligned} \tag{4}
$$
For example $\#E_R=(4-t)PR/2$ and $\#E_B=(4-t)PB$ by counting
intersections. Squaring the pullbacks in (3) and dividing by two
then gives the first two lines.

If $b=8$, there is one further involution on $Y_2$. It has no
fixed curves. To see this, $\theta$ descends on $V$ to a signed
quarter-turn whose fourth power is the center flip. Its fixed
points must lie over $E=0$ and the two eigendirections of the
quarter-turn on $[A:B]$. They avoid all nodes since the four
triple directions are real. Hence no fixed point over an
exceptional curve or its contraction needs to be considered.
Away from these, a point on $Y_1$ fixed by the order-four action
of $\theta$ lifts to a point on $X$ fixed by $\theta$ itself,
since $\theta x=\tau x$ implies $\theta x=x$ for a group of
order eight. At such a point $\psi=\theta^2$ fixes the local
center branch pointwise. It acts trivially on the entry line
and the branch maps locally étale to that line. Thus the point
on $Y_1$ lies on a fixed curve for $\psi$, so it does not give
a node of $Y_1/\langle\psi\rangle$. No exceptional curve of
$Y_2$ can consequently be fixed by the last involution. Nor
can a strict curve be fixed, since a fixed point downstairs
would require $\theta y=y$ or $\theta y=\theta^2 y$ upstairs
on $Y_1$, giving only finitely many points. This proves the
claim. The last quotient resolution is therefore still minimal,
with canonical square $K_{Y_2}^2/2$.

## 5. Final numerical contradiction

The minimal resolution of $V$ has canonical square 576. Equating
the volume of the quotient in (4) to that required by birationality
gives
$$
 (160+16t)f+(384+64t)g=288(1-b/a) . \tag{5}
$$
If $f=0$ the left hand side vanishes. If $t=0$ and $f=1$, the
left side lies between 160 and 208, whereas the right side is
144 or at least 216. For $t>0$, $f\le1/2$, $g\le1/8$, so the
left side is at most 192. Hence $b/a=1/2$. Also $f\le1/4$ would
give at most 136. Thus $f=1/2$, and
$$
 g=(8-t)/(8(6+t)).
$$
The only reciprocal power of two for $t=1,2,3,4$ here is $1/8$,
at $t=1$.

But $g=1/8$ makes conjugation by $\psi$ trivial on $D_0$.
Its half-turn exchanges the four noncentral triples in two
pairs, so their inertia elements in $D_0$ cancel in the sum.
The eight inertia elements sum to zero by the deck presentation
$\{\pm1\}^8/\langle(-1,\ldots,-1)\rangle$. A single active
central triple is impossible. This completes the cyclic exclusion.
