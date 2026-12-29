# Five center primes with four square outer gcds

**2026-12-29. Proposed AI-generated proof, unrefereed.** The
reduction to curves uses neither a rank assumption nor a
low-genus theorem. The finiteness statements use
[Carlson's curve theorem](https://aixiv.online/abs/2612.02329v2)
and Faltings and are ineffective.

## 1. Statement

Consider primitive proper grids with **all four outer root gcds
squares**, including the case where they are all one. The center
root is $e$. Allow arbitrary exponents, any Gaussian rank and
all intermediate indices.

**Theorem.** With at most five distinct primes dividing $e$, the
normalized grids lie on a computable finite list of proper curves
and points. In particular there are only finitely many primitive
grids under these hypotheses.

**Six primes.** In any sequence of these grids with $e\to\infty$
and at most six distinct primes dividing $e$, the following
conditions eventually hold or converge as indicated.

1. There are exactly six primes. At each $p^k\parallel e$ the
   four Gaussian orders $m_{pl}$ of the signed phases satisfy
   $\min_l |m_{pl}|/k\to1$ uniformly over the six primes.
2. The nearest full directions, given by the signs of the pole
   orders up to simultaneous reversal, consist of **three**
   directions of one parity, each taken twice. The two primes
   in each direction give opposite signs on its matching axial
   cover, with the convention in §2.
3. For each of the six prime powers,
   $k\log p/\log e\to1/6$ uniformly.

For any fixed positive rational tolerance, violations of this
description again lie on a computable finite list of proper
curves and points. This includes all six-prime configurations
with four different nearest full directions. If all rows are
full the limiting description is impossible by
[the endpoint rank theorem](../endpoints/README.md).
[Singleton interpolation](singleton-interpolation.md) handles
the remaining six-prime pattern. No result here relies on the
maximality statement about finite étale covers.

## 2. A lifted graph and its local orders

Use both axial covers simultaneously as in
[the two-axis calculation](criterion.md#2-simultaneous-incidence).
The rational lift exists by [the product identity](full-labels.md#2-a-product-identity),
which allows arbitrary support. The cover has degree four. Start
with the oriented geometric strict curves and conics on its smooth
resolution. Each strict lift is a vertex. Each conic gives an
interval of length two between its strict endpoints with the
conic at the midpoint. For coefficients of a divisor take
functions on this graph invariant under Galois including complex
conjugation. There are eight vertex labels per parity, two signs
for each projective direction as in
[the matrix criterion](criterion.md#1-statement). At each
orientation the matching sign is rational over $K=\mathbf Q(\mathrm i)$
and the other square root has constant class $2$ over the vertex
field by [the leading terms](full-labels.md#3-dependences-at-the-generic-point).
Thus the two lifts with the same matching sign are conjugate
over $K$.

Each interval has orbit size **at most four** over $\mathbf Q$.
Indeed a node on the original projective surface is defined
over $K$ when its vanishing slot is $a$ or $b$, and over
$K(\sqrt2)$ for $c$ or $d$. Normalize one surviving root to
one. The other surviving squares are then $\pm1$ in the first
case and $\pm1,\pm2$ in the second, choosing a corner frame
in the second case. Each endpoint of the base conic is defined
over the node field since the oriented branches are distinguished
over $K$. At the endpoint each strict lift is defined over
$K(\sqrt2)$ as just seen. A lifted conic through a specified
lifted endpoint is unique by étaleness. The conics therefore
also descend to $K(\sqrt2)$, proving the bound. The two ends
can always be told apart by parity.

At $p^k\parallel e$ orient by one Gaussian place over $p$ and
use pole orders $-m_{pl}$. At least three have magnitude $k$ by
[block balance](../prime-support/block-balance.md#3-exact-local-valuation-spectrum).
In the full case record the appropriate lifted vertex. Otherwise
let $o$ be the exceptional slot and
$t=|m_{po}|/k$. The prime selects a point on one lifted interval,
up to Galois, at distance $1-t$ from the endpoint specified by
the pole signs. At $t=0$ either endpoint may be taken as nearest.
The sign used in §1 is the matching label at this nearest
endpoint. It agrees with the full sign when $t=1$.

Here are local details for the use of this rule with the covers.
The base chart at the node has
$\lambda\lambda'=E^2$ with $E$ the homogeneous center root and
$\lambda,\lambda'$ its two linear forms $E Z_o^{\pm1}$. On
blowing up, the smaller-order factor and its quotient into $E$
have orders $(1-t)k,tk$ as in
[the local subdivision rule](../global-gaussian/interior.md#2-intersections-at-successive-blowups).
All other root pairs are units. On each outer progression at
least one homogeneous endpoint is a unit. One of the two linear
forms in its endpoints is therefore a unit at the point since
$p$ is odd. Using that choice in (1) of
[the product calculation](full-labels.md#2-a-product-identity)
changes the quadratic class by a square, and homogenization
of the product also only removes a square. Thus both axial
covers are obtained locally by square roots of units, étale
on these odd charts. The same applies at full points with all
offsets surviving. The leading signs and nodes are distinguished
in odd characteristic by the same unit formulas, so the
orders and the interval description persist on the lifted
charts. Subsequent blowups of crossings use the same subtraction
of orders as downstairs.

## 3. Section inequality

For a Galois-invariant piecewise linear function $g$ on this graph
use
$$
     Q(g)=4\sum_s g(s)^2-\sum_I\int_I (g')^2,                   \tag{1}
$$
where the sums count individual geometric vertices and intervals.
Let $\mu$ put mass $k\log p/\log e$ uniformly on the orbit of
the point selected by $p^k\parallel e$. For fixed rational
piecewise linear $g$ with rational breakpoints,
$Q(g)>0$ and $\sum_s g(s)>0$, outside a computable proper equation
one has
$$
                      \int g\,d\mu\ge -C_g/\log e              \tag{2}
$$
with an effective constant.

This is the [signed graph section argument](../four-prime-curves/boundary.md#1-functions-on-the-boundary)
on the lifted graph. We give the transfer details. Rational
subdivision points are obtained by blowing up crossings, giving
each inserted component the sum of its neighbors' multiplicities
in the pullback of the root hyperplane $L'$. Consecutive components
of multiplicities $u,v$ delimit a length $1/(uv)$. Give each
component the coefficient of its multiplicity times $g$ at its
position. Its divisor has square (1), by the same intersection
expansion, and pairing with $L'$ equal to $4\sum_s g(s)$.
After a sufficiently small rational downward constant shift
the two strict inequalities still hold. A large divisible multiple
has a section by Riemann–Roch. Use the shift to absorb four
copies of $L'$ when clearing the two traces as in
[the simultaneous calculation](criterion.md#2-simultaneous-incidence).
This gives a nonzero polynomial in signed roots and axial roots
with pole orders bounded by the coefficients for a positive
multiple of $g$. Search by rational linear algebra in increasing
degree and multiples, checking orders on the finite charts.
The norm of the resulting function to the base gives the proper
equation.

The chart orders in §2 give the barycentric weights between
consecutive vertices as in the cited section argument. Local
denominator errors are effective and have finite support. Indeed
one can multiply the polynomial on each chart by the prescribed
boundary equations to their integral coefficients, then clear
constant denominators in the identities expressing regularity.
On the odd charts choose unit roots as in §2. The two extra
square roots are of units, and the blowup divisions use a
parameter of smallest valuation. Finite principal refinements
of these charts cost at most a fixed denominator by clearing
a polynomial identity for one in their defining functions.
Away from $e$ the signed and axial roots are integral, using
$f_\delta$ at two. At infinity they have absolute value at
most $\sqrt2$. Applying the product formula off the zero set
gives (2).

In particular, to put a compact set of possible measures on
a computable finite list of curves and points, it suffices to
give, for each such measure, a real piecewise linear $g$ with
the two strict inequalities and $\int g\,d\mu<0$. Rational
approximation, including the breakpoints, preserves all these
strict conditions. A finite subcover by strict inequalities
with rational negative margins suffices. For the compact sets
below, masses and positions range over finitely many closed
semialgebraic sets over the rationals. A finite subcover can
be found by enumeration and real quantifier elimination.
Use (2) and include the remaining bounded heights by enumeration.
To deduce finiteness from the list apply Carlson and Faltings
as in [the one-axis result](axial-boundary.md#5-obtaining-the-finite-list).

## 4. A cost per chosen point

Fix at most six marked points, including limiting positions
at vertices. Record one nearest label per point. We seek a
function of positive square and positive vertex sum vanishing
at the marked points. A small downward shift then suffices for
§3. Give weights $x,y$ to the eight labels on the two sides,
including zeros. For linear interpolation on every interval,
[the incidence formula](criterion.md#2-simultaneous-incidence)
gives
$$
 Q(g)/16=-\|x\|^2-\|y\|^2+\tfrac12 x^{\mathsf T} M_0 y,           \tag{3}
$$
where $M_0$ is the entire eight-by-eight matrix, before deleting
any selected labels. Its entries are one except on the four
matched two-by-two blocks where they are
$\left(\begin{smallmatrix}2&0\\0&2\end{smallmatrix}\right)$.

Take nonnegative endpoint weights. Suppose the nearer endpoint
has weight $X$ and the farther one $Y$, and put
$R=(1-t)/(1+t)$ for $0\le t<1$. To go through zero at that
point replace linear interpolation by two linear pieces.
The increase in the energy integral on one interval is
$$
        \frac{X^2}{1-t}+\frac{Y^2}{1+t}
                    -\frac{(X-Y)^2}{2}
          =\frac{(X+RY)^2}{2R}.
$$
Hence the decrease in (3) is at most
$$
                      \frac{(X+RY)^2}{8R}                     \tag{4}
$$
using the orbit size at most four. If several points occur
on one interval use zero between its extreme marks. This costs
at most the sum of the individual costs since linear interpolation
of nonnegative values bounds each single forced-zero interpolant
from above. More explicitly the two outer pieces use the nearest
mark to each respective endpoint, and the omitted middle energy
is nonnegative. For a mark at a vertex require its weight zero
and charge no extra cost.

## 5. All patterns except three doubled directions

Let $u\ge v$ be the numbers of distinct nearest labels on the
two sides. First give these labels weight zero, all other labels
weight one. With $A=8-u,B=8-v$, the available matrix has sum at
least $AB-v$ as in [the six-label calculation](criterion.md#1-statement).
Each mark costs at most $1/8$ by (4).

* When $u+v\le5$ the lower bound
  $-A-B+(AB-v)/2$ is at least one, so even six marks leave
  positive square.
* For $(u,v)=(4,2)$ or $(3,3)$ the same bound is one.
* For $(5,1)$ put $3/2$ on the three available labels of the
  first side, keeping weight one on the seven of the other.
  The bound before the costs is
  $-27/4-7+3\cdot20/4=5/4$.
  The costs sum to at most $(5+9/4)/8<5/4$.

This leaves $(6,0)$ with each first-side mark in a separate
label. Give weight two to the two unused labels on the first
side. On the second side use half the sum of the two corresponding
rows of $M_0$ in each column. These eight weights are between
$1/2$ and $3/2$ and sum to eight. If the unused labels are
in different directions, (3) equals one by the two rows'
squared norms 10 and dot product 8. If in the same direction,
the second side is constant one and (3) equals zero.

Now assign to each of the six marked labels its own weight
$R=(1-t)/(1+t)$, including zero at $t=1$. The gain in (3)
per mark is at least
$$
                    \tfrac72 R-R^2\ge\tfrac52 R
$$
since the row sum against the second-side weights is at least
seven. The cost (4) is at most $25R/32$. Thus we get positive
square also in this case unless the two unused labels belong
to the same direction and **all six points are vertices**.
This proves the five-prime assertion and leaves only three
directions with both signs in each for the limiting six-prime
case.

## 6. The limiting weights

In the last pattern let $g_0$ be the zero-square function of
§5 with weights two on the missing direction, one on the
opposite parity and zero on the six marked labels. Write $w_i$
for the masses on these six labels. If not all are $1/6$,
choose real numbers $b_i$ with $\sum b_i>0$ but $\sum w_i b_i<0$.
This is possible since the two linear forms are linearly
independent. Replace the six zero weights by $\epsilon b_i$ and
interpolate linearly. Formula (3) increases by
$$
                4\epsilon\sum b_i-\epsilon^2\sum b_i^2>0
$$
for sufficiently small positive $\epsilon$, while the integral
against the measure is negative. Thus §3 applies here as well.

For a prescribed positive tolerance remove open neighborhoods
of precisely the limiting patterns with all six weights $1/6$,
using strict position and mass tolerances. The remaining
parameter sets are compact as in §3, allowing zero masses and
repeated positions in taking closures. The five-prime case
already uses the whole compact set. This proves §1.
