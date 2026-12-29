# Making the exceptional set computable

**2026-12-29. AI-generated proposed reduction, unrefereed.**
Assume the prescribed-constant, empty-boundary, relative-degree-one
case of [Theorem A of the 2026 Vojta preprint][A] over number
fields, in dimensions at most 16. We use this as an algorithmic
hypothesis. We give a reduction. Its running time and the
resulting height bound have not been evaluated.

Call a proper geometric point of $V$ of root degree $d\le8$
an exception if it fails the degree and field classification
in [result 3](README.md#results). In particular all proper
points of degree at most seven are exceptions. Under the
stated hypothesis one can compute a proper closed subset
containing them, without prescribing a discriminant bound.

More precisely one can compute finitely many geometrically
integral curves on $V$ and a finite set of geometric points
with the following property. Every exception outside the
finite set is a smooth point on a unique one of the curves.
Write $K$ for that curve's field of definition, $C$ for its
smooth projective normalization, $F$ for the root field and
$D$ for the reduced divisor on $C$ comprising the conjugates
over $K$. Then
$$
 K\subset F,\qquad m=[F:K]=\deg D,\qquad
                  h^0(C,\mathcal O_C(2D))\ge2 .                  \tag{1}
$$
In particular there is a $K$-map $C\to\mathbf P^1$ of degree
$2m$ with a fiber exactly $2D$. Indeed take a nonconstant
$K$-function with poles bounded by $2D$. All poles have the
same order by transitivity, and if the order is one, square
the function. Conversely such a map implies (1).

Using also [Carlson's low-genus classification][C], one may
require $m\ge2$ in this assertion. Thus at $d=1$ the result
recovers a theoretical enumeration of all proper rational
points. See [Long's separate work][L] on effective enumeration
with bounded root discriminant. For higher degrees (1)
records an orbit divisor giving the gonality bound familiar
from [Frey's criterion][F] for infinitely many points of
bounded degree on a curve.
We do not assert that any of these curves carries infinitely
many exceptions.

## 1. The effective input

On a positive-dimensional smooth projective variety $Y$ of
general type over a number field $K$, use empty boundary,
relative degree one, $A=K_Y$, identical height presentations
on the two sides, and $\epsilon=1$ in the hypothesis. Prescribe
an integer constant strictly below $-d(K)$, where $d(K)$ is
the normalized logarithmic discriminant in the theorem.
A rational point outside the computed proper closed set would
give
$$
                 h_{K_Y}\le d(K)+h_{K_Y}+C_0<h_{K_Y}.
$$
Hence we have a procedure producing a proper closed subset
containing all $K$-points of $Y$. The canonical bundle is big
by assumption. A presentation as a difference of generated
bundles can be found by tensoring with successively larger
powers of a very ample bundle and checking generation.

For an integral locally closed parameter variety, take a smooth
projective model with an explicit birational open. One may use
[constructive resolution][R]. Whenever general type has been
proved, the preceding paragraph puts all rational parameters
in a computable proper closed subset after adjoining the
complement of that open. Geometrically reducible components
defined and irreducible over $K$ cause no difficulty since
their $K$-points lie in the intersections of distinct conjugate
components. We recurse on the resulting proper closed subsets,
with dimension dropping at every such step. This needs no
general algorithm deciding whether a variety is of general type.

## 2. Strata of the symmetric product

Start separately for $1\le d\le8$ on the open of distinct
proper points in $\operatorname{Sym}^d V$. We only have to
track rational parameters whose cycle is one Galois orbit.
On each geometrically integral stratum do the following.

* Use the ordered incidence to test dominance of each local
  branch. If a branch has image contained in a proper closed
  subset of $V$, retain that subset and all of its conjugates
  as part of the output. This suffices for every single-orbit
  cycle on the stratum. Indeed one point lies in the indicated
  image closure and the others are its conjugates. One can
  take the ordering cover finite étale over the stratum,
  so each of its components dominates the stratum.
* Otherwise use the trace Grassmannian map of
  [the main proof](README.md#2-two-geometric-consequences).
  For $d\le7$ the stratum is of general type. For $d=8$
  test whether the trace map is generically finite. In that
  case the same general-type argument applies. Use §1
  whenever general type has been established.
* In the remaining degree-eight case the argument of
  [the eight-point note](eight.md) applies directly from
  positive-dimensional general fibers of the trace map.
  Its geometric steps through the construction of the
  four-cell line use only this property. At a rational
  parameter the contraction plane is rational. The rational
  line test and the field calculation therefore hold
  pointwise wherever the indicated ranks, nonvanishings
  and incidences hold. Density of rational parameters is
  unnecessary for this version. All the tests are algebraic
  except for the application of the proved rational line test
  itself, which leaves only a finite list of pairings.
  For rational entries and for reflection pairs the field
  calculation already gives the required classification.
* In the shifted case take [the parameter surface and its
  six double covers](families.md#4-why-smaller-normal-closures-cannot-be-dense-in-the-shifted-case).
  The surface identification only needs the generic pairing
  with fixed signs. In the proof that the covers are of
  general type, the trace image is already known to have
  dimension less than two by the test in the second step.
  Apply §1 on each cover and take the closures of the images
  of the resulting proper subsets. A rational orbit failing
  the required normal closure test lies in these images on
  the open where the covers are étale and the parameters
  and inverse maps are defined. Any locus omitted in taking
  birational opens can also be retained by projecting its
  proper closed complement from the cover.

Here all computations apart from §1 use number-field algebra,
linear algebra on function fields and polynomial elimination.
In particular the trace map is obtained by differentiating
on an ordering cover and summing. The generic dimension of
its image is computable by elimination. In the last two steps
one tests identities, ranks and the finitely many choices of
blocks, pairs and signs at the generic point. If an equality
from a possible pattern is not generic, put its vanishing
locus into the recursion. If none of the allowed patterns
holds generically, the remaining open cannot contain a rational
single-orbit parameter. The geometric lemmas need only hold
generically, so no enumeration of all negative curves removed
in [the interpolation argument](cubics.md) is required.
For example the dimensions of spans, ranks of contractions
and identities defining the line on the four-cell quadric
are checked directly on the parameter stratum.

At every step put all omitted lower-dimensional loci into
the recursion, unless their single-orbit points have already
been covered or classified. The dimension is at most $2d$.
Zero-dimensional strata are explicit. The resulting union
of proper closed subsets of the surface and finite sets of
points is proper.

## 3. First-order interpolation on the curves

Separate the curve components over the algebraic closure.
Include their singularities and pairwise intersections in
the finite set. For any remaining point, every automorphism
fixing it preserves its unique component. Thus the minimal
field of definition $K$ of the component is contained in $F$.
The lift to the normalization has the same field since the
point is smooth.

Fix $C,K,m$ and consider the open in $\operatorname{Sym}^m C$
where the points are distinct and $h^0(2D)=1$. This last
condition is computable by the rank test below. Every
positive-dimensional geometrically integral subvariety of
this open is of general type. Indeed for
$D=P_1+\cdots+P_m$, Riemann–Roch gives
$$
  h^0(K_C)-h^0(K_C-2D)=2m+1-h^0(2D)=2m .
$$
Thus the value and first derivative functionals of canonical
forms, in local parameters at the $P_i$, are all independent.

Take a smooth projective model $Y$ of such a subvariety.
Trace the regular one-forms of $C$ to $Y$ by summing their
pullbacks, just as for two-forms in
[the main proof](README.md#1-tracing-two-forms). Write $v_i$
for the value functional of a one-form at $P_i$ in parameter
$z_i$. In the dual of $H^0(C,K_C)$ the image of the tangent
space of $Y$ under dual trace evaluation is
$$
       W=\left\{\sum_i dz_i(\xi)v_i:\xi\in T_yY\right\}.
$$
At a general point the coordinate functions of the ordered
cycle give an immersion, so the trace forms span the
cotangent space by independence of the $v_i$. The map
$y\mapsto W$ to the Grassmannian is generically immersive
as well. If a tangent vector $\eta$ kills its differential,
differentiate the displayed expression using a local tangent
field $\xi$ extending $\eta$. At the point in question the
result modulo the span of the $v_i$ is
$$
                    \sum_i dz_i(\eta)^2 v_i' .
$$
It must vanish since the differentiated section lies in
$W$ at that point. Independence of the first jets forces
$dz_i(\eta)=0$ for all $i$, hence $\eta=0$.

The Plücker coordinates are the maximal wedges of the traced
forms, sections of $K_Y$. Their generically finite map proves
bigness directly. Applying §1 recursively over $K$ therefore
computes a finite set containing all $K$-rational cycles of
this open. This proves (1). When $m=1$ one may instead apply
§1 directly on the entire curve of genus at least two.
By [Carlson][C] the remaining curves contain no proper points.

[A]: https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L264
[C]: https://aixiv.online/html/2612.02329v2
[L]: https://hexagonmath.org/pdf/2612.01455v1
[F]: https://math.mit.edu/~poonen/papers/dyn_gonality.pdf#page=9
[R]: https://arxiv.org/abs/alg-geom/9508005
