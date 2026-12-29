# Interpolation by the canonical cubics

**2026-12-29. AI-generated proposed proof, unrefereed.**
Work over $\mathbf C$ with the [nine-root surface](README.md).
For a point $p$ use $p^3$ for the functional evaluating homogeneous
cubics at a chosen vector representative. Independence does not
depend on the representatives.

**Lemma.** On some nonempty Zariski open $V_0\subset V$, any set of
at most 15 distinct points has independent cubic evaluations.
If 16 distinct points of $V_0$ have dependent cubic evaluations,
they span a $\mathbf P^4$ and are a reduced complete intersection
of four quadrics there. Any eight distinct points of $V_0$ in a
$\mathbf P^3$ are a reduced complete intersection of three
quadrics in that space.

## 1. Removing low-degree curves

Write $H$ for the hyperplane class. We recall the geometry used
here, also in [Auel–Singer][AS] and the
[progression-cover note](../global-descent/progression-cover.md).
Squaring coordinates gives a finite map to the entry plane,
branched on the nine distinct lines. Their ratios to one of them
are independent modulo squares by the orders on the other lines.
Thus the generic fiber is integral and has degree 256. The six
independent linear relations on the squares cut out a complete
intersection of dimension two. Its components must dominate the
plane by finiteness, and it is generically reduced and hence
integral. It is nondegenerate by the sign changes. The only
singularities are ordinary double points over triple
intersections. At such a point the three zero coordinates give
the local equation $x^2+z^2=2y^2$, with the other roots locally
étale. Elsewhere any vanishing roots are independent parameters.
In particular the surface is normal and its minimal resolution
$\pi:X\to V$ is crepant. By adjunction $K_X=3\pi^*H$ and the
canonical sections are precisely the restrictions of ambient
cubics by the complete intersection resolution.

For each projective $r$-space with $1\le r\le5$, every curve
component of the section has degree at most $2^{r-1}$. The
section has dimension at most one by irreducibility and
nondegeneracy. Intersect successively with $r-1$ general
combinations of the restricted quadrics, cutting dimension at
each step. This proves the bound by Bézout. A curve spanning
that space has arithmetic genus at most the Castelnuovo bound
$$
 \binom m2(r-1)+m\epsilon,\qquad
 d-1=m(r-1)+\epsilon,\quad 0\le\epsilon<r-1
