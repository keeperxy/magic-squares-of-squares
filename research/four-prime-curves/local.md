# A nonunit constant forces all the signed cuts

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [signed surface](../hadamard-intermediate/two-split.md)
$$
             Z_j^2-Z_j^{-2}=2\mathrm i D_j,\qquad
             D=(a,b,a+b,a-b).
$$
A curve is proper for this note if all $D_j$ are nonzero and
pairwise distinct up to sign as functions on it. Let $C$ be a
fixed geometrically irreducible proper curve over $\mathbf Q(\mathrm i)$
on this surface. A ray is the vector of pole orders of the
$Z_j$ at a point of the smooth projective normalization, divided
by their maximum absolute value, with opposite vectors identified.
We take only nonzero vectors.

**Theorem.** Suppose $Z^c=\kappa$ on $C$, with nonzero integral
$c$, $\kappa\in\mathbf Q(\mathrm i)$ of modulus one and
$\kappa\notin\mu_4$. Then **every vertex** of
$[-1,1]^4\cap c^\perp$ occurs as a ray. At every vertex in
the interior of a cube edge, all four leading sign choices at
the three ordinary slots occur with the same orientation.
In particular, unless $c$ is proportional up to switches and
permutation to $(1,1,1,1)$ or $(1,1,0,0)$, the points on $C$
coming from primitive grids with at most five center primes form
an effectively finite set.

This applies even when the relation on a particular rational grid
differs from $c$. The hypothesis here is an identity of functions
**on the fixed curve**. We use a finite place to recover its
geometric boundary. The argument is separate from the
[global intersection calculation](boundary.md).

## 1. Following a valuation on a finite cover

We record elementary facts used to avoid assumptions about smooth
reduction. Let $K$ be an algebraic closure of a number field with
a chosen valuation $v$ over $p$, normalized by $v(p)=1$. Work
with a curve function field $E$ over $K$, a nonconstant $y\in E$
and a fixed finite list of nonzero functions $g_j$.
For $b\in\mathbf R$ put the Gauss valuation on $K(y)$ giving
$\sum a_i y^i$ value $\min_i(v(a_i)+ib)$. The simultaneous
value vectors of the $g_j$ over extensions to $E$ constitute
a finite list with the following properties.

1. Locally these vectors vary continuously as an unordered list.
   At a collision every limiting value vector persists to both
   sides, possibly with several continuations.
