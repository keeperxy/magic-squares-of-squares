# Fixed curves with no constant unit character

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [signed surface and rank conventions](README.md#1-what-the-prime-count-controls).
The support size and exponents below are unrestricted.

**Theorem.** On a proper irreducible curve $X$ on this surface
given over a number field, grids of Gaussian rank three with
primitive roots form an effectively
finite set unless there is a nonzero integral $h$ with
$$
                          Z^h\in\mu_4
$$
identically on $X$. In the latter case the actual normal of every
rank-three grid on $X$ is $h$ up to scaling.

Consequently, in [the boundary estimate](boundary.md#3-uniform-control-of-the-prime-distribution)
one can replace the exceptional equation, for rank three, by a
computable bound on $e$ and a finite computable list of **normals**.
For any prescribed finite collection of invariant rational piecewise
linear tests with rational breakpoints and positive rational tolerances,
one list and one bound suffice. Neither depends on the number of
center primes.

The key point is that two different marks on the same ray require
comparable logarithmic heights. If the ray is outside the actual
row space, only a fixed finite set of primes can supply them, with
exponents in fixed rational proportions. The logarithms of disjoint
sets of rational primes cannot satisfy the resulting rational
equality. We give the quantitative argument since qualitative
finiteness alone would not have the stated consequence.

## 1. Comparing the contributions of marks

As in the [fixed-curve reduction](README.md#3-passing-to-an-exact-character-on-a-fixed-curve)
we can work on a geometrically irreducible curve over
$\mathbf Q(\mathrm i)$ preserved by the real structure. Use its
smooth projective normalization over a number field $K$ containing
$\mathrm i$ and defining every boundary point. Enlarge $K$ as
needed for a finite set of rational functions. Set aside the
finite singular locus. The grids now give $K$-points $P$ with
$Z_j(P)$ Gaussian rational of modulus one.

At every boundary point $Q$ write the vector of pole orders of
the $Z_j$ as $d_Q r$ with $d_Q>0$ its maximum absolute entry.
Choose $f_Q$ with only pole $Q$ of order $b_Q>0$ by Riemann–Roch.
Write $h_{\rm abs}$ for absolute logarithmic height. The numbers
$$
                H_Q(P)=h_{\rm abs}(f_Q(P))/b_Q
$$
are effectively comparable with ratios arbitrarily close to one.
More precisely, for each rational $\epsilon>0$ one has
$$
               H_Q\le (1+\epsilon) H_{Q'}+O_\epsilon(1)       \tag{1}
$$
apart from a computable finite set, in both orders.

Indeed put $f=f_Q$, $g=f_{Q'}$. Choose large positive integers
$u,v$ with $b_Q/b_{Q'}<u/v<(1+\epsilon)b_Q/b_{Q'}$.
By Riemann–Roch, after increasing them proportionally there
is a nonzero $F$ with divisor at least
$v(f)_\infty-u(g)_\infty$. Both $F,F f^v$ are integral over
$K[g]$ since they are regular away from poles of $g$. Their
quotients by $g^u$ are integral over $K[1/g]$ by the same
argument on the other chart. From the monic equations we get
at each place
$$
             |F(P)|\,\max(1,|f(P)|)^v
                      \le C_v\max(1,|g(P)|)^u ,
$$
where the constants are effective and one almost everywhere.
This uses the first chart for $|g(P)|\le1$ and the second for
$|g(P)|>1$. Apply the product formula away from the finite zeros
and poles of $F$. This proves (1). Bounded $H_Q$ gives an
effective finite list by bounded degree, bounded height and finite
fibers. For example, each coefficient of the primitive minimal
polynomial of a number of degree $d$ and height at most $T$ has
absolute value at most $2^d\exp(dT)$ by expansion in the conjugates.

Use the [one-pole estimate](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively).
At a finite place $v$ over $p$, normalized by $v(p)=1$, let
$m_v=(-v(Z_j(P)))_j$. If $v$ sees $Q$, then $p\mid e$ and
$$
       k_p=\|m_v\|_\infty=v_p(e),\qquad
       m_v=k_p r+b_{v,Q},\qquad
       -v(f_Q(P))/b_Q=k_p/d_Q+O_v(1).                         \tag{2}
$$
Here $b_{v,Q}$ is a rational vector from an effectively finite
list, zero outside a fixed finite set of places. Indeed the
estimates for the four coordinates have bounded errors, zero
at good places. Taking the maximum gives (2) and the entries
of $m_v,k_p$ are integers. Increase the seeing thresholds
at the fixed bad places so
normalized rows are in disjoint small neighborhoods of the
different oriented rays. At a nonfull ray the exceptional slot
$o$ must then be the same, with identical signs and extreme
entries elsewhere. In that case $b_{v,Q}$ is a multiple of the
$o$th coordinate vector.

Write $\omega_v=[K_v:\mathbf Q_p]/[K:\mathbf Q]$. Outside the
seeing places the local contributions to $H_Q$ have bounded sum.
This includes the archimedean places by integrality over the
affine coordinate ring and the bounded signed coordinates.
Thus
$$
                H_Q=\sum_{v\ {\rm seeing}\ Q}
                        \omega_v k_p(\log p)/d_Q+O(1).          \tag{3}
$$
Use one oriented point for each desired mark, with the same
orientation on any one ray. The sets of **rational** primes
in (3) for distinct marks are disjoint by the one-pole estimate.

We will use the following consequence twice. Suppose two distinct
marks have seeing places confined to a fixed finite set, with
$$
                          k_p=a_{v,Q} t+c_{v,Q}                 \tag{4}
$$
for one common real parameter $t$ and rational coefficients
from fixed finite lists. Then there are only effectively finitely
many such grids. Indeed (3) becomes $H_Q=L_Q t+O(1)$ where
$L_Q$ is from a finite list of rational linear combinations of
log primes. A zero coefficient gives bounded height. Otherwise
the two nonzero coefficients are distinct because their prime
sets are disjoint. Equality would contradict unique factorization
after clearing denominators and exponentiating. If their signs
differ, nonnegativity bounds $t$. If they agree choose
$\epsilon$ so the larger absolute coefficient exceeds
$1+\epsilon$ times the smaller, and use (1). These comparisons
are effective by rational approximation of the logarithms once
zero and equality are decided by the prime coefficients. All
terms called bounded here are effective.

## 2. Two independent rays in the actual row space

Let $c$ be the normal of a rank-three grid. Whenever $c\cdot r$
is nonzero, the places seeing a point of this ray in (2) belong
to a fixed finite set since $c\cdot m_v=0$. At a nonfull ray
we have more. Writing $b_{v,Q}=\beta_{v,Q}e_o$ gives
$$
                       k_p=-\beta_{v,Q}\frac{c_o}{c\cdot r}.
$$
Thus if two marks occur there, (4) applies. It follows that
apart from an effectively finite set **every nonfull ray with
at least two marks lies in $c^\perp$**.

As in the fixed-curve reduction we may assume that the geometric
rays span at most three dimensions. Four independent rays would
require four independent actual rows by (2), outside a finite
set. Choose a nonzero integral $h$ annihilating the rays. The
character $Z^h$ has zero divisor, so equals a Gaussian constant
$\kappa$, of modulus one if there is any grid. If it is a
unit, every actual row annihilates $h$, proving the stated
exception. Henceforth suppose $\kappa\notin\mu_4$. By switching
columns make $h$ nonnegative and primitive, replacing $\kappa$
accordingly.

The [local theorem](local.md) gives every vertex of
$[-1,1]^4\cap h^\perp$ as a ray, with at least two marks for
every nonfull vertex. Unless $h$ is a permutation of $(1,1,1,1)$
or $(1,1,0,0)$ the [polytope count](boundary.md#4-counting-the-necessary-cuts)
gives at least four opposite vertex pairs with at most two full.
Thus we have two distinct nonfull vertex rays $r_1,r_2$ with
$c\cdot r_i=0$, outside a finite set.

## 3. Two more vertices

Any three distinct vertex rays are independent. They have a
common extreme slot, which can be oriented to be positive.
Linear dependence would make three vertices in that face
collinear. Choose two other distinct vertex rays $r_3,r_4$.
Choose a rational vector $f$ so that $h,f$ form a basis for
the normals annihilating $r_1,r_2$. We have
$f\cdot r_i\ne0$ for $i=3,4$ by independence. Also $c$ is not
proportional to $h$, since the actual valuations of $Z^h=\kappa$
are not all zero. Scale $c$ to write $c=f+t h$.

The places seeing either of $r_3,r_4$ belong to a fixed finite
set since $c\cdot r_i=f\cdot r_i\ne0$. At these places (2)
gives
$$
              k_p=-\frac{h\cdot b_{v,Q}}{f\cdot r_i}\,t
                  -\frac{f\cdot b_{v,Q}}{f\cdot r_i}.
$$
Take one mark on each. This is precisely (4), proving effective
finiteness.

For $(1,1,0,0)$ the [fixed-product proof](zeros.md#1-a-fixed-product-of-two-roots)
works with arbitrary support. For $(1,1,1,1)$ the nonunit
argument in [the three-ray proof](three.md#1-the-constant-and-the-actual-rows)
also works without a support bound. Indeed outside the fixed
primes of $\kappa$ only the three full partitions are possible.
One is absent by rank three. The local theorem supplies its
geometric ray, making its pair product a nonconstant $S$-unit
at the points of interest, and the quartic there bounds it.
This proves the theorem.

For the consequence in the introduction, decompose the finitely
many exceptional equations. On any component compute the integer
kernel of the pole orders and a basis for it. Evaluate the
resulting constant characters. If a basis member has nonunit
constant, the nonunit proof suffices. Otherwise any basis member
fixes the actual normal in rank three. If the kernel is zero,
use four independent rays as above. This gives the claimed finite
list and effective height bound.
