# A criterion on both axial covers

**2026-12-29. Proposed AI-generated proof, unrefereed.** The
positive direction uses only the elementary axial covers and
surface Riemann–Roch. The optimality assertion uses the pointed
cover result cited in [the full-label calculation](full-labels.md).
Finiteness on the resulting fixed curves uses Carlson and Faltings
as in [the one-axis proof](axial-boundary.md#5-obtaining-the-finite-list).

## 1. Statement

Consider primitive proper grids whose center primes are all full.
For each direction $n$ up to overall sign assign a pair $(j,\delta)$
by
$$
          j=\begin{cases}a&n_c=-n_d,\\ b&n_c=n_d,\end{cases}
          \qquad \delta=n_j n_c .
$$
Each of the four pairs occurs once per parity. Call an axis
enabled when its two outer root gcds are squares. If enabled,
use [the sign of the axial root](axial-boundary.md#1-results),
exchanging $a,b$ and negating $d$ for the axis $b$. Each prime
selects its sign in its direction. If the matching axis is
disabled, use two formal copies of the direction and select both
when occupied. In an empty direction select neither.

Index rows by the unselected labels of the even parity and
columns by those of the odd parity. Put
$$
             M_{rs}=1+\eta_r\eta_s
$$
when the two labels have the same $(j,\delta)$ with $j$ enabled.
Put $M_{rs}=1$ otherwise. We use both orientations of each
selected label in the vanishing conditions.

**Theorem.** If the largest singular value of $M$ exceeds four,
all grids of this pattern belong to a computable finite union
of proper curves and points. Thus there are only finitely many
such primitive grids with the cited curve theorem.

**Consequence.** If all four outer gcds are squares and at most
**six distinct labels** are selected, the conclusion holds for
all grids of Gaussian rank four. In particular it holds for at
most six full center primes, with no bound on their exponents.
A label can contain arbitrarily many prime powers.

To check the consequence, let $u\ge v$ be the two numbers of
selected labels. For $u\le5$ and $u+v\le6$ put $A=8-u,B=8-v$.
The sum of entries is at least $AB-v$, since a negative correction
requires an unpaired available sign on each side. For $v=0,1,2,3$
the products $AB$ are respectively at least $24,21,24,25$.
In all cases $AB-v>4\sqrt{AB}$. Use constant unit vectors.
For $u=6,v=0$ the two remaining labels on the first side must
belong to different directions. Otherwise all primes occupy
only three directions, contradicting rank four. The two rows
then have squared norm 10 each and dot product 8, giving largest
singular value $\sqrt{18}$.

**Scope of optimality.** Fix a grid and use finite étale covers of
the smooth affine surface over $K=\mathbf Q(\mathrm i)$ pointed
above it as in [the label theorem](full-labels.md#1-statement).
On each such cover require vanishing on the arithmetic components
selected by the labels, taking the images from a common pointed
cover. A nonzero regular function of positive order along every
selected component exists on some such cover **if and only if**
$\|M\|_{2\to2}>4$. If the norm is strictly below four even a
regular function with nonnegative orders there must be constant.
No such assertion about nonnegative orders is made at equality.
The tests are at the generic points of divisors. They leave open
other arithmetic arguments and covers ramified inside the smooth
affine surface.

## 2. Simultaneous incidence

Take the simultaneous axial cover $H$ adjoining the roots on all
enabled axes. It is defined over the rationals, has a rational
lift of the grid and is étale over the smooth affine locus and
near the center boundary of the resolution. For the affine claim
use the product $f_+ f_-=u^2$ of the
[one-axis calculation](axial-boundary.md#2-splitting-on-the-surface).
Its only common zeros are nodes. The degree $d$ is two to the
number of enabled axes, also geometrically. For independence,
at a node with $a=\pm1,b=0$ the product $L_+L_-$ of
[the two outer forms](full-labels.md#2-a-product-identity)
has odd order on the exceptional conic, whereas the other axis
has even order. Indeed precisely one of the first pair of triples
vanishes, and its nonzero linear form has order one on the
exceptional conic of the quadratic cone. A form from any
nonvanishing triple has even order since its partner has
complementary order in the square of the midpoint and the two
cannot vanish together. Interchange the axes for the other case.

Take a smooth projective resolution of this cover leaving the
boundary unchanged. Over algebraically closed constants each
strict curve and conic has $d$ separate lifts by the
[one-axis calculation](axial-boundary.md#2-splitting-on-the-surface).
Give the $d/2$ lifts with each matching sign its weight if that
axis is enabled. Otherwise give all lifts the common weight of
the two identical formal labels. Use identical weights for
opposite orientations and zero for selected labels. This
assignment is Galois invariant by the rational definition of
the signs and the exchange of orientations under conjugation.

For two neighboring matched axes that differ, the two sign
conditions on a lifted conic are independent. Indeed one is
read on the first double cover and one on the second, and the
lifts on their fiber product are all pairs. When only one sign
condition is present its two values are equally frequent.
For the same matching axis use [the gluing calculation](axial-boundary.md#3-how-the-signs-meet)
with multiplicity $d/2$. Consequently, for weights $x,y$ on
the two parities and endpoint averages on the conics, the
resulting divisor satisfies
$$
 P^2=4d\big(-\|x\|^2-\|y\|^2+\tfrac12 x^{\mathsf T} M y\big).
                                                                    \tag{1}
$$
This includes $d=1$ with formal duplicated labels. For a matrix
on all labels use the same formula before setting selected weights
to zero.

For $\|M\|>4$ choose nonnegative rational weights giving positive
square as in [the single-axis argument](axial-boundary.md#4-a-criterion-for-arbitrary-sets-of-full-directions).
Surface Riemann–Roch gives the vanishing function and the same
effective reduction as in [§5 there](axial-boundary.md#5-obtaining-the-finite-list).
For explicit denominator clearing with $r$ enabled axes use
$mP-(2r+1)L'$ with $m$ large after making $P$ integral.
Multiply the resulting function by the product of the $r$ radicands.
The trace identity there can be applied successively in the $r$
independent involutions, or expand in the basis of squarefree
monomials in the $r$ roots. Each coefficient of a basis monomial
is the trace after multiplying by that monomial, divided by $d$
and the product of the corresponding radicands. This gives
a polynomial after clearing a constant, of order at least one
at each selected lift. The integral expansions apply simultaneously
by taking the two sets of square roots. The norm to the base
surface again gives a nonzero equation outside bounded height.

## 3. Necessity for the vanishing method

Let a regular function on a pointed cover have the required
orders. Pull it to a common maximal pointed cover dominating
both that cover and $H$. Above every oriented full direction
the arithmetic components of this common cover correspond
bijectively to those on $H$, by [the full-label theorem](full-labels.md).
For positive orders take the norm to $H$. For nonnegative orders
take a nonconstant coefficient of the characteristic polynomial
to $H$ if the original function is nonconstant. Such a coefficient
exists by geometric integrality, and each coefficient has
nonnegative order wherever all extensions do. The resulting
functions are regular on the affine normalization, by normality
since only finitely many points were omitted above the affine
nodes. Thus it suffices to work on $H$.

Let $v_i$ be the actual orders along the geometric strict lifts,
$w_B$ those on lifted conics and $F$ the residual effective
divisor away from the boundary. All other components of the
divisor are effective by affine regularity. Intersecting with
each conic $B$ between $i,j$, and with each strict lift $i$,
gives
$$
          2w_B\ge v_i+v_j,\qquad
          12v_i\ge\sum_{B\sim i}w_B,\qquad
          8v_i\ge\sum_{B=ij}v_j .                               \tag{2}
$$
Put $p_i=\max(0,-v_i)$. A nonconstant function requires some
$p_i>0$, or all $w_B$ would be nonnegative and the function
would be regular on the projective surface. Now
$$
                          8p_i\le\sum_{B=ij}p_j .                \tag{3}
$$
There is strict inequality at a positive $p_i$ neighboring any
$v_j>0$. Average these pole weights over Galois, including
conjugation. Over each orientation the orbits are exactly the
arithmetic labels, so the resulting weights have the form in
§2 and still satisfy (3). The selected weights vanish. Summing
(3) per label and using the incidence counts of §2 gives
$$
                     4x\le My,\qquad 4y\le M^{\mathsf T}x .
$$
Indeed the row sums of connections to each other label are
twice the corresponding matrix entries after summing opposite
orientations and dividing by the number of copies of the first
label. This also follows by differentiating (1) with respect
to each weight, tying identical formal copies together.

These inequalities require $\|M\|\ge4$. At equality both vector
inequalities are equalities in every coordinate, since
$4\|x\|\le\|M y\|\le4\|y\|$ and conversely. No unselected
zero-weight label can then neighbor a positive-weight label.
If all selected orders are positive, no selected label can
neighbor one either, by strictness in (3) at the pole. But the
graph on **all** labels is connected. Each row or column is
positive except at most one entry, and the two parts have size
eight. Since the pattern has selected labels and some positive
pole weight, this is a contradiction. This proves necessity.
