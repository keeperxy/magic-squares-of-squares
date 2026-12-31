# Simultaneous specialization on the slope families

**2026-12-31. AI-generated proposed proof, unrefereed.**
The main result, for algebraic parameters, uses Tangli Ge's
published relative bounded-height theorem. It requires no
general finiteness theorem for rational magic squares, height
conjecture or restriction on prime support.
The separate finite-exception corollary
for rational grids uses a computational claim in an aiXiv
preprint as an additional hypothesis.

Use the [two slope families](monodromy.md). For a primitive
proper grid $X_{ij}^2=E+iA+jB$ put
$$
 \rho=B/A,\qquad T=E/A,\qquad b_{ij}=-i-j\rho .
$$
Thus $T-b_{ij}=X_{ij}^2/A$. The point over $(\rho,T)$ on $C^+$
is defined over $\mathbf Q(\sqrt A)$ and its image on $C$ is
rational. For every subset $I$ of size at least three, let
$P_I$ be the class of the corresponding point on
$$
 D_I:\quad y^2=\prod_{a\in I}(T-b_a)
$$
minus the branch at one chosen label in $I$. Changing the
branch adds two-torsion. On an odd-degree model we can also
use the branch at infinity.

Write $\mathcal A$ for the product over the slope base of the
466 relative Jacobians of these $D_I$. It has relative dimension
769. Its even-subset subproduct has relative dimension 321.
We consider the point
$$
 P=(P_I)_I\in\mathcal A_\rho .
$$
The odd-subset factors may equivalently be interpreted on
their rational twists, as explained in the
[rank application](amplification.md).

**Theorem.** Allow arbitrary algebraic parameters $(\rho,T)$
with the nine labels distinct, $T$ finite and different from
each label. Use the tuple $P$ for any choices of the nine
square roots. Apart from a finite collection of curves
described in §3, the parameters for which $P$ lies in a flat
group subscheme of relative codimension at least two have
bounded absolute Weil height. Consequently for each fixed
bound on $[\mathbf Q(\rho,T):\mathbf Q]$ only finitely many
such parameters occur off the curves.
The assertion concerns group schemes over the
slope base, including those defined after a common finite base
change defining the generic geometric endomorphisms.
It makes no assertion about new endomorphisms that occur only
at a single slope.

The same statement holds after appending **one** of the fixed
infinity sections $R$ on either T quotient, with that elliptic
curve added as another factor. The exceptions can be chosen
simultaneously for these two separate tests.
One may also restrict to the even-subset product or to any
subproduct by taking inverse images of subgroups. See the
[consequences for ranks](amplification.md) and
[a more specific curve test for those consequences](exceptions.md).

**Corollary under the curve hypothesis in §4.** Outside finitely
many primitive proper rational grids the three tests above
have no exceptions, including on the curves.

## 1. The relative height input

