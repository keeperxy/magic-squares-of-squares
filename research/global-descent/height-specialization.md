# A simultaneous specialization bound on the signed surface

**2026-12-27. Proposed proof, unrefereed.** This is an asymptotic
result off a proper algebraic set, with a second version on
**all smooth slope fibers** when the entry height dominates the
slope height. Both apply to algebraic points of arbitrary degree.
The proof does not use a finiteness theorem
for rational squares or the Picard-number upper bound in
[the generic computation](generic-ranks.md).

## Theorem

Use the signed surface $V$ of [the cover note](progression-cover.md)
and write $x_{ij}^2=E+iA+jB$. Put
$$
 H=h([E:A:B]),\qquad S=h([A:B]),
$$
with absolute logarithmic heights. Use the smooth locus with distinct
nonzero entries and write $s=A/B$. Let $J_s$ be the
[genus-321 slope Jacobian](slope-rank.md). For an algebraic point
$P$ of $V$ use the Mordell–Weil rank over its field of definition
$K=\mathbb Q(P)$.

There exist a proper closed subset of $V$ and a height cutoff such
that outside the subset and above the cutoff

$$
 \operatorname{rank}J_s(K)\ \ge\ 536 .
 \tag{1}
$$

For **rational** $P$ the bound is **543**, or **545** when all eight
noncentral octics pass the combined [2-adic](dyadic-rank.md) and
[3-adic](slope-rank.md) tests. For every fixed $\eta>0$, allowing
the exceptional set and cutoff to depend on $\eta$, we have

$$
 S\ge\eta H\quad\Longrightarrow\quad
 \boxed{\ \operatorname{rank}J_s(K)\ \ge\ 727\ } .
 \tag{2}
$$

**Uniform version of (1).** There is an absolute $C$ such that
for $H>C(1+S)$, the bound (1) and its rational improvements hold
**with no excluded algebraic set**. In fact every list of moving
points below is independent in that range. For rational squares
[the explicit argument](full-quartets.md) independently proves
the 543 bound for $E\ge(4\max(|u|,|v|))^{760}$.

In the first version the set can be taken to be the inverse image of a polynomial zero
set in the plane of entries, defined over $\mathbb Q$. We do **not**
compute a polynomial or a cutoff. For a primitive integral square,
$H=2\log e+O(1)$ and $S=\log\max(|u|,|v|)$ in the notation
$E=e^2$, $A=hu$, $B=hv$, $\gcd(u,v)=1$.

The proof gives constraints on the individual ranks even if the
total rank is large. It uses families of explicitly marked points.
The number 536 counts the marked points depending on the position
on the slope curve, with multiplicity in distinct sign factors.
For (2) we add 196 contributions from the slope alone. At most one
elliptic list can lose one rank, with multiplicity at most five.

