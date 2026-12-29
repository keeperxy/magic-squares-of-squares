# Interpolation with one prime per lifted label

**2026-12-29. Proposed AI-generated proof, unrefereed.** This
removes the limiting patterns of [the one-axis result](one-axis.md)
and [the two-axis result](intermediate.md) without a rank
hypothesis. It uses the proposed interpolation results linked
below. No assertion of emptiness is made.

## 1. The conclusion

Let the center of a primitive magic square of nine distinct
positive integer squares be $e^2$. Use the four outer progressions
of the coefficient array $e^2(1+ia+jb)$ and the gcds of their
three integer roots. Opposite outer progressions form a pair.

**Theorem.** There is a computable finite list of proper curves
and points on the normalized signed surface containing all grids
in either of the following classes.

* At most **four** distinct primes divide $e$ and the two gcds
  of at least one pair are squares.
* At most **six** distinct primes divide $e$ and all four gcds
  are squares.

The conclusion includes unrestricted prime powers, intermediate
Gaussian indices and Gaussian rank four. Using
[Carlson's low-genus theorem](https://aixiv.online/abs/2612.02329v2)
and Faltings there are only finitely many primitive grids in
these two classes. This last assertion is ineffective. The
reduction to a computable proper closed set needs neither
of those two results.

We adapt [the interpolation on signed fibers](../four-prime-curves/progression-ends.md).
There a small character comes from an exact relation in rank
three. Here the boundary calculation instead gives the limiting
mass on **each individual axial sign**. This permits a separate
rate and even a separate orientation per sign, without an
exact relation. It is important to use the whole lifted curve
for interpolation. Opposite signs on the same direction must
remain disjoint on the same fixed fiber.

## 2. Three lists of parameters

Write $H=\log e$. A label in this proof refers to a nearest
direction with its axial sign when that sign is used. Each label
has just **one** prime. By [the four-prime separation](one-axis.md)
and [the six-prime separation](intermediate.md), to any prescribed
accuracy outside computable proper curves and bounded heights
we need only consider the following three patterns. In each
the nearest directions are given by nonzero signs and every
absolute index divided by its prime exponent is close to one.

| Pattern | Character $Y$ | Cover degree over signed surface | $d$ | Numbers $b_s$ |
| --- | --- | ---: | ---: | --- |
| Four nonmatching directions | Two edge slots | 1 | 16 | $4,4,4,4$ |
| Three directions with one matching pair of signs | Four slots | 2 | 48 | $16,16,8,8$ |
| Three directions with three pairs of signs | Four slots | 4 | 96 | $16,16,16,16,16,16$ |

In the first row the four directions have $n_c=n_d$ after the
possible exchange of axes. Use $Y=Z_c/Z_d$ up to a constant
unit. In the last two rows take the fourth direction of the
same parity missing from the list as exponent vector of $Y$.
In all cases switch columns by $Z_j\mapsto\mathrm i/Z_j$ so
$Y$ is the product of the indicated phases. This can change
$Y$ by a constant unit and preserves every offset. Continue
to read matching signs in the original coordinates.

In the table $d=\sum b_s$. With $p_s^{k_s}$ the prime power
in a label we have
$$
          k_s\log p_s/H=(b_s/d)(1+o(1)).                       \tag{1}
$$
In the second row the two labels with $b_s=16$ are the
nonmatching directions. Here and below a limit in a reduction
to curves means that any required fixed accuracy is obtained
after restricting to computable neighborhoods and excluding
computable proper equations and bounded heights. We will not
use finiteness on those equations in the proof of the reduction.

Let $y=Y(P)$ be the actual value at a grid. Set
$$
 n_s=|v_{\pi_s}(y)|,\qquad G=\sum_s n_s\log p_s .
$$
If the exceptional slot is in the product, $n_s$ is its gap
from full magnitude. Otherwise it is zero, also for a full
prime. Bounded $G$ gives finitely many computable values of
$y$, since its circle denominator is $\exp G$. Include these
fibers among the proper curves. No effective result on a fixed
fiber is needed. The character is nonconstant by its boundary
orders. For the other cases take $G$ as large as required.

Use only labels with $n_s>0$ for the rates and interpolation
lists. At the place where $y$ has a zero orient the nearest
vector by the pole orders there. Then the omitted slot is
positive in the product part of this vector. Put
$$
  l_s=k_s/n_s-2,\qquad S=\sum_{n_s>0} b_s/l_s .
$$
All used $l_s$ tend to infinity. Directly from (1),
$$
               S=o(1),\qquad H/G=(d/S)(1+o(1)).                \tag{2}
$$
Indeed $G/H=\sum_s(b_s/d)(1+o(1))/(l_s+2)$ over the used labels.
Fix $s_*$ maximizing $b_s/l_s$, so $b_{s_*}/(l_{s_*}S)\ge1/6$.

## 3. The lifted geometric fiber

Let $R$ be the first switched phase in the product for $Y$.
Use smooth projective models of the fibers. For the first row
the [degree-sixteen calculation](../four-prime-curves/pair-limit.md#2-a-curve-of-degree-sixteen)
gives an integral geometric generic fiber. There are four points
per oriented direction, all simple zeros or poles of $R$.

For the other two rows use [the fixed vertex](fixed-vertex.md#2-boundary-points-and-inertia)
or [the geometric generic fiber argument](../four-prime-curves/progression-ends.md#2-geometric-fibers).
On the signed surface the geometric generic fiber has eight
simple points per oriented direction of the three partitions.
At each, $R$ has a simple zero or pole, and these are all its
zeros and poles. The axial covers are étale at the boundary
and on the smooth affine chart. The degree-two or degree-four
cover stays geometrically connected on the generic fiber.

Here is the last assertion for the simultaneous cover.
Each nonempty product of the axial classes branches on at
least one affine exceptional conic, by
[the independent node orders](criterion.md#2-simultaneous-incidence).
If it became square on the geometric generic fiber, the
corresponding quadratic extension of the surface field over
algebraically closed constants would come by pullback from the
$Y$-line. Indeed the surface field is linearly disjoint from
algebraic extensions of the parameter field by geometric
integrality. Pass to a finite Galois parameter extension in
which the square root appears, and take the fixed field of
its index-two stabilizer.

Every nonzero finite fiber of $Y$ has a simple component
meeting the affine smooth locus. In fact the two horizontal
boundary curves with positive corners and with positive edges
have disjoint branch sets over the parameter line. In the
squared offset ratio $t=b/a$ description their equations are
$Y^2=t/(1-t^2)$ and its reciprocal. The discriminants in $t$
are $1+4Y^4$ and $4+Y^4$. The additional square roots in
the boundary field ramify only over zeros or poles of these
rational functions of $t$. Thus for the prescribed nonzero
finite value take an unramified horizontal point, where the
fiber is transverse and continues into the affine smooth locus.
Consequently a pulled-back square class unramified there must
be $1$ or $Y$. Neither branches on an affine exceptional conic,
since all phases are units there. This is a contradiction.

All geometric assertions needed here hold off a computable
finite list of parameter values by [the specialization argument](../four-prime-curves/progression-ends.md#2-geometric-fibers).
One may compute the generic function field over $R$, exclude
degree drops and reducible specializations by factor equations,
and spread out the smooth projective model and the marked
points. Include exceptional fibers in the list of curves.
In particular the genus $g$ on the retained fibers is fixed.

Each matched sign divides the points over a given oriented
direction equally, by (2) of
[the axial calculation](axial-boundary.md#2-splitting-on-the-surface).
On the horizontal component the normalized root is identically
that sign. Hence the partition by this sign is preserved by
continuation as the parameter varies. A nonmatching direction
in the second row uses both sheets together. This gives
exactly $b_s$ points per oriented label as in the table,
and $\deg R=d$. At $Y=0$ use the chosen orientation of each
used label, at $Y=\infty$ the opposite. **No point belongs to
both lists on the fixed fiber.** Even if two labels have the
same projective direction and opposite choices of orientation
at zero, their axial signs are different in either orientation.

## 4. End expansions and the missing points

Use $u=Y$ at zero and $u=1/Y$ at infinity. Work on one fixed
splitting cover of the parameter line for the boundary points
and their jets. In the first row the
[two-slot expansions](../four-prime-curves/pair-limit.md#3-marked-points-at-the-two-ends-of-the-product-parameter)
supply a fast parameter $T$ of order at least $l_s n_s$ at the
relevant place, with $u$ of order $n_s$. At zero the two ordinary
corner phases in their pole orientations have a ratio whose
initial square is $1$ or $-1$. Indeed the exceptional slot is
an edge, so the two corner offsets have equal absolute leading
multipliers. Two of the four points have each ratio sign. At
$s_*$ omit from full constraints the two points of the unused
sign at zero. The actual prime picks a single ratio in
$\mu_4$ modulo its Gaussian place, independently of any
extension.

For the other two rows use the
[four-slot chart](../four-prime-curves/progression-ends.md#3-local-coordinates-at-the-ends).
At zero take one positive slot $o$ as omission, the other $l$
and the negative slots $j,k$. Write
$$
 w=1/Z_l,\quad T=w/Y,\quad
 U_o=wZ_o=YU_j U_k,\qquad U_j=w/Z_j,\quad U_k=w/Z_k.
$$
After writing $D_j=A_jD_l+B_jD_o$, the equations are
$$
 U_j^2-w^4/U_j^2=-A_j(1-w^4)-B_j(U_o^2-w^4/U_o^2)
$$
and similarly for $k$. Substituting $w=YT$ gives integral
implicit expansions at odd primes with four choices of the
initial roots of $-A_j,-A_k$, signed powers of two. The two
possible omissions give four points each. At infinity invert
the phases and $Y$. In either chart $T$ has actual order
$k_s-n_s\ge l_s n_s$ and is a local parameter on the generic
fiber.

The same charts give all the lifted expansions. In the physical
pole orientation every inverse surviving phase is $T$ times
an integral series, since for the omitted slot the factor $Y$
cancels from $w/U_o$. Thus at a matching axis (2) in
[the axial calculation](axial-boundary.md#2-splitting-on-the-surface)
gives a unit square for the normalized root with leading value
one. Its two roots have signs $\pm1$ at $T=0$, also at $u=0$.
This is the sign at the endpoint in [the graph proof](intermediate.md#2-a-lifted-graph-and-its-local-orders).
For a nonmatching axis use the radicand with leading term
proportional to a **surviving** edge phase squared. Either
edge can be obtained by choosing $f_+$ or $f_-$. After
multiplication by $w^2$ this gives a unit with both simple
square roots over the constant field enlarged by $\sqrt2$.
Recover the partner by their product. In particular both
roots have Laurent series with bounded negative exponents in
$u,T$ and integral coefficients at odd places.

In the two four-slot rows, for each branch of the parameter
cover over zero, exactly half of the $b_{s_*}$ points have
the other omission from the actual one. Each of the four base
points of either omission has the same number of lifts of the
specified sign.
Use these points for the discount. In all three rows this gives
$$
                       m=b_{s_*}/2
$$
discounted points at zero and none at infinity. Their identities
may depend on the branch of the parameter cover. The **whole**
list per oriented label is independent of the branch on a
fixed fiber by §3. Only this whole-list property is needed
for the projections below.

For clarity the parameter cover itself can be taken split
unramified at both ends over a fixed number field. On the
horizontal curves the matching sign is constant, and the
nonmatching root divided by the appropriate surviving phase
is a constant square root of $\pm1/2$. Consequently the base
splitting cover already suffices after extending constants.
The implicit expansions at $T=0$ above and the two-slot
expansions supply all its branches. Their coefficients through
index $q$ have conjugate sizes and common denominators bounded
by $\exp(O(q+1))$, by the [simple implicit recursion](../paired-wide/near-equal.md#1-the-sixteen-choices-over-the-small-power).
These estimates persist for fixed rational formulas by Laurent
division. The expansions parametrize the local choices under
specialization at the gap primes, for both signs of the simple
roots. In particular the actual lift never uses a discounted
point there.

## 5. Frozen sections and interpolation

Fix a large integer $J$, set $B=J^2$ and let $D_\infty$ be
the reduced pole divisor of $R$ on the lifted fiber. Use a
basis $\Phi$ of $\mathcal L(BD_\infty)$ computed generically
and specialized at $Y=y$. Its dimension is $N=dB+1-g$.
At a pole of $R$ take the frame $R^{-B}\Phi$, at a zero use
$\Phi$. Initial jets at the listed points of total length
at most $dB-2g-2$ are independent even with one additional
evaluation $c_*$ at the actual lifted grid. This follows by
Riemann–Roch on the connected smooth fiber. Full prefixes are
unchanged as spaces by a change of uniformizer or unit frame.

The [basis and denominator argument](../four-prime-curves/progression-ends.md#4-a-space-of-sections-on-the-frozen-fiber)
works directly on the lifted fiber. Indeed over the generic
parameter the affine chart is smooth. Both axial roots on
each enabled axis, with their product prescribed, give its
finite étale lift since one radicand is a unit locally. Thus
each basis entry is polynomial in the signed and axial roots
over the parameter field. It is integral over the polynomial
ring in $R$ there, and in the pole frame integral over the
polynomial ring in $1/R$. Clear denominators of these three
presentations by multiplying the entire basis by one polynomial
in $Y$. Discard its exceptional fibers. The finite-place cost
of any entry then satisfies
$$
          -v(\Phi_i)\le B\max(0,-v(R))+O_B(|v(Y)|+1_v),         \tag{3}
$$
with $1_v$ supported on fixed primes, by the monic equations.
The archimedean sizes are bounded in terms of $B$ by the
polynomial expressions and bounded grid roots. The framed
series multiplied by $u^{C_B}$ for a fixed sufficiently large
$C_B$ are integral power series in $u,T$ at odd places.
Indeed the polynomial expressions first give Laurent series
bounded below in each variable and regularity on the generic
fiber cancels every negative power of $T$ identically. These
scalings do not change jet independence.

Choose a lift $P_*$ of $y$ on the fixed parameter cover.
For each point $x$ of the parameter cover over an end and each
listed expansion there, use the algebraic branch whose expansion
at $x$ supplies that point. Each framed jet coefficient on this
branch is a rational formula on the parameter cover. Evaluate
that formula at $P_*$ to obtain the frozen column indexed by
$x$, the branch and the jet order. Keep the interpolation
variable $Y$ separate. Changing $x$ can permute the branch
indices, without changing the spans of complete prefixes. Set
$$
 \begin{gathered}
 C=2g+10d+10,\quad q=\lfloor(dB-C)/S\rfloor,\quad
 D=\lfloor q/(16J)\rfloor,\qquad
 \rho=m/(l_{s_*} S)\ge1/12,\quad e_0=\lfloor\rho D\rfloor,\\
 \epsilon=1/10000,\quad
 T_0=\lceil q-e_0+4\epsilon D\rceil,\quad r=\lfloor\beta D\rfloor,
 \qquad 0<\beta<\epsilon .
 \end{gathered}                                                \tag{4}
$$
Take vector functions $\mathcal F$ of length $N$ on the
parameter cover, with poles bounded by $T_0$ times the fiber
of infinity. At each end use the regular frame, multiplying
by $Y^{-T_0}$ over infinity. Require contraction with the
frozen column of index $j\ge0$ at a listed point $P$ to vanish
to order
$$
            \max(0,\lceil q_P-jl_s\rceil),\qquad
 q_P=q-D\text{ at discounted points},\qquad q_P=q\text{ otherwise}.
$$
Only bounded jet indices occur since $q/l_s\le dB/b_s$.

We verify that the first $r$ Taylor coefficients of
$c_*^{\mathsf T}\mathcal F$ at $P_*$ range over $\mathbf C^r$.
Use the [dual differential and Wronskian argument](../hadamard-intermediate/interpolation.md#3-the-dual-differential)
as in [the one-end interpolation](../four-prime-curves/progression-ends.md#5-a-saving-at-one-end).
In case of failure the indicated differential has nonzero
principal part along $c_*$ at $P_*$. At the ends pole level
$k$ allows the span of prefixes of lengths
$\max(0,\lceil(q_P-k+1)/l_s\rceil)$ in the dual frames.

For $h=0,\ldots,J$ project away the first $\lceil hD/l_s\rceil$
columns at every point of each used label at **both** ends.
The projected-away spaces are fixed and nested by §§3–4.
At most $2JDS+2d$ columns are removed, so $c_*$ survives.
Since $N(1-\epsilon)^J<1$ for large $J$, at some $h<J$ the
dimension $w>0$ of the projected constant span drops by
at most $\epsilon w$ at the next projection. Levels above
$q-hD$ disappear and each of the next $D$ levels costs at
most $\epsilon w$ per branch.

Pair branches over opposite ends by any bijection. In the
middle range $hD+D-e_0<k\le q-(h+1)D$ pair level $k$ at
zero with $q-e_0+1-k$ at infinity. Before projection these
two lists include the removed prefixes, and their combined
length is at most
$$
       (q+e_0+1)S-mD/l_{s_*}+2d
                          \le (q+1)S+2d\le dB-2g-2 .
$$
Their supports are disjoint by §3. Therefore their images
after projection are disjoint by jet independence. Each
pair of levels costs at most $w$. Counting $w$ on each of
the bottom $hD+D-e_0$ levels at both ends, the cited Wronskian
inequality divided by $w$ and the splitting degree gives
$$
             T_0\le q-e_0+2\epsilon D+r+O_B(1).
$$
This contradicts (4) for small $S$ and proves the assertion.

## 6. Evaluating the auxiliary functions

Use [arithmetic on a fixed cover](../paired-wide/near-equal.md#4-arithmetic-on-a-fixed-cover)
with $Y$ as variable. The parameter has modulus one at all
archimedean places and height $G/2$. The splitting cover and
its coefficients satisfy the end estimates of §4. The
finitely many frozen columns are fixed rational formulas at
the chosen lift and have heights $O_B(1+G)$, excluding finitely
many exceptional fibers. The scalar rank in §5 is $\gg_B q$.
Consequently there is a vector satisfying the constraints
with integral coefficients in the cited basis and an index
$0\le j<r$ such that
$$
 I=\Pi(y)^j c_*^{\mathsf T}(\partial_j\mathcal F)(P_*)\ne0,
       \qquad \partial_j f=[v^j]f(Y(1+v)).
$$
The clearing polynomial $\Pi$ is fixed independently of
$\beta$. Put $C_1=\deg\Pi$ and choose $\beta$ so
$C_1\beta<\epsilon$. The logarithmic archimedean sizes of $I$
are $O_B(q+G)$ by §5 and the cited arithmetic estimate.

At a gap prime use orders in units $n_s$ on both ends. In
the regular frames each actual list has $q_P=q$. Its index
$i$ contributes at least
$$
             \max(0,\lceil q-i l_s\rceil)+i l_s\ge q
$$
including the tail, because $T$ has order at least $l_s n_s$.
In detail, at each extension of the chosen Gaussian place,
$P_*$ specializes to an end $x$ in the split unramified charts.
The actual local expansion selects one of the algebraic branches
indexed at this $x$. Its coefficients evaluated at $y$ are
exactly the columns frozen at $P_*$ with these indices, by
the implicit expansions of §4. The branch can change with the
extension. The constraints were imposed at every such $x$ and
for every branch. The divided derivative
preserves the constraints by integral binomial multipliers
on Laurent coefficients. The two parameter frames and the
clearing polynomial cost at most $T_0+C_1 j+O_B(1)$ in these
units. The two $R$ frames together cost at most $Bk_s$ in
ordinary orders. At unused primes the derivative is integral
and (3) gives the same $R$ cost with at most fixed constants.
Outside the center support use the integral polynomial
presentations. Fixed bad places cost $O_B(q+1)$ in total
by [the bad-place estimate](../four-prime-curves/progression-ends.md#6-specialization),
which uses convergence and exponential coefficient bounds for
large $n_s$ and the cleared derivative polynomials for bounded
$n_s$. This estimate applies verbatim with local parameter $Y$
instead of a square root and with the integral framed basis of §5.

Multiplying the absolute product formula by two gives
$$
       (2q-T_0-C_1 j-O_B(1))G-BH\le O_B(q+G).                  \tag{5}
$$
Choose $J$ sufficiently large. By (2) and (4) we have
$BH/G\le q+\epsilon D$ for sufficiently small prescribed
tolerances, since the fixed loss $C/S+1$ is $O(D/J)+1$.
But $e_0\ge D/12-1$, so (5) is impossible for sufficiently
small $S$ and large $G$. All choices use fixed effective
constants or finite algebraic operations as in the cited
arguments. This leaves only the computable proper equations
and bounded cases of §2, proving the theorem.