Use [Tangli Ge, *Intersecting subvarieties of abelian schemes
with group subschemes I*, Compositio Mathematica **162**
(2026), 231–275, §1.4, Theorem C and §6](https://doi.org/10.1017/S0010437X26103066).
Work over a number field, after a finite base change of the
smooth slope curve and restriction to an open set so all
generic geometric endomorphisms are defined and the required
level structures are available. This is possible by taking
fields of definition of finite generating sets and adjoining
level structure. Take a smooth geometrically irreducible
component after enlarging the number field. A full level
structure also trivializes the torsion of that level on
each abelian quotient with connected kernel, by surjectivity
on torsion of that order. We can also trivialize the eight
constant elliptic factors there.

In the form needed here, let $\mathcal B$ be the ambient
abelian scheme of relative dimension $g$, and $\mathcal X$
a surface inside it not contained in a strict group subscheme.
For every abelian subscheme $\mathcal B_0$, consider the map
$$
 \mathcal X\longrightarrow\mathcal B/\mathcal B_0
                    \longrightarrow\mathfrak A_{g-\dim_S\mathcal B_0},
$$
where the second arrow is the mixed period map recording the
polarized fiber and the point. If every such image has dimension
at least $\min(2,g-\dim_S\mathcal B_0)$, the threshold in
Definition 1.3 is $g-2$. Indeed for relative quotient dimension
$k$ the required dimension loss is at most
$\max(0,2-k)$. Theorem C then bounds total height, on a dense
open subset of $\mathcal X$, for the union of **all** flat
group subschemes of relative codimension at least two.
Here we use only the group subschemes themselves, contained
in the height neighborhood of Ge's statement.

## 2. Verification of the period dimensions

Let $\mathcal X$ be the image of the family $C^+$ under the
tuple of its maps to the Jacobians. This surface is irreducible
after the chosen base change because the geometric generic
fiber of $C^+$ is irreducible. Its fibers have one-dimensional
image, and the differences of points on the generic fiber
generate the full product by the
[character decomposition](monodromy.md#1-character-factors).
Consequently it is not contained in any strict group subscheme.

For any quotient of positive relative dimension, projection of
the generic fiber is nonconstant. If the polarized quotient has
nonconstant moduli, the base contributes another dimension to
the period image, giving dimension two. At a fixed moduli point
the marking of the point loses at most a finite automorphism
group, or none after taking fine level structure.

Otherwise the quotient becomes constant after finite base change.
By [the fixed-part calculation](monodromy.md) every map to
it factors through the eight CM elliptic quotients.
Their coordinates on the cover are precisely the eight points
of the [joint calculation](joint.md), up to translations by
two-torsion and choices of signs. Indeed the three labels on
each grid line give a cubic in $T$ with equally spaced roots,
and dividing its abscissa difference from the middle root by
the spacing gives the corresponding one of $f_i,g_j,d_\pm$.
These maps live on the same finite extension after adjoining
the square roots of the step ratios to the slope field.
The 28 pairwise wedge products of their pulled-back invariant
differentials are linearly independent by
[§1 of that calculation](joint.md#1-a-simultaneous-cover-and-the-intersection-form).
This remains true on any further dominant finite cover.
If the constant quotient has dimension at least two, two
independent invariant forms pull back to independent linear
combinations of these eight forms. Their exterior product
cannot vanish, so the image has dimension two. A constant
quotient of dimension one already has nonconstant fiber image.
This checks all the requirements in §1.

For the extra assertion take the graph obtained by adding
one T infinity section, in a new elliptic factor $\mathcal T$.
Its model over the slope line is
$$
 y^2=(x-1)(x^2-\rho^2),\qquad R=(0,\rho)
$$
or the same with $\rho$ replaced by $1/\rho$.
The $j$-invariant has a pole at zero in the displayed parameter.
Also $2R+(1,0)$ has abscissa $4/\rho^2-3$ and is a nonzero
formal point there, proving generic nontorsion. Thus the graph
still generates the entire ambient group. Its fiber differences
generate $\mathcal A$ and the remaining projection is nontorsion.
Any quotient of dimension at least two sees the moving product,
since killing it would leave only the new elliptic factor.
An isotrivial quotient still factors through the same eight
constant elliptic curves. For a quotient of dimension one killing
the moving product, nonconstant moduli alone give the required
one-dimensional image. This proves the assertion with the
extra factor.

## 3. An intrinsic description of the exceptional curves

The sharpened open set in [Ge's Theorem C](https://doi.org/10.1017/S0010437X26103066)
removes exactly the degeneracy locus at $t=g-2$. It is closed.
For our surface it is proper by §2. Its positive-dimensional
components are precisely the irreducible curves $Z$ such that
$$
 \dim_S\langle Z\rangle_{\rm ws}-1 < g-2 ,
$$
where relative dimension of the weakly special closure is taken
over its own base image. This follows immediately from Ge's
definition of vertical defect and degeneracy locus. Its defining
union contains no isolated points. Thus there are only finitely
many such curves. By [Ge, Proposition 9.1](https://doi.org/10.1017/S0010437X26103066)
the degeneracy locus is defined over a number field on the
chosen level cover, so all its geometric components are defined
over $\overline{\mathbf Q}$.

No vertical curve qualifies. At every retained slope the fiber
of the surface is irreducible and generates by differences a
product of dimension $g$ without the extra section, or $g-1$
with it. The same character calculation works at every smooth
fiber, irrespective of extra endomorphisms there.
For a horizontal curve the inequality says that after passage
to a relative quotient of dimension at least two, the generic
point on the curve becomes constant modulo torsion. Here
constant means a point from the geometric constant part after
finite base change. Indeed a weakly special variety dominating
the base is an abelian subscheme translated by a constant
multisection in the sense of [Ge, §4.2](https://doi.org/10.1017/S0010437X26103066).
Conversely such a quotient condition puts the curve in the
corresponding translate, using a complementary abelian subscheme
up to isogeny to lift constants. The only constant part comes
from the eight specified triples. In the even-subset product
alone it vanishes, so there the condition is an identity of
torsion in a quotient of dimension at least two along the
entire curve. For this last assertion apply §§1–2 to the
even-subset product itself, whose fibers still generate by
differences and whose nonzero quotients have varying moduli.

Pull back these curves to the parameter cover and project to
$(\rho,T)$. Add any finitely many slope fibers removed to make
the base changes. This gives the asserted finite collection of
curves. The two coordinates $\rho,T$ are recovered from the
tuple by the base projection and the abscissa of any one
triple, undoing the translation by its origin. Thus their
heights are bounded in terms of total height. Indeed choose the
projective embedding for Ge's total height to include these two
maps to projective lines by the graph and Segre embeddings.
For a triple the abscissa extends as a morphism to the projective
line on the complete elliptic family. The family of covers has
finite fibers over the tuple since these coordinates determine
all the square roots up to finitely many choices.
Northcott now gives the assertion for bounded parameter degree.

## 4. Rational grids and the additional curve hypothesis

**Curve hypothesis.** Each fixed irreducible curve on the
projective nine-root surface $V$ contains only finitely many
rational points in the open set of nine distinct nonzero squares.

This is exactly [Corollary 1.2 in Drew Carlson's
aiXiv:2612.02329v2](https://aixiv.online/html/2612.02329v2).
The [submission record](https://aixiv.online/abs/2612.02329)
identifies an AI-derived preprint dated 2026-12-07. It reports
computations for the low-genus classification. I have not
independently verified those computations or found a refereed
publication as of 2026-12-31. This note therefore treats the
corollary as separate input. It follows from the claimed
classification and Faltings. It does not assume the paper's
conditional Corollary 1.3 on finiteness of all proper grids.

On $V$ the projection to $(E:A:B)=(T:1:\rho)$ is finite by
the nine square-root equations. Each curve from §3 pulls back
to a finite union of curves and points. The curve hypothesis
handles their proper rational points. The theorem already
handles the rational parameters off the curves. Each rational
point determines only finitely many primitive grids by clearing
denominators and choosing signs. This proves the corollary.
The [curve tests](exceptions.md) give a smaller class of curves
sufficient for the rank bounds, even without the hypothesis.

Under the same curve hypothesis, the last step upgrades (2) of the
[joint height theorem](joint.md) to all but finitely many
primitive proper grids for each fixed $\epsilon>0$.
In particular the eight progression points have rank at least
seven outside finitely many grids. The separate proof of (1)
in that note avoids Carlson's classification.

## 5. Why the two fixed sections are different

Appending both infinity sections leaves a quotient of dimension
two recording only those two sections. Its period image is a
curve, since all of its data depend on the slope alone.
Thus the criterion of §1 fails for this enlarged graph.
In particular the theorem does not by itself exclude two
rank-four T quotients when both relations essentially use
their respective infinity sections.