2. Suppose at $b=0$ we have an extension and then a valuation
   of its residue field, trivial on residue constants, giving
   $\bar y$ value 1. Write $u_j,u'_j$ for the lexicographic
   values of $g_j$, using constants of appropriate value to
   normalize the residues. For all sufficiently small $b>0$
   the vector $(u_j+b u'_j)_j$ occurs.
3. As $b\to+\infty$, every limit of value vectors divided by
   $b$ comes from the orders at some geometric point $Q$ over
   $y=0$, divided by $\operatorname{ord}_Q y$.

For a proof take all embeddings of $E$ into a valued algebraic
closure of $K(y)$ over its base, counting repetitions.
This gives every extension by conjugacy of extensions of
valuations. For any one function use its characteristic
polynomial over $K(y)$. The values of its roots are the
negatives of the slopes of the lower Newton polygon, repeated
according to horizontal lengths. This follows also by multiplying
the linear factors using multiplicativity of the Gauss minimum
at every weight. Coefficient values are continuous piecewise
linear functions of $b$. The sorted list of root values therefore
varies continuously. For simultaneous values apply this result
to products $\prod g_j^{n_j}$ with integer exponents. Indeed
the individual lists give a bounded finite set of possibilities
for the limiting tuples locally. A single integer linear form
separating the possible tuples identifies all multiplicities
of the limit. This proves 1.

For 2 the composite valuation restricts on the base to the
Gauss minimum with weight $(0,1)$ in lexicographic order. The
first coordinate of each value belongs to $\mathbf Q$, and
the residue extension is finite over $\bar K(\bar y)$, with
$\bar K$ here denoting the residue field. For each of the
finitely many Newton polygon comparisons the lexicographic
calculation is unchanged on replacing $(u,u')$ by $u+b u'$
for sufficiently small positive $b$. Apply this to individual
functions and one separating product on the possible tuples
of pairs. This proves 2, using the same linear-factor proof
over the ordered group. For 3, division of the coefficient
values by $b$ gives in the limit the orders at zero with
trivial valuation on $K$. Use the same separating-product
argument and the correspondence of extensions of this valuation
with the points over zero on the normalization.

## 2. A positive vertex and its ordinary ratios

Choose an odd prime with $v(\kappa)=-L<0$, possible since
$\kappa$ has norm one and is not a unit. Call a sign vector
$s$ positive if $A=c\cdot s>0$. We say such a vertex occurs
locally if some extension to $K(C)$ has
$$
          -v(Z_j)=u s_j,\qquad u=L/A>0,
          \qquad t=b/a\ \text{of transcendental residue}.
$$
Here $b$ is the second offset, independent of the weight
notation of §1.

At least one positive vertex occurs locally. First, $t$ is
nonconstant on $C$. Otherwise all $D_j$ are distinct nonzero
multiples of the same nonconstant function $a$, with distinct
absolute multipliers in the sense of equality up to sign.
The four quadratic discriminants $1-D_j^2$ then have disjoint
simple zeros on the $a$-line. In the field generated by the
$Z_j^2$ over $K(a)$ we may invert any single $Z_j^2$ up to
a minus sign. Applying this to $(Z^c)^2=\kappa^2$ contradicts
nonconstancy at an index with $c_j\ne0$. Now extend the Gauss
valuation of $t$ at weight zero. At least one $Z_j$ has nonzero
value by the character, so one $D_j$ has a pole. All their ratios
are units by the transcendental residue. All four absolute
values of the orders are therefore equal and nonzero. The
character gives the claimed sign and size.

At any such vertex take an ordinary reference slot $l$. Put
$$
 z=Z_l^{-s_l},\quad x_j=z Z_j^{s_j},\qquad x_l=1 .
$$
The residues satisfy
$$
               \bar x_j^2=s_js_l\,\overline{D_j/D_l}.         \tag{1}
$$
In the residue field the three square roots in (1) generate
a degree-eight extension of the rational function field in
$\bar t$. Each has a simple zero at its own distinct linear
form, also when the place is infinity. This uses $p\ne2$.
For any chosen $o\ne l$, at $D_o/D_l=0$ there is consequently
a place of this field for **every** choice of the two remaining
ordinary signs. Indeed the two nonzero radicands split over the
local series field by simple root lifting, and the remaining
radicand has a simple zero. Extend this place to the residue
field of $K(C)$ and normalize it to give $\bar x_o$ value one.
This is possible since the latter field is finite over the
rational residue field.

## 3. Crossing an edge or going to infinity

Fix $s,o,l$ as above. Write $y=x_o$ and $B=c_o s_o$.
Use $d=v(y)$ for the Gauss weight of §1. The expected values
along this edge are
$$
     v(z)=u(d)=\frac{L+Bd}{A},\qquad v(x_j)=0\quad(j\ne o),
     \qquad 0<d<2u(d).                                      \tag{2}
$$
This interval is $0<d<2L/(A-2B)$ if the other vertex is positive
and the whole positive half-line otherwise. For the two ordinary
slots besides $l$ write $D_j=p_jD_l+q_jD_o$ and choose
$\alpha_j^2=s_js_l p_j$ over $K$, using the signs of §2.
All nonzero coefficients $p_j,q_j$ are signed powers of two.
Include $z$, the $x_j$ and the differences $x_j-\alpha_j$ in
the list for §1. Since $\bar y^2=s_os_l\overline{D_o/D_l}$
is nonconstant in $\bar t$, the starting valuation does restrict
to the Gauss valuation of $y$ at weight zero. None of the latter differences is identically
zero by (1).

At every $d$ in (2) there is an extension with those values and
$v(x_j-\alpha_j)>0$ for both ordinary choices. To see this,
§1, part 2 starts it for all small $d>0$. The ordinary ratios
are units of the designated residues there. The exact character
$$
                  z^{-A}\prod_j x_j^{s_j c_j}=\kappa
$$
forces the value $u(d)$. These conditions on the list are open
along the interval. Indeed $v(z)>0$, $0<d<2v(z)$ and positive
values of the two differences are open, and imply the unit
and character equalities. They are also closed in the interval.
In fact
$$
 x_j^2-z^4/x_j^2 =
     s_js_l p_j(1-z^4)+s_js_o q_j(y^2-z^4/y^2)
$$
gives
$$
             v(x_j-\alpha_j)\ \ge\ \min(2d,4u(d)-2d)
$$
since $x_j+\alpha_j$ is a unit. Both assertions about persistence
of a list member follow from §1, part 1. Connectedness proves
the claim.

If the other vertex $s'$ is positive, take the finite endpoint
$d=2u(d)$. A list member persists there. Replacing $y$ by
$z^2/y$ gives the four unit ratios for $s'$ with
$v(z)=L/(A-2B)$. The residue of $t$ is again transcendental.
Otherwise all four normalized ratios at $s'$ would have constant
residues by (1), since all offsets again have the same pole
order. The character would make the residue of $z$, after
scaling by a constant of the right value, algebraic over residue
constants as well, since $A-2B>0$. Thus $y$ after scaling
would have constant residue, contrary to its Gauss valuation
at this rational weight. This proves local occurrence of $s'$,
including when $B=0$. All positive vertices are connected by such
steps, by successively flipping negative contributions to
$c\cdot s$ and then any zero contributions as needed.

Otherwise $A-2B\le0$, so $B>0$ and $d$ can increase indefinitely.
By §1, part 3, at a geometric boundary point the normalized
pole vector is
$$
      r_j=s_j\quad(j\ne o),\qquad
      r_o=s_o(1-A/B).
$$
Indeed $u(d)/d\to B/A$. In the strict cut case $A<2B$
both difference valuations grow at least linearly with $d$,
so the ordinary ratios on the **geometric** curve at that
point are exactly the chosen $\alpha_j$. This gives all four
possibilities, not just their reductions. In the equality case
we obtain the adjacent full ray. Every strict cut has a positive
endpoint, and every zero vertex has a positive neighbor since
$c$ is nonzero and the signed sum vanishes. This proves the
geometric assertion.

## 4. Counting the signs

For a corner exception both $\alpha_j$ lie in $\mu_4$ by
the [ordinary multiplier table](nonfull.md#1-statement). This
gives four marks at one orientation. For an edge exception
take the two ordinary corners for the ratio in $\mu_4$.
This gives two marks, ignoring the other choice. At a full ray
use one mark. By [the effective place argument](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively)
these marks require distinct rational primes outside an effectively
finite set of points. The proof there applies verbatim to four
choices since any two differ in some Gaussian ratio. The
[polytope count](boundary.md#4-counting-the-necessary-cuts)
gives at least six marks unless the weights are exceptional
as stated.

For later use the same local argument has a converse observation.
If $\kappa$ is a unit and a Gaussian point on $C$ lies above
an odd prime, its normalized row annihilates $c$ exactly.
If all $c_j$ are nonzero, every such row is necessarily one
of the geometric rays of $C$. Here are details, since a
constant error at a bad prime would not suffice for this statement.

## 5. Unit constants and actual rows

In fact only the coefficient of an exceptional slot needs
to be nonzero for the assertion about a **nonfull** row.
Use the normalized actual row $r$ at an odd Gaussian prime,
choosing the sign by pole orders. It is an isolated point of
the cube edges in $c^\perp$ for a nonfull row with $c_o\ne0$,
and for any full row if all coefficients are nonzero.
Let the maximum absolute order be $k>0$.

First obtain a valuation of the curve function field having
the same orders on the $Z_j$, for which the residues of the
$Z_j$ after scaling to units have transcendence degree one.
Here is a construction. Rescale the four coordinates by constants
so the point is integral with all coordinates units. Take
the closure in the four-dimensional torus over the discrete
valuation ring of the chosen place of a number field of definition.
The point reduces to this model. Each irreducible component
of the special fiber has dimension one. Indeed the closure is
integral, flat over the discrete valuation ring and of relative
dimension one by the dimension formula, and the components
are of codimension one by the principal ideal theorem. At a
generic point of such a component take an order on the
normalization above it and normalize $v(p)=1$. This preserves
the transcendence degree of the field generated by the four
residues, which are torus coordinates on the component.
One can extend to algebraically closed constants without changing
transcendence degree.

Choose any ordinary $l$, with $s_l=r_l$, and put $z=Z_l^{-s_l}$.
Its scaled residue must be transcendental. At a nonfull row
the three ordinary ratios are algebraic after reduction by (1)
with the exceptional form set to zero. The remaining scaled
coordinate is then algebraic over the scaled reference residue
by the character and $c_o\ne0$. At a full row, (1) and the
square of the character make $\bar t$ algebraic. Indeed
$\prod_{j\ne0}(D_j/D_0)^{r_j c_j}$ is constant on reduction at
that point and is a nonconstant rational function of $t$ since
the three forms have distinct zeros at odd primes. This remains
true if the function is inseparable. Again (1) suffices for
all the ratios. These conclusions force transcendence at
the reference coordinate. Thus the valuation restricts to
the Gauss valuation of $z$ with weight $k$.

For any positive Gauss weight of $z$, the possible normalized
nonzero order vectors lie in the same section of the cube
edges. This follows from the linear offset relations, whose
two-by-two determinants are units at odd primes, and from
$v(\kappa)=0$. By §1, part 1, the weights having a list member
of normalized vector $r$ form a nonempty open and closed subset
of the positive half-line. Indeed $r$ is isolated and the
reference coordinate has strictly positive order. Part 3 as the
weight tends to infinity now supplies the required ray.