The analytic argument below is in the spirit of
[Gao and Habegger's height method][GH] and [Gao's Betti-rank
criterion][G]. Here the key differential test is for **real
linear combinations** of the marked points, including limiting
directions of integer relations. We give its proof. The passage
from a generic sequence to an exceptional set follows the method
of [Long's eight marks][L8], which treats a different set of
points on a constant elliptic curve.

## 1. Lists of points

For an even subset $I$ of size $2g+2=4,6,8$ of the nine grid
labels, use the curve
$$
 Y^2=\prod_{(i,j)\in I}(X-is-j).
$$
A signed point of $V$ gives a point above $X=-E/B$ with ordinate
$\prod_I x_{ij}/B^{g+1}$. These expressions are projectively
well-defined. Subtract a rational branch point in the Jacobian to
obtain a **moving point**. Changing its sign negates this class.
On a fixed slope fiber its differential has the sign character $I$
under $\{\pm1\}^9/\{\pm1\}$. In particular distinct $I$ give
distinct characters. This can also be seen from the differentials
$X^j\,dX/Y$, $0\le j<g$.

Group subsets into families under translation, reflection through
a point and common rational scaling. More precisely $I'$ and $I$
are equivalent if $I'=aI+b$ with $a\in\mathbb Q^\times$ and
$b\in\mathbb Q^2$. The affine transformation of $X$ and scaling
of $Y$ by $a^{g+1}$ identify the corresponding curves over
$\mathbb Q(s)$. Bring the moving points to a single representative
using fixed choices of these maps. For a family of size $m$ this
gives $m$ marked points on one Jacobian. Every rank proved on this
Jacobian counts $m$ times in $J_s$, by the separate sign factors.
In particular the four unit boxes and the box of side two belong to
**one** family of size five.

We sometimes split a Jacobian into two factors. Translate the
variable to put the center of a centrally symmetric set at zero.

* For a symmetric sextet use both elliptic quotients
  $$
   y^2=\prod_{i=1}^3(z-r_i^2),\qquad
   w^2=z\prod_{i=1}^3(z-r_i^2),
  $$
  where the six roots are $\pm r_i$. The maps use $z=X^2$ and
  $y=Y$, respectively $w=XY$. Their differentials pull back to
  multiples of $X\,dX/Y$ and $dX/Y$. Use a list of the $m$ projected
  moving points on **each** elliptic curve.
* For the central octic similarly use [the elliptic and genus-two
  quotients](central-elliptic.md), one moving point on each.
  In both splittings the differentials span the original space,
  so the products of the two quotients are isogenous to the
  Jacobians.

For the other families use the unsplit Jacobian. Call the resulting
abelian varieties the targets of the lists. In every case the moving
points in a list have distinct sign characters. The two components
of a split set keep the same character for a given $I$ but have
complementary differential spaces.

For the **base points** on each target, which depend only on $s$,
use the classes constructed in [§2 of the generic calculation](generic-ranks.md#2-the-individual-rational-ranks-by-sections).
Take $D=[\infty_+-\infty_-]$ for all but the 22 parallelogram
quartets and two sextets omitting a central diagonal triple.
On symmetric sextets $D$ projects entirely up to isogeny to the
second elliptic quotient, since $X\mapsto-X$ exchanges the two
infinities. For the central octic take both $D$ and the difference
above $X=0$, on the elliptic factor. Those intersection calculations
give independence of the base points in each list over the function
field. They use no Picard upper bound.

Here is the enumeration. Moving and base columns give the totals
**including multiplicities** in $J_s$.

| Subsets | Families by size | Moving | Base |
| --- | --- | ---: | ---: |
| Nonparallelogram quartets | 32 of size 2, 10 of size 4 | 288 | 104 |
| Parallelograms | 5 of size 1, 6 of size 2, 1 of size 5 | 54 | 0 |
| Nonsymmetric sextets | 38 of size 2 | 152 | 76 |
| Symmetric sextets | 4 of size 1, 2 of size 2 | 24 | 6 |
| Noncentral octics | 4 of size 2 | 16 | 8 |
| Central octic | 1 of size 1 | 2 | 2 |
| **Total** | | **536** | **196** |

For instance a size-two family of symmetric sextets contributes
$2\cdot 2^2=8$ moving ranks. This code gives the shape counts.

~~~python
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd

def normalize(I):
    a = min(x for x, y in I)
    b = min(y for x, y in I)
    d = gcd(*(z for x, y in I for z in (x-a, y-b)))
    return tuple(sorted(((x-a)//d, (y-b)//d) for x, y in I))

for n in (4, 6, 8):
    families = defaultdict(list)
    for I in combinations(product((-1, 0, 1), repeat=2), n):
        u, v = normalize(I), normalize([(-x, -y) for x, y in I])
        families[(min(u, v), u == v)].append(I)
    print(Counter((len(L), symmetric)
                  for (_, symmetric), L in families.items()))
~~~

## 2. A differential test in real directions

Work over a small complex disk of smooth slopes. Each target has
a nonconstant period map, also after replacing the polarization by
a multiple. For the unsplit targets this follows from Torelli.
The branch configurations vary because the cross-ratio of any
four original linear labels is nonconstant. Constancy would match
the two numerator difference forms to the denominator forms up to
scalars. Either matching would put the four grid points on a line,
which is impossible. A varying ordered cross-ratio cannot be
explained by finite relabelings.

For the symmetric sextets the three distinct linear forms $r_i$
up to sign are not all proportional. For the first elliptic
quotient the ratio $(r_1^2-r_2^2)/(r_1^2-r_3^2)$ varies. If the
three forms have different directions their squares are linearly
independent by the quadratic Veronese map. If two directions agree,
put these first and the conclusion is immediate. For the second
quotient choose an $r_i$ with direction distinct from both others.
Where it vanishes its squared label collides with zero and both
other squared labels are nonzero. The cross-ratio with these latter
two labels in the other pair specializes to one, unlike its generic
value. For the central octic the elliptic quotient has just one
double collision at $s=2$, and the genus-two quotient has branch
labels including $0,\infty,1,s^2$. This proves the assertion in
every case.

In analytic coordinates write the periods of an abelian target
as $(I,\tau(s))$ with $\operatorname{Im}\tau$ positive definite.
We may use principal polarizations on the Jacobians and take block
periods for products. Write $z$ for a local parameter along the
slope fiber on $V$. Use local holomorphic logarithms of the marked
points. Take a real linear combination $\ell$ of them in one list,
or a vector of such combinations in a product of targets. Define
$$
 b=(\operatorname{Im}\tau)^{-1}\operatorname{Im}\ell,\qquad
 \Omega=d\ell-(d\tau)b .
$$
Changing the period representatives does not change $\Omega$.
For integer coefficients this is the vertical differential of the
map to the family in the smooth Betti trivialization. In real
coordinates $\ell=a+\tau b$ it equals $da+\tau db$. It is a
complex-linear differential in $(s,z)$, depending real-linearly
on the chosen coefficients.

Suppose $\Omega_z=\partial_z\ell$ spans the full target tangent
space as $z$ varies for fixed general $s$, and its dimension is
at least two. Then
$$
 \operatorname{rank}_{\mathbb C}\Omega=2
 \quad\text{somewhere on the surface}. \tag{3}
$$
In fact if $\Omega_z\wedge\Omega_s$ were identically zero,
differentiate with respect to $\bar z$ to get
$$
 \Omega_z\ \wedge\
 \tau'(s)(\operatorname{Im}\tau)^{-1}\overline{\Omega_z}=0 .
$$
Choose $s$ with $\tau'(s)\ne0$. By the spanning assumption the
second vector is not identically zero in $z$. Its projective
direction is antiholomorphic and agrees on an open set with the
holomorphic projective direction of the first vector. Both must be
constant, contradicting spanning. This proves (3). The argument is
local in a smooth chart. Linear independence of holomorphic forms
on the entire connected fiber implies independence on every disk.

We will use (3) in three situations.

1. For a list of target dimension at least two take any real
   combination having some nonzero moving coefficient. The
   components of $\partial_z\ell\,dz$ are independent holomorphic
   differentials. Projecting to a character with nonzero coefficient
   reduces the claim to pullback of a basis of forms on the target.
   The curve quotient maps used in §1 give injective pullback.
2. For two different elliptic lists take one combination in each,
   each having a nonzero moving coefficient. Their two differentials
   are independent by different sign characters or, on a split
   sextet, by the complementary differential spaces in §1.
3. For a single elliptic list take two combinations with linearly
   independent moving coefficient vectors, into two copies of that
   target. Distinct signs again give independence.

In particular no comparison or classification of isogenies between
different elliptic lists is required.

## 3. From differentials to heights

Here are details on the needed height implication. Resolve $V$ and
the slope pencil once, obtaining a smooth projective surface $Y$,
a morphism to the slope line with fiber class $F$, and a nef and
big class $L$ pulled back from a line in the entry plane. Thus
$h_L=H+O(1)$ and $h_F=S+O(1)$. Work over a fixed open set of
smooth slopes, shrinking by finitely many slopes when needed.
All listed maps into abelian schemes are regular there. For each
target choose a projective embedding from a sufficiently high
power of a symmetric ample line bundle on the generic fiber. Use
a product embedding for products, and include the base by the
Segre embedding with the slope line. Write $h_{\rm emb}$ for this
height and $\widehat h_s$ for the fiberwise canonical height for
the chosen line bundle, added across product components. We use
$$
 |h_{\rm emb}(Q)-\widehat h_s(Q)|\le C(1+S). \tag{4}
$$
This is the usual uniform height comparison in an abelian family
over a curve, as in [Gao–Habegger][GH]. To see it here, take a
projectively normal embedding on the generic fiber. The coordinates
of $[2]$ are homogeneous quartics since $[2]^*\mathcal L\simeq
\mathcal L^4$. They have no common zero on that fiber. The upper
height inequality follows from the coefficients. For the reverse
inequality express a power of each coordinate in their ideal modulo
the equations of the generic fiber by the homogeneous
Nullstellensatz. The coefficients in these fixed identities have
height $O(1+S)$ after specialization away from finitely many slopes.
The resulting duplication error telescopes after division by
successive powers of four. Adding the base height changes only
the constant in (4).

Take a sequence of algebraic points $P_i$ with $H_i\to\infty$
eventually avoiding every fixed proper closed subset defined over
$\overline{\mathbb Q}$. Suppose real directions as in §2 have
normalized canonical height tending to zero, in the sense that the
quadratic forms on the finite lists divided by $H_i$ converge and
the chosen coefficient vectors lie in their kernels. For a product
use the sum of the forms. These normalized forms are bounded by
(4), $S\le H$ and the height upper bounds for the fixed rational
maps, so subsequences giving limits always exist.

For integers $n\to\infty$ round $n$ times the chosen real vectors
componentwise to integers. Call the resulting map to the abelian
scheme $f_n$. On a resolution of its projective map let $M_n$ be
the pullback of the embedding hyperplane. This is nef. We have
$$
 M_n\cdot L=O(n^2),\qquad M_n^2\gg n^4 \tag{5}
$$
under (3). To see the first bound, restrict to a general member
of a fixed very ample system on $Y$, missing the finitely many
indeterminacy points of $f_n$. One may take a single complex
curve avoiding these countably many finite sets, since the maps
are defined over $\overline{\mathbb Q}$. Over its function field
the degree of the projective map differs from its canonical
height by a constant independent of the point in the generic
abelian variety, by the same telescoping as in (4). The canonical
height of the rounded combination is $O(n^2)$ by quadraticity.
A sufficiently large multiple of that very ample class minus $L$
is ample, which gives the first bound by nefness.

For the second bound take a small relatively compact chart on
which (3) has a nonzero minor bounded away from zero. The vertical
differentials of $f_n$ there are $n\Omega+O(1)$ uniformly, since
only the rounding errors enter. The Fubini–Study metric of the
embedding including the base dominates a fixed positive constant
times the squared norms of the vertical projections in Betti
coordinates. Indeed these projections are smooth linear maps on
the family above a compact subdisk and that family is proper there.
It follows that the square of the pulled-back Fubini–Study form
has integral at least $c n^4$ on the chart by the nonzero minor.
The form is semipositive elsewhere on the resolution. With the
usual Chern normalization its total integral is $M_n^2$, giving
(5).

For the nef class $N_n=M_n$ in (5) and a sufficiently
small fixed rational $\epsilon>0$ the divisor
$N_n-\epsilon n^2 L$ has positive square and positive intersection
with $L$ for all large $n$. For the latter use
$N_n\cdot L\ge\sqrt{N_n^2 L^2}$ by the Hodge index theorem.
Surface Riemann–Roch gives an effective multiple. For each fixed
$n$ the generic sequence eventually avoids its support and the
exceptional images of the resolution. Therefore
$$
 \liminf_{i\to\infty} h_{N_n}(P_i)/H_i\ \ge\ \epsilon n^2 .
$$
On the other hand (4) and the limiting quadratic forms bound the
limsup by a constant independent of $n$. Indeed the limiting forms
kill the unrounded vectors, leaving only bounded rounding errors.
The comparison constant in (4) is for the target embedding and
does not depend on $n$. The height comparison on the chosen
resolution may additionally cost $O_n(1)$, which disappears as
$i\to\infty$ with $n$ fixed. This is a contradiction. It is
essential to take the limit in $i$ **first**.

## 4. Relative height comparison on every smooth slope

This part needs no generic sequence. Suppose $H\to\infty$ and
$S/H\to0$, allowing arbitrary fields of definition and any smooth
slopes of the problem. For a fixed list use each moving point and
each pair sum as a map $f$ to the corresponding abelian scheme.
Over the open of good slopes in §3 let $D$ extend the divisor class
of its pulled-back embedding hyperplane to $Y$. This is possible
by closure since $Y$ is smooth. Set $\alpha=D F/(L F)$.
We claim that along the sequence
$$
 h_D(P)/H\longrightarrow\alpha . \tag{6}
$$

For any positive rational $\epsilon$, the two classes
$$
 B_\pm=\epsilon L\pm(D-\alpha L)
$$
have strictly positive degree on every fiber of this open. Take
a fixed multiple clearing denominators and giving degree at least
$2g$ with $g=321$. These line bundles have vanishing first
cohomology on each smooth fiber and are generated there by sections.
By cohomology and base change their pushforwards to the slope line
evaluate surjectively over this open. The pushforwards on the whole
line are coherent, so twisting by sufficiently many copies of
$\mathcal O(1)$ makes each generated by global sections. Pulling
back gives global sections of the two multiples, with added fixed
multiples of $F$, that have no common zero over the open for each
system separately. Their heights are bounded below there, as is
seen by using any of the finitely many effective section divisors
missing the point. Thus
$$
 |h_D(P)-\alpha H|\le\epsilon H+O_\epsilon(1+S),
$$
giving (6). The same comparison applies to the actual projective
height of $f(P)$ by using an extension of the map on a resolution
of its graph. This may change the model off the open, which has
no effect on the argument.

By (4), canonical heights have the same limits after division by
$H$. The finitely many smooth slopes deleted for the embedding in
§3 cause no exceptions. On each of them choose a fixed symmetric
ample embedding and use the identical degree comparison on the
single curve, by positive degree of the two classes $B_\pm$ there.
The usual fixed-curve canonical height differs by $O(1)$ from the
chosen projective height on the abelian variety.

On a fixed fiber the degree pairing on maps into the target for
a symmetric ample line bundle is quadratic by the theorem of the
square. Every moving map is nonconstant, so has positive degree.
Two different moving maps in a list have distinct sign characters
even on an individual smooth fiber. Precomposing by a sign change
fixing one and negating the other preserves degrees, so their
degree pairing is zero. Consequently (6) for the points and
pair sums makes the limiting height matrices positive definite
after division by $H$. This proves independence for $H>C(1+S)$
for some absolute $C$. Otherwise a sequence of failures with
$H/(1+S)\to\infty$ would contradict this argument, passing if
necessary to one list and either the open or one deleted slope.

## 5. Counting the independent points

Pass to a generic sequence as above on which $S_i/H_i$ and the
normalized height matrices converge.

* If the slope-height ratio tends to zero, §4 proves positive
  definiteness on the moving points of every list. This gives (1).
* If the ratio has positive limit, the base-only submatrices have
  positive definite limits by [Silverman's height limit theorem,
  as stated in Gao–Habegger, Theorem 11.1][Sil]. In detail, the
  targets have zero constant trace over $\overline{\mathbb Q}(s)$.
  A nonzero homomorphism to a constant abelian variety would give
  such a homomorphism on the full generic Jacobian by its isogeny
  splitting. Composing with an Abel map would give a nonconstant
  rational map from $Y$ to a constant abelian variety, impossible
  since $q(Y)=0$. Duality gives the same conclusion for maps in
  the opposite direction. Thus the function-field canonical height
  is positive definite on the real span of the independent base points
  modulo torsion by [Conrad, Lemma 10.1 and Theorem 10.2](https://math.stanford.edu/~conrad/papers/Kktrace.pdf#page=37).
  Apply the limit theorem to these points and their pair sums.

In the second case any null vector must therefore have a nonzero
moving part. Situation 1 of §2 and (5) rule this out on all
targets of dimension at least two. Situation 2 rules it out on
two different elliptic lists simultaneously. Situation 3 rules
out two independent null vectors on one elliptic list since
projection of the kernel onto moving coefficients is injective.
Hence at most one elliptic list can have nullity one. The total
rank loss is at most five, the largest family size. This gives
$536+196-5=727$. Positive minors of a limiting matrix stay positive
eventually, so these lower bounds apply to the actual ranks.

For rational points in the small-ratio case the
[central elliptic result](central-elliptic.md) contributes a second
rank on that elliptic factor. The [3-adic bound](slope-rank.md)
gives three ranks on at least six noncentral octics where the
moving lists gave two. This yields $536+1+6=543$, or $545$ when
both local arguments together cover all eight.

Finally, if a claimed bound failed outside every proper closed set
and every cutoff, enumerate the proper closed subsets over
$\overline{\mathbb Q}$ and take successive counterexamples of
height tending to infinity outside their successive finite unions.
The subsequence argument just given contradicts their ranks. For
(2) impose the fixed inequality throughout. The finite map to the
entry plane takes a proper closed subset to a proper closed subset,
and multiplying conjugate equations gives one over $\mathbb Q$.

## Scope

For algebraic points the uniform version of (1) still has an
unspecified constant.
The stronger estimate (2) also allows an exceptional algebraic
set. These arguments by themselves cannot replace
the [all-height rank obstruction](README.md) for a
specific rational slope. The algebraic-point version is independent
of qualitative rational finiteness. Even if that finiteness is
assumed, no explicit exceptional equation or height bound for its
remaining rational points follows from this argument.

[GH]: https://arxiv.org/pdf/1801.05762
[Sil]: https://arxiv.org/pdf/1801.05762#page=53
[G]: https://www.cambridge.org/core/journals/compositio-mathematica/article/generic-rank-of-betti-map-and-unlikely-intersections/848E09D48859A32BF303EC0B235AF1E0
[L8]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/eight-marks.md