$$
for $r\ge2$ and degree $d$. For $r=1$ it is a line.
The bound at $d=2^{r-1}$ for $r=2,3,4,5$ is respectively
$0,1,5,21$. Throughout these ranges the genus is strictly less
than $1+3d/2$ (the bound is piecewise linear convex in $d$).
See for example [Harris's lectures on curves][H] for the
Castelnuovo bound and lemma.

The strict transform $C$ of any such integral curve maps
finitely and birationally to it, so its arithmetic genus is no
larger. By adjunction $C^2=2p_a(C)-2-3d<0$. These curves are
finite in number. For example their classes in the Néron–Severi
lattice have bounded intersection with $\pi^*H$ and bounded
self-intersection in both directions. Use $p_a(C)\ge0$ for the
lower bound. By the Hodge index theorem the orthogonal
complement of $\pi^*H$ is negative definite, so only finitely
many numerical classes occur. Two distinct integral curves in
the same such class would have negative mutual intersection.

Delete their images and the singular points to form $V_0$.
In particular every point of $V_0$ lying in a projective
$r$-space for $r\le5$ is isolated in its section. At most
$2^r$ such points occur in any one section. If a curve occurs
in it, at most $2^r-2$ occur. Indeed after the first $r-1$
cuts remove all curve components contained in the base locus
with their multiplicities. This costs at least one degree.
One more general quadric cuts the remaining curve properly
and includes all the isolated points. If the section is finite
and attains $2^r$ distinct points, $r$ general quadrics already
cut out just those points, reduced. This proves the eight-point
assertion and rules out any smaller span for those eight points.

## 2. A minimal dependency spans at most a four-space

Take a minimally dependent subset $S$ of size $n\le16$, with span
$\mathbf P^r$. Let $h_j$ be the rank of evaluations at degree $j$
in this span. The unique relation in degree three has every
coefficient nonzero. Its coefficients give a nonsingular diagonal
pairing on $\mathbf C^n$ under which linear and quadratic
evaluation spaces are orthogonal. Therefore
$$
 h_1=r+1,\qquad h_2\le n-r-1,\qquad h_3=n-1 .
$$
Quotient the homogeneous coordinate ring of $S$ by a general
linear form. It is a nonzerodivisor, so the resulting graded
algebra has dimensions $\Delta h_j=h_j-h_{j-1}$ with $h_{-1}=0$.
In particular
$$
          \Delta h_2\le 14-2r,\qquad \Delta h_3\ge r .
$$

Suppose $r\ge5$. There are at most four standard quadratic
monomials for a graded monomial order. A standard cubic must
have all its quadratic divisors in that list. With at most
three quadratics one gets at most four cubics. With four
quadratics one gets at most five cubics, and reaching five
requires $x^2,xy,y^2$ in the list for some two variables.
Indeed regard squares as loops and mixed terms as edges.
Allowed cubics count one per loop, one per incidence of an
edge with a looped vertex, and one per ordinary triangle.
With four terms and zero, one, two, three or four loops the
upper bounds are respectively $1,4,5,5,4$. For two or three
loops equality at five requires an edge with both endpoints
looped.

Thus only $r=5$ with four quadratic and five cubic standard
monomials is possible. In this case the quadrics in the
quotient ideal already form a Gröbner basis for the ideal
they generate, using a row-echelon basis of their degree-two
space. In fact there are no new leading monomials in degree
three. Every degree-three S-polynomial therefore reduces to
zero. Distinct leading quadratics with no common variable
satisfy Buchberger's product criterion, so this covers every
pair. Consequently all monomials in $x,y$ are standard for
the ideal generated by the quadrics. Its projective zero set
has dimension at least one by the Hilbert function. But it
is contained in the general hyperplane section of
$V\cap\mathbf P^5$, which has dimension at most zero. This
contradiction proves the claim.

## 3. The four-space case

For $1\le r\le3$, the bound $n\le2^r$ contradicts
$n\ge h_1+h_2\ge 2(r+1)$, with strict inequality in the latter
whenever $h_1<n$. Indeed equality $h_2=h_1$ would force all
subsequent differences to vanish, whereas eventually $h_j=n$.
A point alone gives no relation.

Let $r=4$. If the section by the span is finite, choose four
general restricted quadrics cutting out a zero-dimensional
complete intersection $B$ containing $S$. An Artinian reduction
of its ring by a general linear form surjects onto the reduction
for $S$. The former is a complete intersection with Hilbert
series $(1+t)^4$ and one-dimensional socle in degree four.
The latter has nonzero degree four since $h_3=n-1$ and the
differences cannot stop before reaching $n$. Every nonzero ideal
of the Artinian local ring meets its socle, so this surjection
is an isomorphism. Thus $n=16$ and $B=S$ as schemes.

If the section contains a curve, §1 gives $n\le14$. Suppose
some hyperplane in the span contains $k\ge5$ of the points.
Then $k\le8$ by §1. The residual $n-k\le9$ points have a
quadratic evaluation relation with every coefficient nonzero,
by multiplying quadrics by this hyperplane equation. If the
residual span has projective dimension $s$, the same diagonal
pairing now gives $2(s+1)\le n-k$, so $s\le3$. The bound
$n-k\le 2^s$ forces $s=3$ and $n-k=8$. In particular every
hyperplane containing at least five points contains at most six.
Yet the residual span is a hyperplane containing eight.

Hence the points are in linear general position. Any nine impose
independent conditions on quadrics, by separating each point
with the product of two hyperplanes through the other eight.
The same separation works for fewer points. Thus $h_2\ge
\min(n,9)$, and $h_2\le n-5$ forces $n=14$ and $h_2=9$.
[Castelnuovo's lemma][C] puts these points on a rational normal
quartic. Every quadric for $V$ then vanishes on the whole
quartic by degree, contrary to §1. This finishes the proof.

[AS]: https://arxiv.org/abs/2609.09351
[H]: https://staff.math.su.se/shapiro/UIUC/curvesHarris.pdf
[C]: https://people.math.harvard.edu/~mpopa/papers/castelnuovo.pdf#page=4
