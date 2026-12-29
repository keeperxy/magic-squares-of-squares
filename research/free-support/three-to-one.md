# Effective finiteness for the three-to-one split

**2026-12-29. Proposed AI-generated proof with finite certificates,
unrefereed.** This uses the [specialization at three](mod-three.md)
with a different last step. It does not use a low-genus theorem,
Faltings or a conjectural height bound. The [weighted theorem](weighted.md)
extends the conclusion to intermediate rows on the three intervals
joining the minority direction to the majority directions.

## 1. Statement

Consider primitive magic squares of nine distinct positive squares
with center root $e$. Use the [signed convention](vertex-norms.md#1-statement)
and [axial signs](axial-boundary.md#1-results). Assume the following.

1. All center primes are full and the four occupied directions
   have a three-to-one parity split. Let $\epsilon$ be the
   majority parity. Each block may contain arbitrarily many
   prime powers of arbitrary exponents.
2. On one axis the product of the two opposite outer root gcds
   is square. Use midpoints $1\pm a$ after possibly interchanging
   $a,b$ and negating $d$.
3. At least one matching majority block is coherent, i.e. the
   sign of $h_\delta/Z_a^{n_a}$ is constant within it. Here
   $n_c=-n_d$ and $\delta=n_a n_c$.

**Theorem.** Under these assumptions the primitive grids form
an effectively computable finite set.

In particular this covers four full center primes with four
directions in this split and either axial product square.
There is always a matching majority block, and at a single
prime the sign is automatically coherent.

The [positive-square construction](axial-boundary.md#4-a-criterion-for-arbitrary-sets-of-full-directions)
and [section argument](axial-boundary.md#5-obtaining-the-finite-list)
give computably many fixed curves and points on the axial cover.
At the coherent matching majority direction select only the
occupied lift. Select both lifts at each of the three other
occupied directions. As usual take both orientations.
By replacing $b$ by $-b$ and swapping $c,d$, arrange that the
coherent matching majority has $\delta=+1$. Choose the sign of
$p=h_+$ so that $p/Z_a^{n_a}$ has leading sign $-1$ there.

## 2. Two degrees on a fixed curve

Use [the one-pole argument](mod-three.md#2-boundary-points-of-a-fixed-curve)
on each geometric curve. If it meets an unselected strict lift
or any conic in characteristic zero the result is effective.
The argument for wrong parity there is replaced by the identical
comparison with an absent direction. Assume henceforth that a
curve meets only the selected strict components away from the
conics, and that it contains a proper rational grid. Denote the
intersection degrees with the minority and three majority
directions by $m,q_1,q_2,q_3$, including both orientations.
Their sum $d_0$ is the degree against the pulled-back root
hyperplane. It is positive since the curve meets the affine
chart and the affine map down to the signed roots is finite.

One has
$$
                         m\le d_0/4.                           \tag{1}
$$
In fact orient the minority as $s$ and each majority to differ
from it in one slot $i$. Use the [three forms](../full-parity-split/README.md#1-three-simultaneous-quotients)
$$
 F_i=\sum_{j\ne i}\lambda_{ij}s_j R_j
     =\sum_{j\ne i}\lambda_{ij}s_j Z_j^{2s_j}
     =\sum_{j\ne i}\lambda_{ij}s_j Z_j^{-2s_j},
$$
where $\sum_{j\ne i}\lambda_{ij}D_j=0$ is the primitive
linear dependence among the remaining offsets. Each form
is nonzero on the grid. For three equal absolute coefficients
a zero would require a primitive cube root of unity in the
Gaussian rationals. For absolute coefficients $2,1,1$ a zero
forces equal absolute offsets by equality in the triangle
inequality. Hence the forms are nonzero functions on the curve.
At the minority and the corresponding majority boundary one
of the phase sums vanishes to order at least twice the local
hyperplane multiplicity. Poles elsewhere cost at most twice
the local multiplicity. The divisor degree gives
$m+q_i\le d_0/2$. Add these three inequalities for (1).

## 3. Specialization and connectedness

Use the [model over a discrete valuation ring above three](mod-three.md#3-specialization-preserves-the-boundary-restriction).
There is again an effective relative boundary divisor $P$ of
positive intersection with every strict component and zero
intersection with every conic. Here the coefficients of some
conics are zero.

Indeed take weight one on the three unselected majority labels,
meaning the single spare and the two labels in the missing
direction. At unselected minority labels take
$y=(17/18)M^{\mathsf T}\mathbf1/4$, with the
[incidence matrix](axial-boundary.md#4-a-criterion-for-arbitrary-sets-of-full-directions)
restricted to the three rows and six columns in question. Take
zero on selected labels. A nonmatching pair of labels receives
equal weights. Give every conic the average of its endpoints
and clear denominators.

For each geometric strict lift the sum of neighboring weights
is twice the corresponding matrix sum. This follows from
[the gluing counts](mod-three.md#3-specialization-preserves-the-boundary-restriction),
including the equal distribution from a nonmatching component
to a matching neighbor. The column sums of $M$ are positive.
They are all three except possibly for one pair $2,4$ when
the spare has its matching partner among the six columns.
Each row has sum six and
$MM^{\mathsf T}\mathbf1\ge18\mathbf1$. Indeed the deviation
$-1,+1$ in a column pair either cancels or gives a positive
correction on the spare row. Hence $My>4\mathbf1$ and
$M^{\mathsf T}\mathbf1>4y$. Every selected lift has a
positive neighbor. These inequalities give the claimed
intersections by the same calculation as for one parity.

Let $C_0$ be the geometric special fiber of the flat closure.
Its degree against $P$ is zero, so it contains no strict
components. Every component meeting the affine chart avoids
the unselected strict components and all positive-weight conics.
The fiber is connected. Indeed take the reduced projective
closure of the integral generic curve in this model. Its
global functions form a finite algebra over the valuation ring.
This algebra lies in the fraction field because the generic
curve is geometrically integral and projective.
They thus equal the valuation ring, and
[Stein factorization](https://stacks.math.columbia.edu/tag/03GX)
gives geometric connectedness. Since distinct conics are
disjoint and the grid gives an affine specialization, no
positive-weight conic can occur as a fiber component either.

A polynomial in the signed affine coordinates and $p$ that
has no pole on the selected strict components in characteristic
three now has a **single constant value** on the reduced
special fiber. To see this, every remaining conic joins two
selected components. Intersect the principal divisor with the
conic of square $-2$. The orders on the two neighbors are
nonnegative, as are all other contributions apart from the
self-intersection term, so the order on the conic is also
nonnegative. This checks regularity along the entire relevant
boundary by smoothness there. A function identically zero on
a surface component already has the desired regularity.
Regularity on the affine chart is automatic. Use connectedness
and projectivity to conclude.

## 4. A finite calculation on the special fiber

We now prove that every component of $C_0$ meeting the affine
chart has at least one of $a,b,c,d$ identically zero. All
formulas in §§4–6 are over $\mathbf F_3$ or its algebraic
closure. Set
$$
\begin{gathered}
 A=(Z_a+Z_a^{-1})/2,\quad R=R_a,\quad
 D=(R_c-R_d)/2,\quad w=(R_c+R_d)/2,\quad B=\epsilon R_b,\\
 x=R+D=p^2,\quad y=R-D,\quad z=2Ap,\quad W=a^2+w^2,\\
 R=-(x+y),\qquad D=y-x,\qquad S=1-xy=a^2+D^2,\\
 N=1-R^2=a^2,\qquad Z=x(x+y-1),\qquad C=xyN,\qquad E=C+S^2 .
\end{gathered}
$$
The [axial identities](../hadamard/axial-gap.md#1-an-integer-for-every-numerator)
give
$$
       SW=N,\quad z^2=Z,\quad S w^2=C,\quad S B^2=E,\quad
       w^2D^2=a^2b^2.                                                \tag{2}
$$
At the grid specialization $x=y=W=1$ and $z,w,B$ are signs
by [the reduction modulo three](mod-three.md#6-the-four-affine-expansions).
We allow all eight choices of signs.

For a nonmatching direction $X$ orient $n_a=1$ and put
$\alpha=n_c=n_d$. Then $w/R$ has leading sign $\alpha$.
At a majority $X$ the ratio $B/D$ has sign $\alpha$, at a
minority $X$ it has sign $-\alpha$. For a matching direction
$Y_\pm$ use the subscript $n_c=\pm1$ with $n_d=-n_c$.
The ratio $B/w$ has leading sign $-n_c$ at a majority and
$n_c$ at a minority. At the specified coherent majority
$Y_+$ we also have $z/x\sim-1$. These statements follow
from $R_j\sim\mathrm i n_j D_j$ and the selection of $p$.

One may simultaneously negate $w,B$ as variables in (2).
This flips both signs at each $X$ and preserves the ratios at
the matching directions. With two majority $X$ use this freedom
to label a minority $X$ by $\alpha=1$ if present. With one
majority $X$ arrange its sign to be $+1$. The seven cases in
the certificate all include the majority $X$ with sign $+1$
and the coherent majority $Y_+$. The other two directions
are as follows. In this table the subscript on $X$ means the
leading sign of $w/R$ after the possible simultaneous negation.

| Case | Other majority | Minority |
| --- | --- | --- |
| a1 | $X_-$ | $X_+$ |
| b | $X_-$ | $Y_+$ |
| c | $X_-$ | $Y_-$ |
| d1 | $Y_-$ | $X_+$ |
| d-1 | $Y_-$ | $X_-$ |
| e | $Y_-$ | $Y_+$ |
| f | $Y_-$ | $Y_-$ |

The [first mixed certificate](../axial-mixed/) excludes cases b
and c at all heights. The [second certificate](../axial-mixed/remaining/)
does the same for the other five cases. Together they show the
finite set in §1 is empty. We retain all seven cases here for the
[weighted extension](weighted.md).

For each case two polynomial functions $f_1,f_2$ in
$x,y,W,z,w,B$ have the following certified properties.

1. They have no poles on the indicated strict components.
2. For every pair $c_1,c_2\in\mathbf F_3$, take the norms of
   $f_i-c_i$ by multiplying over the eight sign choices of
   $z,w,B$ using (2). Clear powers of $S$. The two nonzero polynomials in $x,y$ have
   gcd supported on
   $$
              Sxy(x-y)(x^2-1)(y^2-1)(R^2-1)=0.                \tag{3}
   $$

By §3 every affine component must have the joint values of the
specialized grid. If $S=0$ then $a=0$. Otherwise, for constant
$x,y$, also $R,D,w,B$ are constant by (2), forcing $a,b$
constant. The finite map to the offset plane excludes a curve
of this kind. Thus for nonconstant $(x,y)$ the two norm
polynomials share the irreducible equation of the projected
curve over the algebraic closure. Their gcd works over that
field as well, by base change or by multiplying conjugate
factors. This proves (3) identically on the projection.

The factor $R^2-1$ gives $a=0$. For $xy=0$ one has $w=0$,
and for $x-y=0$ one has $D=0$, so either gives $ab=0$.
Finally, assume $aS\ne0$ as the earlier cases already cover
$aS=0$. If $x^2=1$ or $y^2=1$, then
$$
      cd=a^2-b^2=0.
$$
Indeed use $b^2=D^2xy/S$ from (2) to get
$S(a^2-b^2)=S^2-D^2$. The latter vanishes when $x=\pm1$
or $y=\pm1$. This proves the claimed restriction on $C_0$.

## 5. Contradiction by comparing parities

Use the relative boundary divisor with weight one at **all**
minority-parity strict components, zero at the other parity,
and $1/2$ at every conic. Double the divisor to work integrally.
Before doubling it has degree $m$ on the generic curve.
It has degree zero on every conic by the average rule. Each
remaining component of the special fiber has a vanishing offset
by §4, so at infinity the corresponding pair of normalized
roots is constant and the other three slots have full poles.
Such a branch meets the interior of a conic, away from either
endpoint. In fact in the homogeneous chart $xy=E^2$ of §3
of [the specialization argument](mod-three.md#3-specialization-preserves-the-boundary-restriction)
both phase forms of this slot have exactly the order of the
center root. Here $x,y,E$ are local chart coordinates.
The root hyperplane and the parity divisor therefore have
local multiplicities
in ratio two to one. Including every component with its generic
length gives
$$
                              m=d_0/2 ,
$$
by constancy of degree. This contradicts (1).

## 6. Certificate specification and verification

[The data](three.txt) encode both polynomials per case. A row is
`case e f g l axis fixed digits`. Starting at position $n=0$, a
digit gives the coefficients of
$$
                      x^i y^j W^l z^e w^f B^g
$$
in the two polynomials, as the least significant and the next
base-three digit. For axis `x` take $(i,j)=(n,\mathrm{fixed})$,
for `y` take $(\mathrm{fixed},n)$. Sum all contributions.

The [checker](three.cpp) uses FLINT 3. It first clears
$S^L$ with $L=\max l$ using $W=N/S$, retaining the eight
squarefree monomials in $z,w,B$. For the boundary calculation
use weights in units of **two** pole orders. The weights on
$x,y$ are $(1,1)$ at $X$, $(1,-1)$ at $Y_+$ and $(-1,1)$
at $Y_-$. In fact $xy$ is a unit at either $Y$ since
$S=a^2/W$ is a unit and $xy=w^2/W$ is a unit there.
At $X$ both $x,y$ have full poles by the generic offset ratios.
The weights of $w,B$ are one throughout and that of $z$ is
one except at $Y_-$ where it is zero.

For $X$ let $a_0,b_0$ be the prescribed signs of $w/R,B/D$.
Use the replacements
$$
            w\mapsto a_0(C/S)^{14}/R^{27},\qquad
            B\mapsto b_0(E/S)^{14}/D^{27}.
$$
Each has relative error of order at least 54 in these units.
Indeed $w^2-R^2=W-1$ and $B^2-D^2=W$, bounded at $X$.
So each signed ratio differs from one by order at least two,
and taking the 27th power multiplies this by 27 in characteristic
three. For $Y_\pm$ replace
$$
            B\mapsto b_0 w(E/C)^{14},\qquad b_0\sim B/w .
$$
Here $B^2-w^2=S$ is bounded, giving the same error.
At $Y_+$ replace $z$ by $a_0 Z^{41}/x^{81}$ for the indicated
sign $a_0$ of $z/x$, checking both when unrestricted. Since
$Z-x^2=x(y-1)$ the relative error has order at least 81.

The checker bounds every initial monomial weight by 54. Thus
these replacements preserve all strictly positive weight terms.
After reducing $w^2=C/S$ when needed, the checker verifies
nonpositive weight for every remaining coefficient including
the weights of the retained radicals. For the denominators the
displayed weights are exact at generic boundary points by the
nonconstant slope. The test only needs upper bounds on numerator
weights. For the affine calculation it successively multiplies
by the conjugates in $z,w,B$, clearing powers of $S$ along the
way. After stripping $S$ the nine gcd degrees for each row
are as follows. The column index is $3c_1+c_2$ for the
representatives $0,1,2$.

| Case | Degrees |
| --- | --- |
| a1 | 16 0 0 0 0 0 0 2 0 |
| b | 0 0 0 0 0 0 16 0 0 |
| c | 0 0 0 0 0 0 16 0 0 |
| d1 | 8 0 2 0 0 0 8 0 0 |
| d-1 | 8 0 0 0 0 0 0 8 2 |
| e | 0 0 0 0 8 0 0 0 0 |
| f | 4 0 8 0 0 0 0 0 0 |

The checker divides out every allowed factor and requires a
nonzero constant remainder after exact divisions. From this
directory run

~~~sh
work=$(mktemp -d "$HOME/.cache/three-to-one.XXXXXXXX")
g++ -std=c++20 -O2 three.cpp -lflint -o "$work/check"
"$work/check" < three.txt
rm "$work/check"
rmdir "$work"
~~~
