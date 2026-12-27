# The second projection cannot have degree two

**2026-12-27. Proposed corollary, unrefereed.** Use the notation and
geometric inputs of [the progression-cover theorem](progression-cover.md).
Let $p:Z\to V$ be finite surjective with $Z$ connected and normal,
étale over $V_{\rm sm}$. Every dominant rational map
$q:Z\dashrightarrow V$ of degree two is $\sigma p$ for an automorphism
$\sigma$ of $V$, even allowing contracted curves. On the normalization
of an irreducible correspondence, second degree two is therefore
impossible.

## 1. Numerical constraints

Write $a=\deg p$. By the [degree argument](progression-cover.md#5-degree-loss-for-any-exception),
we need only consider $a>2$, a power of two dividing 128. Indeed,
at equality the map would be $\sigma p$, which **is** possible
when $a=2$. Suppose henceforth that a new map exists.

Let $X\to Z$ be the minimal resolution and $P$ the pullback of $H$
to $X$. Call a triple active if its block flip is nontrivial in
$D/G$, where $Z=U/G$. Write $t$ for the number of active triples.
Over each active node there are $a/2$ smooth points, and over each
inactive node there are $a$ nodes. Since $V$ has Euler number
$768-256=512$ ([Auel–Singer, Theorem 2][AS]), we get

$$
 \begin{aligned}
 P^2&=64a,\qquad K_X=3P,\qquad K_X^2=576a,\\
 e(X)&=256a+32t(a/2)+32(8-t)\,2a=(768-48t)a,\\
 \chi(\mathcal O_X)&=(112-4t)a .
 \end{aligned}
 \tag{1}
$$

The last equality is Noether's formula.

The quadratic function field extension has an involution $\tau$,
acting regularly on $Z$ (its canonical model) and on $X$. This also
follows by the canonical-map argument since $K_Z$ is ample and the
nodes are crepant. On $Z$ the involution descends to an automorphism
$\sigma$ of $V$ by the progression-cover theorem applied to
$p\tau$. If $\sigma=1$, the quotient by $\tau$ is an intermediate
cover of degree $a/2$ over $V$, of canonical volume $576a/2$.
It cannot be birational to $V$ when $a>2$. Hence $\sigma$ is an
involution.

Let $R$ be the fixed divisor of $\tau$ on $X$ and $\nu$ the number
of isolated fixed points. The quotient $X/\tau$ is smooth except
for ordinary nodes at the isolated fixed points, and its resolution
$Y$ is birational to $V$. Thus $\chi(\mathcal O_Y)=112$ and
$K_Y^2\le576$ by minimality of the resolved target. For reference,
the double-cover formulas give

$$
  K_X\cdot R=4\chi(\mathcal O_X)-8\cdot112+\nu,\qquad
  2K_Y^2=(K_X-R)^2 .
 \tag{2}
$$

For the first identity see also [Ciliberto–Mendes Lopes–Pardini,
(2.1)][C]. Directly, the smooth fixed curves contribute
$e(R)=-R^2-K_X\cdot R$, so $2e(Y)=e(X)+e(R)+3\nu$ by the Euler
number of the quotient and resolution. Ramification and crepancy
give the second identity. Substitution in Noether's formula yields
the first. In particular

$$
 \frac{K_X\cdot R}{a}\ \ge\ 448-16t-896/a .
 \tag{3}
$$

## 2. Fixed curves downstairs

By [Auel–Singer, Theorem 1][AS], $\sigma$ is a signed grid symmetry.
Because the central root is fixed up to sign, an involution has a
representative whose square is the identity matrix. An eigenvector
therefore has multiplier $\pm1$, and its **squared** coordinates
are fixed as vectors.

For a pure sign involution, only a flip of one cell $c$ (up to
global sign) fixes a curve. Its fixed divisor is $x_c=0$ of class
$H$. Two distinct zero cells give only finitely many points. A
half-turn of the grid requires $A=B=0$, again finite. A reflection
requires a line of equality of entries, with three exchanged pairs
and three fixed cells. On a generic fiber over this line all roots
are nonzero. The three fixed cells determine the common eigenvalue
if one exists, and the three exchanged pairs cost three independent
sign choices. Thus at most $1/8$ of that fiber is fixed. The line
pulls back with class $2H$ and is generically unramified. The total
$H$-degree fixed in this case is at most $2H^2/8=16$.

Exceptional curves on $X$ have zero canonical degree. Consequently
$K_X\cdot R/a\le192$ in all cases and at most $48$ for a reflection.
For $a\ge8$ the right side of (3) is at least $208$. For $a=4$ it
is at least $96$. Only a single cell flip with $a=4$ remains.

## 3. The four-sheeted case

Let $F$ be the pullback to $X$ of $x_c=0$. Each nonexceptional
component has multiplicity one. If every such component is fixed
then $K_X-R=2P+(F-R)$ differs from $2P$ by an exceptional divisor.
Use volume here since $Y$ need not be minimal. Any section
of $m(K_X-R)$ is a section of $2mP$ off the exceptional locus,
and hence comes from a section downstairs of $2m\,p^*H$ by extension
across points. Therefore $\operatorname{vol}(K_X-R)\le1024$.
But $K_X-R$ is the pullback of the quotient canonical divisor, whose
volume is 576 by crepancy and birational invariance. A finite map
of degree two multiplies volume by two, giving 1152, a contradiction.

If some but not all components are fixed, at most half the degree of
$F$ can be fixed. Here is why the fractions are so restricted. The
group of all lifts to $U$ of projective sign changes of $V$ acts
transitively over each generic point of the cell line in the entry
plane. This follows from transitivity downstairs and the deck group
$D$. These lifts centralize $D$. On each triple an independent sign
change of the three roots preserves its conic and lifts to an
invertible linear substitution in that block by (1) of the
[cover note](progression-cover.md). Indeed the projective action on
the conic comes from $\operatorname{PGL}_2$ and a common factor can
be absorbed by a scalar square root on that block. Thus all the lifts
descend to $Z$ and commute with its deck group $D/G$.

On $Z$ the involution $\tau$ is one of these lifts modulo $G$.
Its commutator with any lifted sign change is a deck transformation,
central in this group. If $\tau$ fixes one point over a general
point of the cell line, its fixed fraction there is the reciprocal
of the order of the image of the commutator homomorphism
$g\mapsto[\tau,g]$. Indeed the deck action at such points is free
and the sign lifts act transitively. Equivalently the stabilizer
of the chosen point lies in the kernel of this homomorphism. The
fraction is constant generically, so a proper positive fraction
is at most $1/2$.

Now (3) forces exactly half, $t=8$ and $\nu=0$. In particular $Z=X$
is smooth. Write $F=R+R'$ with no shared components. Away from the
nodes downstairs the divisor $x_c=0$ is smooth, since at a crossing
of just two cell lines the two vanishing roots are local coordinates.
At each node belonging to a triple through $c$, the pulled-back
equation is one of the nondegenerate binary quadrics in the cover
formula. Its two branches are transverse. There are at most four
such triples and each of their $32$ nodes has $a/2=2$ preimages.
Hence

$$
 R\cdot R'\le256,\qquad R^2=P\cdot R-R\cdot R'\ge128-256=-128 .
$$

Equation (2) now yields $2K_Y^2\ge2304-2\cdot384-128=1408$,
contradicting $2K_Y^2\le1152$. This finishes the degree-two exclusion
for a new map. For cyclic higher degrees see
[the cyclic quotient calculation](reverse-cyclic.md).

[AS]: https://arxiv.org/pdf/2609.09351v1
[C]: https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806605257100652546-1806605257100652546-25b9e0bbe08d360f4ef7dcfc01914f83.pdf#page=3
