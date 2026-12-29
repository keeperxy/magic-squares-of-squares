# Splitting the mass inside an exception slot

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the hypotheses and notation of [the two-slot result](split-mass.md).
There is a further restriction from the original nine roots. All
limits below are effective as $s$ and $G$ both tend to infinity.
By the bounded gap argument there, this suffices as $s,e\to\infty$.

**Proposed theorem.** Each corner exception slot splits into four
sign classes with contributions $g_{io}/4+o(G)$ each. Each edge
exception slot splits into two with contributions $g_{io}/2+o(G)$
each. In particular any partition with $g_i/G$ bounded away from
zero eventually requires at least the following numbers of
**distinct rational primes**.

| positive slots | required primes |
|---|---:|
| two corners | 8 |
| one corner and one edge | 6 |
| two edges | 4 |

For example, if all three partitions carry a positive limiting
share, at least 16 primes are needed, or 20 for an aligned corner
pair. This is a restriction on the equal split case, not an
exclusion for unrestricted support.

## 1. Signs at the three ordinary slots

Take square roots $Z_j$ of $w_j$ on the Gaussian rational circle.
Fix a partition $i$ and exception $o$ and at each of its primes
use the place where $m=\prod w_j$ has a zero. For the other three
slots put $B_j=Z_j^{H_{ij}}$. At the boundary the ratios of
$B_j^2$ are the ratios of the three ordinary offsets with fixed
signs. In detail let $r$ be the positive ordinary slot and $p',q'$
the two negative ones. In the notation of
[the local calculation](uniform.md#3-which-points-occur-at-the-center-primes)
the ratios to $B_r^2$ at $X=0$ are
$$
                   1,\quad -U(z),\quad -V_*(z),
 \qquad z=mU(z)V_*(z),                                       \tag{1}
$$
where $U,V_*$ are the two affine forms there, and $z$ is the
small solution. Their constants at $m=0$ are signed powers of two.
When the exceptional offset is set to zero the other three
offsets have equal absolute ratios for a corner exception, and
two corners of equal absolute ratio and one edge of double that
size for an edge exception.

Select any ordinary pair $j,k$ with equal absolute ratio.
Set $\eta=B_j/B_k$, $u=\eta^2$. Its marked value $u_0$ in (1)
has initial term $\pm1$. Fix one square root $\alpha$ of that
term in $\mathbf Q(\mathrm i)$. The sign at the prime is determined
by $\eta\equiv\pm\alpha$. At the conjugate place the marked
function for $u$ is the reciprocal. Use the **same** reference
root $\alpha$ there, since $\alpha^2=\pm1$ is its own inverse.
Indeed if $\eta\equiv\epsilon\alpha$ at the first place then
$\eta^{-1}\equiv\epsilon\alpha^{-1}$ at its conjugate, as both
$\eta$ and $\alpha$ have norm one. Inverting gives the same
residue sign for $\eta$ at both places. This also covers
$\alpha=\pm\mathrm i$. A different global square-root choice
only permutes the classes.

We show that the two sign sums differ by $o(G)$ for **every**
such pair. This proves the theorem for an edge. For a corner,
choose two ratios to a common slot. The third pair gives the
product of their signs up to a fixed sign, so the three nonconstant
characters of the two bits have sums $o(G)$. Inverting the four
character sums proves the four-class assertion. Finally use
[the two-slot estimate](split-mass.md) to count the primes.

## 2. A double cover of the genus-one curve

Use $V=w_0w_1$, $Y=B/4$ on the aligned genus-one curve
[(2) of the uniform argument](uniform.md#2-a-curve-with-twelve-marked-points).
In this section $M$ denotes the phase product parameter. We need
the following facts about $u=w_j^{H_{ij}}/w_k^{H_{ik}}$.

* It is a rational function on the genus-one curve over
  $\mathbf Q(\mathrm i)(M)$ and is not a square over
  $\overline{\mathbf Q(\mathrm i)(M)}$ in the curve variable.
* At the two marked points for the selected slot (one at each
  end in the interpolation argument), it is a unit with values
  as in (1) and by inversion. At the actual point its local
  square root on the specified branch is $\eta$.

Here are details. Over the field of $M,V$ put $F=w_0$, $w_1=V/F$,
$W=M/V$. Given the differences $d_2,d_3$ of slots 2 and 3 from
[the mixed calculation](uniform.md#2-a-curve-with-twelve-marked-points),
solve $w_2-w_3/W=d_2$, $w_3-w_2/W=d_3$. Thus each remaining
slot is of the form $aF+b/F$. The product equation $w_2w_3=W$
gives a quadratic in $F^2$ with nonzero extreme coefficients
generically. The determinant $Y$ belongs to that algebra, and
its square is a nonsquare in the variable $V$ by the simple
quartic roots. Consequently $F^2$ generates exactly the field
of $V,Y$ over the parameter field, and all even products descend.
The quadratic and determinant calculation can also be taken on
the phase surface. The two parameters $M,V$ are independent
there since the displayed elimination gives finite generic fibers
(the expansion at $V=\infty$ with nonconstant leading $M$
also proves independence).

For any partition use the product $P$ of its two pole slots,
and $z$ the ratio of the two. At $P=\infty$ the leading product
parameter is $z/(U(z)V_*(z))$ as in (1). Both roots in $z$ are
simple at generic $M$. The unit equations in
[the local chart](README.md#2-an-identity-for-a-whole-unbounded-interval)
thus give expansions of all even products in integral powers of
$1/P$ at fixed $M$, by formal implicit solution for $z$ near
either root. Equivalently first expand the two small phases using
the quadratic formula at fixed $z$ and then solve for $z$. This
uses no series at $z=0$ when $z$ is generic. The parameter $1/P$
has order one on the even-product curve since it belongs to its
field and gives series with integral orders. The points are exactly
the listed boundary points by the determinant calculation. In
particular $u$ is a unit at the selected points. At a different
partition where the signed exponents of $u$ agree with its two
slots up to a global reversal, it has a simple zero or pole by
these same expansions. Such a partition exists because the sign
product at $j,k$ takes both values among the three partitions.
This proves nonsquareness.

These fixed rational formulas specialize outside a computable
finite set of $m$ (clear the denominators and exclude degree drops
and collisions of the indicated points). Their heights are bounded
on that finite set. At the actual point any additional nonzero
denominator in $M,V$ cannot vanish for large $s,G$: a fixed
polynomial relation would give $h(v)=O(G+1)$ by the root bound,
whereas $h(v)\ge z_0=2x_0-g_0$ in absolute logarithmic height
from partition zero and $z_0/G\to\infty$ by [§1 of the two-slot proof](split-mass.md#1-aggregate-heights-and-the-bounded-gap-case).
Denominators in $Y$ can first be normed to $M,V$.

For the local square root, use $1/P$ as parameter at the selected
point or its inverted chart. Its order at the actual prime in the
units of the uniform proof is $2\alpha_{io}-1$. The formal implicit
solution just used converges there for sufficiently large $s$.
More explicitly, take $z$ as in (1) on the small branch and
$X=1/(2P)$. The two unit equations have constant terms at
$X=z=0$ equal to 1 and $z=m$ times the product of their two
normalized affine factors with the unit corrections. The Jacobian
for these three unknowns at $X=m=0$ is invertible over
$\mathbf Z[1/2]$. Thus $z$ and both units are integral series
over this ring in $X,m$, by successive coefficient comparison.
The square root of their unit ratio with initial value $\alpha$
has the same property over $\mathbf Z[\mathrm i,1/2]$.
This proves the assertion for actual signs at every odd prime.
The regular-frame expansions of the phase basis in $X$ have
the same bounds needed in (4) of the uniform proof, up to fixed
constants times $L+j+1$ at index $j$. Indeed $z/m$ is a unit
series and the fixed Laurent factors in the local chart cost at
most a constant times their exponent length. In the mixed case
$V$ has $X$ order zero, and $Y$ has no negative $X$ powers
by the determinant square. In the aligned case the frame removes
the negative powers. These arguments apply after inversion too.

## 3. Separating the two signs

We describe the changes to [§§2–4 of the two-slot proof](split-mass.md#2-two-weighted-lists-at-each-end).
All auxiliary curves and finite algebraic formulas below are
fixed independently of $K$. Write $L=K^5$, $n=4L$ as there.
Use
$$
 q=\lfloor(n-C)/(2S)\rfloor,\qquad D=\lfloor q/K^3\rfloor
$$
with a sufficiently large absolute constant $C$ specified by
the dimension losses below. At all slots impose weight $q$ on
**two** copies $f,g$ of the basis space. At the selected slot
replace these two lists by jets of
$$
                          f+\sqrt u\,g,\qquad f-\sqrt u\,g
$$
with weights $q+D$ for the more frequent sign by gap mass and
$q-D$ for the other. The branch is as in §1. As before a weight
$Q$ means jet indices with positive $\lceil Q-jl_i\rceil$.
The evaluated functional is $f(v,b)+\eta g(v,b)$.

The independence assertion used in pairing levels still holds
when the total jet count is below $2n-C_0$ for a fixed $C_0$.
Here each unselected point has matching lists on $f,g$, and at
the selected points the two counts may differ. First remove the
common jets on both coordinates at the unselected points, by
subtracting the corresponding divisor from the original degree
$n$ pole divisor. Denote the residual divisor by $D'$. The
common jets are independent by Riemann–Roch on the genus-one
curve. On the smooth double cover $\pi$ defined by $z_*^2=u$,
every section with pole bound
$\pi^*D'-(z_*)_0$ is of the form $f+z_* g$ with both coefficients
in the space for $D'$. Indeed take half the sum with its conjugate,
and half the difference divided by $z_*$. At the two selected
points the two lifts are distinct and $z_*$ is a unit.
Riemann–Roch on this cover therefore prescribes all remaining
jets independently if
$C_0>\deg (z_*)_0+2g_{\rm cover}+2$. This works also after one
more evaluation at the actual point by increasing $C_0$ by two,
since $\eta$ is finite and nonzero there. These constants are
bounded effectively by the degree of the fixed rational formula
for $u$ and Riemann–Hurwitz. Take $C>C_0+100$.

Project away $\lceil2hD/l_i\rceil$ initial jets in both coordinates
at all four points of each nonfull partition. At the selected
points equal initial lists in both signs are equivalent to equal
lists on the coordinates since the square root is a unit. Use
$0\le h\le\lfloor K^3/16\rfloor$ and take a step with at most
$1/K$ relative dimension loss as before, now starting at $2n$.
The highest $2D$ remaining levels, above $q-(2h+1)D$, are killed
at the next step. For the middle levels
$$
                    (2h+1)D<k\le q-(2h+1)D
$$
pair opposite ends at $k$ and $q+1-k$. The two weight changes
cancel in the sum of lengths before rounding. Including the
removed jets this gives at most $4(q+1)S+48<2n-C_0$ columns:
each end has four lists per label, the removed part has eight,
and each ceiling costs at most one. Hence the two projected
spans are disjoint. The lowest $(2h+1)D$ levels count twice,
the middle ones once and the high levels cost at most $4D/K$
in the normalized sum. Thus the bound on $T$ in the Wronskian
argument before any change of base is $q+4D/K+O(r+n)$.

## 4. The interpolation parameter and heights

Here are details ensuring the additional branch selections in
§3 actually give constant subspaces on a fixed interpolation
curve. Use $t$ with $M=t^2$, evaluated at $\tau=\prod Z_j$,
so $\tau^2=m$. Use the four radicals (3) of the uniform proof
with $M=t^2$. Adjoin also square roots of the two possible
functions $u_0$ in (1) and of the two reciprocal choices at
$1/M$. Use the finite algebra with each square root adjoined
formally, allowing a product of fields. Its components after
normalization give fixed smooth projective curves over the
$t$-line. In characteristic zero all generic radicals are
nonzero. At the actual $\tau$ exclude the finite set of branch
values, zeros and poles of the defining functions, as well as
any exceptional specializations from §2. This only bounds $G$.

All branches at 0 and infinity are unramified in $t$. Indeed
$U,V_*$ are nonproportional affine linear forms with nonzero
constants and slopes, all signed powers of two, with determinant
a signed power of two. At $M=0$ the two solutions for $z$ are
small and large of orders $1,-1$ in $M$. At infinity they
approach the two distinct zeros of the affine forms, with
difference of order one in $1/M$ from the corresponding zero.
Thus the leading coefficients in (1) are signed powers of two
and all orders are even in $t$. All expansions have coefficients
in $\mathbf Q(\mathrm i,\sqrt2)$ integral away from 2 by these
formulas, the quadratic formula and binomial expansion.
At each branch over zero use the root of (1) with the specified
leading term $\alpha$. At infinity take the root with initial
term $\alpha$ of the reciprocal marked function as in §1.
These rules commute with conjugation over $\mathbf Q(\mathrm i)$
since the specified term belongs to that field. In the frozen
algebra at $\tau$ evaluate the chosen radical formula, just as
for the original four radicals. This makes the sign assignment
correct at every extension of the actual prime, regardless of
which branch realizes the lift.

Double all vanishing orders of §3 in the parameter $t$, so that
each previous level occurs twice. At a fixed frozen lift apply
the Wronskian argument on the component of the interpolation
curve containing it, with as many branches at each end as its
degree. The paired counts apply to any bijection of the two
fibers. The genus and degree are fixed. The resulting necessary
bound for failure of scalar jet surjectivity is
$$
                    T\le 2q+8D/K+O(r+n).
$$
Take $T=2q+\lceil12D/K\rceil$ and
$r=\lfloor D/(c_1 K)\rfloor$ for a sufficiently large fixed
$c_1$. This contradicts the bound for all sufficiently large $s$
at fixed large $K$.

For clarity one can work in the formal radical monomial basis on
the moving curve, using powers of $t$ from $c_2$ to $T-c_2$
with a fixed $c_2$. The added radicals have poles only over
zero and infinity, since at finite nonzero $M$ the two roots
of (1) are finite and nonzero and neither affine factor vanishes.
Choose $c_2$ to cover all pole orders of the basis at the ends.
The squarefree radical products form a free basis of the formal
algebra over $\mathbf Q(\mathrm i)(t)$ by monic reduction, even
if it splits. Hence after extending constants this subspace of
scalar functions has codimension $O(1)$ in the direct sum of
the spaces with pole bound $T$ at infinity, by Riemann–Roch.
One may impose the interpolation conditions on every component.
At a frozen lift, scalar jet surjectivity on its component still
gives rank at least $r-O(n)$ in the restricted basis, by starting
with zero on the other components. For fixed $K$ this exceeds
$r/2$ as $s$ grows.

The box and derivative argument of [uniform §§4–5](uniform.md#4-small-sections-and-a-nonzero-value)
now applies. We spell out the dependence on heights here.

* The frozen algebra has fixed dimension. The equations at each
  end are imposed for all branches. Splitting their coefficients
  into the two coordinates over $\mathbf Q(\mathrm i)$ does not
  add constraints after base change, since the conjugate branch
  equations are included. Truncations to order $O(q)$ on the
  fixed cover cost $O(q)$ bits, by the explicit radical expansions
  above. For fixed $K$ only finitely many jet indices and formulas
  are needed on the frozen side. Clearing their denominators
  costs $O_K(G+1)$ bits by ordinary number field arithmetic, or
  by inverting their multiplication matrices in the frozen algebra.
  There are $O(nq)$ unknowns against a nonvanishing jet rank at
  least $r/2$ in each frozen component. Thus the Gaussian box
  argument gives logarithmic size $O_K(q+G)$.
* The divided derivative in $t$ has the same Laurent multipliers
  as before. For any basis function on the fixed cover its $k$th
  divided derivative can be expressed in that basis after
  multiplication by a fixed nonzero integral polynomial in $t$
  to the power $O(k+1)$, with degree and logarithmic coefficient
  size $O(k+1)$. For instance expand each defining square root
  at $t(1+h)$ by the binomial series, starting at the bottom of
  the tower. Inversion of a fixed nonzero element uses its
  multiplication matrix. In a product contributing to degree
  $k$ the positive indices sum to $k$, the number of ordered
  compositions is at most $2^k$, and dyadic denominators cost
  at most two bits per index per radical layer. Fixed rational
  functions use geometric expansion after clearing their constant
  terms. This proves the bounds by induction on the fixed tower.
  Exclude zeros of the fixed clearing polynomial as before.
  The evaluated clearing factors therefore cost $O((r+1)G+q)$
  in logarithmic height, with an absolute constant.
* At the center primes the local orders in $t$ cost half as
  much as in $M$. The frame and tails cost $O_K(G)$ in the
  product formula by §2 and the uniform proof. At unselected
  points the two coordinates were treated separately. The extra
  factor $\eta$ in the second coordinate costs at most $O(\log e)$
  in total by its definition, with an absolute constant. The same
  bound covers full primes, in addition to the original aligned
  frame cost $4Lx_0$. Fixed frozen basis values have height
  $O(G+1)$, so clearing their denominators or allowing their
  local poles costs that much. At all other places the moving
  basis evaluated at $\tau$ has the same bounded height apart
  from the derivative clearing factors already counted. Powers
  of $\tau$ have modulus one there and at all complex places.

Write $J$ for the absolute difference of the two selected sign
masses divided by $G$. Consequently the product formula gives
$$
       (2q+2DJ-T/2)G-4Lx_0
            \le O(rG+\log e)+O_K(q+G).
$$
Here the constants outside $O_K$ are independent of $K$.
For fixed $K$ let $s,G$ grow. By §1 of the two-slot proof,
$\log e/G=O(1/S)$ and
$4Lx_0/G\le q+O(1/S)+o_K(q)$, where the absolute constant
allows the fixed $C$ above. As $D\sim q/K^3$ and $n=4K^5$,
division by $DG$ gives $\limsup J=O(1/K)$. Letting $K$ grow
proves the theorem. All losses are effective via the fixed
algebraic formulas, with no need for a numerical cutoff here.
